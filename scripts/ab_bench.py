"""Paired AI-LABS comparison on explicitly approved repository tasks.

TASKS.json is private. Each object contains id, repo (clean Git root), objective,
files, plan, criteria, check (trusted, predeclared harness baked into the image
under /opt/elonext-bench; candidate code is mounted separately at /work).
--usd is the TOTAL reservation across all arms, not a provider billing cap.
Live calls require explicit authorization, independently confirmed provider
billing cap, and a preinstalled digest-pinned check image. Zero is dry-run only.
No provider call means no measured comparison. Prompt sizes are not token usage.
"""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_DOWN
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from orchestration import providers  # noqa: E402
from orchestration.central import _outside_git  # noqa: E402
from orchestration.core import Controller  # noqa: E402
from orchestration.efficiency import resources  # noqa: E402


def git_head(repo):
    return subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'],
                                   text=True).strip()


def validate_tasks(tasks, state):
    if not isinstance(tasks, list) or not 1 <= len(tasks) <= 100:
        raise ValueError('Require 1–100 tasks')
    _outside_git(state)
    if state.exists() and (not state.is_dir() or any(state.iterdir())):
        raise ValueError('Use a new empty private state directory')
    ids = set()
    for task in tasks:
        if not isinstance(task, dict) or not isinstance(task.get('id'), str) or not re.fullmatch(
                r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', task['id']):
            raise ValueError('Invalid task ID')
        if task['id'] in ids:
            raise ValueError('Duplicate task ID')
        ids.add(task['id'])
        for name in ('repo', 'objective'):
            if not isinstance(task.get(name), str) or not task[name].strip():
                raise ValueError('Missing task field')
        for name in ('files', 'plan', 'criteria', 'check'):
            if not isinstance(task.get(name), list) or not task[name] or not all(
                    isinstance(v, str) and v.strip() for v in task[name]):
                raise ValueError('Missing or invalid task list')
        repo = Path(task['repo']).resolve()
        if state.is_relative_to(repo):
            raise ValueError('State must be outside every task repo')
        task['repo'] = str(repo)
        task['commit'] = git_head(repo)


def per_arm(total, count):
    if not total.is_finite() or total < 0 or not 1 <= count <= 2000:
        raise ValueError('Invalid total reservation or number of arms')
    return float((total / count).quantize(Decimal('0.000001'), rounding=ROUND_DOWN))


def valid_harness(task):
    return bool(re.fullmatch(r'/opt/elonext-bench/[A-Za-z0-9_-][A-Za-z0-9_.-]*',
                             task['check'][0]))


def docker_check(task, worktree, image):
    # A proposal is untrusted code. Never execute it in the provider/controller
    # environment; only a read-only candidate mount, no network, no credentials.
    if not valid_harness(task):
        return dict(exit=None, completed=False)
    name = 'elo-bench-' + uuid.uuid4().hex
    cmd = ['docker', 'run', '--rm', '--name', name, '--pull', 'never',
           '--network', 'none', '--read-only', '--cap-drop', 'ALL',
           '--security-opt', 'no-new-privileges', '--user', '65534:65534',
           '--pids-limit', '64', '--cpus', '1', '--memory', '512m',
           '--tmpfs', '/tmp:rw,noexec,nosuid,size=64m',
           '--mount', f'type=bind,src={Path(worktree).resolve()},dst=/work,readonly',
           '-w', '/work', '--entrypoint', task['check'][0], image, *task['check'][1:]]
    try:
        r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           timeout=600, check=False)
        return dict(exit=r.returncode, completed=0 <= r.returncode < 125)
    except (OSError, subprocess.TimeoutExpired):
        return dict(exit=None, completed=False)
    finally:
        try:
            subprocess.run(['docker', 'rm', '-f', name], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=15, check=False)
        except (OSError, subprocess.TimeoutExpired):
            pass


