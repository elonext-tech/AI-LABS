"""Fixed public tasks. Local retrieval runs by default. Live calls require opt-in."""
import argparse
import json
import re
from pathlib import Path
import subprocess
import tempfile
from time import perf_counter

from . import Controller, providers
from .isolate import verify
from .policies import skills
from .retrieval import _catalog, _entries, rank

SUITE = json.loads((Path(__file__).with_name('benchmark_cases.json')).read_text(encoding='utf-8'))
SPLITS = ('dev', 'holdout', 'holdout2', 'holdout3', 'holdout4', 'holdout5', 'holdout6', 'holdout7', 'holdout8', 'holdout9', 'holdout10', 'holdout11', 'holdout12', 'holdout13', 'holdout14')
CASES = [(query, targets) for split in SPLITS for query, targets in SUITE[split]]
METHODS = ('literal', 'concepts', 'bm25')


def measure(method, cases):
    """top1, top3 and mean reciprocal rank over hand-labeled accepted answers."""
    start = perf_counter()
    results = [rank(query, method=method) for query, _ in cases]
    positions = [next((i for i, name in enumerate(rows) if name in targets), None)
                 for rows, (_, targets) in zip(results, cases)]
    return dict(cases=len(cases), elapsed_ms=round(1000*(perf_counter()-start), 2),
                top1=sum(p == 0 for p in positions),
                top3=sum(p is not None and p < 3 for p in positions),
                mrr=round(sum(1/(p+1) for p in positions if p is not None)/len(cases), 3))


def measure_department(cases):
    """Ranking inside the department of the first accepted skill, plus how often
    route() selects that department. This is how find_skills is used after
    route_task; the global BM25 numbers keep falling as the catalog grows."""
    from .departments import department_of, route
    start = perf_counter()
    positions, routed = [], 0
    for query, targets in cases:
        department = department_of(targets[0])
        rows = rank(query, department=department)
        positions.append(next((i for i, name in enumerate(rows) if name in targets), None))
        routed += department in [d['id'] for d in route(query)['departments']]
    return dict(cases=len(cases), elapsed_ms=round(1000*(perf_counter()-start), 2),
                top1=sum(p == 0 for p in positions),
                top3=sum(p is not None and p < 3 for p in positions),
                mrr=round(sum(1/(p+1) for p in positions if p is not None)/len(cases), 3),
                routed=routed)


def local():
    rank('warm-up', method='bm25')  # build the cached index outside the timing
    report = {split: {method: measure(method, SUITE[split]) for method in METHODS}
              for split in SPLITS}
    for split in SPLITS:
        report[split]['bm25_department'] = measure_department(SUITE[split])
    # Context an agent would send when loading every skill versus the top three.
    everything = skills([item['name'] for item in _entries(_catalog()[0])])
    top3 = [sum(len(everything[n]) for n in rank(q, method='bm25')[:3]) for q, _ in CASES]
    report['context_chars'] = dict(all_skills=sum(map(len, everything.values())),
                                   top3_average=round(sum(top3)/len(top3)))
    return report


def trial(author, reviewer, reserve):
    """One independent task per direction. Never execute or merge proposals."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        repo = root/'fixture'
        repo.mkdir()
        (repo/'answer.json').write_text('{}', encoding='utf-8')
        for args in [('init','-q'), ('add','answer.json'),
                     ('-c','user.name=Test','-c','user.email=test@example.org',
                      'commit','-qm','fixture')]:
            subprocess.run(['git', *args], cwd=repo, check=True)
        routes = {name: dict(authorized=True, reserve=reserve, roles=[role])
                  for name, role in [(author,'develop'), (reviewer,'review')]}
        task = Controller(root/'private', 'sum')
        task.create(repo, dict(objective='Compute 19 + 23. Reviewer must independently state the numeric result.',
                               files=['answer.json'], plan=['Set total to the sum in answer.json'],
                               criteria=['JSON object with only one integer field total']),
                    dict(routes=routes, budget=2*reserve, max_attempts=1))
        state = task.run()
        passed = reviewed = False
        if state['status'] == 'proposal':
            candidate = state['proposal']['changes'].get('answer.json', '')
            passed = verify('sum', candidate)
            state = task.run(review=True)
            reviewed = (state['status'] == 'reviewed' and
                        state['review']['provider'] == reviewer and
                        bool(re.search(r"\b42\b", state["review"]["summary"])))
        return dict(author=author, reviewer=reviewer, usage=state['usage'],
                    status=state['status'], correct=passed, review_mentions_result=reviewed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--authorize-live-usd', type=float)
    args = parser.parse_args()
    reserve = args.authorize_live_usd
    names = ['codex', 'claude']
    report = dict(retrieval=local(), configured={n: providers.available(n) for n in names})
    if reserve is not None:
        import math
        if not math.isfinite(reserve) or reserve/4 <= 0 or not all(report['configured'].values()):
            parser.error('Positive reservation and both authorized CLIs required')
        if not verify('sum', '{"total":42}'):
            raise RuntimeError('Isolated check unavailable')
        report['live'] = []
        for author, reviewer in (names, names[::-1]):
            result = trial(author, reviewer, reserve/4)
            report['live'].append(result)
            if result['status'] != 'reviewed':
                break
    print(json.dumps(report, indent=2))
    if reserve is not None and not all(r['correct'] and r['review_mentions_result']
                                       for r in report['live']):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
