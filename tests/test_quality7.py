import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from examplelab import check, lab  # noqa: E402
import quality7  # noqa: E402


class ExampleLab(unittest.TestCase):
    def test_checks(self):
        self.assertEqual(check('python', 'x = 1\n')[0], 'validated')
        self.assertEqual(check('python', 'def (:\n')[0], 'failed')
        self.assertEqual(check('json', '{"a": 1}')[0], 'validated')
        self.assertEqual(check('csv', 'a,b\n1,2\n')[0], 'validated')
        self.assertEqual(check('csv', 'a,b\n1,2,3\n')[0], 'failed')
        self.assertEqual(check('kotlin', 'val x = 1')[0], 'not tested')

    def test_no_broken_example(self):
        broken = {p.parent.name for p in (ROOT/'skills').glob('*/SKILL.md')
                  if lab(p.read_text('utf-8'))['status'] == 'failed'}
        self.assertEqual(broken, set())


class Score(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(sum(a+e for a, e in quality7.WEIGHTS.values()), 100)
        self.assertEqual(sum(a for a, _ in quality7.WEIGHTS.values()), 79)

    @unittest.skipUnless(quality7.INVENTORY.exists(), 'private records not checked out (runs in ELONEXT-INTERNAL CI)')
    def test_inventory(self):
        inv = json.loads(quality7.INVENTORY.read_text('utf-8'))['skills']
        self.assertEqual(len(inv), len(list((ROOT/'skills').glob('*/SKILL.md'))))
        for name, r in inv.items():
            self.assertEqual(sum(r['categories'].values()), r['score_7'], name)
            if not r['external_evidence']:
                # Automated assessment never reaches 90: that needs independent evidence.
                self.assertLessEqual(r['score_7'], 79, name)
            self.assertIn(r['audit'], ('pending', 'read'), name)
            for f in r['findings']:
                self.assertIn(f['severity'], ('critical', 'high', 'medium', 'low'), name)

    def test_audit_notes(self):
        if not quality7.AUDIT.exists():
            return
        notes = json.loads(quality7.AUDIT.read_text('utf-8'))['skills']
        for name, n in notes.items():
            self.assertTrue((ROOT/'skills'/name/'SKILL.md').exists(), name)
            self.assertIn(n['status'], ('pending', 'read'), name)
            if n['status'] == 'read':
                self.assertTrue(n.get('date') and n.get('reviewer'), name)
                self.assertIn('não independente', n['reviewer'], name)

    @unittest.skipUnless(quality7.DASHBOARD.exists(), 'private records not checked out (runs in ELONEXT-INTERNAL CI)')
    def test_dashboard(self):
        text = quality7.DASHBOARD.read_text('utf-8')
        self.assertIn('| Total de skills | 400 |', text)
        self.assertIn('não é certificação humana', text)


if __name__ == '__main__':
    unittest.main()
