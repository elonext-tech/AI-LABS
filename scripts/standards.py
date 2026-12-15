"""Publication standards for the tracked tree (docs/governance.md, "Padrões de publicação").

Checks: promotional tool signatures, conversational assistant filler, temporary
files, unfinished-code markers, portal links to missing files, counts in the
READMEs that differ from catalog.json, and indicator data without evidence.
Secrets and private paths are checked by scripts/guard.py. Third-party material
(upstream/, discovery/) keeps its original text and is skipped.

Usage: python3 scripts/standards.py   (exit 1 and one line per finding)"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THIRD_PARTY = ('upstream/', 'discovery/')
TEXT = ('.md', '.py', '.js', '.html', '.css', '.json', '.toml', '.yml', '.yaml', '.txt', '.xml')
# Built from parts so this file does not match itself.
PROMO = re.compile('|'.join([
    r'generated (with|by) \[?(claude|chatgpt|codex|gemini|copilot)',
    r'(made|built|written|powered) (with|by) (claude|chatgpt|codex|gemini|copilot)\b',
    r'(gerado|feito|criado|escrito) (com|pelo|pela|por) (o |a )?(claude|chatgpt|codex|gemini|copilot)\b',
    '\U0001f916' + r'\s*generated']), re.I)
FILLER = re.compile('|'.join([
    r'\bas an ai( language model)?\b', r'\bi hope this helps\b', r'\bcertainly! here',
    r'\bcomo (um )?modelo de linguagem\b', r'\bespero (que isso|ter) ajud', r'\bclaro! aqui est']), re.I)
TEMP = re.compile(r'(^|/)(__pycache__|\.ipynb_checkpoints|\.pytest_cache|checkpoints)(/|$)|'
                  r'(\.tmp|\.temp|\.bak|\.orig|\.rej|\.swp|\.swo|~|\.pyc|\.log)$|(^|/)(\.DS_Store|Thumbs\.db)$', re.I)
UNFINISHED = re.compile(r'\b(TODO|FIXME|XXX|HACK)\b')
CODE_DIRS = ('scripts/', 'orchestration/', 'portal/', 'tests/', '.github/')
BLOB = re.compile(r'https://github\.com/elonext-tech/AI-LABS/blob/main/([^"#?\s]+)')
COMPAT = {'validada', 'parcialmente validada', 'simulada', 'não testada'}
SUITE = {'passed', 'failed', 'not run'}


def tracked():
    out = subprocess.check_output(['git', '-C', str(ROOT), 'ls-files', '-z'])
    return [n for n in out.decode('utf-8').split('\0') if n]


def readme_counts(catalog):
    own = sum(1 for e in catalog if e.get('author') == 'EloNext')
    expected = {'README.md': [(r'\*\*(\d+) entradas\*\*', len(catalog)), (r'\*\*(\d+) entradas da EloNext\*\*', own),
                              (r'\*\*(\d+) entradas de terceiros\*\*', len(catalog) - own)],
                'README.en.md': [(r'\*\*(\d+) entries\*\*', len(catalog)), (r'\*\*(\d+) EloNext entries\*\*', own),
                                 (r'\*\*(\d+) third-party entries\*\*', len(catalog) - own)]}
    for name, rules in expected.items():
        text = (ROOT/name).read_text('utf-8')
        for pattern, value in rules:
            m = re.search(pattern, text)
            if not m or int(m.group(1)) != value:
                yield f'{name}: count for {pattern!r} should be {value}'


def findings():
    names = tracked()
    for name in names:
        if TEMP.search(name):
            yield f'{name}: temporary or cache file'
        if name.startswith(THIRD_PARTY) or not name.endswith(TEXT) or name == 'scripts/standards.py':
            continue
        path = ROOT/name
        if not path.is_file():
            continue
        text = path.read_text('utf-8', errors='replace')
        if PROMO.search(text):
            yield f'{name}: promotional tool signature'
        if FILLER.search(text) and not name.startswith('skills/'):
            yield f'{name}: conversational assistant filler'
        if name.startswith(CODE_DIRS) and name != 'tests/test_standards.py' and UNFINISHED.search(text):
            yield f'{name}: unfinished-code marker'
    for source in ('scripts/market.html', 'scripts/market.py'):
        for rel in BLOB.findall((ROOT/source).read_text('utf-8')):
            if not (ROOT/rel).exists():
                yield f'{source}: portal link to missing {rel}'
    catalog = json.loads((ROOT/'catalog.json').read_text('utf-8'))
    yield from readme_counts(catalog)
    for row in json.loads((ROOT/'docs/compatibility.json').read_text('utf-8'))['platforms']:
        if row['status'] not in COMPAT or not row.get('evidence', '').strip():
            yield f"docs/compatibility.json: {row['name']} needs a known status and evidence"
    # Suite results are private records; check them where the private checkout exists.
    sys.path.insert(0, str(ROOT))
    from orchestration.lab import RESULTS
    if RESULTS.exists():
        for suite, row in json.loads(RESULTS.read_text('utf-8'))['suites'].items():
            if row['result'] not in SUITE or (row['result'] == 'not run' and not row.get('reason')):
                yield f'private lab/results.json: suite {suite} needs a known result and, if not run, a reason'


def main():
    found = list(findings())
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main())
