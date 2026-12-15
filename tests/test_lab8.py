"""Testing Lab and temporary profiles (AI-LABS 8.0)."""
import json
import unittest
from pathlib import Path

from orchestration import lab
from orchestration.orchestrator import plan

ROOT = Path(__file__).resolve().parents[1]
SPEC = json.loads((ROOT/'orchestration'/'departments.json').read_text('utf-8'))


class Lab(unittest.TestCase):
    def test_never_assumes_credentials(self):
        st = lab.status()
        self.assertFalse(st['live-models']['runnable'])
        out = lab.run(['live-models'])
        self.assertEqual(out['live-models']['result'], 'not run')

    def test_runs_a_real_suite(self):
        out = lab.run(['agents-audit'])
        self.assertEqual(out['agents-audit']['result'], 'passed')

    def test_teams(self):
        cases = json.loads((ROOT/'orchestration'/'plan_cases.json').read_text('utf-8'))
        rows = lab.teams([q for q, _, _ in cases['dev']])
        self.assertEqual(set(rows), set('ABCDEFG'))
        self.assertLess(rows['G']['context_chars_per_task'], rows['F']['context_chars_per_task'])
        self.assertLess(rows['G']['calls_per_task'], rows['F']['calls_per_task'])
        for r in rows.values():
            self.assertTrue(r['success_rate'].startswith('não medido'))

    @unittest.skipUnless(lab.RESULTS.exists(), 'private records not checked out (runs in ELONEXT-INTERNAL CI)')
    def test_recorded_results_are_honest(self):
        data = json.loads(lab.RESULTS.read_text('utf-8'))
        for name, r in data.get('suites', {}).items():
            self.assertIn(r['result'], ('passed', 'failed', 'not run'), name)
            if name == 'live-models':
                self.assertEqual(r['result'], 'not run')


class Compatibility(unittest.TestCase):
    def test_statuses(self):
        rows = json.loads((ROOT/'docs'/'compatibility.json').read_text('utf-8'))['platforms']
        allowed = {'validada', 'parcialmente validada', 'simulada', 'não testada', 'incompatível'}
        for row in rows:
            self.assertIn(row['status'], allowed, row['name'])
            self.assertTrue(row['evidence'], row['name'])
        # Only the protocol layer has a real run on record; no model platform is validated.
        self.assertEqual([r['name'] for r in rows if r['status'] == 'validada'], ['MCP (protocolo)'])


class Profiles(unittest.TestCase):
    def test_forty_department_profiles(self):
        focus = [(d['id'], role, text) for d in SPEC['departments'] for role, text in d['profiles'].items()]
        self.assertEqual(len(focus), 40)
        self.assertEqual(len({t for _, _, t in focus}), 40)
        self.assertEqual({r for _, r, _ in focus}, {'researcher', 'tester'})

    def test_activation(self):
        p = plan('migrar o banco MySQL inteiro para PostgreSQL sem parar o sistema')
        roles = [x['role'] for t in p['teams'].values() for x in t['profiles']]
        self.assertEqual(p['level'], 4)
        self.assertEqual(sorted(roles), ['researcher', 'tester'])
        self.assertTrue(all(x['temporary'] and x['focus'] for t in p['teams'].values() for x in t['profiles']))
        self.assertEqual(plan('adicionar paginação na lista de pedidos da API')['team_size'], 3)


if __name__ == '__main__':
    unittest.main()
