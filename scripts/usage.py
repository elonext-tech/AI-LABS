"""Summarize how a real project used the AI-LABS skills and agents.

Input: a usage record kept in the project's own repository (docs/ai-labs-usage.json),
one entry per skill applied in each task:
  {"ai_labs_commit": "<sha>", "entries": [{"task": "...", "plan_level": 2,
   "departments": ["frontend"], "skill": "threejs-engineering", "agent": "...",
   "result": "worked|partial|failed|not_used", "evidence": "...", "note": "..."}]}

Output: per skill and per agent counts, the skills that failed or need work, and
names that do not exist in this catalog. Only names, results and notes are kept.

Usage: python3 scripts/usage.py RECORD.json [--project NAME] [--write]"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ('worked', 'partial', 'failed', 'not_used')


def summarize(record):
    catalog = json.loads((ROOT/'catalog.json').read_text('utf-8'))
    skills = {e['name'] for e in catalog if e['category'] == 'skills' and e.get('author') == 'EloNext'}
    agents = {e['name'] for e in catalog if e['category'] == 'agents' and e.get('author') == 'EloNext'}
    entries = record.get('entries')
    if not isinstance(entries, list) or not entries:
        raise ValueError('record needs a non-empty entries list')
    by_skill, by_agent = defaultdict(Counter), defaultdict(Counter)
    notes, unknown = defaultdict(list), Counter()
    for i, e in enumerate(entries):
        if e.get('result') not in RESULTS or not e.get('skill') or not e.get('task'):
            raise ValueError(f'entry {i}: task, skill and a known result are required')
        skill = e['skill']
        if skill not in skills:
            unknown[skill] += 1
        by_skill[skill][e['result']] += 1
        agent = (e.get('agent') or 'não informado').split()[0]
        by_agent[agent][e['result']] += 1
        if e['result'] != 'worked' and e.get('note'):
            notes[skill].append(dict(task=e['task'][:200], result=e['result'], note=e['note'][:400],
                                     evidence=e.get('evidence', '')[:200]))
    return dict(
        ai_labs_commit=record.get('ai_labs_commit', ''), entries=len(entries),
        totals=dict(Counter(e['result'] for e in entries)),
        skills={k: dict(v) for k, v in sorted(by_skill.items())},
        agents={k: dict(v) for k, v in sorted(by_agent.items())},
        agents_known=sorted(a for a in by_agent if a in agents),
        needs_work={k: v for k, v in sorted(notes.items())},
        unknown_skills=dict(unknown))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('record')
    ap.add_argument('--project', default='project')
    ap.add_argument('--write', action='store_true', help='save to the private records, validation/PROJECT.json')
    args = ap.parse_args()
    summary = summarize(json.loads(Path(args.record).read_text('utf-8')))
    text = json.dumps(dict(project=args.project, **summary), ensure_ascii=False, indent=1) + '\n'
    print(text)
    if args.write:
        sys.path.insert(0, str(ROOT))
        from orchestration.private import private_path
        out = private_path('validation', f'{args.project}.json')
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, 'utf-8')
    return 0


if __name__ == '__main__':
    sys.exit(main())
