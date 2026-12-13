import json
import unittest
from unittest.mock import patch

from orchestration import benchmark, providers
from orchestration.isolate import verify
from orchestration.retrieval import rank


class Runtime(unittest.TestCase):
    def test_concepts(self):
        self.assertIn('spreadsheet-report',rank('planilha')[:3])
        self.assertEqual(rank(''), [])

    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            verify('shell', 'invalid')

    def test_offline_benchmark(self):
        with patch.object(providers, 'run', side_effect=AssertionError):
            self.assertEqual(benchmark.local()['literal']['cases'], len(benchmark.CASES))

    def test_handoff_protocol(self):
        outputs = [dict(status='ok',text=json.dumps(dict(
            summary='candidate', changes={'answer.json':'{"total":42}'}))),
            dict(status='ok',text=json.dumps(dict(summary='verified 42')))]
        with patch.object(providers,'available',return_value=True), \
             patch.object(providers,'run',side_effect=outputs) as run, \
             patch.object(benchmark,'verify',return_value=True):
            result = benchmark.trial('codex','claude',1)
        self.assertTrue(result['correct'] and result['review_mentions_result'])
        self.assertEqual([c.args[0] for c in run.call_args_list], ['codex','claude'])
        self.assertIn('candidate',run.call_args.args[1])
        self.assertIn('19 + 23',run.call_args.args[1])
