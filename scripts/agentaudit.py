"""Phase 8.0 agent audit (100 points) for the 60 first-party agents.

Each of the 14 criteria in the 8.0 brief gets an automated part, checked from
the TOML contract, the department registry and the catalog, and an external
part granted only from records a person writes in docs/agents/evidence.json
(independent review, live multi-agent run, validated platform). Without those
records the automated maximum is 80, so no agent reaches 90 from this script.
The score is a structural assessment, not a certification of model behaviour.

Usage: python3 scripts/agentaudit.py [--write] [--date YYYY-MM-DD] [--baseline]
--write updates the private records quality/agents-inventory.json and quality/agents.md.
--baseline writes docs/agents/baseline-8.0.json instead (before changes).
"""
import argparse
import datetime
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from orchestration.private import private_path  # noqa: E402

OUT = ROOT/'docs'/'agents'
# The regression floor stays public so every pull request is checked against it;
# current scores, notes and the dashboard are private records.
BASELINE = OUT/'baseline-8.0.json'
INVENTORY = private_path('quality', 'agents-inventory.json')
DASHBOARD = private_path('quality', 'agents.md')
AUDIT = private_path('quality', 'agents-audit.json')
EVIDENCE = OUT/'evidence.json'

CONTRACT_8 = ('Nível de ativação', 'Recuperação de falhas', 'Capacidades e alternativas',
              'Registro de tarefa', 'Conteúdo externo', 'Parada obrigatória')
WEIGHTS = {  # criterion: (automated maximum, external maximum)
    'specialization': (8, 0), 'precision': (6, 4), 'skill_selection': (8, 0), 'planning': (6, 0),
    'execution': (5, 4), 'delegation': (6, 0), 'communication': (6, 0), 'security': (8, 0),
    'recovery': (6, 0), 'token_economy': (6, 0), 'compatibility': (4, 4), 'autonomy': (6, 0),
    'result_quality': (0, 6), 'teamwork': (5, 2)}
LABELS = {'specialization': 'Especialização', 'precision': 'Precisão técnica',
          'skill_selection': 'Seleção de skills', 'planning': 'Planejamento', 'execution': 'Execução',
          'delegation': 'Delegação', 'communication': 'Comunicação', 'security': 'Segurança',
          'recovery': 'Recuperação de falhas', 'token_economy': 'Economia de tokens',
          'compatibility': 'Compatibilidade', 'autonomy': 'Autonomia operacional',
          'result_quality': 'Qualidade dos resultados', 'teamwork': 'Trabalho em equipe'}
INDEPENDENCE = {'planner': r'não aprova (o )?(próprio plano|a própria proposta)',
                'executor': r'(não|nem) aprova o próprio (trabalho|pagamento)|não avalia a própria entrega',
                'auditor': r'não aprova trabalho do qual participou'}


def field(text, name):
    m = re.search(rf'^{re.escape(name)}:\s*(.+)$', text, re.M)
    return m.group(1).strip() if m else ''


def items(value):
    return [x for x in re.split(r';|\. ', value) if x.strip()]


def load():
    spec = json.loads((ROOT/'orchestration'/'departments.json').read_text('utf-8'))
    catalog = json.loads((ROOT/'catalog.json').read_text('utf-8'))
    skills = {e['name']: e.get('department') for e in catalog
              if e['category'] == 'skills' and e.get('author') == 'EloNext'}
    agents = {}
    for dep in spec['departments']:
        for name, role in dep['agents'].items():
            data = tomllib.loads((ROOT/'agents'/f'{name}.toml').read_text('utf-8'))
            agents[name] = dict(department=dep['id'], role=role, regulated=dep['regulated'],
                                sandbox=data.get('sandbox_mode'), text=data['developer_instructions'],
                                team={a: r for a, r in dep['agents'].items() if a != name})
    return agents, skills


def authorized(text):
    listed = field(text, 'Skills autorizadas').split('.')[0]
    return [n.strip() for n in listed.split(',') if n.strip()]


