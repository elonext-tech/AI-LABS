import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import skillaudit  # noqa: E402
from orchestration import mcp_server  # noqa: E402
from orchestration.skillparts import CORE, select  # noqa: E402


class SkillAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT/'catalog.json').read_text('utf-8'))
        cls.own = sorted(e['name'] for e in cls.catalog if e['category'] == 'skills'
                         and e['path'] == f"skills/{e['name']}/SKILL.md")
        cls.cases = json.loads(skillaudit.CASES.read_text('utf-8'))['skills']
        cls.report = skillaudit.audit()

    def test_every_skill_has_cases(self):
        self.assertEqual(sorted(self.cases), self.own)
        for name, case in self.cases.items():
            self.assertGreaterEqual(len(case['queries']), 2, name)
            self.assertGreaterEqual(len(case['concepts']), 5, name)
            for _, accepted in case['queries']:
                self.assertIn(name, accepted)
                self.assertTrue(set(accepted) <= set(self.own))

    def test_structure(self):
        self.assertEqual(self.report['total'], len(self.own))
        self.assertEqual(self.report['cycles'], [])
        for name, r in self.report['skills'].items():
            self.assertEqual(r['spec'], [], name)
            self.assertEqual(r['unknown_collaborators'], [], name)
            self.assertIsNotNone(r['points'], name)
            for key, entry in r['record'].items():
                if isinstance(entry, dict):
                    self.assertTrue(entry['evidence'].strip(), (name, key))

    def test_external_points_need_evidence(self):
        # Without a person-written record, independent review, live benchmark
        # and client tests are never granted, so the ceiling stays at 83.
        evidence = json.loads(skillaudit.EVIDENCE.read_text('utf-8'))
        for name, r in self.report['skills'].items():
            if name not in evidence:
                self.assertLessEqual(r['points'], 83, name)
                self.assertNotIn('independente', r['record']['security']['evidence'])
                self.assertNotIn('modelo real', r['record']['tests']['evidence'])

    def test_baseline_kept(self):
        base = json.loads((ROOT/'docs/skills/baseline.json').read_text('utf-8'))
        self.assertEqual(base['total'], 74)
        self.assertEqual(sum(base['distribution'].values()), 74)

    def test_cycles(self):
        self.assertTrue(skillaudit.cycles({'a': ['b'], 'b': ['a']}))
        self.assertFalse(skillaudit.cycles({'a': ['b'], 'b': ['c'], 'c': []}))

    def test_frontmatter_rules(self):
        meta, _ = skillaudit.frontmatter('---\nname: x-y\ndescription: "d"\nmetadata:\n  version: "1"\n---\n# T\n')
        self.assertEqual(skillaudit.spec_errors('x-y', meta), [])
        self.assertIn('name', skillaudit.spec_errors('x--y', dict(meta, name='x--y')))
        self.assertIn('field:extra', skillaudit.spec_errors('x-y', dict(meta, extra='1')))

    def test_progressive_loading(self):
        text = ('---\nname: a\n---\n# A\n\n' + ''.join(
            f'## {h}\n\n{h} texto.\n\n' for h in
            ('Ativação', 'Procedimento', 'Exemplo', 'Segurança', 'Aprovação', 'Referências')))
        core = select(text, 'core')
        for h in ('Ativação', 'Procedimento', 'Segurança', 'Aprovação', 'name: a'):
            self.assertIn(h, core)
        self.assertNotIn('Exemplo texto', core)
        self.assertIn('example', core)
        self.assertIn('Exemplo texto', select(text, 'example'))
        self.assertEqual(select(text, 'all'), text)
        with self.assertRaises(ValueError):
            select(text, 'secrets')
        with self.assertRaises(ValueError):
            mcp_server.skill_procedure('pdf-ocr', '../x')
        self.assertIn('name: pdf-ocr', mcp_server.skill_procedure('pdf-ocr', 'all'))
        self.assertEqual(len(CORE), 4)


if __name__ == '__main__':
    unittest.main()
