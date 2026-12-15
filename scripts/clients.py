"""Load the first-party skills in real clients without credentials or model calls.

- Agent Skills reference validator (skills-ref, agentskills.io) on every skill.
- Gemini CLI: `gemini skills list` in a temporary trusted project with all skills.
- Codex CLI: `codex debug prompt-input` (the model-visible prompt, built locally)
  with all skills, and with each department's 20 skills.
Claude Code and agent loading need a signed-in session and are reported as not run.
Everything happens in a temporary directory with a temporary HOME; nothing is sent.

Usage: python3 scripts/clients.py [--out results.json]
Binaries: GEMINI_BIN and CODEX_BIN, or gemini and codex on PATH."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from orchestration.departments import registry  # noqa: E402

SKILLS = sorted(p.name for p in (ROOT/'skills').iterdir() if (p/'SKILL.md').is_file())


def run(cmd, cwd, home, timeout=180):
    env = {'PATH': os.environ.get('PATH', ''), 'HOME': str(home), 'CODEX_HOME': str(home/'.codex'),
           'USERPROFILE': str(home), 'LANG': 'C.UTF-8', 'NO_COLOR': '1', 'CI': '1'}
    if os.name == 'nt':  # .cmd shims need the shell and the Windows system variables
        for key in ('SystemRoot', 'ComSpec', 'PATHEXT', 'TEMP', 'TMP', 'APPDATA', 'LOCALAPPDATA'):
            env[key] = os.environ.get(key, '')
    # Output goes to a file: Node CLIs that exit right after a large write can lose
    # the end of it on a pipe (seen on macOS with gemini skills list).
    with tempfile.TemporaryFile() as out:
        proc = subprocess.run(cmd, cwd=cwd, env=env, stdout=out, stderr=subprocess.STDOUT, timeout=timeout)
        out.seek(0)
        return proc.returncode, out.read().decode('utf-8', errors='replace')


def version(binary, home, cwd):
    code, out = run([binary, '--version'], cwd, home, 60)
    lines = [x for x in out.splitlines() if re.search(r'\d+\.\d+', x) and 'WARNING' not in x]
    return lines[-1].strip() if code == 0 and lines else None


def reference():
    try:
        from skills_ref.validator import validate
    except ImportError:
        return dict(result='not run', reason='missing: skills-ref')
    errors = {name: validate(ROOT/'skills'/name) for name in SKILLS}
    bad = {k: v for k, v in errors.items() if v}
    import importlib.metadata
    return dict(result='passed' if not bad else 'failed', tool='skills-ref ' + importlib.metadata.version('skills-ref'),
                valid=len(SKILLS) - len(bad), total=len(SKILLS), errors=dict(list(bad.items())[:10]))


def project(tmp, folder, names):
    target = tmp/'project'/folder
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    for name in names:
        shutil.copytree(ROOT/'skills'/name, target/name)
    return tmp/'project'


def gemini(tmp):
    binary = os.environ.get('GEMINI_BIN') or shutil.which('gemini')
    if not binary:
        return dict(result='not run', reason='missing: gemini')
    home = tmp/'home'
    (home/'.gemini').mkdir(parents=True, exist_ok=True)
    proj = project(tmp, '.gemini/skills', SKILLS)
    (home/'.gemini'/'trustedFolders.json').write_text(json.dumps({str(proj): 'TRUST_FOLDER'}))
    code, out = run([binary, 'skills', 'list'], proj, home)
    found = set(re.findall(r'^([a-z0-9-]+) \[Enabled\]', out, re.M))
    missing = sorted(set(SKILLS) - found)
    return dict(result='passed' if code == 0 and not missing else 'failed', client='Gemini CLI ' + str(version(binary, home, proj)),
                command='gemini skills list', listed=len(found & set(SKILLS)), total=len(SKILLS), missing=missing[:20])


def codex(tmp):
    binary = os.environ.get('CODEX_BIN') or shutil.which('codex')
    if not binary:
        return dict(result='not run', reason='missing: codex')
    home = tmp/'home'
    (home/'.codex').mkdir(parents=True, exist_ok=True)

    def listed(names):
        proj = project(tmp, '.agents/skills', names)
        code, out = run([binary, 'debug', 'prompt-input', 'ok'], proj, home)
        return code, set(re.findall(r'- ([a-z0-9][a-z0-9-]+): \(file: r\d+/', out.replace('\\n', '\n'))) & set(names)

    code, full = listed(SKILLS)
    departments = {}
    for dep_id, dep in registry().items():
        c, got = listed(dep['skills'])
        departments[dep_id] = len(got) if c == 0 else None
    complete = sum(1 for d, n in departments.items() if n == len(registry()[d]['skills']))
    missing = sorted(set(SKILLS) - full)
    return dict(result='passed' if code == 0 and complete == len(departments) else 'failed',
                client='Codex CLI ' + str(version(binary, home, tmp)), command='codex debug prompt-input',
                all_skills_listed=len(full), total=len(SKILLS), first_missing=missing[:5],
                departments_complete=complete, departments=len(departments),
                note='Com todas as skills no projeto, o catálogo do prompt lista apenas parte delas; instale por departamento.'
                     if missing else '')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out')
    args = ap.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        report = dict(reference=reference(), gemini=gemini(tmp), codex=codex(tmp),
                      claude_code=dict(result='not run', reason='missing: credentials (loading needs a signed-in session)'))
    text = json.dumps(report, ensure_ascii=False, indent=1)
    print(text)
    if args.out:
        Path(args.out).write_text(text + '\n', encoding='utf-8')
    return 1 if any(v['result'] == 'failed' for v in report.values()) else 0


if __name__ == '__main__':
    sys.exit(main())
