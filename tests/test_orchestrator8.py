"""Master orchestrator and the six central functions (AI-LABS 8.0)."""
import json
import tempfile
import tomllib
import unittest
from pathlib import Path

from orchestration import central
from orchestration.orchestrator import classify, plan

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT/'orchestration'/'plan_cases.json').read_text('utf-8'))
SPEC = json.loads((ROOT/'orchestration'/'departments.json').read_text('utf-8'))


def measure(split):
    level = primary = same = 0
    for query, want, deps in CASES[split]:
        got = classify(query)
        level += got['level'] == want
        primary += bool(got['departments']) and got['departments'][0] == deps[0]
        same += set(got['departments']) == set(deps)
    return level, primary, same


class Planner(unittest.TestCase):
    def test_floors(self):
        # Cases written before the planner (commit 2fbe64f). Signals, DOC_WEIGHT and
        # COLLAB_RATIO were chosen on dev only. Measured 2026-12-15: dev (25, 23, 21),
        # holdout (24, 22, 22) of 30. Baselines on holdout: always level 2 gives 7/30;
        # the best-skill department alone gives 19/30 primary.
        self.assertGreaterEqual(measure('dev'), (25, 23, 21))
        level, primary, same = measure('holdout')
        self.assertGreaterEqual(level, 24)
        self.assertGreaterEqual(primary, 22)
        self.assertGreaterEqual(same, 22)

    def test_smallest_team(self):
        sizes = {1: 1, 2: 3, 3: 4, 4: 5}
        for query, _, _ in CASES['dev'] + CASES['holdout']:
            p = plan(query)
            if p['level'] in sizes:
                self.assertEqual(p['team_size'], sizes[p['level']], query)
            else:
                self.assertGreaterEqual(p['team_size'], 6, query)
                self.assertLessEqual(len(p['departments']), 3, query)

    def test_steps(self):
        for query, _, _ in CASES['dev'] + CASES['holdout']:
            p = plan(query)
            ids = [s['id'] for s in p['steps']]
            self.assertEqual(len(ids), len(set(ids)))
            seen = set()
            for s in p['steps']:  # listed in dependency order: a DAG by construction
                self.assertTrue(set(s['after']) <= seen, (query, s))
                seen.add(s['id'])
            for dep, team in p['teams'].items():
                if p['level'] > 1:
                    self.assertNotEqual(team['agents']['executor'], team['agents']['auditor'])
                    audit = next(s for s in p['steps'] if s['id'] == f'{dep}.audit')
                    self.assertEqual(audit['owner'], team['agents']['auditor'])
            for skills in p['skills'].values():
                self.assertLessEqual(len(skills), 3)

    def test_regulated_need_people(self):
        p = plan('reestruturar todo o processo de contas a pagar da empresa')
        self.assertIn('finance', p['human_review'])


class Central(unittest.TestCase):
    def record(self, task_id='t-1', files=('a.py',), state='running'):
        return dict(id=task_id, objective='Adicionar soma', owner='software_engineer', department='software',
                    level=2, skills=['safe-refactoring'], dependencies=[], scope='calc', files=list(files),
                    state=state, done=[], pending=['soma'], evidence=[], errors=[], next_action='testar',
                    criteria=['soma(2,3) == 5'], permissions=dict(write=True, network=False, human_approval=[]),
                    updated='')

    def test_router(self):
        names = central.select_skills('consulta SQL lenta', department='database')
        self.assertTrue(names and len(names) <= 3)
        self.assertEqual(set(central.load_cores(names[:2])), set(names[:2]))
        with self.assertRaises(ValueError):
            central.load_cores(names + ['a', 'b'])

    def test_store(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = central.TaskStore(Path(tmp)/'state')
            store.create(self.record())
            with self.assertRaises(PermissionError):
                store.update('t-1', 'software_engineer', criteria=['outra'])
            store.update('t-1', 'software_engineer', lock='software_engineer')
            with self.assertRaises(PermissionError):
                store.update('t-1', 'udp_review', state='auditing')
            store.update('t-1', 'software_engineer', lock=None, state='testing')
            self.assertEqual(len(store.history('t-1')), 3)
            brief = store.handoff('t-1')
            self.assertEqual(brief['criteria'], ['soma(2,3) == 5'])
            with self.assertRaises(ValueError):
                store.create(dict(self.record('t-2'), level=9))
        with self.assertRaises(ValueError):
            central.TaskStore(ROOT/'private-state-test')  # inside a Git checkout

    def test_conflicts_and_duplicates(self):
        a, b = self.record('a-1'), self.record('b-1', files=('a.py', 'b.py'))
        self.assertEqual(central.conflicts([a, b]), [('a-1', 'b-1', ['a.py'])])
        self.assertEqual(central.duplicates([a, dict(b, objective='adicionar  SOMA')]), [('a-1', 'b-1')])

    def test_loop(self):
        with self.assertRaises(ValueError):
            central.VerificationLoop('x', 'x')
        loop = central.VerificationLoop('software_engineer', 'udp_review', max_attempts=2, baseline={'mrr': 0.8})
        for phase in ('plan', 'select', 'execute', 'test'):
            loop.advance(phase)
        self.assertEqual(loop.test_result(True, 'pytest: 3 passed', {'mrr': 0.7}), 'fix')
        self.assertTrue(loop.test_result(False, 'pytest: 1 failed').startswith('blocked'))
        loop = central.VerificationLoop('software_engineer', 'udp_review')
        self.assertEqual(loop.test_result(True, 'pytest: 3 passed'), 'audit')
        with self.assertRaises(PermissionError):
            loop.audit('software_engineer', True, [])
        self.assertEqual(loop.audit('udp_review', True, []), 'validated')

    def test_security(self):
        self.assertFalse(central.authorize('udp_review', 'auditor', 'write')[0])
        self.assertFalse(central.authorize('x', 'executor', 'payment')[0])
        self.assertTrue(central.authorize('x', 'executor', 'payment', [dict(action='payment', by='human')])[0])
        self.assertFalse(central.authorize('x', 'executor', 'write', granted_by='x')[0])
        budget = central.Budget(tokens=100)
        self.assertTrue(budget.reserve(tokens=60))
        self.assertFalse(budget.reserve(tokens=60))

    def test_gateway(self):
        caps = central.detect()
        self.assertEqual(caps['network'], 'unknown')
        for dep in SPEC['departments']:
            for name, role in dep['agents'].items():
                for target in ('claude', 'gemini'):
                    text = central.export_agent(name, target)
                    head = text.split('---\n')[1]
                    self.assertIn(f'name: {name}\n', head)
                    writes = 'Write' in head or 'write_file' in head
                    self.assertEqual(writes, role == 'executor', (name, target))
                tomllib.loads(central.export_agent(name, 'codex'))
        with self.assertRaises(ValueError):
            central.export_agent('../x', 'claude')


if __name__ == '__main__':
    unittest.main()
