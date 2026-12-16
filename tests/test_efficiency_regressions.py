"""Regression checks for safe cache reuse and coordination."""
from pathlib import Path
import subprocess
import tempfile
import unittest

from orchestration.central import ready_steps
from orchestration.efficiency import Metrics, RepoMap, ResultCache, fingerprint
from orchestration.subagents import StepFailed, run_plan


def git(repo, *args):
    subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True)


class CacheRegressions(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.repo, self.cache = root / 'repo', root / 'cache'
        self.repo.mkdir()
        git(self.repo, 'init', '-q')
        (self.repo / 'app.py').write_text('x = 1\n', encoding='utf-8')
        git(self.repo, 'add', '.')
        git(self.repo, '-c', 'user.name=Test', '-c', 'user.email=t@t',
            'commit', '-qm', 'fixture')

    def test_untracked_content_change_invalidates_pass(self):
        path = self.repo / 'new.py'
        path.write_text('x = 1\n', encoding='utf-8')
        first = fingerprint(self.repo)
        cache = ResultCache(self.cache)
        cache.put('unit', first, True, 'fixture')
        self.assertTrue(cache.get('unit', fingerprint(self.repo))['passed'])
        path.write_text('x = 2\n', encoding='utf-8')
        self.assertIsNone(cache.get('unit', fingerprint(self.repo)))

    def test_blob_summary_depends_on_file_type(self):
        content = 'def example():\n    pass\n'
        (self.repo / 'example').write_text(content, encoding='utf-8')
        (self.repo / 'example.py').write_text(content, encoding='utf-8')
        git(self.repo, 'add', '.')
        index = RepoMap(self.repo, self.cache)
        index.build()
        self.assertTrue(index.files['example']['binary'])
        self.assertEqual(index.files['example.py']['symbols'], ['example'])
        self.assertEqual(index.build()['read'], 0)


class CoordinationRegressions(unittest.TestCase):
    def test_owner_and_department_are_exclusive(self):
        steps = [
            dict(id='frontend.a', owner='person1', after=[], kind='execute'),
            dict(id='frontend.b', owner='person2', after=[], kind='execute'),
            dict(id='backend.a', owner='person1', after=[], kind='execute'),
            dict(id='security.a', owner='person3', after=[], kind='execute'),
        ]
        self.assertEqual([s['id'] for s in ready_steps(steps, set())],
                         ['frontend.a', 'security.a'])

    def test_string_false_is_not_success(self):
        steps = [dict(id='frontend.a', owner='person1', after=[], kind='test')]
        with self.assertRaises(StepFailed):
            run_plan(steps, {'test': lambda step, inbox: dict(ok='false', evidence='fixture')})

    def test_duplicate_ids_rejected_before_execution(self):
        steps = [dict(id='frontend.a', owner='person1', after=[], kind='test')] * 2
        called = []
        def worker(step, inbox):
            called.append(step['id'])
            return dict(ok=True, evidence='fixture')
        with self.assertRaises(ValueError):
            run_plan(steps, {'test': worker})
        self.assertEqual(called, [])

    def test_parallelism_must_be_positive_integer(self):
        for limit in (0, -1, True, 1.5):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                run_plan([], {}, max_parallel=limit)

    def test_success_requires_evidence(self):
        steps = [dict(id='frontend.a', owner='person1', after=[], kind='test')]
        with self.assertRaises(StepFailed):
            run_plan(steps, {'test': lambda step, inbox: dict(ok=True)})


class MetricsRegressions(unittest.TestCase):
    def test_unmeasured_cost_not_reported_as_zero(self):
        with tempfile.TemporaryDirectory() as root:
            m = Metrics(Path(root) / 'metrics.jsonl')
            m.record(task='fixture', tier='simple', success=True, tokens_estimate=12)
            self.assertIsNone(m.summary()['simple']['usd_total'])

    def test_measured_zero_cost_is_preserved(self):
        with tempfile.TemporaryDirectory() as root:
            m = Metrics(Path(root) / 'metrics.jsonl')
            m.record(task='fixture', tier='simple', success=True, usd=0.0)
            self.assertEqual(m.summary()['simple']['usd_total'], 0.0)


if __name__ == '__main__':
    unittest.main()
