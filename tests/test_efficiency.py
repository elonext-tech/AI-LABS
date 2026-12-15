import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from orchestration.central import TaskStore
from orchestration.efficiency import (Metrics, RepoMap, ResultCache, TIERS, budget_for, context_pack,
                                      estimate_tokens, fingerprint, resources, resume_text)

BASE = Path(__file__).resolve().parents[1]


def git(repo, *args):
    subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True)


class Resources(unittest.TestCase):
    def test_simple_question_gets_minimal_envelope(self):
        env = resources('o que é o atributo alt em uma imagem?')
        self.assertEqual(env['tier'], 'simple')
        self.assertLessEqual(len(env['skills']), 1)
        self.assertEqual(env['subagents'], [])
        self.assertEqual(env['tests'], 'none')
        self.assertEqual(env['model'], 'small')

    def test_complex_task_gets_more_but_bounded(self):
        env = resources('pesquisar e comparar três bancos vetoriais e testar a latência de cada um')
        self.assertEqual(env['tier'], 'complex')
        self.assertLessEqual(len(env['skills']), 3)
        self.assertLessEqual(len(env['subagents']), TIERS['complex']['subagents'])
        self.assertEqual(env['tests'], 'full')

    def test_paid_calls_disabled_by_default(self):
        env = resources('criar um componente de abas acessível em React')
        self.assertEqual(env['budget']['usd'], 0.0)
        b = budget_for(env)
        self.assertFalse(b.reserve(usd=0.01))
        self.assertTrue(b.reserve(tokens=100))

    def test_credentials_always_complex_with_human_review(self):
        for q in ('trocar o token de acesso do bot do Discord no servidor',
                  'a chave da API do mapa apareceu num commit público',
                  'renovar o token do GitHub Actions', 'trocar a senha do banco de homologação'):
            env = resources(q)
            self.assertEqual(env['tier'], 'complex', q)
            self.assertIn('credentials', env['human_review'], q)

    def test_design_tokens_are_not_credentials(self):
        self.assertNotIn('credentials', resources('criar tokens de design para cores e espaçamentos')['human_review'])

    def test_labeled_tier_accuracy_floor(self):
        cases = json.loads((BASE/'orchestration'/'efficiency_cases.json').read_text('utf-8'))['cases']
        right = sum(resources(q)['tier'] == t for q, t in cases)
        self.assertGreaterEqual(right, 24, 'tier accuracy fell below the measured 24/30')


class Context(unittest.TestCase):
    def test_pack_is_core_only_and_smaller(self):
        p = context_pack('add pagination to the orders REST endpoint')
        self.assertTrue(p['cores'])
        self.assertLess(p['chars'], p['baseline']['selected_full'])
        self.assertLess(p['chars'] * 10, p['baseline']['department_full'])
        self.assertEqual(p['tokens_estimate'], estimate_tokens(p['chars']))


class Repo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.repo, self.cache = root/'repo', root/'cache'
        self.repo.mkdir()
        git(self.repo, 'init', '-q')
        (self.repo/'app.py').write_text('def ranking_points(x):\n    return x\n\nclass Board:\n    pass\n')
        (self.repo/'README.md').write_text('# Placar\n')
        git(self.repo, 'add', '.')

    def tearDown(self):
        self.tmp.cleanup()

    def test_unchanged_blobs_are_not_read_again(self):
        m = RepoMap(self.repo, self.cache)
        self.assertEqual(m.build()['read'], 2)
        self.assertEqual(m.build()['read'], 0)
        (self.repo/'README.md').write_text('# Placar novo\n')
        git(self.repo, 'add', 'README.md')
        second = m.build()
        self.assertEqual((second['read'], second['reused']), (1, 1))
        self.assertEqual(m.files['app.py']['symbols'], ['ranking_points', 'Board'])
        self.assertEqual(m.relevant('fix ranking points')[0], 'app.py')

    def test_cache_refuses_git_directories(self):
        with self.assertRaises(ValueError):
            RepoMap(self.repo, self.repo/'cache')

    def test_result_reused_only_while_tree_unchanged(self):
        git(self.repo, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'init')
        rc = ResultCache(self.cache)
        fp = fingerprint(self.repo)
        rc.put('unit', fp, True, 'ok')
        self.assertTrue(rc.get('unit', fingerprint(self.repo))['passed'])
        (self.repo/'app.py').write_text('def other():\n    pass\n')
        self.assertIsNone(rc.get('unit', fingerprint(self.repo)))
        (self.repo/'new.py').write_text('x = 1\n')
        self.assertNotEqual(fingerprint(self.repo), fp)


class Continuity(unittest.TestCase):
    def test_resume_text_from_handoff(self):
        with tempfile.TemporaryDirectory() as d:
            store = TaskStore(d)
            store.create(dict(id='t-1', objective='Corrigir contraste do botão', owner='frontend_developer',
                              department='frontend', level=2, skills=['accessibility-engineering'],
                              dependencies=[], scope='botão', files=['style.css'], state='running',
                              done=['medido 4.01:1'], pending=['aplicar cor'], evidence=[], errors=[],
                              next_action='trocar a cor e medir', criteria=['contraste >= 4.5:1'],
                              permissions=dict(write=True, network=False, human_approval=[]),
                              updated='2026-12-15T00:00:00Z'))
            text = resume_text(store.handoff('t-1'))
        self.assertIn('Próxima ação: trocar a cor e medir', text)
        self.assertIn('contraste >= 4.5:1', text)
        self.assertIn('executor never approves', text)


class MetricsLog(unittest.TestCase):
    def test_summary_separates_estimates_from_measured(self):
        with tempfile.TemporaryDirectory() as d:
            m = Metrics(Path(d)/'metrics.jsonl')
            m.record(task='a', tier='simple', seconds=2, success=True, attempts=1, chars=800,
                     tokens_estimate=200)
            m.record(task='b', tier='simple', seconds=4, success=False, attempts=3, chars=900,
                     tokens=310, usd=0.0, reused=True)
            s = m.summary()['simple']
            with self.assertRaises(ValueError):
                m.record(task='c', price=1)
        self.assertEqual(s['tasks'], 2)
        self.assertEqual(s['success_rate'], 0.5)
        self.assertEqual(s['tokens_measured'], 1)
        self.assertEqual(s['tokens_total'], 310)
        self.assertEqual(s['reused'], 1)


if __name__ == '__main__':
    unittest.main()
