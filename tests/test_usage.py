"""Usage records from real projects are validated and summarized by name only."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import usage  # noqa: E402


class Usage(unittest.TestCase):
    def test_summary(self):
        record = dict(ai_labs_commit='abc', entries=[
            dict(task='cena 3D', skill='threejs-engineering', agent='graphics_engineer', result='worked'),
            dict(task='cena 3D', skill='shader-development', result='partial', note='sem fallback WebGL1'),
            dict(task='rolagem', skill='inexistente', result='not_used', note='nome errado')])
        s = usage.summarize(record)
        self.assertEqual(s['totals'], {'worked': 1, 'partial': 1, 'not_used': 1})
        self.assertEqual(s['unknown_skills'], {'inexistente': 1})
        self.assertIn('shader-development', s['needs_work'])
        self.assertNotIn('threejs-engineering', s['needs_work'])

    def test_rejects_bad_entries(self):
        for bad in [dict(entries=[]), dict(entries=[dict(task='x', skill='y', result='ok')])]:
            with self.assertRaises(ValueError):
                usage.summarize(bad)
