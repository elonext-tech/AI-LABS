"""Real Git + SQLite with synthetic, isolated provider responses."""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from orchestration import Controller
from orchestration import providers


def proposal(text='x = 42\n'):
    data = {'changes': {'calc.py': text}, 'summary': 'replaced placeholder'}
    return {'status':'ok','text':json.dumps(data),'tokens':7,'cost':0.01}


class Missions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name).resolve() / 'source'
        self.repo.mkdir()
        self.git('init', '-q')
        (self.repo / 'calc.py').write_text('x = 0\n')
        (self.repo / 'private.txt').write_text('do not share')
        self.git('add', '.')
        self.git('-c', 'user.name=CI', '-c', 'user.email=ci@example.org', 'commit', '-qm', 'init')
        self.state = self.repo.parent/'state'
        self.c = Controller(self.state, 'demo')
        self.spec = dict(objective='Improve calculator', plan=['replace', 'verify'],
                         files=['calc.py'], criteria=['valid syntax'], skills=['release-check'])
        self.cfg = dict(budget=5, routes={name:dict(authorized=True, reserve=0.5)
                                      for name in ('codex','claude')})
        availability = patch.object(providers, 'available', return_value=True)
        self.available = availability.start()
        self.addCleanup(availability.stop)
        runner = patch.object(providers, 'run', return_value=proposal())
        self.provider = runner.start()
        self.addCleanup(runner.stop)

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], text=True).strip()

    def create(self):
        self.c.create(self.repo, self.spec, self.cfg)

    def test_records_departments(self):
        self.spec['objective'] = 'criar um assistente com RAG que responde clientes no app Android'
        state = self.create() or self.c.status()
        ids = [d['id'] for d in state['departments']['departments']]
        self.assertIn('ai', ids)
        self.assertTrue(state['departments']['multi'])

    def test_prompt_sends_core_sections_only(self):
        self.create()
        core = self.c._prompt(self.c.log.load(), 'develop')
        self.c2 = Controller(self.state.parent/'state-all', 'demo')
        self.c2.create(self.repo, self.spec, dict(self.cfg, skill_sections='all'))
        full = self.c2._prompt(self.c2.log.load(), 'develop')
        self.assertLess(len(core), len(full))
        self.assertIn('release-check', core)
        from orchestration.core import DEFAULTS
        from orchestration.skillparts import select
        base = Path(__file__).resolve().parents[1]/'skills'
        for skill in sorted(base.iterdir()):
            text = (skill/'SKILL.md').read_text('utf-8')
            sent = select(text, DEFAULTS['skill_sections'])
            for line in text.splitlines():
                if line.startswith(('- **Interrompa se:**', '- **Ciclo e evidência:**')):
                    self.assertIn(line, sent, skill.name)
        with self.assertRaises(ValueError):
            Controller(self.state.parent/'bad', 'demo').create(self.repo, self.spec,
                                                                 dict(self.cfg, skill_sections='../x'))

    def test_codex_unavailable(self):
        self.create()
        self.available.side_effect = lambda n: n != 'codex'
        self.assertEqual(self.c.run()['switches'], ['claude'])

    def test_claude_unavailable(self):
        self.create()
        self.c.control('select','claude')
        self.available.side_effect = lambda n: n != 'claude'
        self.assertEqual(self.c.run()['switches'], ['codex'])

    def test_quota_successor_gets_original_mission(self):
        self.create()
        self.c.note('Keep existing scripts')
        self.provider.side_effect = [{'status':'quota'}, proposal()]
        state = self.c.run()
        self.assertEqual(state['switches'], ['codex','claude'])
        first, second = (call.args[1] for call in self.provider.call_args_list)
        for text in first, second:
            self.assertIn(self.spec['objective'], text)
            self.assertIn('Keep existing scripts', text)
            self.assertNotIn('do not share', text)
        self.assertEqual(state['tokens'], 7)
        self.assertEqual(state['cost'], 0.01)

    def test_quota_cooldown_and_original_resumes(self):
        self.create()
        self.provider.side_effect = [dict(status='quota', retry_after=60), proposal()]
        state = self.c.run()
        self.assertEqual(state['switches'], ['codex', 'claude'])
        self.assertEqual(set(state['cooldowns']), {'codex'})
        self.assertIsNotNone(state['resume_at'])
        self.c.stage()
        self.c.accept('synthetic test passed')
        # While codex is paused, the next step goes straight to claude.
        self.provider.side_effect = [proposal('x = 43\n')]
        state = self.c.run()
        self.assertEqual(state['switches'][-1], 'claude')
        self.assertIn('codex:cooldown', state['errors'])
        self.assertEqual(self.provider.call_count, 3)
        self.c.rollback()
        # After the pause ends, codex (priority) resumes the same task.
        with patch('orchestration.core.time.time', return_value=state['resume_at'] + 1):
            self.provider.side_effect = [proposal('x = 44\n')]
            state = self.c.run()
        self.assertEqual(state['switches'][-1], 'codex')
        self.assertNotIn('codex', state['cooldowns'])
        self.assertEqual(state['completed'], ['replace'])

    def test_all_limited_waits_without_retrying(self):
        self.create()
        self.provider.side_effect = [dict(status='quota'), dict(status='budget')]
        state = self.c.run()
        self.assertEqual(state['status'], 'waiting')
        self.assertEqual(set(state['cooldowns']), {'codex', 'claude'})
        self.provider.side_effect = AssertionError('must not call a paused provider')
        state = self.c.run()
        self.assertEqual(state['status'], 'waiting')
        self.assertIn('Provedor em pausa', state['recommendation'])

    def test_offline(self):
        self.create()
        self.provider.side_effect = ConnectionError()
        self.assertEqual(self.c.run()['status'], 'waiting')
        self.assertEqual(self.provider.call_count, 2)

    def test_retryable_context(self):
        self.create()
        self.provider.side_effect = [{'status':'context'},proposal()]
        self.assertEqual(self.c.run()['status'],'proposal')

    def test_all_unavailable(self):
        self.create()
        self.available.return_value = False
        self.assertEqual(self.c.run()['status'],'waiting')
        self.provider.assert_not_called()

    def test_no_budget(self):
        self.cfg['budget'] = 0
        self.create()
        self.assertEqual(self.c.run()['status'],'waiting')
        self.provider.assert_not_called()

    def test_fail_closed(self):
        self.create()
        self.provider.return_value = {'status':'denied'}
        self.c.run()
        self.assertEqual(self.provider.call_count, 1)

    def test_recovery_after_process_exit(self):
        self.create()
        source = """
import os, sys
from orchestration import Controller, providers
providers.available=lambda n: True
providers.run=lambda *a, **kw: os._exit(47)
Controller(sys.argv[1], 'demo').run()
"""
        code = subprocess.run([sys.executable,'-c',source,str(self.state)], timeout=15).returncode
        self.assertEqual(code,47)
        checkpoint = json.loads((self.state/'demo/checkpoint.json').read_text())
        self.assertEqual(checkpoint['event'],'handoff')
        self.assertEqual(checkpoint['reservations'],0.5)
        recovered = Controller(self.state,'demo')
        recovered.control('select','claude')
        state = recovered.run()
        self.assertIn('interrupted',state['errors'])
        self.assertEqual(state['objective'],self.spec['objective'])
        self.assertEqual(state['pending'],self.spec['plan'])

    def test_mission_lock(self):
        self.create()
        with self.c.log.connect() as db, self.assertRaises(sqlite3.IntegrityError):
            db.execute("UPDATE mission SET spec='{}'")
        tampered = self.c.status()
        tampered['mission']['objective']='different'
        with self.assertRaises(ValueError):
            self.c.log.save(tampered,'tampering')

    def test_concurrency(self):
        self.create()
        other = Controller(self.state,'another')
        other.create(self.repo,self.spec,self.cfg)
        with self.c.locked(), self.assertRaises(RuntimeError):
            other.run()
        self.provider.assert_not_called()

    def test_conflict(self):
        self.create()
        self.c.run()
        (self.repo/'calc.py').write_text('y=1')
        with self.assertRaises(RuntimeError):
            self.c.stage()
        self.assertEqual((self.repo/'calc.py').read_text(),'y=1')

    def test_failed_syntax_cannot_be_accepted(self):
        self.create()
        self.provider.return_value = proposal('invalid=\n')
        self.c.run()
        self.c.stage()
        self.assertEqual(self.c.status()['status'],'failed-tests')
        with self.assertRaises(RuntimeError):
            self.c.accept('ok')
        self.c.rollback()
        self.assertIsNone(self.c.status()['worktree'])
        self.assertEqual(self.git('status','--porcelain'),'')

    def test_review_and_manual_accept(self):
        self.create()
        self.c.run()
        review = self.c.run(review=True)
        self.assertEqual(review['review']['provider'],'claude')
        self.assertEqual(review['completed'],[])
        self.c.stage()
        state = self.c.status()
        self.assertEqual((Path(state['worktree'])/'calc.py').read_text(),'x = 42\n')
        self.assertEqual((self.repo/'calc.py').read_text(),'x = 0\n')
        self.c.accept('manual test 1')
        self.assertEqual(self.c.status()['pending'],['verify'])
        self.c.run()
        self.c.stage()
        self.c.accept('manual test 2')
        self.assertEqual(self.c.status()['status'],'completed')

    def test_credential_blocked(self):
        (self.repo/'calc.py').write_text("secret = 'synthetic'\n")
        self.git('add','.')
        self.git('-c','user.name=CI','-c','user.email=ci@example.org','commit','-qm','fixture')
        with self.assertRaises(ValueError):
            self.create()
        self.provider.assert_not_called()

    def test_credential_in_response(self):
        self.create()
        self.provider.return_value = proposal("password = 'synthetic'\n")
        self.assertEqual(self.c.run()['status'],'waiting')
        self.assertNotIn('synthetic',self.c.log.db.read_bytes().decode('ascii','ignore'))

    def test_out_of_scope(self):
        self.create()
        self.provider.return_value = {'status':'ok','text':json.dumps(
            {'summary':'test','changes':{'../other':'no'}})}
        self.assertEqual(self.c.run()['status'],'waiting')
        self.assertIsNone(self.c.status()['proposal'])

    def test_pause_stops_transfer(self):
        self.create()
        def pause(*args, **kwargs):
            self.c.control('pause')
            return {'status':'temporary'}
        self.provider.side_effect = pause
        self.assertEqual(self.c.run()['status'],'paused')
        self.assertEqual(self.provider.call_count,1)

    def test_memory_is_private_across_restart(self):
        self.create()
        self.c.remember('planilha memorando local')
        self.c.remember('planilha memorando local')
        resumed = Controller(self.state, 'demo')
        self.assertEqual(resumed.recall('xlsx'), ['planilha memorando local'])
        resumed.run()
        self.assertNotIn('memorando local', self.provider.call_args.args[1])

    def test_dynamic_order_requires_independence(self):
        self.create()
        with self.assertRaises(RuntimeError):
            self.c.prioritize('verify')

    def test_order_and_optional_skills(self):
        self.spec.update(plan=['layout', 'planilha'], independent_steps=True,
                         optional_skills=['spreadsheet-report','threejs-engineering'])
        self.create()
        self.c.prioritize('excel')
        state = self.c.run()
        self.assertEqual(state['pending'], ['planilha','layout'])
        self.assertEqual(state['mission']['plan'], self.spec['plan'])
        prompt = self.provider.call_args.args[1]
        self.assertIn('spreadsheet-report', prompt)
        self.assertNotIn('threejs-engineering', prompt)
        self.assertIn('release-check', prompt)
        self.assertEqual(state['usage'][0]['chars'],len(prompt))

    def test_private_dashboard_metrics(self):
        from orchestration.dashboard import Session
        self.create()
        self.provider.side_effect = [{'status':'quota'},proposal()]
        self.c.run()
        view = Session(lambda:self.c).view()
        self.assertEqual([r['outcome'] for r in view['metrics']], ['quota','proposal'])
        self.assertNotIn('tokens',view['metrics'][0])
        self.assertNotIn('proposal',view)
        self.assertNotIn('local_vectors',view)
