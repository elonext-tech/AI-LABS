"""Static checks for the code blocks in each skill's Example section.

Phase 7.0 testing lab, structural layer. A block is "validated" only when a
local parser or compiler accepts it: Python (compile), JSON, TOML, CSV
(consistent column count), YAML (safe_load, when PyYAML exists), shell (bash -n) and JavaScript (node --check, when
node exists). Other languages are reported as "not tested", never as passed.
Nothing is executed: compile and syntax checks only, in a temporary folder,
with no network and no credentials.
"""
import ast
import csv
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from orchestration.skillparts import sections  # noqa: E402
try:
    import yaml
    from yaml import YAMLError
except ImportError:  # optional: without PyYAML, YAML blocks stay "not tested"
    yaml, YAMLError = None, ValueError

BLOCK = re.compile(r'```([\w+-]*)\n(.*?)```', re.S)
NODE = shutil.which('node')
BASH = shutil.which('bash')


def blocks(example):
    return [(lang.lower(), body) for lang, body in BLOCK.findall(example or '')]


def check(lang, body):
    """Return (status, detail): validated, failed or not tested."""
    try:
        if lang in ('python', 'py'):
            ast.parse(body)
            return 'validated', 'python ast'
        if lang == 'json':
            json.loads(body)
            return 'validated', 'json'
        if lang in ('yaml', 'yml') and yaml:
            list(yaml.safe_load_all(body))
            return 'validated', 'yaml safe_load'
        if lang == 'toml':
            tomllib.loads(body)
            return 'validated', 'toml'
        if lang == 'csv':
            rows = [r for r in csv.reader(io.StringIO(body.strip())) if r]
            widths = {len(r) for r in rows if not r[0].startswith('#')}
            if len(rows) >= 2 and len(widths) == 1:
                return 'validated', f'csv {len(rows)} linhas x {widths.pop()} colunas'
            return 'failed', f'csv com larguras {sorted(widths)}'
        if lang in ('bash', 'sh', 'shell') and BASH:
            run = subprocess.run([BASH, '-n'], input=body, text=True, capture_output=True, timeout=20)
            return ('validated', 'bash -n') if run.returncode == 0 else ('failed', run.stderr.strip()[:200])
        if lang in ('js', 'javascript', 'mjs') and NODE:
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp)/'example.mjs'
                path.write_text(body, encoding='utf-8')
                run = subprocess.run([NODE, '--check', str(path)], capture_output=True, text=True, timeout=20)
            return ('validated', 'node --check') if run.returncode == 0 else ('failed', run.stderr.strip()[-200:])
    except (SyntaxError, ValueError, tomllib.TOMLDecodeError, YAMLError) as error:
        return 'failed', f'{lang}: {error}'[:200]
    return 'not tested', f'sem verificador local para {lang or "bloco sem linguagem"}'


def lab(text):
    """Summary for one SKILL.md: overall status and one entry per block."""
    body = text.split('\n---', 2)[-1] if text.startswith('---') else text
    example = sections(body).get('example', '')
    found = [dict(lang=lang or 'text', status=s, detail=d)
             for lang, code in blocks(example) for s, d in [check(lang, code)]]
    if not found:
        return dict(status='no code', blocks=[])
    statuses = {b['status'] for b in found}
    status = 'failed' if 'failed' in statuses else 'validated' if statuses == {'validated'} else \
        'partial' if 'validated' in statuses else 'not tested'
    return dict(status=status, blocks=found)


if __name__ == '__main__':
    report = {p.parent.name: lab(p.read_text('utf-8')) for p in sorted((ROOT/'skills').glob('*/SKILL.md'))}
    from collections import Counter
    print(json.dumps(Counter(r['status'] for r in report.values()), ensure_ascii=False))
    for name, r in report.items():
        if r['status'] == 'failed':
            print(name, [b['detail'] for b in r['blocks'] if b['status'] == 'failed'])
