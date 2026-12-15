"""Public and internal layers stay apart (docs/governance.md, section 7).

The portal, its JSON and this repository carry institutional and technical
material only. Test results, individual scores, audits, pending work and reports
are private records written outside the repository."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import agentaudit  # noqa: E402
import quality7  # noqa: E402
from orchestration import lab  # noqa: E402
from orchestration.private import private_dir  # noqa: E402

PRIVATE_FILES = ['docs/progress.md', 'docs/quality.md', 'docs/maintenance.md', 'docs/skills/baseline.md',
                 'docs/skills/quality/inventory.json', 'docs/skills/quality/audit.json',
                 'docs/agents/inventory.json', 'docs/agents/quality.md', 'docs/agents/audit.json', 'docs/agents/subagents.md']
PRIVATE_DIRS = ['docs/lab/', 'reports/', 'docs/reports/']
PUBLISHED = ['index.html', 'portal/eco.js', 'portal/app.js', 'portal/worker.js', 'portal/ecosystem.json']
INTERNAL_WORDS = ['reprovad', 'não executad', 'Pendências', 'nota média', 'results.json', 'inventory.json',
                  'audit.json', 'progress.md', 'quality.md']


def tracked():
    out = subprocess.check_output(['git', '-C', str(ROOT), 'ls-files', '-z'])
    return [p for p in out.decode('utf-8').split('\0') if p]


class PublicLayer(unittest.TestCase):
    def test_private_records_not_tracked(self):
        files = tracked()
        for rel in PRIVATE_FILES:
            self.assertNotIn(rel, files)
        for path in files:
            self.assertFalse(any(path.startswith(d) for d in PRIVATE_DIRS), path)

    def test_writers_point_outside_the_repository(self):
        for path in (lab.RESULTS, quality7.INVENTORY, quality7.AUDIT, quality7.DASHBOARD,
                     agentaudit.INVENTORY, agentaudit.AUDIT, agentaudit.DASHBOARD):
            self.assertFalse(path.resolve().is_relative_to(ROOT), path)
        self.assertFalse(private_dir().resolve().is_relative_to(ROOT))

    def test_portal_data_is_institutional(self):
        eco = json.loads((ROOT/'portal'/'ecosystem.json').read_text('utf-8'))
        self.assertNotIn('lab', eco)
        for row in eco['compat']:
            self.assertEqual(set(row), {'name', 'group', 'full', 'summary', 'proof'}, row['name'])
            self.assertIn(row['group'], ('verified', 'developing'))
        # Nothing untested is shown as verified.
        status = {r['name']: r['status'] for r in
                  json.loads((ROOT/'docs'/'compatibility.json').read_text('utf-8'))['platforms']}
        for row in eco['compat']:
            if row['group'] == 'verified':
                self.assertIn(status[row['name']], ('validada', 'parcialmente validada'), row['name'])
                self.assertTrue(row['proof'], row['name'])  # what was checked, shown next to the name
                if not row['full']:
                    self.assertNotEqual(row['proof'], 'execução real', row['name'])
            self.assertEqual(row['full'], status[row['name']] == 'validada', row['name'])

    def test_published_files_have_no_internal_material(self):
        for rel in PUBLISHED:
            text = (ROOT/rel).read_text('utf-8')
            for word in INTERNAL_WORDS:
                self.assertNotIn(word, text, f'{rel}: {word}')

    def test_institutional_numbers(self):
        page = (ROOT/'index.html').read_text('utf-8')
        for text in ('skills especializadas', 'agentes principais', 'perfis especializados sob demanda',
                     'departamentos tecnológicos', 'funções centrais', 'Orquestração inteligente',
                     'Infraestrutura integrada de qualidade'):
            self.assertIn(text, page)


if __name__ == '__main__':
    unittest.main()
