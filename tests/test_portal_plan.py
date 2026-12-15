"""The portal's orchestration demo runs the same plan() as orchestration/orchestrator.py."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from orchestration.orchestrator import plan

ROOT = Path(__file__).resolve().parents[1]
HARNESS = r"""
const fs=require('fs'),vm=require('vm');
const [worker,index,eco,queries]=process.argv.slice(1).map(p=>fs.readFileSync(p,'utf8'));
const ctx=vm.createContext({});
vm.runInContext(worker+';this.plan=plan;',ctx);
const i=JSON.parse(index),e=JSON.parse(eco);
console.log(JSON.stringify(JSON.parse(queries).map(q=>ctx.plan(q,i,e))));
"""


class PortalPlan(unittest.TestCase):
    def test_published_ecosystem_is_current(self):
        import sys
        sys.path.insert(0, str(ROOT/'scripts'))
        import market
        self.assertEqual((ROOT/'portal/ecosystem.json').read_text(encoding='utf-8'), market.ecosystem_json())

    def test_browser_plan_matches_python(self):
        if not shutil.which('node'):
            if os.environ.get('CI'):
                self.fail('Node.js is required in CI for the portal parity test')
            self.skipTest('Node.js not installed')
        cases = json.loads((ROOT/'orchestration/plan_cases.json').read_text(encoding='utf-8'))
        queries = [q for split in ('dev', 'holdout') for q, *_ in cases[split]]
        queries += ['Criar uma cena 3D com Three.js e shaders', 'zzqx', 'Revise este contrato']
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        tmp = Path(folder.name)/'queries.json'
        tmp.write_text(json.dumps(queries), encoding='utf-8')
        out = subprocess.run(['node', '-e', HARNESS, str(ROOT/'portal/worker.js'), str(ROOT/'portal/bm25.json'),
                              str(ROOT/'portal/ecosystem.json'), str(tmp)],
                             capture_output=True, text=True, timeout=120, check=True).stdout
        for query, browser in zip(queries, json.loads(out)):
            self.assertEqual(browser, json.loads(json.dumps(plan(query))), query)
