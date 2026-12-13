"""Validate catalog metadata, local documentation links and the staged tree."""
import hashlib
import json
import re
from pathlib import Path
from guard import inspect

ROOT = Path(__file__).resolve().parents[1]


def validate(items, root=ROOT):
    names = set()
    if not isinstance(items, list) or not items:
        raise ValueError('Missing resources')
    for entry in items:
        for key in 'name category version author license platform compatibility install docs status history path'.split():
            if not isinstance(entry.get(key), str) or not entry[key].strip():
                raise ValueError(key)
        if not isinstance(entry.get('dependencies'), list):
            raise ValueError('dependencies')
        if not all(entry.get('description', {}).get(k) for k in ['pt', 'en']):
            raise ValueError('translations')
        if entry['name'].casefold() in names or entry['status'] not in ('Stable','Beta','Experimental','Deprecated'):
            raise ValueError('Duplicate or invalid status')
        names.add(entry['name'].casefold())
        if not re.fullmatch(r'\d+\.\d+\.\d+', entry['version']) or entry['license'] != 'MIT':
            raise ValueError('Version or license requires review')
        for key in ('path','docs','history'):
            file = (root / entry[key]).resolve()
            if not file.is_relative_to(root) or not file.is_file():
                raise ValueError(key)
        if hashlib.sha256((root/entry['path']).read_bytes()).hexdigest() != entry.get('sha256'):
            raise ValueError('Integrity mismatch '+entry['name'])
    paths = {e['path'] for e in items}
    for skill in root.glob('skills/*/SKILL.md'):
        if skill.relative_to(root).as_posix() not in paths:
            raise ValueError('Unregistered skill')
    for doc in root.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            if link.startswith(('https://','#')):
                continue
            target = (doc.parent / link.split('#')[0]).resolve()
            if not target.is_relative_to(root) or not target.exists():
                raise ValueError(f'Invalid local link {doc.name} {link}')


if __name__ == '__main__':
    validate(json.loads((ROOT/'catalog.json').read_text()))
    findings = inspect(ROOT)
    if findings:
        raise SystemExit(str(dict(findings)))
    print('Catalog, local links and Git index OK')
