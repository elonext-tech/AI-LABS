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
        for tag in ['style','script']:
            self.assertEqual(html.count('<'+tag+'>'),1)
            body=html.split('<'+tag+'>')[1].split('</'+tag+'>')[0]
            self.assertIn('sha256-'+base64.b64encode(hashlib.sha256(body.encode()).digest()).decode(),html)
