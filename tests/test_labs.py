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
