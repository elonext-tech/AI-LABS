"""Opt-in proposal providers. Only the controller can approve or apply changes."""
from __future__ import annotations

import json
import math
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import tempfile

from ..policies import check

# One dedicated opt-in credential per provider. Never forward an ambient login.
KEYS = {
    "codex": "CODEX_API_KEY",
    "claude": "ANTHROPIC_API_KEY",
    "gemini": "GEMINI_API_KEY",
    "copilot": "COPILOT_GITHUB_TOKEN",
    "opencode": "OPENAI_API_KEY",
}
PROVIDERS = (*KEYS, "cursor")
LIMIT = 2 * 1024 * 1024


def _credential(name):
    return os.environ.get("ELONEXT_" + name.upper() + "_KEY", "")


def _executable(name):
    if name not in KEYS:
        return None
    # Do not search a product's working directory or relative PATH entries.
    trusted = os.pathsep.join(
        p for p in os.get_exec_path() if Path(p).is_absolute()
        and Path(p).resolve() != Path.cwd()
    )
    binary = shutil.which(name, path=trusted)
    if not binary or Path(binary).suffix.lower() in {".bat", ".cmd"}:
        return None
    return binary


def available(name: str) -> bool:
    """Local prerequisites only. Never call providers to estimate quota."""
    if name == "opencode" and not re.fullmatch(
            r"openai/[A-Za-z0-9._-]+", os.getenv("ELONEXT_OPENCODE_MODEL", "")):
        return False
    return bool(name in KEYS and _credential(name) and _executable(name))


def _command(name, root, prompt):
    if name == "codex":
        args = ["exec", "--sandbox", "read-only", "--skip-git-repo-check",
                "--ephemeral", "--json", "-c", 'web_search="disabled"']
        for feature in ("shell_tool", "unified_exec", "plugins", "apps",
                        "computer_use", "multi_agent", "multi_agent_v2"):
            args += ["--disable", feature]
        return args + ["-"], prompt
    if name == "claude":
        return ["-p", "--output-format", "json", "--tools=", "--strict-mcp-config",
                "--no-session-persistence", "--max-turns", "1"], prompt
    if name == "gemini":
        directory = root / ".gemini" / "policies"
        directory.mkdir(parents=True)
        (directory / "block.toml").write_text(
            '[[rule]]\ntoolName = "*"\ndecision = "deny"\npriority = 999\n',
            encoding="utf-8")
        return ["--output-format", "json", "-p", "Return only your text proposal."], prompt
    if name == "copilot":
        (root / "request.txt").write_text(prompt, encoding="utf-8")
        return ["-p", "Return only the requested proposal for the attached data.",
                "--attachment=request.txt", "--silent", "--disable-builtin-mcps",
                "--no-custom-instructions", "--no-ask-user", "--no-auto-update",
                "--disable-client-telemetry", "--sync-session=off",
                "--deny-tool=shell,write,read,url,web_fetch,web_search,task"], ""
    if name == "opencode":
        model = os.environ["ELONEXT_OPENCODE_MODEL"]
        if not re.fullmatch(r"openai/[A-Za-z0-9._-]+", model):
            raise ValueError("Invalid model")
        (root / "opencode.json").write_text(json.dumps({
            "permissions": [{"action": "*", "resource": "*", "effect": "deny"}]
        }), encoding="utf-8")
        return ["run", "--standalone", "--model", model], prompt
    raise ValueError("No safe headless adapter")


def _result(status, text="", tokens=None, cost=None):
    return dict(status=status, text=text, tokens=tokens, cost=cost,
                error="" if status == "ok" else status)


# Default pause after a usage limit when the provider does not say when it resets.
COOLDOWN = {"quota": 900, "budget": 3600}


def _retry_after(value):
    """Seconds from messages such as 'retry after 30', 'try again in 5 minutes'."""
    match = re.search(r"(?:retry[- _]after|try again in|resets? in)\D{0,4}(\d{1,9})\s*"
                      r"(s|sec|seconds?|m|min|minutes?|h|hours?)?\b", value)
    if not match:
        return None
    unit = (match.group(2) or "s")[0]
    return min(int(match.group(1)) * {"s": 1, "m": 60, "h": 3600}[unit], 86400)


def _failure(message):
    value = message.casefold()
    for status, markers in (
        ("budget", ("max_budget", "budget exceeded", "insufficient credit")),
        ("quota", ("rate limit", "rate_limit", "quota", "429", "usage limit")),
        ("context", ("context_length", "context window", "prompt is too long", "too many tokens")),
        ("denied", ("unauthorized", "invalid api key", "authentication", "forbidden", "401", "403")),
        ("temporary", ("timeout", "timed out", "network", "connection", "overloaded",
                       "unavailable", "502", "503", "504", "econnreset", "enotfound")),
    ):
        if any(marker in value for marker in markers):
            result = _result(status)
            if status in COOLDOWN:
                result["retry_after"] = _retry_after(value) or COOLDOWN[status]
            return result
    return _result("error")


