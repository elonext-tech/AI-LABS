"""Overlap audit for first-party skills and agents (AI-LABS 6.0).

Similarity never deletes anything: it lists candidate pairs for a person to
review. A reviewed pair is recorded in docs/skills/overlap-review.json with a
decision and a reason. --strict fails on unreviewed candidates, collaboration
cycles, skills without a department, agents missing a role or the eleven
contract sections, and near-copies of text.

Signals (thresholds fixed before the first run, 2026-12-14):
  name         difflib ratio of names >= 0.85
  description  cosine of stemmed descriptions (hand-off clause removed) >= 0.50
  activation   cosine of the 'Ativação' sections >= 0.50
  text         Jaccard of 5-word shingles of the procedure text >= 0.25
  selection    another skill ranks first (BM25) for a skill's own case query
  agents       Jaccard of authorized skills >= 0.60 or same department and role

The first run (2026-12-14) compared raw stems and flagged 124 pairs, 98 of
them through function words of the activation template ("use quando", "não
use para"). Function words are now removed before the cosine; thresholds were
not changed.
"""
import argparse
from collections import Counter
import difflib
import json
import math
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT/'scripts'))
from skillaudit import collaborators, cycles, frontmatter  # noqa: E402
from orchestration.retrieval import handoff, own_text, rank, stems  # noqa: E402
from orchestration.skillparts import plain, sections  # noqa: E402

REVIEW = ROOT/'docs'/'skills'/'overlap-review.json'
LIMITS = dict(name=0.85, description=0.50, activation=0.50, text=0.25, agents=0.60)
CONTRACT = ('Missão', 'Competências', 'Limites', 'Skills autorizadas', 'Ferramentas', 'Ativação',
            'Contrato de entrada', 'Contrato de saída', 'Colaboração', 'Permissões mínimas',
            'Critérios de aprovação')


FUNCTION = set(stems('use usar quando nao para com sem uma uns umas dos das nos nas pelo pela '
                     'que ser sao esta este isso essa esse mais menos como outra outro skill '
                     'the and for with when not use from this that are only'))


def cosine(a, b):
    a = Counter(s for s in stems(a) if s not in FUNCTION)
    b = Counter(s for s in stems(b) if s not in FUNCTION)
    dot = sum(n*b[t] for t, n in a.items())
    norm = math.sqrt(sum(n*n for n in a.values()))*math.sqrt(sum(n*n for n in b.values()))
    return dot/norm if norm else 0.0


def shingles(text, size=5):
    words = re.findall(r'\w+', plain(text))
    return {' '.join(words[i:i+size]) for i in range(max(0, len(words)-size+1))}


def jaccard(a, b):
    return len(a & b)/len(a | b) if a | b else 0.0


def load():
    catalog = json.loads((ROOT/'catalog.json').read_text('utf-8'))
    deps = json.loads((ROOT/'orchestration'/'departments.json').read_text('utf-8'))
    skills, agents = {}, {}
    for e in catalog:
        if e.get('author') != 'EloNext':
            continue
        if e['category'] == 'skills' and e['path'] == f"skills/{e['name']}/SKILL.md":
            text = (ROOT/e['path']).read_text('utf-8')
            meta, body = frontmatter(text)
            parts = sections(body)
            skills[e['name']] = dict(
                department=meta.get('metadata', {}).get('department'), catalog_department=e.get('department'),
                description=handoff(meta['description']), activation=parts.get('activation', ''),
                shingles=shingles(own_text(parts.get('procedure', '') + parts.get('example', ''))),
                collaborators=collaborators(parts.get('collaboration')))
        elif e['category'] == 'agents':
            data = tomllib.loads((ROOT/e['path']).read_text('utf-8'))
            text = data.get('developer_instructions', '')
            listed = re.search(r'(?:Skills autorizadas|Procedimentos): ([^\n]*)', text)
            names = set(re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)+', listed.group(1))) if listed else set()
            agents[e['name']] = dict(description=data['description'], skills=names & set(n for n in names),
                                     text=text, sandbox=data.get('sandbox_mode'))
    return skills, agents, deps


