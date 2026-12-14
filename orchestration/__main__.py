"""Run from a trusted AI Labs checkout with python -m orchestration."""
import argparse
import json
from pathlib import Path
import subprocess
from .core import Controller


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('state_dir', type=Path)
    parser.add_argument('task')
    commands = parser.add_subparsers(dest='command', required=True)
    create = commands.add_parser('init')
    create.add_argument('repo', type=Path)
    create.add_argument('mission', type=Path)
    create.add_argument('--config', type=Path)
    for action in ['status','run','review','stage','rollback','pause','stop']:
        commands.add_parser(action)
    commands.add_parser('select').add_argument('agent')
    commands.add_parser('accept').add_argument('evidence')
    commands.add_parser('note').add_argument('message')
    commands.add_parser('remember').add_argument('file', type=Path)
    commands.add_parser('recall').add_argument('query')
    commands.add_parser('prioritize').add_argument('query')
    args = parser.parse_args()
    try:
        ctrl = Controller(args.state_dir, args.task)
        action = args.command
        if action == 'init':
            config = json.loads(args.config.read_text('utf-8')) if args.config else None
            ctrl.create(args.repo, json.loads(args.mission.read_text('utf-8')), config)
        elif action in ('run', 'review'):
            ctrl.run(review=action == 'review')
        elif action in ('select','pause','stop'):
            ctrl.control(action, getattr(args, 'agent', None))
        elif action == 'stage':
            ctrl.stage()
        elif action == 'rollback':
            ctrl.rollback()
        elif action == 'remember':
            ctrl.remember(args.file.read_text(encoding='utf-8'))
        elif action == 'recall':
            print(json.dumps(ctrl.recall(args.query)))
            return 0
        elif action == 'prioritize':
            ctrl.prioritize(args.query)
        elif action == 'note':
            ctrl.note(args.message)
        elif action == 'accept':
            ctrl.accept(args.evidence)
        state = ctrl.status()
        # The full payload is for private local review only.
        print(json.dumps({k:state[k] for k in
              ('task_id','status','checkpoint','branch','commit','work_branch',
               'active','available','switches','reservations','cost','tokens','errors')
              if k in state} | {'departments': [d['id'] for d in
                                state.get('departments', {}).get('departments', [])]},
              ensure_ascii=True, indent=2))
        if action in ('run','review','stage','accept') and state['status'] in (
                'waiting', 'failed-tests','paused','stopped'):
            return 2
    except (KeyError, TypeError, ValueError, OSError, RuntimeError, subprocess.SubprocessError) as err:
        parser.error('Operation refused (' + type(err).__name__ + '). Inspect input, lock and private state.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
