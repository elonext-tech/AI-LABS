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
        # 2026-12-14, maintainer's decision: global floors became a per-batch drop
        # budget (orchestration/benchmark_baseline.json), because global BM25 falls
        # as the catalog grows towards 400 skills. Quality is guarded inside the
        # department, which is how find_skills is used after route_task. Floors
        # below are the values measured when adopted, rounded down. Lower only with
        # a documented reason (private handoff log, docs/governance.md section 7).
        report = benchmark.local()
        baseline = json.loads((benchmark.Path(__file__).resolve().parents[1]
                               /'orchestration'/'benchmark_baseline.json').read_text(encoding='utf-8'))
        for split in benchmark.SPLITS:
            self.assertGreaterEqual(report[split]['bm25']['mrr'],
                                    round(baseline['mrr'][split] - baseline['budget'], 3), split)
            self.assertGreaterEqual(report[split]['bm25']['mrr'], report[split]['concepts']['mrr'], split)
        floors = {  # split: (in-department top3, in-department MRR, routed)
            'dev': (24, 0.95, 24), 'holdout': (28, 0.92, 26), 'holdout2': (39, 0.95, 38),
            'holdout3': (38, 0.86, 36), 'holdout4': (31, 0.70, 31), 'holdout5': (32, 0.68, 31),
            # holdout3 MRR 0.87 -> 0.86 (maintainer's decision, 2026-12-14, batch 18): IDF
            # drift with the larger catalog moved webhook-delivery from 1st to 2nd (by 0.03)
            # on 'notificar parceiros quando um pedido muda de status'; measured 0.863.
            # holdout3 MRR 0.88 -> 0.87 and holdout5 routed 31 -> 30 (maintainer's decision,
            # 2026-12-14, batch 14): generic English words in the new quality skills
            # ('score', 'thousands') won two vague queries; seven routing variants checked
            # against holdout10 (written first) fixed one split only by hurting another.
            # holdout4 routed 33 -> 31 (maintainer's decision, 2026-12-14, batch 13): the new
            # automation department took the 5th route slot in two vague queries; seven
            # routing variants hurt holdout3/holdout6 or lengthened routes. holdout9 added.
            # holdout6 MRR 0.78 -> 0.77 (maintainer's decision, 2026-12-14, batch 10): a
            # graphics near-tie flipped with catalog growth; same 0.02 margin as the
            # other floors. holdout7 floor added at the same time.
            # holdout7 routed 47 -> 46 (maintainer's decision, 2026-12-14, batch 19): two AI
            # queries lost the 5th route slot by 0.1 and 0.3 (IDF drift); routing gets fixed in
            # batch 20 with holdout12 written first.
            # Phase 7.0 (2026-12-14): holdout6 MRR back to 0.78 and holdout7 routed back to 47,
            # the floors before those decisions; both pass on main 42eebcb without changes.
            # Phase 7.0 frontend batch: holdout5 routed back to 31 (measured 31) after the
            # frontend descriptions were rewritten; no expected label changed.
            'holdout6': (41, 0.78, 44), 'holdout7': (43, 0.82, 47),
            'holdout8': (39, 0.84, 38),
            # holdout9 written in batch 13 before any routing change; measured (36, 0.76, 39).
            'holdout9': (34, 0.74, 37),
            # holdout10 written in batch 14 before any routing change; measured (40, 0.902, 38).
            'holdout10': (38, 0.88, 36),
            # holdout11 written in batch 17 before the routing change (ratio 0.5 -> 0.52);
            # measured (48, 0.822, 45).
            'holdout11': (46, 0.80, 43),
            # holdout12 written in batch 19 before the batch-20 routing change (ratio
            # 0.52 -> 0.53); measured (49, 0.782, 52).
            'holdout12': (47, 0.76, 50),
            # holdout13 written at the start of phase 7.0 before any change; measured (53, 0.811, 54).
            'holdout13': (51, 0.79, 52),
            # holdout14 written at the end of phase 7.0 before the capabilities section left
            # the BM25 body; measured (32, 0.722, 37) after the change, (32, 0.709, 37) before.
            'holdout14': (30, 0.70, 35)}
        for split, (top3, mrr, routed) in floors.items():
            measured = report[split]['bm25_department']
            self.assertGreaterEqual(measured['top3'], top3, split)
            self.assertGreaterEqual(measured['mrr'], mrr, split)
            self.assertGreaterEqual(measured['routed'], routed, split)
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
