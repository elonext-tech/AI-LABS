"""Local adapters only. The fixture never uses a network or a real account."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from orchestration import providers as p


class Providers(unittest.TestCase):
    def test_no_consent_or_unknown_name(self):
        with patch.object(p, '_invoke') as launch:
            self.assertEqual(p.run('codex', 'hello', 1)['status'], 'denied')
            self.assertFalse(p.available('arbitrary-command'))
            self.assertFalse(p.available('cursor'))
            self.assertEqual(p.run('claude', 'a', -1, authorized=True)['status'], 'denied')
            launch.assert_not_called()

    def test_opt_in(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "mock"}, clear=True):
            self.assertFalse(p.available("codex"))

    def test_json_formats(self):
        usage = {"input_tokens": 4, "output_tokens": 8}
        text = json.dumps({"result": "done", "usage": usage, "total_cost_usd": 0.5})
        self.assertEqual(p._parse("claude", text), p._result("ok", "done", 12, 0.5))
        answer = {"response": "ok", "stats": {"models": {"model": {"tokens": {"total": 10}}}}}
        self.assertEqual(p._parse("gemini", json.dumps(answer))["tokens"], 10)
        incomplete = '{"type":"item.completed","item":{"type":"agent_message","text":"a"}}'
        self.assertEqual(p._parse("codex", incomplete)["status"], "error")
        complete = incomplete + '\n' + json.dumps({"type":"turn.completed", "usage":usage})
        self.assertEqual(p._parse("codex", complete), p._result("ok", "a", 12))
        self.assertIsNone(p._parse("copilot", "ok")["tokens"])
        self.assertIsNone(p._parse("opencode", "ok")["cost"])

    def test_failures_never_forward_raw_logs(self):
        for message, status in [("quota exhausted", "quota"), ("network down", "temporary"),
                                ("context window exceeded", "context"), ("401", "denied"),
                                ("budget exceeded", "budget"), ("unknown", "error")]:
            result = p._failure(message + " private data")
            self.assertEqual(result.pop("retry_after", None), p.COOLDOWN.get(status))
            self.assertEqual(result, p._result(status))

    def test_retry_after(self):
        for message, seconds in [("429 rate limit, retry after 30", 30),
                                 ("Usage limit reached. Try again in 5 minutes", 300),
                                 ("quota resets in 2h", 7200),
                                 ("quota retry-after: 99999999", 86400)]:
            self.assertEqual(p._failure(message)["retry_after"], seconds)

    def test_filter_and_isolation(self):
        codes = {"ELONEXT_" + x.upper() + "_KEY": "fixture-" + x for x in p.KEYS}
        codes["ELONEXT_OPENCODE_MODEL"] = "openai/approved"
        with patch.dict(os.environ, codes), patch.object(p, "_executable", return_value="/bin/mock"):
            with patch.object(p, "_invoke", return_value="fixture-claude") as call:
                for name in p.KEYS:
                    result = p.run(name, "private test objective", 3, authorized=True)
                    self.assertNotEqual(result["status"], "ok")
                    argv, directory, env, _, _ = call.call_args.args
                    self.assertNotIn("private test objective", str(argv))
                    self.assertFalse(directory.exists())
                    self.assertEqual([x for x in env if x in p.KEYS.values()], [p.KEYS[name]])
                    self.assertNotIn("GH_TOKEN", env)
            with patch.object(p, "_invoke") as call:
                for prompt in ("fixture-claude", "password=example", "abc@example.invalid"):
                    self.assertEqual(p.run("codex", prompt, 2, authorized=True)["status"], "denied")
                call.assert_not_called()

    def test_temporary_policy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p._command("gemini", root, "test")
            self.assertIn('decision = "deny"', (root/".gemini/policies/block.toml").read_text())
            with patch.dict(os.environ, {"ELONEXT_OPENCODE_MODEL": "openai/test"}):
                p._command("opencode", root, "test")
                policy = json.loads((root/"opencode.json").read_text())
                self.assertEqual(policy["permissions"][0]["effect"], "deny")

    @unittest.skipUnless(os.name == "posix", "POSIX executable fixture")
    def test_real_local_process_success_timeout_and_quota(self):
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp)/"claude"
            exe.write_text(f"#!{sys.executable}\n" + """
import sys, os, time
value = sys.stdin.read()
assert '--tools=' in sys.argv
assert os.environ['ANTHROPIC_API_KEY']=='local-fake'
assert os.getcwd()==os.environ['HOME']
if value=='wait':
    time.sleep(10)
if value=='limit':
    sys.exit('quota exceeded')
print('{"result":"completed"}')
""")
            exe.chmod(0o700)
            with patch.dict(os.environ, {"PATH": tmp, "ELONEXT_CLAUDE_KEY":"local-fake"}, clear=True):
                for value, timeout, status in [("hello", 5, "ok"), ("limit", 5, "quota"),
                                               ("wait", 0.1, "temporary")]:
                    result = p.run("claude", value, timeout, authorized=True)
                    self.assertEqual(result["status"], status)

    @unittest.skipUnless(shutil.which("codex"), "No local Codex binary")
    def test_codex_arguments_against_cli_help(self):
        with tempfile.TemporaryDirectory() as tmp:
            args, _ = p._command("codex", Path(tmp), "")
            result = subprocess.run([shutil.which("codex"), *args[:-1], "--help"],
                                    cwd=tmp, capture_output=True, timeout=10,
                                    env={"HOME":tmp,"CODEX_HOME":tmp,"PATH":os.environ["PATH"]})
            self.assertEqual(result.returncode, 0)
            self.assertIn(b"--sandbox", result.stdout)
