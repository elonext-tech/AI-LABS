import base64
import collections
import hashlib
import json
import unittest
from scripts.references import SOURCES, TOPICS, ROOT


class Portal(unittest.TestCase):
    def test_index(self):
        rows=json.loads((ROOT/'discovery/references.json').read_text())
        seen=set()
        topics={(e['category'],e['name'].lower()):'local'
                for e in json.loads((ROOT/'catalog.json').read_text())}
        for name,kind,platform,topic,repo,rev,path in rows:
            self.assertIn(repo,SOURCES)
            self.assertRegex(rev,'^[0-9a-f]{40}$')
            self.assertRegex(path,'^[a-zA-Z0-9._/-]+$')
            self.assertNotIn('..',path.split('/'))
            self.assertFalse(path.startswith('/'))
            self.assertIn(kind,('skills','plugins'))
            self.assertTrue(path.endswith('/SKILL.md' if kind=='skills' else '/plugin.json'))
            key=kind,platform,name.lower()
            self.assertNotIn(key,seen)
            seen.add(key)
            topics.setdefault((kind,name.lower()),topic)
        counts=collections.Counter((kind,topic) for (kind,_),topic in topics.items())
        for topic in TOPICS:
            for kind in ['plugins','skills']:
                self.assertGreaterEqual(counts[kind,topic],100,(kind,topic))

    def test_policy(self):
        html=(ROOT/'index.html').read_text()
        self.assertIn("default-src 'none'",html)
        self.assertNotIn('unsafe-inline',html)
        self.assertNotIn('innerHTML',html)
        self.assertLess(len(html.encode()),15000)
        self.assertNotIn('SKILL.md',html)
        self.assertEqual(html.count("tree/main/skills/"),6)
        self.assertNotIn('DATA_HERE',html)
        for name in ('app.js','lights.js','font.css','style.css'):
            body=(ROOT/'portal'/name).read_bytes()
            self.assertIn('sha384-'+base64.b64encode(hashlib.sha384(body).digest()).decode(),html)
            self.assertNotIn(b'innerHTML',body)
        self.assertIn('rel="icon"',html)
        self.assertTrue((ROOT/'branding/portal.png').is_file())

    def test_unique_sources(self):
        rows=json.loads((ROOT/'discovery/references.json').read_text())
        self.assertEqual(len(rows),len({(r[1],r[4],r[6]) for r in rows}))
