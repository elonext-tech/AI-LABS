"""Refresh integrity fields after manual review, never on an untrusted import."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def refresh():
    catalog = root/'catalog.json'
    records = [r for r in json.loads(catalog.read_text()) if not r['path'].startswith('upstream/')]
    vendor = json.loads((root/'upstream/index.json').read_text())
    for r in vendor:
        r['title'] = r['path'].split('/')[-2] if r['category']!='commands' else Path(r['path']).stem
    for r in records + vendor:
        path = (root/r['path']).resolve()
        if not path.is_relative_to(root):
            raise ValueError('Path outside library')
        r['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    catalog.write_text(json.dumps(records+vendor, indent=2,ensure_ascii=False)+'\n')


if __name__=='__main__':
    refresh()
