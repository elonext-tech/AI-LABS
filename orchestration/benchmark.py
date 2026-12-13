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
from .retrieval import rank

CASES = [('planilha', 'spreadsheet-report'), ('videoconferência', 'webrtc-engineer'),
         ('tipografia', 'typography-engineering'), ('glsl', 'shader-development'),
         ('firestore', 'firebase-engineering'), ('apk', 'android-engineer'),
         ('3d', 'threejs-engineering'), ('ocr', 'pdf-ocr')]


def local():
    output = {}
    for method in ('literal', 'concepts'):
        start = perf_counter()
        results = [rank(query, method == 'concepts') for query, _ in CASES]
        output[method] = dict(
            cases=len(CASES), elapsed_ms=round(1000*(perf_counter()-start), 2),
            top1=sum(rows[:1] == [target] for rows, (_, target) in zip(results, CASES)),
            top3=sum(target in rows[:3] for rows, (_, target) in zip(results, CASES)))
    return output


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
