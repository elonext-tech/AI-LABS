"""Deterministic efficiency benchmark (program 9.2). Prints JSON; keep results in
the private records, not in this repository (docs/governance.md, section 7).

  python3 scripts/efficiency_bench.py [--repo PATH ...]

Measures, without any model call:
- context: characters loaded by context_pack() against the full selected skills,
  the whole primary department and the whole library, on every labeled query;
- selection: how often the pack contains an accepted skill (benchmark_cases.json);
- tiers: complexity tier accuracy on orchestration/efficiency_cases.json;
- repo map: files read on a cold build, a warm build and after one change.
Token figures are estimates (characters / 4).
"""
import argparse
import json
from pathlib import Path
import statistics
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from orchestration.benchmark import CASES  # noqa: E402
from orchestration.efficiency import RepoMap, context_pack, estimate_tokens, resources  # noqa: E402

BASE = Path(__file__).resolve().parents[1]


def context_and_selection(cases):
    rows = []
    for query, targets in cases:
        p = context_pack(query)
        rows.append(dict(chars=p['chars'], hit=any(s in targets for s in p['resources']['skills']),
                         skills=len(p['resources']['skills']), tier=p['resources']['tier'], **p['baseline']))
    tot = {k: sum(r[k] for r in rows) for k in ('chars', 'selected_full', 'department_full', 'library_full')}
    return dict(
        queries=len(rows),
        pack_chars_median=statistics.median(r['chars'] for r in rows),
        pack_tokens_estimate_median=estimate_tokens(int(statistics.median(r['chars'] for r in rows))),
        skills_per_task_mean=round(sum(r['skills'] for r in rows)/len(rows), 2),
        ratio_vs_selected_full=round(tot['chars']/tot['selected_full'], 3),
        ratio_vs_department=round(tot['chars']/tot['department_full'], 4),
        ratio_vs_library=round(tot['chars']/tot['library_full'], 5),
        accepted_skill_in_pack=round(sum(r['hit'] for r in rows)/len(rows), 3),
        tiers={t: sum(r['tier'] == t for r in rows) for t in ('simple', 'standard', 'complex')})


def tiers():
    cases = json.loads((BASE/'orchestration'/'efficiency_cases.json').read_text('utf-8'))['cases']
    misses = []
    for query, expected in cases:
        got = resources(query)['tier']
        if got != expected:
            misses.append(dict(query=query, expected=expected, got=got))
    return dict(cases=len(cases), correct=len(cases) - len(misses),
                accuracy=round(1 - len(misses)/len(cases), 3), misses=misses)


def repo_map(repo):
    with tempfile.TemporaryDirectory() as cache:
        m = RepoMap(repo, cache)
        t0 = time.perf_counter()
        cold = m.build()
        t1 = time.perf_counter()
        warm = m.build()
        t2 = time.perf_counter()
    return dict(repo=Path(repo).resolve().name, files=cold['files'], bytes=cold['bytes'],
                cold_read=cold['read'], cold_ms=round(1000*(t1-t0)),
                warm_read=warm['read'], warm_reused=warm['reused'], warm_ms=round(1000*(t2-t1)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', action='append', default=[])
    args = ap.parse_args()
    out = dict(context=context_and_selection(CASES), tiers=tiers(),
               repo_maps=[repo_map(r) for r in (args.repo or [str(BASE)])],
               note='Estimativas determinísticas; sem chamada a modelo. Tokens = caracteres / 4.')
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