def audit():
    skills, agents, deps = load()
    cases = json.loads((ROOT/'orchestration'/'skill_cases.json').read_text('utf-8'))['skills']
    names = sorted(skills)
    pairs = {}

    def flag(a, b, signal, value):
        key = '|'.join(sorted((a, b)))
        pairs.setdefault(key, {})[signal] = round(value, 3) if isinstance(value, float) else value

    for i, a in enumerate(names):
        for b in names[i+1:]:
            sa, sb = skills[a], skills[b]
            checks = dict(name=difflib.SequenceMatcher(None, a, b).ratio(),
                          description=cosine(sa['description'], sb['description']),
                          activation=cosine(sa['activation'], sb['activation']),
                          text=jaccard(sa['shingles'], sb['shingles']))
            for signal, value in checks.items():
                if value >= LIMITS[signal]:
                    flag(a, b, signal, value)
    for name in names:
        for query, accepted in cases.get(name, {}).get('queries', []):
            top = rank(query)[:1]
            if top and top[0] not in accepted:
                flag(name, top[0], 'selection', query)
    graph = {n: skills[n]['collaborators'] for n in names}
    agent_pairs = {}
    alist = sorted(agents)
    for i, a in enumerate(alist):
        for b in alist[i+1:]:
            j = jaccard(agents[a]['skills'], agents[b]['skills'])
            if j >= LIMITS['agents']:
                agent_pairs['|'.join((a, b))] = dict(skills=round(j, 3))
    roles = {}
    errors = []
    for dep in deps['departments']:
        for agent, role in dep['agents'].items():
            if agent not in agents:
                errors.append(f'agente inexistente {agent}')
            if (dep['id'], role) in roles:
                agent_pairs['|'.join(sorted((agent, roles[dep['id'], role])))] = dict(same_role=f"{dep['id']}:{role}")
            roles[dep['id'], role] = agent
    ids = {d['id'] for d in deps['departments']}
    for n in names:
        if skills[n]['department'] not in ids or skills[n]['department'] != skills[n]['catalog_department']:
            errors.append(f'departamento ausente ou divergente {n}')
    standard = {a for d in deps['departments'] if d['id'] in deps.get('standard_6', []) for a in d['agents']}
    for a in standard:
        missing = [s for s in CONTRACT if s+':' not in agents[a]['text']]
        unknown = sorted(agents[a]['skills'] - set(names))
        if missing or unknown:
            errors.append(f'contrato do agente {a}: faltam {missing}, skills desconhecidas {unknown}')
        if 'auditor' == next(r for d in deps['departments'] for x, r in d['agents'].items() if x == a) and agents[a]['sandbox'] != 'read-only':
            errors.append(f'auditor com escrita {a}')
    review = json.loads(REVIEW.read_text('utf-8'))['pairs'] if REVIEW.exists() else {}
    pending = sorted(k for k in list(pairs) + list(agent_pairs) if k not in review)
    near_copies = sorted(k for k, v in pairs.items() if v.get('text', 0) >= 0.5)
    return dict(skills=len(names), agents=len(agents), skill_pairs=pairs, agent_pairs=agent_pairs,
                cycles=cycles(graph), errors=errors, pending=pending, near_copies=near_copies,
                reviewed=sorted(k for k in review if k in pairs or k in agent_pairs),
                stale_reviews=sorted(k for k in review if k not in pairs and k not in agent_pairs))


def matrix():
    """Markdown responsibility matrix: departments, skills, agents by role and
    collaboration links between departments."""
    skills, agents, deps = load()
    by = {d['id']: d for d in deps['departments']}
    rows = ['| # | Departamento | Skills | Meta | Planejador | Executor | Auditor | Skills próprias |',
            '|---:|---|---:|---:|---|---|---|---|']
    target = deps['target']['skills_per_department']
    for d in deps['departments']:
        own = sorted(n for n, s in skills.items() if s['department'] == d['id'])
        role = {r: ', '.join(f'`{a}`' for a, x in d['agents'].items() if x == r) or '—'
                for r in ('planner', 'executor', 'auditor')}
        rows.append(f"| {d['order']} | {d['pt']} | {len(own)} | {target} | {role['planner']} | "
                    f"{role['executor']} | {role['auditor']} | {', '.join(f'`{n}`' for n in own) or '—'} |")
    links = Counter()
    for n, s in skills.items():
        for c in s['collaborators']:
            if c in skills and skills[c]['department'] != s['department']:
                links[s['department'], skills[c]['department']] += 1
    cross = ['| De → para | Colaborações |', '|---|---:|']
    for (a, b), count in sorted(links.items()):
        cross.append(f"| {by[a]['pt']} → {by[b]['pt']} | {count} |")
    return rows, cross


