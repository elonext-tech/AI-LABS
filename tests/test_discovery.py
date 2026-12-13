from discovery.discover import classify, shortlist, search
from unittest import TestCase, mock
from pathlib import Path
import tempfile


class Discovery(TestCase):
    def test_names(self):
        self.assertEqual(classify('demo/SKILL.md'),'skills')
        self.assertEqual(classify('.github/workflows/test.yml'),'workflows')
        self.assertEqual(classify('agents/a.toml'),'agents')

    def test_merge(self):
        r=dict(repo='org/name',stars=20,pushed='2026-01-01T00:00:00Z',license='MIT')
        rows=shortlist({'a':[r],'b':[r]},[])
        self.assertEqual(rows[0]['categories'],['a','b'])
        self.assertEqual(len(rows),1)
        with self.assertRaises(ValueError):
            shortlist({'a':[dict(r,repo='../../outside')]},[])

    def test_cache(self):
        with tempfile.TemporaryDirectory() as d, mock.patch('discovery.discover.github') as api:
            api.return_value=dict(total_count=101,incomplete_results=False,items=[])
            for _ in range(2):
                search(Path(d),queries={'test':'demo'},pause=0)
            self.assertEqual(api.call_count,2)

    def test_cli_persists_ranked_page(self):
        import json
        import sys
        from discovery import discover
        with tempfile.TemporaryDirectory() as folder:
            cache=Path(folder)
            out=cache/'proposal.json'
            def fake_search(path,pages):
                path.mkdir(parents=True)
                discover.save(path/'demo-1.json',{'incomplete':False,'items':[
                    dict(repo='example/project',stars=15,license='MIT',pushed=None)]})
            with mock.patch.object(discover,'search',fake_search), \
                 mock.patch.object(discover,'QUERIES',{'demo':'query'}), \
                 mock.patch.object(sys,'argv',['discover',folder,'--proposal',str(out)]):
                discover.main()
            self.assertEqual(json.loads(out.read_text())[0]['repo'],'example/project')
