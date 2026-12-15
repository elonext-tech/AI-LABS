"""Master orchestrator (AI-LABS 8.0): objective -> level -> departments -> team -> skills -> steps.

Deterministic and local: it reuses the BM25 scores of retrieval.py and the
department routing of departments.py, makes no model or network call and
returns names only, so a caller loads the core of at most three skills per
department instead of the whole library.

Levels (smallest team that can meet the requirements):
1 single agent (question, explanation or short review);
2 main team of one department (planner, executor, auditor);
3 main team plus one temporary profile (researcher or tester);
4 main team plus both temporary profiles (broad scope);
5 main teams of two or more departments, coordinated by the primary planner.

Signals and thresholds were tuned only on the dev split of
orchestration/plan_cases.json, written before this module; the holdout split
only measures."""
from collections import Counter
from functools import lru_cache
import json
import math
import re
import tomllib
import unicodedata

from .departments import ROLES, department_of, registry, route
from .policies import BASE
from .retrieval import rank, scores, stems

QUESTION = re.compile(r'^(o que|qual (a|e a) diferen|diferen[cç]a entre|como funciona|explica|explique|'
                      r'what is|what are|explain|how does|why does)\b')
REVIEW = re.compile(r'^(revise|revisar|review|proofread)\b')
RESEARCH = re.compile(r'\b(vale atualizar|versao nova|nova versao|lei atual|conforme a lei|regras atuais|'
                      r'recomendacoes atuais|current|latest|comparar|compare|escolher entre|fornecedores?|'
                      r'vendors?)\b')
TESTING = re.compile(r'\b(as vezes|sometimes|intermitente|trava|travando|lent[ao]|regrediu|regressao|'
                     r'parou de|duplicad[oa]s?|falha|bug|crash|inventar|slow)\b')
SENSITIVE = re.compile(r'\b(cpf|dados pessoais|endereco|pagamento|pix|cartao|producao|alunos|senhas?|'
                       r'contrato|cookie|consent\w*|banking|bancari[oa])\b')
BROAD = re.compile(r'\b(do zero|from scratch|completa|completo|complete|full|inteir[oa]|entire|whole|'
                   r'toda a|todo o|migrar|reestruturar|implantar|plataforma)\b')
JOIN = re.compile(r'\b(com|e|and|with|para a|to the)\b|,')
DOC_WEIGHT = 0.75    # department text vs best skill score; chosen on dev among 0, .25, .5, .75, 1
COLLAB_RATIO = 0.95   # chosen on dev among .7 to .95: same level-5 recall, fewest false level 5
MAX_DEPARTMENTS = 3
PROFILES = {
    'researcher': 'pesquisa documentação oficial e versões atuais, compara soluções e entrega fontes com data',
    'tester': 'reproduz o problema, roda testes reais e adversos, mede e registra evidências e regressões'}


def normalize(text):
    return unicodedata.normalize('NFKD', text.lower()).encode('ascii', 'ignore').decode().strip()


def signals(query):
    q = normalize(query)
    return dict(question=bool(QUESTION.search(q)), review=bool(REVIEW.search(q)),
                research=bool(RESEARCH.search(q)), testing=bool(TESTING.search(q)),
                sensitive=bool(SENSITIVE.search(q)), broad=bool(BROAD.search(q)),
                joined=bool(JOIN.search(q)))


@lru_cache(maxsize=1)
def _department_docs():
    """BM25 index of one document per department: names, keywords, references and the
    mission, competences and activation of its three agents (departments.json, agents/)."""
    spec = json.loads((BASE/'orchestration'/'departments.json').read_text('utf-8'))
    docs = {}
    for dep in spec['departments']:
        parts = [dep['pt'], dep['en'], dep['references'], dep['keywords'], dep['keywords']]
        for agent in dep['agents']:
            data = tomllib.loads((BASE/'agents'/f'{agent}.toml').read_text('utf-8'))
            parts.append(data['description'])
            for name in ('Missão', 'Competências', 'Ativação'):
                m = re.search(rf'^{name}:(.*)$', data['developer_instructions'], re.M)
                parts.append(m.group(1) if m else '')
        docs[dep['id']] = Counter(stems(' '.join(parts)))
    df = Counter(t for c in docs.values() for t in c)
    avg = sum(sum(c.values()) for c in docs.values()) / len(docs)
    return docs, df, avg


def department_scores(query, k1=1.2, b=0.75):
    """Combined department score in [0, 1]: department text (BM25) and best skill (BM25)."""
    docs, df, avg = _department_docs()
    n, terms = len(docs), set(stems(query))
    text = {}
    for dep, counts in docs.items():
        size = sum(counts.values())
        text[dep] = sum(math.log(1 + (n - df[t] + .5)/(df[t] + .5)) * counts[t] * (k1 + 1)
                        / (counts[t] + k1*(1 - b + b*size/avg)) for t in terms if t in counts)
    best = {}
    for name, value in scores(query).items():
        dep = department_of(name)
        if dep and value > best.get(dep, 0):
            best[dep] = value
    top_t, top_s = max(text.values()) or 1, max(best.values(), default=0) or 1
    return {d: DOC_WEIGHT*text[d]/top_t + (1 - DOC_WEIGHT)*best.get(d, 0)/top_s for d in docs}


