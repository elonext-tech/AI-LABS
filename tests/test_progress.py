"""The public handoff log must stay complete and free of private material."""
from pathlib import Path
import re
import unittest

from orchestration.policies import SECRET

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ('Objetivo original', 'Identificador e requisitos', 'Estado atual', 'Arquivos modificados', 'Decisões técnicas',
            'Tarefas concluídas', 'Tarefas pendentes', 'Erros encontrados',
            'Testes executados', 'Reversão', 'Próxima ação recomendada')


class Progress(unittest.TestCase):
    def test_sections(self):
        text = (ROOT/'docs'/'progress.md').read_text(encoding='utf-8')
        headings = re.findall(r'(?m)^## (.+)$', text)
        for name in SECTIONS:
            self.assertTrue(any(h.startswith(name) for h in headings), name)
        self.assertRegex(text, r'Último commit em `main`: `[0-9a-f]{7,40}`')
        self.assertIsNone(SECRET.search(text))

    def test_agents_point_to_log(self):
        self.assertIn('docs/progress.md', (ROOT/'AGENTS.md').read_text(encoding='utf-8'))
        self.assertIn('@AGENTS.md', (ROOT/'CLAUDE.md').read_text(encoding='utf-8'))