def arm(task, name, skills, state_dir, provider, usd, *, authorized=False, image=None):
    if git_head(task['repo']) != task['commit']:
        return dict(arm=name, status='bloqueado', reason='baseline mudou')
    ctl = Controller(state_dir/name, task['id'])
    mission = dict(objective=task['objective'], files=task['files'], plan=task['plan'],
                   criteria=task['criteria'], skills=skills)
    live = authorized is True and provider and usd > 0 and image and providers.available(provider)
    config = dict(budget=usd if live else 0, max_attempts=1,
                  routes={provider: dict(reserve=usd, authorized=True)} if live else {})
    try:
        ctl.create(task['repo'], mission, config)
    except (ValueError, RuntimeError, OSError):
        return dict(arm=name, status='bloqueado', reason='política ou checkout')
    state = ctl.log.load()
    out = dict(arm=name, skills=skills, commit=state['commit'],
               prompt_chars=len(ctl._prompt(state, 'develop')),
               max_chars=state['config']['max_chars'], measured=False)
    if state['commit'] != task['commit']:
        return out | dict(status='bloqueado', reason='baseline mudou')
    if not live:
        return out | dict(status='não executado', reason='sem autorização, provedor, credencial, orçamento ou isolamento')
    t0 = time.monotonic()
    try:
        status = ctl.run()
        state = ctl.log.load()
        usage = state.get('usage', [])
        out.update(seconds=round(time.monotonic() - t0, 3), status=status.get('status'),
                   tokens=state.get('tokens'), cost=state.get('cost'),
                   model=usage[-1].get('model') if usage else None)
        if state.get('status') not in ('proposal', 'reviewed') or not usage:
            return out
        try:
            ctl.stage()
            state = ctl.log.load()
            out['static_checks_passed'] = state['status'] == 'staged'
            if state['status'] == 'staged' and state.get('worktree'):
                out['check'] = docker_check(task, state['worktree'], image)
                out['measured'] = out['check']['completed']
            elif state['status'] == 'failed-tests':
                out['check'] = dict(exit=None, completed=True)
                out['measured'] = True
            return out
        finally:
            ctl.rollback()
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError):
        out.update(status='erro', measured=False)
        return out


def verdict(rows):
    # A comparison needs matched pairs and an actual intervention, not two
    # identical baselines. A failed project check may still be measured.
    if not rows:
        return 'não comprovado'
    for row in rows:
        arms = row['arms']
        pairs = {}
        for arm in arms:
            name = re.fullmatch(r'(ai-labs|baseline)-([1-9][0-9]*)', arm.get('arm', ''))
            if not name or arm.get('measured') is not True or not arm.get('model') or not arm.get('commit'):
                return 'não comprovado'
            kind, repeat = name.groups()
            pair = pairs.setdefault(repeat, {})
            if kind in pair or (kind == 'ai-labs' and not arm.get('skills')) or (
                    kind == 'baseline' and arm.get('skills') != []):
                return 'não comprovado'
            pair[kind] = arm
        if not pairs or any(set(p) != {'ai-labs', 'baseline'} for p in pairs.values()):
            return 'não comprovado'
        if len({a['model'] for a in arms}) != 1 or len({a['commit'] for a in arms}) != 1:
            return 'não comprovado'
    return 'medido'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tasks')
    ap.add_argument('--state', required=True, help='new private directory outside every repository')
    ap.add_argument('--provider', choices=providers.PROVIDERS)
    ap.add_argument('--usd', type=Decimal, default=Decimal(0), help='TOTAL reservation across all arms')
    ap.add_argument('--repeat', type=int, default=3)
    ap.add_argument('--authorize-live', action='store_true')
    ap.add_argument('--provider-cap-confirmed', action='store_true',
                    help='operator verified a separate hard provider-side cap')
    ap.add_argument('--check-image', help='already installed image pinned by digest')
    a = ap.parse_args()
    state = Path(a.state).resolve()
    try:
        tasks = json.loads(Path(a.tasks).read_text('utf-8'))
        validate_tasks(tasks, state)
        if not 1 <= a.repeat <= 10:
            raise ValueError('Repeat must be 1–10')
        usd = per_arm(a.usd, 2 * len(tasks) * a.repeat)
        if a.usd > 0:
            if not (usd > 0 and a.provider and a.authorize_live and a.provider_cap_confirmed
                    and a.check_image and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._:/-]*@sha256:[0-9a-f]{64}', a.check_image)):
                raise ValueError('Live mode requires explicit authorization, a verified provider cap and pinned Docker image')
            if not all(valid_harness(t) for t in tasks):
                raise ValueError('Live checks require trusted harnesses baked into the pinned image')
            r = subprocess.run(['docker', 'image', 'inspect', a.check_image], stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL, timeout=15, check=False)
            if r.returncode:
                raise ValueError('Pinned image is not installed')
    except (ValueError, InvalidOperation, OSError, subprocess.SubprocessError):
        ap.error('Invalid task, state, reservation or live prerequisites')
    state.mkdir(mode=0o700, parents=True, exist_ok=True)
    rows = []
    for task in tasks:
        env = resources(task['objective'])
        base = state/task['id']
        arms = []
        for i in range(a.repeat):
            pair = [(f'ai-labs-{i+1}', env['skills']), (f'baseline-{i+1}', [])]
            if i % 2:
                pair.reverse()
            for name, skills in pair:
                arms.append(arm(task, name, skills, base, a.provider, usd,
                                authorized=a.authorize_live and a.provider_cap_confirmed,
                                image=a.check_image))
        rows.append(dict(id=task['id'], tier=env['tier'], arms=arms))
    print(json.dumps(dict(tasks=rows, verdict=verdict(rows), total_reserved_usd=str(a.usd),
                          note='reservation is not billing; provider-reported tokens/cost only; checks are not release approval'),
                     ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