def _usage(usage):
    values = [usage.get("input_tokens"), usage.get("output_tokens")]
    return sum(values) if all(type(n) is int and n >= 0 for n in values) else None


def _parse(name, output):
    tokens = cost = model = None
    text = output.strip()
    if name == "codex":
        text = ""
        finished = False
        for line in output.splitlines():
            event = json.loads(line)
            kind = event.get("type")
            if kind in ("turn.failed", "error"):
                return _failure(line)
            item = event.get("item", {})
            if kind == "item.completed" and item.get("type") == "agent_message":
                text = item["text"]
            if kind == "turn.completed":
                finished = True
                tokens = _usage(event.get("usage", {}))
                model = event.get("model")
        if not finished:
            return _result("error")
    if name in {"claude", "gemini"}:
        data = json.loads(output)
        if data.get("is_error") or data.get("error"):
            return _failure(output)
        model = data.get("model")
        if name == "claude":
            models = data.get("modelUsage")
            if isinstance(models, dict) and len(models) == 1:
                model = next(iter(models))
            text = data["result"]
            tokens = _usage(data.get("usage", {}))
            cost = data.get("total_cost_usd")
            if type(cost) not in (int, float) or not math.isfinite(cost) or cost < 0:
                cost = None
        else:
            text = data["response"]
            values = [m.get("tokens", {}).get("total")
                      for m in data.get("stats", {}).get("models", {}).values()]
            if values and all(type(n) is int and n >= 0 for n in values):
                tokens = sum(values)
    if not isinstance(text, str) or not text.strip():
        return _result("error")
    result = _result("ok", text.strip(), tokens, cost)
    if isinstance(model, str) and re.fullmatch(r"[a-zA-Z0-9._:/-]{1,100}", model):
        result["model"] = model
    return result


def _invoke(argv, root, env, payload, timeout):
    # Files avoid pipe deadlocks and unbounded memory use on verbose providers.
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        with subprocess.Popen(argv, cwd=root, env=env, shell=False,
                              stdin=subprocess.PIPE, stdout=out, stderr=err,
                              start_new_session=(os.name == "posix")) as proc:
            try:
                proc.communicate(payload.encode("utf-8"), timeout=timeout)
            except BaseException:
                if os.name == "posix":
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                else:
                    proc.kill()
                raise
            if max(out.tell(), err.tell()) > LIMIT:
                return _result("error")
            out.seek(0)
            err.seek(0)
            output = out.read(LIMIT).decode("utf-8")
            if proc.returncode:
                return _failure(err.read(LIMIT).decode("utf-8", "replace") + output)
    return output


def run(name: str, prompt: str, timeout: float, *, authorized=False) -> dict:
    """One bounded attempt. Authorization must come from a trusted task policy."""
    if authorized is not True or not isinstance(prompt, str) or not prompt.strip():
        return _result("denied")
    if type(timeout) not in (int, float) or not math.isfinite(timeout) or timeout <= 0:
        return _result("denied")
    if not available(name):
        return _result("unavailable")
    try:
        check(prompt)
    except ValueError:
        return _result("denied")
    keys = tuple(_credential(p) for p in KEYS if _credential(p))
    if any(key in prompt for key in keys):
        return _result("denied")
    try:
        with tempfile.TemporaryDirectory(prefix="elo-proposal-") as tmp:
            root = Path(tmp)
            binary = _executable(name)
            if not binary:
                return _result("unavailable")
            # Never forward the controller's authenticated account or product env.
            env = {"HOME": tmp, "USERPROFILE": tmp, "TMPDIR": tmp, "TEMP": tmp,
                   "TMP": tmp, "CODEX_HOME": tmp, "COPILOT_HOME": tmp,
                   "PATH": os.pathsep.join([str(Path(binary).parent), os.defpath]),
                   "LANG": "C.UTF-8", "NO_COLOR": "1", KEYS[name]: _credential(name)}
            if os.name == "nt":
                env["SystemRoot"] = os.environ["SystemRoot"]
            args, payload = _command(name, root, prompt)
            raw = _invoke([binary, *args], root, env, payload, timeout)
            if isinstance(raw, dict):
                return raw
            result = _parse(name, raw)
            if any(key in result["text"] or key in result.get("model", "") for key in keys):
                return _result("denied")
            try:
                check(result["text"])
                check(result.get("model", ""))
            except ValueError:
                return _result("denied")
            return result
    except subprocess.TimeoutExpired:
        return _result("temporary")
    except OSError:
        return _result("unavailable")
    except (TypeError, KeyError, ValueError, AttributeError, OverflowError):
        return _result("error")
