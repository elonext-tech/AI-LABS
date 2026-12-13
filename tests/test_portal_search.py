"""The browser recommendation uses the same BM25 scores as the controller."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from orchestration.benchmark import CASES
from orchestration.retrieval import export_index, scores

ROOT = Path(__file__).resolve().parents[1]
HARNESS = r"""
const fs=require('fs'),vm=require('vm');
const [worker,index,queries]=process.argv.slice(1).map(p=>fs.readFileSync(p,'utf8'));
const ctx=vm.createContext({});
vm.runInContext(worker+';this.bm25=bm25;',ctx);
const data=JSON.parse(index);
console.log(JSON.stringify(JSON.parse(queries).map(q=>Object.fromEntries(ctx.bm25(q,data)))));
"""


class PortalSearch(unittest.TestCase):
    def test_published_index_is_current(self):
        published = json.loads((ROOT/'portal/bm25.json').read_text(encoding='utf-8'))
        self.assertEqual(published, json.loads(json.dumps(export_index())))

    @unittest.skipUnless(shutil.which('node'), 'Node.js not installed')
    def test_browser_matches_python(self):
        queries = [q for q, _ in CASES] + ['Criar uma cena 3D com Three.js e shaders', 'zzqx']
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        tmp = Path(folder.name)/'queries.json'
        tmp.write_text(json.dumps(queries), encoding='utf-8')
        out = subprocess.run(['node', '-e', HARNESS, str(ROOT/'portal/worker.js'),
                              str(ROOT/'portal/bm25.json'), str(tmp)],
                             capture_output=True, text=True, timeout=60, check=True).stdout
        for query, browser in zip(queries, json.loads(out)):
            expected = scores(query)
            self.assertEqual(set(browser), {'skills/' + n for n in expected}, query)
            for name, value in expected.items():
                self.assertAlmostEqual(browser['skills/' + name], value, delta=0.01, msg=query)