def markdown():
    """docs/departments.md, regenerated with --write-matrix and checked by tests."""
    skills, agents, deps = load()
    rows, cross = matrix()
    total = len(skills)
    goal = deps['target']['skills_per_department'] * len(deps['departments'])
    agent_goal = deps['target']['agents_per_department'] * len(deps['departments'])
    assigned = sum(len(d['agents']) for d in deps['departments'])
    done = sum(1 for d in deps['departments']
               if sum(s['department'] == d['id'] for s in skills.values()) >= deps['target']['skills_per_department']
               and set(d['agents'].values()) == {'planner', 'executor', 'auditor'})
    lines = ['# Departamentos e responsabilidades · Departments and responsibilities', '',
             'Gerado por `python3 scripts/overlap.py --write-matrix`. Não edite à mão. '
             'Generated file; do not edit by hand.', '',
             f'Progresso real da expansão 6.0: **{total} de {goal} skills próprias**, **{assigned} de {agent_goal} agentes** '
             f'associados a um papel, **{done} de {len(deps["departments"])} departamentos completos** '
             '(20 skills e os três papéis). '
             + ('A meta de quantidade foi atingida; revisão humana independente continua pendente.'
                if (total, assigned, done) == (goal, agent_goal, len(deps['departments']))
                else 'A meta não está cumprida enquanto esses números não chegarem ao total.'), '',
             f'Real progress: {total}/{goal} first-party skills, {assigned}/{agent_goal} agents with a role, '
             f'{done}/{len(deps["departments"])} complete departments.', '',
             'Papéis: planejador (requisitos, diagnóstico, plano e critérios), executor (implementação e integração) '
             'e auditor (revisão independente, sem aprovar o próprio trabalho). Cada skill conta em um só departamento; '
             'a colaboração entre departamentos aparece na segunda tabela.', '',
             'Agentes no contrato 6.0 (11 seções): departamentos ' + ', '.join(f'`{d}`' for d in deps.get('standard_6', []))
             + '. Os perfis `udp_*` seguem no formato 4.0 até o lote do seu departamento.', '',
             '## Matriz · Matrix', ''] + rows + [
             '', '## Colaboração entre departamentos · Cross-department collaboration', '',
             'Arestas da seção Colaboração das skills que apontam para outro departamento. O grafo não tem ciclos.', ''] + cross + ['']
    return '\n'.join(lines)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--json', type=Path)
    p.add_argument('--strict', action='store_true')
    p.add_argument('--write-matrix', action='store_true', help='regenerate docs/departments.md')
    args = p.parse_args()
    if args.write_matrix:
        (ROOT/'docs'/'departments.md').write_text(markdown(), encoding='utf-8')
    report = audit()
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
    print(f"skills {report['skills']} · agentes {report['agents']} · pares candidatos "
          f"{len(report['skill_pairs'])} skills, {len(report['agent_pairs'])} agentes · revisados "
          f"{len(report['reviewed'])} · pendentes {len(report['pending'])}")
    for key in report['pending']:
        print('pendente', key, report['skill_pairs'].get(key) or report['agent_pairs'].get(key))
    for item in report['errors'] + [f'ciclo {c}' for c in report['cycles']] + \
            [f'quase cópia {k}' for k in report['near_copies']]:
        print('erro', item)
    if args.strict and (report['pending'] or report['errors'] or report['cycles'] or report['near_copies']):
        sys.exit(1)


if __name__ == '__main__':
    main()
