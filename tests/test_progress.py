"""The handoff log is private; when the private checkout exists it must stay complete."""
from pathlib import Path
import re
import unittest

from orchestration.policies import SECRET
from orchestration.private import available, private_path

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ('Objetivo original', 'Identificador e requisitos', 'Estado atual', 'Arquivos modificados', 'Decisões técnicas',
            'Tarefas concluídas', 'Tarefas pendentes', 'Erros encontrados',
            'Testes executados', 'Reversão', 'Próxima ação recomendada')


class Progress(unittest.TestCase):
    @unittest.skipUnless(available(), 'private records not checked out (runs in ELONEXT-INTERNAL CI)')
    def test_sections(self):
        text = private_path('progress.md').read_text(encoding='utf-8')
        headings = re.findall(r'(?m)^## (.+)$', text)
        for name in SECTIONS:
            self.assertTrue(any(h.startswith(name) for h in headings), name)
        self.assertRegex(text, r'Último commit em `main`: `[0-9a-f]{7,40}`')
        self.assertIsNone(SECRET.search(text))

    def test_agents_point_to_log(self):
        self.assertIn('ELONEXT-INTERNAL/ai-labs/progress.md', (ROOT/'AGENTS.md').read_text(encoding='utf-8'))
        self.assertIn('@AGENTS.md', (ROOT/'CLAUDE.md').read_text(encoding='utf-8'))

    def test_log_is_not_public(self):
        self.assertFalse((ROOT/'docs'/'progress.md').exists())


if __name__ == '__main__':
    unittest.main()
