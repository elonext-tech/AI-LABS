"""Synthetic regressions: no credentials, live models or Docker calls."""
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, mock
from types import SimpleNamespace
import subprocess

from scripts import ab_bench as bench
from orchestration.subagents import run_plan, audited, StepFailed
from orchestration.efficiency import fingerprint, ResultCache, Metrics


class BenchTests(TestCase):
    def test_total_reservation(self):
        self.assertLessEqual(bench.per_arm(Decimal('1.00'), 18)*18, 1)
        self.assertEqual(bench.per_arm(Decimal(0), 18), 0)
        with self.assertRaises(ValueError):
            bench.per_arm(Decimal('NaN'), 18)

    def test_waiting_is_not_measured(self):
        self.assertEqual(bench.verdict([{'arms':[{'status':'waiting'}]}]), 'não comprovado')

    def test_matched_model_and_commit(self):
        arm = dict(arm='ai-labs-1', skills=['synthetic-skill'], measured=True, model='model', commit='123')
        baseline = dict(arm, arm='baseline-1', skills=[])
        self.assertEqual(bench.verdict([{'arms':[arm, baseline]}]), 'medido')
        self.assertEqual(bench.verdict([{'arms':[arm, dict(baseline, model='other')]}]), 'não comprovado')
        self.assertEqual(bench.verdict([{'arms':[arm]}]), 'não comprovado')
        self.assertEqual(bench.verdict([{'arms':[dict(arm, skills=[]), baseline]}]), 'não comprovado')

    @mock.patch.object(bench, 'git_head', return_value='123')
    @mock.patch.object(bench.providers, 'available', return_value=True)
    @mock.patch.object(bench, 'Controller')
    def test_positive_budget_authorized_and_waiting(self, controller, available, head):
        ctl=controller.return_value
        ctl.log.load.return_value=dict(commit='123', config={'max_chars':1000},
                                       status='waiting', usage=[])
        ctl.run.return_value={'status':'waiting'}
        ctl._prompt.return_value='prompt'
        task=dict(id='fixture', repo='repo', commit='123', objective='fixture',
                  files=['a'], plan=['step'], criteria=['check'])
        out=bench.arm(task,'a',[],Path('/tmp/state'),'gemini',0.1,authorized=True,image='pinned')
        self.assertTrue(ctl.create.call_args.args[2]['routes']['gemini']['authorized'])
        self.assertFalse(out['measured'])
        ctl.reset_mock()
        bench.arm(task,'a',[],Path('/tmp/state'),'gemini',0,authorized=True,image='pinned')
        ctl.run.assert_not_called()

    @mock.patch.object(bench.subprocess, 'run', return_value=SimpleNamespace(returncode=0))
    def test_check_is_container_only(self, run):
        result=bench.docker_check({'check':['/opt/elonext-bench/check-fixture']}, '/tmp/candidate', 'pinned')
        cmd=run.call_args_list[0].args[0]
        self.assertEqual(cmd[:2],['docker','run'])
        self.assertIn('--read-only',cmd)
        self.assertIn('none',cmd)
        self.assertIn('type=bind,src=/tmp/candidate,dst=/work,readonly',cmd)
        self.assertTrue(result['completed'])
        self.assertEqual(run.call_args_list[1].args[0][:3],['docker','rm','-f'])

    @mock.patch.object(bench.subprocess, 'run', return_value=SimpleNamespace(returncode=-9))
    def test_killed_docker_not_measured(self, run):
        result=bench.docker_check({'check':['/opt/elonext-bench/check-fixture']}, '/tmp/candidate', 'pinned')
        self.assertFalse(result['completed'])

    @mock.patch.object(bench.subprocess, 'run')
    def test_candidate_harness_refused(self, run):
        result=bench.docker_check({'check':['/work/test.py']}, '/tmp/candidate', 'pinned')
        self.assertFalse(result['completed'])
        run.assert_not_called()

    def test_invalid_task_id_before_calls(self):
        with TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                bench.validate_tasks([{'id':'../escape'}], Path(temp)/'state')


def worker(step, inbox):
    return dict(ok=True, evidence='test fixture')


def independent_worker(step, inbox):
    return dict(ok=True, evidence='review fixture')


class AuditTests(TestCase):
    def steps(self, auditor='auditor'):
        return [dict(id='e',kind='execute',owner='dev',after=[]),
                dict(id='t',kind='test',owner='dev',after=['e']),
                dict(id='a',kind='audit',owner=auditor,after=['t'])]

    def test_self_audit_rejected(self):
        with self.assertRaises(ValueError):
            run_plan(self.steps('dev'),dict(execute=worker,test=worker,audit=independent_worker))

    def test_same_callable_rejected(self):
        with self.assertRaises(ValueError):
            run_plan(self.steps(),dict(execute=worker,test=worker,audit=worker))

    def test_distinct_audit(self):
        self.assertTrue(run_plan(self.steps(),dict(execute=worker,test=worker,
                                                  audit=independent_worker))['ok'])

    def test_audit_without_test_rejected(self):
        steps=self.steps()
        steps[2]['after']=['e']
        with self.assertRaises(ValueError):
            run_plan(steps,dict(execute=worker,test=worker,audit=independent_worker))

    def test_untested_direct_audit_dependency_rejected(self):
        steps=self.steps()
        steps.append(dict(id='other',kind='execute',owner='auditor',after=[]))
        steps[2]['after'].append('other')
        with self.assertRaises(ValueError):
            run_plan(steps,dict(execute=worker,test=worker,audit=independent_worker))

    def test_worker_cannot_change_dependencies_or_inbox(self):
        steps=self.steps()
        def mutate(step, inbox):
            step['after'].clear()
            inbox['t']['ok']=False
            return dict(ok=True,evidence='fixture')
        with mock.patch('orchestration.subagents.audited',return_value='fix') as audit:
            with self.assertRaises(StepFailed):
                run_plan(steps,dict(execute=worker,test=worker,audit=mutate))
            audit.assert_called_once()
        self.assertEqual(steps[2]['after'], ['t'])

    def test_nonboolean_metric_rejected(self):
        with TemporaryDirectory() as temp:
            metric=Metrics(Path(temp)/'metrics.jsonl')
            with self.assertRaises(ValueError):
                metric.record(task='fixture',tier='simple',success='false')
            metric.record(task='fixture',tier='simple')
            self.assertIsNone(metric.summary()['simple']['success_rate'])

    def test_nonboolean_audit_rejected(self):
        with self.assertRaises(ValueError):
            audited('executor','auditor','false',' ','false')
        with self.assertRaises(ValueError):
            audited('executor','auditor',True,'fixture','false')

    def test_nonboolean_cached_result_rejected(self):
        with TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                ResultCache(temp).put('fixture','fp','false')

    def test_submodule_caching_rejected(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            for repo in (root/'child',root/'parent'):
                repo.mkdir()
                def git(*args):
                    subprocess.run(['git','-C',str(repo),*args],check=True,capture_output=True)
                git('init','-q')
                (repo/'app.py').write_text('x = 1')
                git('add','.')
                git('-c','user.name=Test','-c','user.email=t@t','commit','-qm','fixture')
            git('-c','protocol.file.allow=always','submodule','add',str(root/'child'),'child')
            with self.assertRaises(ValueError):
                fingerprint(root/'parent')
