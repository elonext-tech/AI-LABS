import contextlib
import io
import sys
from pathlib import Path
import tempfile
import tomllib
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import labs
import market


class Package(unittest.TestCase):
    def test_plugin(self):
        entries=labs.read()
        with tempfile.TemporaryDirectory() as d:
            output=Path(d)/'store'
            labs.package(output,entries)
            self.assertEqual(len(list(output.rglob('SKILL.md'))),len(list((labs.ROOT/'skills').glob('*/SKILL.md'))))
            self.assertFalse(list(output.rglob('*.py')))
            self.assertFalse(list(output.rglob('pm-skills')))
        for e in entries:
            if e['category']=='agents':
                self.assertEqual(tomllib.loads(labs.verified(e).decode())['name'],e['name'])

    def test_cycle(self):
        item=labs.select('threejs-engineering',labs.read())[0]
        with tempfile.TemporaryDirectory() as d,contextlib.redirect_stdout(io.StringIO()):
            home=Path(d)
            for action in ['install','verify','update','remove','restore','verify']:
                labs.change(home,item,action,True)
            with self.assertRaises(ValueError):
                labs.verified(dict(item,sha256='bad'))
            with self.assertRaises(ValueError):
                labs.managed(dict(item,name='../other'))

    def test_market(self):
        self.assertEqual(market.markdown(),(labs.ROOT/'docs/catalog.md').read_text())
        self.assertEqual(market.build(),(labs.ROOT/'index.html').read_text())


class SharedRanking(unittest.TestCase):
    def test_cli_search_uses_measured_selection(self):
        # Floors recorded 2026-12-13 after unifying with orchestration.retrieval.
        # Batch 17 (2026-12-14): 25 -> 24 with Juni's approval. Corpus growth (IDF) moved
        # webrtc-engineer from 3rd to 4th (by 0.04) on one non-marketing query.
        # Phase 7.0 (2026-12-15): back to 25 after the standardized capabilities section
        # left the BM25 body (holdout14 written first); measured 25.
        from orchestration.benchmark import SUITE
        catalog = labs.read()
        hits = 0
        for query, targets in SUITE['holdout']:
            names = [e['name'] for e in labs.select(query, catalog)
                     if e['category'] == 'skills' and e['path'] == f"skills/{e['name']}/SKILL.md"]
            hits += any(n in targets for n in names[:3])
        self.assertGreaterEqual(hits, 25)

    def test_other_categories_still_listed(self):
        found = {e['category'] for e in labs.select('release', labs.read())}
        self.assertGreater(len(found), 1)
