import json
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from orchestration import benchmark, providers
from orchestration.isolate import verify
from orchestration.retrieval import rank


class Runtime(unittest.TestCase):
    def test_concepts(self):
        self.assertIn('spreadsheet-report',rank('planilha')[:3])
        self.assertEqual(rank(''), [])

    def test_mcp_tools_without_sdk(self):
        from orchestration import mcp_server as m
        self.assertEqual(m.find_skills('planilha', 1), ['spreadsheet-report'])
        info = m.skill_info('pdf-ocr')
        self.assertEqual(info['path'], 'skills/pdf-ocr/SKILL.md')
        self.assertNotIn('sha256', info)
        self.assertIn('name: pdf-ocr', m.skill_procedure('pdf-ocr'))
        for bad in ('../../etc/passwd', 'Guard', 'x'*65, 'unknown', None):
            with self.assertRaises(ValueError):
                m.skill_procedure(bad)
        for args in (('', 1), ('x', 0), ('x', 75), ('x', True), ('x'*513, 1)):
            with self.assertRaises(ValueError):
                m.find_skills(*args)

    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            verify('shell', 'invalid')

    def test_isolated_exit_codes(self):
        # Docker returns 1 when the daemon is down: never read that as a rejection.
        from orchestration import isolate
        for code, expected in ((0, True), (isolate.REJECTED, False)):
            with patch.object(isolate.subprocess, 'run', return_value=SimpleNamespace(returncode=code)):
                self.assertIs(verify('sum', '{}'), expected)
        for code in (1, 125, 127):
            with patch.object(isolate.subprocess, 'run', return_value=SimpleNamespace(returncode=code)):
                with self.assertRaises(RuntimeError):
                    verify('sum', '{}')

    def test_check_programs(self):
        from orchestration.isolate import CHECKS, REJECTED
        cases = [('sum', '{"total":42}', 0), ('sum', '{"total":41}', REJECTED),
                 ('sum', 'invalid', REJECTED), ('json', '[]', 0), ('json', 'invalid', REJECTED)]
        for name, data, code in cases:
            result = subprocess.run([sys.executable, '-I', '-B', '-c', CHECKS[name]],
                                    input=data.encode(), capture_output=True, timeout=30)
            self.assertEqual(result.returncode, code, (name, data))

    def test_offline_benchmark(self):
        with patch.object(providers, 'run', side_effect=AssertionError):
            report = benchmark.local()
        self.assertEqual(sum(report[s]['bm25']['cases'] for s in benchmark.SPLITS),
                         len(benchmark.CASES))

    def test_selection_regression(self):
        # Floors recorded on 2026-12-13. Lower only with a documented reason.
        report = benchmark.local()
        holdout = report['holdout']
        self.assertGreaterEqual(holdout['bm25']['top3'], 26)
        # 2026-12-14: lowered from 0.85 to 0.80 by the maintainer's decision. The
        # catalog grew to 133 skills and three holdout queries became ambiguous
        # with new backend skills; holdout cases cannot guide tuning, so the
        # quality guard moves to holdout3 and holdout4 below (docs/progress.md).
        self.assertGreaterEqual(holdout['bm25']['mrr'], 0.80)
        for split in benchmark.SPLITS:
            self.assertGreaterEqual(report[split]['bm25']['mrr'], report[split]['concepts']['mrr'])
        # holdout2: 36/40 (MRR 0.782) before the description rewrite, 39/40 (0.950) after.
        self.assertGreaterEqual(report['holdout2']['bm25']['top3'], 39)
        self.assertGreaterEqual(report['holdout2']['bm25']['mrr'], 0.9)
        # holdout3 (tuning set since 2026-12-14) and holdout4 (validation, written
        # before the synonym groups): floors at the values measured when adopted.
        self.assertGreaterEqual(report['holdout3']['bm25']['top3'], 35)
        self.assertGreaterEqual(report['holdout3']['bm25']['mrr'], 0.78)
        self.assertGreaterEqual(report['holdout4']['bm25']['top3'], 23)
        self.assertGreaterEqual(report['holdout4']['bm25']['mrr'], 0.52)
        self.assertLess(report['context_chars']['top3_average'] * 10,
                        report['context_chars']['all_skills'])

    def test_labels_are_first_party(self):
        known = {
            e['name'] for e in json.loads((benchmark.Path(__file__).resolve().parents[1]
                                          /'catalog.json').read_text(encoding='utf-8'))
            if e['category'] == 'skills' and e['path'] == f"skills/{e['name']}/SKILL.md"}
        for query, targets in benchmark.CASES:
            self.assertTrue(query.strip() and targets)
            self.assertLessEqual(set(targets), known, query)
        queries = [q.casefold() for q, _ in benchmark.CASES]
        self.assertEqual(len(queries), len(set(queries)))

    def test_bm25_ignores_unknown_terms(self):
        self.assertEqual(rank('zzqx'), [])
        self.assertEqual(rank('testes unitários')[:1], rank('unit tests')[:1])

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
