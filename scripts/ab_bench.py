"""With/without AI-LABS comparison on real repository tasks (program 9.2).

  python3 scripts/ab_bench.py TASKS.json --state DIR [--provider claude --usd 2.0]

TASKS.json (keep it private) is a list of objects:
  {"id": "...", "repo": "/path/to/clean/git/root", "objective": "...",
   "files": ["tracked/file"], "plan": ["step"], "criteria": ["..."],
   "check": ["command", "args"]}            # run in the staged worktree

Each task runs twice through orchestration.core.Controller with the same files,
plan and criteria: arm "ai-labs" adds the skills chosen by efficiency.resources(),
arm "baseline" adds none. Recorded per arm: prompt characters, provider-reported
tokens and cost, seconds, proposal status and the result of the check command.

Without --provider, or when the provider has no ELONEXT_<NAME>_KEY credential and
CLI, nothing is called and nothing is spent: the arms report prompt sizes only
and the comparison is marked "não comprovado". The USD limit is enforced by the
Controller reservation (budget) and defaults to 0, which blocks every paid call.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from orchestration import providers  # noqa: E402
from orchestration.core import Controller  # noqa: E402
from orchestration.efficiency import resources  # noqa: E402


def arm(task, name, skills, state_dir, provider, usd):
    ctl = Controller(state_dir/name, task['id'])
    mission = dict(objective=task['objective'], files=task['files'], plan=task['plan'],
                   criteria=task['criteria'], skills=skills)
    config = dict(budget=usd, routes={provider: dict(reserve=usd)} if provider and usd > 0 else {})
    try:
        ctl.create(task['repo'], mission, config)
    except ValueError as e:  # the policy refuses secrets, binaries and dirty trees
        return dict(arm=name, skills=skills, status='bloqueado', reason=str(e))
    state = ctl.log.load()
    out = dict(arm=name, skills=skills, prompt_chars=len(ctl._prompt(state, 'develop')),
               max_chars=state['config']['max_chars'])
    if not (provider and usd > 0 and providers.available(provider)):
        return out | dict(status='não executado', reason='sem provedor, credencial ou orçamento')
    t0 = time.monotonic()
    status = ctl.run()
    out.update(seconds=round(time.monotonic() - t0, 1), status=status.get('status'))
    state = ctl.log.load()
    out.update(tokens=state.get('tokens'), cost=state.get('cost'), errors=state.get('errors', []))
    if state.get('status') in ('proposal', 'reviewed'):
        ctl.stage()
        state = ctl.log.load()
        out['checks'] = state['tests']
        if task.get('check') and state.get('worktree'):
            r = subprocess.run(task['check'], cwd=state['worktree'], capture_output=True, text=True,
                               timeout=600, check=False)
            out['check'] = dict(exit=r.returncode, tail=(r.stdout + r.stderr)[-600:])
        ctl.rollback()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tasks')
    ap.add_argument('--state', required=True, help='private directory outside every repository')
    ap.add_argument('--provider', choices=providers.PROVIDERS)
    ap.add_argument('--usd', type=float, default=0.0, help='spending limit per arm; 0 blocks paid calls')
    ap.add_argument('--repeat', type=int, default=3, help='runs per arm (default 3)')
    a = ap.parse_args()
    state = Path(a.state).resolve()
    rows = []
    for task in json.loads(Path(a.tasks).read_text('utf-8')):
        env = resources(task['objective'])
        base = state/task['id']
        arms = []
        for i in range(max(1, a.repeat)):
            arms += [arm(task, f'ai-labs-{i+1}', env['skills'], base, a.provider, a.usd),
                     arm(task, f'baseline-{i+1}', [], base, a.provider, a.usd)]
        rows.append(dict(id=task['id'], tier=env['tier'], arms=arms))
    ran = rows and all(a.get('status') not in ('não executado', 'bloqueado') for r in rows for a in r['arms'])
    print(json.dumps(dict(tasks=rows, verdict='medido' if ran else 'não comprovado',
                          note='tokens e custo vêm do provedor; sem chamada não há comparação de qualidade'),
                     ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
