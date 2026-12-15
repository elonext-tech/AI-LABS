"""Publication standards hold for the tracked tree and the patterns catch real cases."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import standards  # noqa: E402


class Standards(unittest.TestCase):
    def test_tree_is_clean(self):
        self.assertEqual(list(standards.findings()), [])

    def test_patterns(self):
        robot = '\U0001f916'
        # Samples are built from parts so this file passes its own check.
        chat, gem = 'Chat' + 'GPT', 'Gem' + 'ini'
        for text in [robot + ' Generated with [' + 'Claude Code](x)', 'Powered by ' + chat, 'Gerado pelo ' + gem]:
            self.assertTrue(standards.PROMO.search(text), text)
        for text in ['Co-Authored-By: a model', 'Compatível com Claude Code e Gemini CLI']:
            self.assertFalse(standards.PROMO.search(text), text)
        self.assertTrue(standards.FILLER.search('Espero ' + 'que isso ajude!'))
        for name in ['a/b.pyc', 'x.bak', 'docs/.DS_Store', 'tmp/checkpoints/a.json', 'notes.md~']:
            self.assertTrue(standards.TEMP.search(name), name)
        self.assertFalse(standards.TEMP.search('docs/progress.md'))
        self.assertTrue(standards.UNFINISHED.search('# TO' + 'DO: finish'))