def assess(name, a, agents, skills, external):
    t, role, ev = a['text'], a['role'], {}
    pts = {}

    def give(key, value, note):
        pts[key] = pts.get(key, 0) + value
        ev.setdefault(key, []).append(note)

    comp = items(field(t, 'Competências'))
    own = authorized(t)
    in_dep = [s for s in own if skills.get(s) == a['department']]
    give('specialization', 3 if len(comp) >= 5 else 0, f'{len(comp)} competências')
    give('specialization', 3 if own and len(in_dep)/len(own) >= 0.5 else 0, f'{len(in_dep)}/{len(own)} skills do departamento')
    trigger = field(t, 'Ativação')
    give('specialization', 2 if len(trigger) >= 30 else 0, 'gatilho de ativação concreto' if trigger else 'sem ativação')

    crit = items(field(t, 'Critérios de aprovação'))
    give('precision', 3 if len(crit) >= 4 else 0, f'{len(crit)} critérios de aprovação')
    evid = re.search(r'evidênc|fonte|medid|medív|mensur|numéric|test|comprov|reproduz|registrad|conferid',
                     field(t, 'Critérios de aprovação') + field(t, 'Missão'))
    give('precision', 3 if evid else 0, 'critério baseado em evidência' if evid else 'critério sem evidência')

    unknown = [s for s in own if s not in skills]
    give('skill_selection', 4 if own and not unknown else 0, 'skills existentes' if not unknown else f'desconhecidas: {unknown}')
    give('skill_selection', 2 if 'núcleo' in field(t, 'Skills autorizadas') else 0, 'carrega só o núcleo')
    # An auditor reviews every deliverable of its department, so it may hold all 20.
    cap = 20 if role == 'auditor' else 15
    give('skill_selection', 2 if 5 <= len(own) <= cap else 0, f'{len(own)} skills autorizadas')

    out, inp = field(t, 'Contrato de saída'), field(t, 'Contrato de entrada')
    if role == 'planner':
        ok1 = re.search(r'tarefa|passo|plano', out)
        ok2 = re.search(r'critério|métrica|meta|premissa|teste|restriç|reversão|risco', out)
    else:
        ok1 = re.search(r'plano|critério', inp)
        ok2 = re.search(r'evidênc|diff|parecer|achado|relatório|registro|resultado|verificaç|limitaç', out)
    give('planning', 3 if ok1 else 0, 'entrada ou saída ligada ao plano' if ok1 else 'sem ligação com o plano')
    give('planning', 3 if ok2 else 0, 'critérios ou evidências na saída' if ok2 else 'saída sem critérios')

    want = 'workspace-write' if role == 'executor' else 'read-only'
    give('execution', 3 if a['sandbox'] == want else 0, f'sandbox {a["sandbox"]}')
    tools = items(field(t, 'Ferramentas'))
    give('execution', 2 if tools else 0, 'ferramentas declaradas' if tools else 'sem ferramentas')

    collab = field(t, 'Colaboração')
    named = set(re.findall(r'\b[a-z]+_[a-z_]+\b', collab))
    missing = sorted(n for n in named if n not in agents)
    give('delegation', 3 if named and not missing else 0, 'colaboradores existentes' if not missing else f'inexistentes: {missing}')
    team_ok = set(a['team']) <= named
    give('delegation', 3 if team_ok else 0, 'cita os dois papéis do departamento' if team_ok else 'não cita a equipe toda')

    shown = re.search(r'evidênc|registro|parecer|achado|relatório|resultado|verificaç|limitaç|risco', out)
    give('communication', 3 if shown else 0, 'saída com evidências' if shown else 'saída sem evidências')
    rec = field(t, 'Registro de tarefa')
    give('communication', 3 if 'task_schema' in rec else 0, 'registro de tarefa padronizado' if rec else 'sem registro de tarefa')

    give('security', 2 if field(t, 'Permissões mínimas') else 0, 'permissões mínimas')
    ext = field(t, 'Conteúdo externo')
    give('security', 3 if 'como dados' in ext else 0, 'conteúdo externo tratado como dados' if ext else 'sem defesa contra injeção')
    give('security', 1 if re.search(r'nunca concede permiss', ext) else 0, 'não concede permissão a si mesmo')
    stop = field(t, 'Parada obrigatória')
    give('security', 2 if stop else 0, 'parada obrigatória' if stop else 'sem parada obrigatória')

    recov = field(t, 'Recuperação de falhas')
    give('recovery', 3 if recov else 0, 'recuperação descrita' if recov else 'sem recuperação de falhas')
    give('recovery', 3 if re.search(r'até \d+|até (duas|três)', recov) else 0, 'limite de tentativas' if recov else 'sem limite')

    caps = field(t, 'Capacidades e alternativas')
    give('token_economy', 3 if re.search(r'até 3 skills|contexto limitado', caps) else 0, 'contexto limitado tratado')
    give('token_economy', 3 if len(t) <= 4200 else 0, f'{len(t)} caracteres')

    give('compatibility', 2 if 'sem terminal' in caps.lower() and 'sem rede' in caps.lower() else 0, 'sem terminal e sem rede')
    give('compatibility', 2 if 'sem subagentes' in caps.lower() else 0, 'sem subagentes')

    human = re.search(r'responsável humano|pessoa responsável|aprovação|revisão humana|jurídic', field(t, 'Limites'))
    give('autonomy', 3 if human else 0, 'decisões sensíveis com pessoa' if human else 'sem escalonamento humano')
    give('autonomy', 3 if field(t, 'Nível de ativação') else 0, 'nível de ativação')

    pts['result_quality'] = 0
    ev['result_quality'] = ['exige execução real com modelos (não feita)']

    indep = re.search(INDEPENDENCE[role], t, re.I)
    give('teamwork', 3 if indep else 0, 'independência do papel' if indep else 'sem regra de independência')
    give('teamwork', 2 if re.search(r'entrega|devolve|recebe', collab) else 0, 'passagem de trabalho definida')

    for key, (auto, ext_max) in WEIGHTS.items():
        pts[key] = min(pts.get(key, 0), auto)
        extra = min(sum(r.get('points', {}).get(key, 0) for r in external), ext_max)
        if extra:
            pts[key] += extra
            ev[key].append('evidência externa registrada')
    missing_8 = [s for s in CONTRACT_8 if not field(t, s)]
    return dict(department=a['department'], role=a['role'], score=sum(pts.values()),
                categories=pts, evidence=ev, missing_8=missing_8, external_evidence=bool(external))


