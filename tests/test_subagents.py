import subprocess
import sys
import unittest

from orchestration.orchestrator import plan
from orchestration.subagents import audited, run_plan

TASK = 'a API ficou lenta depois da última versão, descobrir o que regrediu'


def command_worker(seconds):
    def work(step, inbox):
        out = subprocess.run([sys.executable, '-c', f'import time; time.sleep({seconds}); print("{step["id"]}")'],
                             capture_output=True, text=True, check=False)
        return dict(ok=out.returncode == 0, evidence=out.stdout.strip(), inbox=sorted(inbox))
    return work


class Coordinator(unittest.TestCase):
    def setUp(self):
        self.p = plan(TASK)
        self.assertGreaterEqual(len(self.p['departments']), 2, self.p['departments'])

    def workers(self, seconds=0.2):
        w = command_worker(seconds)
        return {k: command_worker(seconds) if k == 'audit' else w
                for k in ('plan', 'execute', 'test', 'audit', 'research')}

    def test_dependencies_respected_and_inbox_delivered(self):
        r = run_plan(self.p['steps'], self.workers(0), max_parallel=4)
        self.assertTrue(r['ok'])
        order = [t['id'] for t in r['trace']]
        for s in self.p['steps']:
            for a in s['after']:
                self.assertLess(order.index(a), order.index(s['id']))
        self.assertEqual(len(order), len(self.p['steps']))

    def test_parallel_departments_take_fewer_waves(self):
        par = run_plan(self.p['steps'], self.workers(), max_parallel=4)
        seq = run_plan(self.p['steps'], self.workers(), max_parallel=1)
        self.assertLess(par['waves'], seq['waves'])
        self.assertLess(par['seconds'], seq['seconds'])

    def test_failure_stops_dependents(self):
        w = self.workers(0)
        w['test'] = lambda step, inbox: dict(ok=False, evidence='1 failed')
        r = run_plan(self.p['steps'], w)
        self.assertFalse(r['ok'])
        self.assertNotIn('integrate', [t['id'] for t in r['trace']])

    def test_unknown_dependency_and_missing_worker(self):
        with self.assertRaises(ValueError):
            run_plan([dict(id='a', owner='x', after=['zz'], kind='plan')], self.workers())
        with self.assertRaises(ValueError):
            run_plan([dict(id='a', owner='x', after=[], kind='deploy')], self.workers())


class IndependentAudit(unittest.TestCase):
    def test_executor_cannot_audit(self):
        with self.assertRaises(ValueError):
            audited('a', 'a', True, 'cmd ok', True)

    def test_needs_evidence_and_auditor(self):
        self.assertEqual(audited('dev', 'auditor', True, 'npm test: 21 passed', True), 'validated')
        self.assertEqual(audited('dev', 'auditor', False, 'npm test: 1 failed', True), 'fix')
        with self.assertRaises(ValueError):
            audited('dev', 'auditor', True, '', True)


if __name__ == '__main__':
    unittest.main()

