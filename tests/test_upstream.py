import hashlib
import json
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]/'upstream'


class Vendor(unittest.TestCase):
    def test_license_and_integrity(self):
        meta=json.loads((ROOT/'provenance.json').read_text())
        base=ROOT/'pm-skills'
        self.assertIn('Copyright (c) 2026 Pawel Huryn',(base/'LICENSE').read_text())
        self.assertEqual({p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file()},set(meta['files']))
        for path,record in meta['files'].items():
            file=base/path
            self.assertFalse(file.is_symlink())
            self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(),record['sha256'],path)
            self.assertTrue(path=='LICENSE' or path.endswith(('.md','plugin.json')))
            text=file.read_text()
            self.assertNotRegex(text, r'[\u200b-\u200f\u202a-\u202e\u2066-\u2069]')
            self.assertNotRegex(text,r'(?i)ignore (all )?(previous|prior) instructions|<script\b|\bcurl\s+https?://')
            if path.endswith('plugin.json'):
                self.assertFalse(set(json.loads(text)) & {'hooks','mcpServers','lspServers'})

    def test_documents(self):
        rows=json.loads((ROOT/'index.json').read_text())
        self.assertEqual(len(rows),len(set(e['path'] for e in rows)))
        for e in rows:
            self.assertEqual(e['license'],'MIT')
            self.assertTrue((ROOT.parent/e['path']).is_file())
            if e['category']=='skills':
                self.assertTrue((ROOT.parent/e['path']).read_text().startswith('---'))

    def test_engineering_pack(self):
        base=ROOT/'engineering'
        manifest=json.loads((ROOT/'engineering.json').read_text())['files']
        self.assertIn('Copyright (c) 2026 Matt Pocock',(base/'LICENSE').read_text())
        self.assertEqual({p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file()},set(manifest))
        for p,entry in manifest.items():
            f=base/p
            self.assertFalse(f.is_symlink())
            self.assertTrue(p=='LICENSE' or p.endswith(('.md','agents/openai.yaml')))
            self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(),entry['sha256'])
            if p.endswith('.md'):
                self.assertIn('EloNext documentation adaptation',f.read_text())
                self.assertNotRegex(f.read_text(),r'(?i)<script\b|ignore previous instructions|\bcurl\s+https?://')
