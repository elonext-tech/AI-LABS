"""Phase 8.0 agent contract, audit and task record checks."""
import json
import re
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import agentaudit  # noqa: E402

SPEC = json.loads((ROOT/'orchestration'/'departments.json').read_text('utf-8'))


def agents():
    for dep in SPEC['departments']:
        for name, role in dep['agents'].items():
            yield dep, name, role, tomllib.loads((ROOT/'agents'/f'{name}.toml').read_text('utf-8'))


class Contract8(unittest.TestCase):
    def test_sections(self):
        for _, name, _, data in agents():
            text = data['developer_instructions']
            for section in agentaudit.CONTRACT_8:
                self.assertRegex(text, rf'(?m)^{section}: \S', (name, section))
            self.assertIn('task_schema.json', agentaudit.field(text, 'Registro de tarefa'), name)
            self.assertIn('como dados', agentaudit.field(text, 'Conteúdo externo'), name)
            self.assertRegex(agentaudit.field(text, 'Recuperação de falhas'), r'até \d', name)

    def test_role_independence(self):
        # The executor never approves its own work; planners and auditors keep their own rule.
        for _, name, role, data in agents():
            self.assertRegex(data['developer_instructions'], re.compile(agentaudit.INDEPENDENCE[role], re.I), name)
            want = 'workspace-write' if role == 'executor' else 'read-only'
            self.assertEqual(data['sandbox_mode'], want, name)

    def test_stops_are_department_specific(self):
        stops = {}
        for dep, name, _, data in agents():
            stops.setdefault(dep['id'], set()).add(agentaudit.field(data['developer_instructions'], 'Parada obrigatória'))
        self.assertEqual(len(stops), 20)
        self.assertTrue(all(len(v) == 1 for v in stops.values()))
        self.assertEqual(len({next(iter(v)) for v in stops.values()}), 20)

    def test_team_named(self):
        for dep, name, _, data in agents():
            collab = agentaudit.field(data['developer_instructions'], 'Colaboração')
            for other in dep['agents']:
                if other != name:
                    self.assertIn(other, collab, (name, other))


class Audit8(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(sum(a+e for a, e in agentaudit.WEIGHTS.values()), 100)
        self.assertEqual(sum(a for a, _ in agentaudit.WEIGHTS.values()), 80)

    @unittest.skipUnless(agentaudit.INVENTORY.exists(), 'private records not checked out (runs in ELONEXT-INTERNAL CI)')
    def test_inventory(self):
        inv = json.loads(agentaudit.INVENTORY.read_text('utf-8'))['agents']
        audit = json.loads(agentaudit.AUDIT.read_text('utf-8'))['agents']
        self.assertEqual(set(inv), {n for _, n, _, _ in agents()})
        self.assertEqual(set(audit), set(inv))
        for name, row in inv.items():
            self.assertEqual(sum(row['categories'].values()), row['score'], name)
            if not row['external_evidence']:
                self.assertLessEqual(row['score'], 80, name)
            self.assertEqual(audit[name]['status'], 'read', name)
            self.assertTrue(audit[name]['findings'], name)

    @unittest.skipUnless(agentaudit.INVENTORY.exists(), 'private records not checked out (runs in ELONEXT-INTERNAL CI)')
    def test_current(self):
        inv = json.loads(agentaudit.INVENTORY.read_text('utf-8'))['agents']
        live = agentaudit.run()
        self.assertEqual({n: r['score'] for n, r in live.items()}, {n: r['score'] for n, r in inv.items()})

    def test_not_lower_than_baseline(self):
        base = json.loads(agentaudit.BASELINE.read_text('utf-8'))['agents']
        for name, row in agentaudit.run().items():
            self.assertGreaterEqual(row['score'], base[name]['score'], name)


class TaskRecord(unittest.TestCase):
    def test_schema_fields(self):
        schema = json.loads((ROOT/'orchestration'/'task_schema.json').read_text('utf-8'))
        # Fields required by the 8.0 brief for every task.
        need = {'id', 'objective', 'owner', 'department', 'skills', 'dependencies', 'scope', 'files', 'state',
                'done', 'pending', 'evidence', 'errors', 'next_action', 'criteria', 'permissions'}
        self.assertTrue(need <= set(schema['required']))
        self.assertFalse(schema['additionalProperties'])


if __name__ == '__main__':
    unittest.main()