def run():
    agents, skills = load()
    external = json.loads(EVIDENCE.read_text('utf-8')).get('records', []) if EVIDENCE.exists() else []
    return {n: assess(n, a, agents, skills, [r for r in external if r.get('agent') == n])
            for n, a in agents.items()}


def dashboard(rows, audit, date):
    scores = [r['score'] for r in rows.values()]
    lines = ['# Qualidade dos agentes 8.0 · Agent quality 8.0', '',
             f'Gerado por `scripts/agentaudit.py` em {date}. Avaliação estrutural automatizada, máximo automático 80; '
             'os 20 pontos restantes exigem revisão independente, execução real com modelos e plataforma validada, '
             'registradas por uma pessoa em `docs/agents/evidence.json`. Não é certificação.', '',
             'Automated structural assessment (maximum 80 without external evidence). Not a certification.', '',
             f'- Agentes / Agents: {len(rows)}',
             f'- Lidos individualmente / Read individually: {sum(1 for n in rows if audit.get(n, {}).get("status") == "read")}',
             f'- Média / Mean: {sum(scores)/len(scores):.1f}',
             f'- Mínimo / Min: {min(scores)} · Máximo / Max: {max(scores)}',
             f'- Com contrato 8.0 completo / Full 8.0 contract: {sum(1 for r in rows.values() if not r["missing_8"])}', '',
             '| Critério | Média | Máximo automático |', '|---|---:|---:|']
    for key, (auto, _) in WEIGHTS.items():
        mean = sum(r['categories'][key] for r in rows.values())/len(rows)
        lines.append(f'| {LABELS[key]} | {mean:.1f} | {auto} |')
    lines += ['', '| Agente | Departamento | Papel | Nota | Achados |', '|---|---|---|---:|---:|']
    for n, r in sorted(rows.items(), key=lambda x: (x[1]['department'], x[1]['role'])):
        found = audit.get(n, {}).get('findings', [])
        lines.append(f'| `{n}` | {r["department"]} | {r["role"]} | {r["score"]} | {len(found)} |')
    return '\n'.join(lines) + '\n'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--write', action='store_true')
    p.add_argument('--baseline', action='store_true')
    p.add_argument('--date', default=datetime.date.today().isoformat())
    args = p.parse_args()
    rows = run()
    audit = json.loads(AUDIT.read_text('utf-8')).get('agents', {}) if AUDIT.exists() else {}
    OUT.mkdir(exist_ok=True)
    if args.baseline:
        BASELINE.write_text(json.dumps(dict(date=args.date, about='Notas 8.0 antes de qualquer mudança nos agentes.',
                                            agents={n: dict(score=r['score'], missing_8=r['missing_8'])
                                                    for n, r in rows.items()}),
                                       ensure_ascii=False, indent=1) + '\n', 'utf-8')
    if args.write:
        INVENTORY.parent.mkdir(parents=True, exist_ok=True)
        INVENTORY.write_text(json.dumps(dict(date=args.date, agents=rows), ensure_ascii=False, indent=1) + '\n', 'utf-8')
        DASHBOARD.write_text(dashboard(rows, audit, args.date), 'utf-8')
    scores = [r['score'] for r in rows.values()]
    print(f'agents={len(rows)} mean={sum(scores)/len(scores):.1f} min={min(scores)} max={max(scores)}')


if __name__ == '__main__':
    main()
