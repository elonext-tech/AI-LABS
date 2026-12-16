"""Department registry and multi-department routing (AI-LABS 6.0).

Membership of first-party skills comes from the hash-verified catalog
(``department`` field, mirrored from each SKILL.md ``metadata.department``).
Routing reuses the BM25 scores of retrieval.py: no new model, download or
network call, and only the names of the selected skills are returned, so a
caller never loads the whole library."""
from functools import lru_cache
import json

from .policies import BASE
from .retrieval import _catalog, scores

ROLES = ('planner', 'executor', 'auditor')


@lru_cache(maxsize=2)
def _registry(digest):
    raw, current = _catalog()
    if current != digest:
        raise RuntimeError('Catalog changed while loading departments')
    spec = json.loads((BASE/'orchestration'/'departments.json').read_text('utf-8'))
    catalog = json.loads(raw.decode('utf-8'))
    out = {}
    for dep in spec['departments']:
        out[dep['id']] = dict(dep, skills=[], agents=dict(dep['agents']))
    for entry in catalog:
        if entry.get('author') != 'EloNext' or 'department' not in entry:
            continue
        if entry['category'] == 'skills' and entry['path'] == f"skills/{entry['name']}/SKILL.md":
            out[entry['department']]['skills'].append(entry['name'])
    for dep in out.values():
        dep['skills'].sort()
    return out


def registry():
    """{id: {pt, en, references, regulated, skills, agents}} for the 20 departments."""
    return _registry(_catalog()[1])


def department_of(skill):
    for key, dep in registry().items():
        if skill in dep['skills']:
            return key
    return None


def summary():
    """Counts per department and progress against the 20 skills / 3 agents target."""
    spec = json.loads((BASE/'orchestration'/'departments.json').read_text('utf-8'))
    target = spec['target']
    rows = []
    for key, dep in registry().items():
        roles = sorted(set(dep['agents'].values()))
        rows.append(dict(id=key, name=dep['pt'], skills=len(dep['skills']),
                         agents=len(dep['agents']), roles=roles,
                         complete=len(dep['skills']) >= target['skills_per_department']
                         and set(roles) == set(ROLES)))
    return rows


def route(query, ratio=0.53, limit=5, per_department=3):
    """Departments a task needs, strongest first.

    limit went from 4 to 5 in batch 11 (2026-12-14), when 11 of 20 departments
    had skills: chosen on dev and holdout3, checked on holdout6 to holdout8
    (holdout8 written first); the average list stays below 3.5 departments.
    ratio went from 0.5 to 0.52 in batch 17 (2026-12-14), when 17 departments
    pushed the average list to 3.55: the smallest ratio that keeps it under 3.5
    with no loss on dev and holdout3, out of 17 variants (ratio, limit, score
    gap, two-skill average, minimum matched terms); checked on the other splits
    and on holdout11, written first.
    ratio went from 0.52 to 0.53 in batch 20 (2026-12-14), when the 20th
    department (finance) pushed the average list to 3.52: out of 18 variants
    (ratio 0.50 to 0.60, limit 4 to 6) it is the only one that keeps the average
    under 3.5 (3.43) with no loss on dev and holdout3 and no split below its
    floor; checked on holdout12, written first in batch 19 (52 of 60 routed at
    both 0.52 and 0.53). Finance descriptions were also rid of generic words
    ('only', 'order', 'email', 'pedido', 'outra pessoa') that stole routes.

    A department joins when its best skill scores at least ``ratio`` of the
    best skill overall. ``multi`` is True when more than one department joins,
    which tells the orchestrator the task needs collaboration."""
    if not isinstance(query, str) or not 1 <= len(query.strip()) <= 512:
        raise ValueError('Invalid query')
    if not 0 < ratio <= 1 or type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError('Invalid routing parameters')
    values = scores(query)
    reg = registry()
    membership = {}
    for key, dep in reg.items():
        for skill in dep["skills"]:
            membership.setdefault(skill, key)
    best = {}
    for name, value in sorted(values.items(), key=lambda x: (-x[1], x[0])):
        key = membership.get(name)
        if key is None:
            continue
        best.setdefault(key, []).append((value, name))
    if not best:
        return dict(departments=[], multi=False)
    top = max(rows[0][0] for rows in best.values())
    chosen = sorted((k for k, rows in best.items() if rows[0][0] >= ratio * top),
                    key=lambda k: -best[k][0][0])[:limit]
    result = []
    for key in chosen:
        dep = reg[key]
        result.append(dict(id=key, name=dep['pt'], score=round(best[key][0][0], 3),
                           skills=[n for _, n in best[key][:per_department]],
                           agents={role: next((a for a, r in dep['agents'].items() if r == role), None)
                                   for role in ROLES},
                           regulated=dep['regulated']))
    return dict(departments=result, multi=len(result) > 1)