def collaborating(query):
    """Departments whose deliverable the task needs, strongest first."""
    combined = department_scores(query)
    top = max(combined.values())
    if top <= 0:
        return []
    ranked = sorted(combined, key=lambda d: -combined[d])
    return [d for d in ranked if combined[d] >= COLLAB_RATIO * top][:MAX_DEPARTMENTS]


def classify(query):
    s = signals(query)
    routed = route(query)
    deps = collaborating(query)
    if s['question']:
        level = 1
    elif len(deps) >= 2 and s['joined']:
        level = 5
    elif s['broad']:
        level = 4
    elif s['research'] or s['testing'] or s['sensitive']:
        level = 3
    elif s['review']:
        level = 1
    else:
        level = 2
    if level < 5:
        deps = deps[:1]
    return dict(level=level, departments=deps, signals=s, routed=routed)


def team(dep_id, level, s):
    agents = registry()[dep_id]['agents']
    by_role = {role: next(a for a, r in agents.items() if r == role) for role in ROLES}
    if level == 1:
        role = 'auditor' if s['review'] else 'planner'
        return dict(agents={role: by_role[role]}, profiles=[])
    profiles = []
    if level == 4:
        profiles = ['researcher', 'tester']
    elif level == 3:
        profiles = ['researcher'] if s['research'] and not s['testing'] else ['tester']
    elif level == 5:
        profiles = [p for p, on in (('researcher', s['research']), ('tester', s['testing'])) if on]
    focus = registry()[dep_id].get('profiles', {})
    return dict(agents=by_role, profiles=[dict(id=f'{dep_id}_{p}', role=p, duty=PROFILES[p],
                                               focus=focus.get(p, ''), temporary=True) for p in profiles])


def steps(level, teams, primary):
    """Directed steps with dependencies; parallel only across departments."""
    if level == 1:
        role, agent = next(iter(teams[primary]['agents'].items()))
        return [dict(id='answer', owner=agent, after=[], kind='answer' if role == 'planner' else 'review')]
    out = []
    for dep, t in teams.items():
        a = t['agents']
        prefix = f'{dep}.'
        first = []
        if any(p['role'] == 'researcher' for p in t['profiles']):
            out.append(dict(id=prefix+'research', owner=f'{dep}_researcher', after=[], kind='research'))
            first = [prefix+'research']
        after_plan = [f'{primary}.plan'] if dep != primary else []
        out.append(dict(id=prefix+'plan', owner=a['planner'], after=first + after_plan, kind='plan'))
        out.append(dict(id=prefix+'execute', owner=a['executor'], after=[prefix+'plan'], kind='execute'))
        tester = any(p['role'] == 'tester' for p in t['profiles'])
        out.append(dict(id=prefix+'test', owner=f'{dep}_tester' if tester else a['executor'],
                        after=[prefix+'execute'], kind='test'))
        out.append(dict(id=prefix+'audit', owner=a['auditor'], after=[prefix+'test'], kind='audit'))
    if len(teams) > 1:
        audits = [s['id'] for s in out if s['kind'] == 'audit']
        lead = teams[primary]['agents']
        out.append(dict(id='integrate', owner=lead['executor'], after=audits, kind='execute'))
        out.append(dict(id='integration_test', owner=lead['executor'], after=['integrate'], kind='test'))
        out.append(dict(id='final_audit', owner=lead['auditor'], after=['integration_test'], kind='audit'))
    return out


def plan(query):
    """Smallest team plan for a task. Names only; no skill text is loaded here."""
    c = classify(query)
    level, deps, s = c['level'], c['departments'], c['signals']
    if not deps:
        return dict(level=0, departments=[], teams={}, skills={}, steps=[], human_review=[],
                    note='Nenhum departamento reconhecido: peça mais detalhes antes de planejar.')
    teams = {d: team(d, level, s) for d in deps}
    skills = {d: rank(query, department=d)[:2 if level == 1 else 3] for d in deps}
    reg = registry()
    human = sorted({d for d in deps if reg[d]['regulated']} | ({'sensitive'} if s['sensitive'] else set()))
    size = sum(len(t['agents']) + len(t['profiles']) for t in teams.values())
    return dict(level=level, departments=deps, primary=deps[0], teams=teams, skills=skills,
                steps=steps(level, teams, deps[0]), human_review=human, team_size=size, signals=s,
                limits=dict(attempts_executor=3, rounds_auditor=2, plan_revisions=2))


if __name__ == '__main__':
    import sys
    if len(sys.argv) != 2:
        raise SystemExit('usage: python3 -m orchestration.orchestrator "task description"')
    print(json.dumps(plan(sys.argv[1]), ensure_ascii=False, indent=1))

