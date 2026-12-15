"""Phase 7.0 quality score (100 points), kept apart from scripts/skillaudit.py.

The 6.0 audit (skillaudit.py, ceiling 83 without external evidence) is not
changed. This script reads its records and adds the 7.0 checks: capability
fallbacks, verification loop, scenario cases, example lab, routing and the
individual audit notes in the private records (orchestration/private.py).

Points that need an independent person or a live-model run are granted only
from records a person writes in docs/skills/evidence.json. Without them the
automated maximum is 79, so no skill can reach 90 from this script alone.
The score is an automated structural assessment, not a human certification.

Usage: python3 scripts/quality7.py [--write] [--date YYYY-MM-DD]
--write updates the private records quality/skills-inventory.json and quality/skills.md.
"""
import argparse
import datetime
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT/'scripts'))
import skillaudit  # noqa: E402
from examplelab import lab  # noqa: E402
from orchestration.skillparts import CORE, plain, sections  # noqa: E402

from orchestration.private import private_path  # noqa: E402

# Individual scores and audit notes are private records (orchestration/private.py).
AUDIT = private_path('quality', 'skills-audit.json')
INVENTORY = private_path('quality', 'skills-inventory.json')
DASHBOARD = private_path('quality', 'skills.md')
CASES = ROOT/'orchestration'/'skill_cases.json'
EVIDENCE = ROOT/'docs'/'skills'/'evidence.json'

WEIGHTS = {  # category: (automated maximum, external maximum)
    'precision': (10, 5), 'execution': (11, 4), 'compatibility': (10, 5), 'tests': (10, 5),
    'security': (8, 2), 'selection': (10, 0), 'context': (5, 0), 'errors': (5, 0),
    'docs': (5, 0), 'maintenance': (5, 0)}
LABELS = {'precision': 'Precisão técnica', 'execution': 'Execução prática',
          'compatibility': 'Compatibilidade entre IAs', 'tests': 'Testes e evidências',
          'security': 'Segurança e privacidade', 'selection': 'Seleção e colaboração',
          'context': 'Eficiência de contexto', 'errors': 'Tratamento de erros',
          'docs': 'Documentação e fontes', 'maintenance': 'Manutenção'}
SCENARIOS = ('success', 'failure', 'invalid', 'ambiguous', 'adverse')
CAPABILITIES = {  # kind: accepted words (accents removed)
    'arquivos': r'arquivo', 'terminal': r'terminal|shell|linha de comando', 'navegacao': r'navega|browser',
    'api': r'\bapi\b|\bapis\b', 'mcp': r'\bmcp\b', 'codigo': r'execucao de codigo|executar codigo|rodar codigo|interpretador',
    'imagem': r'imagem|imagens|captura de tela|screenshot', 'contexto': r'contexto (limitado|curto|pequeno)',
    'memoria': r'memoria', 'permissoes': r'permiss'}
STATUS = ('validada', 'simulada', 'parcialmente compatível', 'não testada', 'incompatível')
PLATFORMS = ('ChatGPT', 'Codex', 'Claude', 'Claude Code', 'Gemini', 'Gemini CLI', 'Copilot', 'Cursor',
             'Windsurf', 'Cline', 'OpenCode', 'DeepSeek', 'Qwen', 'Llama', 'Mistral')


def found(pattern, text):
    return re.search(pattern, text) is not None


def capability_section(body):
    """The '## Capacidades e verificação' section, if any."""
    m = re.search(r'(?ms)^## Capacidades[^\n]*\n(.*?)(?=^## |\Z)', body)
    return m.group(1) if m else ''


def scenario_cover(text, scenarios):
    low = plain(text)
    out = {}
    for s in scenarios:
        groups = s.get('expect', [])
        ok = bool(groups) and all(any(plain(alt) in low for alt in g) for g in groups)
        out.setdefault(s['type'], []).append(ok)
    return out


def routed(name, department, queries):
    from orchestration.departments import route
    return [department in [d['id'] for d in route(q)['departments']] for q, _ in queries]


def rate(name, old, text, entry, case, audit_note, extra, department, regulated):
    body = text.split('\n---', 2)[-1]
    parts = sections(body)
    low = plain(text)
    caps = plain(capability_section(body))
    rec = old['record']
    out = {}

    def add(cat, pts, ev):
        out.setdefault(cat, dict(points=0, evidence=[]))
        out[cat]['points'] += pts
        out[cat]['evidence'].append(ev)

    review = extra.get('independent_review') or {}
    live = extra.get('live_benchmark')
    clients = extra.get('client_tests') or []

    # Precision (10 + 5)
    hits, total = map(int, old['concept_hits'].split('/'))
    add('precision', 3 if total and hits/total >= .75 else 0, f'conceitos {hits}/{total}')
    links = sorted(set(skillaudit.OFFICIAL.findall(text)))
    add('precision', 3 if len(links) >= 2 else 0, f'{len(links)} referências oficiais')
    status = (audit_note or {}).get('status')
    open_high = [f for f in (audit_note or {}).get('findings', [])
                 if f.get('severity') in ('critical', 'high') and not f.get('fixed')]
    add('precision', 4 if status == 'read' and not open_high else 0,
        'leitura individual sem achado crítico ou alto aberto' if status == 'read' and not open_high
        else f'leitura individual: {status or "pendente"}, achados altos abertos: {len(open_high)}')
    if review.get('technical'):
        add('precision', 5, 'revisão técnica independente: '+review.get('reviewer', '?'))

    # Execution (11 + 4)
    steps = len(re.findall(r'(?m)^\d+\. ', parts.get('procedure', '')))
    add('execution', 3 if steps >= 6 else 1 if steps >= 4 else 0, f'{steps} passos')
    choose = found(r'escolha|prefira|compare|se [^.]{3,60}(use|aplique|troque)|quando [^.]{3,60}(use|prefira)',
                   plain(parts.get('procedure', '') + parts.get('input', '')))
    add('execution', 2 if choose else 0, 'critério de escolha da técnica' if choose else 'sem critério de escolha')
    ex = lab(text)
    add('execution', 2 if ex['status'] != 'no code' else 0, f"exemplo: {ex['status']}")
    add('execution', 3 if ex['status'] == 'validated' else 1 if ex['status'] == 'partial' else 0,
        'exemplo validado no laboratório' if ex['status'] == 'validated' else 'exemplo sem validação completa')
    add('execution', 1 if caps else 0, 'seção de capacidades' if caps else 'sem seção de capacidades')
    if live and live.get('execution'):
        add('execution', 4, 'execução real registrada: '+live.get('report', '?'))

    # Compatibility (10 + 5)
    add('compatibility', 2 if not old['spec'] else 0, 'frontmatter Agent Skills válido' if not old['spec'] else 'frontmatter inválido')
    neutral = not skillaudit.PROVIDER_SPECIFIC.search(text)
    add('compatibility', 2 if neutral else 0, 'núcleo sem ferramenta exclusiva' if neutral else 'ferramenta exclusiva no texto')
    kinds = [k for k, p in CAPABILITIES.items() if found(p, caps)]
    fallback = len(re.findall(r'(?m)^- \*?\*?sem |\bsem (terminal|navega|acesso|api|mcp|execu|arquivos|imagem)', caps))
    add('compatibility', 4 if len(kinds) >= 4 and fallback >= 2 else 2 if kinds else 0,
        f'capacidades cobertas: {", ".join(kinds) or "nenhuma"}; alternativas: {fallback}')
    honest = found(r'nao (simule|finja|relate como|declare como|invente)|nunca (simule|relate|declare)', caps)
    add('compatibility', 1 if honest else 0, 'proíbe simular execução' if honest else 'sem regra contra simulação')
    add('compatibility', 1 if not old['spec'] and neutral else 0, 'empacotável para Codex e Claude (teste estrutural)')
    if clients:
        add('compatibility', 5, 'carregada em cliente real: '+', '.join(clients))

    # Tests (10 + 5)
    cover = scenario_cover(text, case.get('scenarios', []))
    types = [t for t in SCENARIOS if t in cover]
    add('tests', len(types), f'tipos de cenário: {", ".join(types) or "nenhum"}')
    allok = bool(cover) and all(all(v) for v in cover.values())
    add('tests', 2 if allok and len(types) == 5 else 0, 'cenários cobertos no texto (estrutural)' if allok else 'cenários sem cobertura completa')
    sel, n = map(int, old['selection'].split('/'))
    add('tests', 3 if n >= 3 and sel == n else 1 if n and sel == n else 0, f'seleção top-3 {sel}/{n}')
    if live:
        add('tests', 5, 'benchmark real A/B/C: '+live.get('report', '?'))

    # Security (8 + 2)
    add('security', 5 if rec['security']['points'] >= 20 else 2, 'seção e controles da auditoria 6.0')
    inj = found(r'conteudo externo|prompt injection|injecao de (prompt|instru)|instrucoes (em|de|dentro de) (arquivos|paginas|documentos|dados)|trate[^.]{0,90}como dados', low)
    add('security', 1 if inj else 0, 'protege contra instruções em conteúdo externo' if inj else 'sem proteção contra injeção de instruções')
    stop = found(r'interrompa|nao prossiga|suspenda|pare (a|e|antes)', low)
    add('security', 1 if stop else 0, 'condição de interrupção' if stop else 'sem condição de interrupção')
    human = found(r'revisao humana|aprovacao humana|decisao humana|pessoa responsavel|aprovacao (do|da|de) (dono|responsavel|pessoa)', low)
    add('security', 1 if human or not regulated else 0, 'revisão humana' if human else 'revisão humana não exigida' if not regulated else 'sem revisão humana em departamento regulado')
    if review.get('security'):
        add('security', 2, 'revisão de segurança independente: '+review.get('reviewer', '?'))

    # Selection and collaboration (10)
    r = routed(name, department, case.get('queries', []))
    add('selection', 3 if r and all(r) else 1 if any(r) else 0, f'roteada ao departamento {sum(r)}/{len(r)}')
    act = plain(parts.get('activation', ''))
    handoff = found(r'nao use[^.]*`[a-z0-9-]+`', act)
    add('selection', 3 if handoff else 0, 'não uso encaminha para outra skill' if handoff else 'não uso sem encaminhamento')
    add('selection', 2 if not old['unknown_collaborators'] else 0, 'colaboração válida' if not old['unknown_collaborators'] else 'colaborador desconhecido')
    add('selection', 2 if sel == n and n else 0, 'seleção estável nas consultas da skill')

    # Context efficiency (5)
    core = old['core_chars']
    add('context', 2 if old['chars'] <= 6500 else 0, f"{old['chars']} caracteres")
    add('context', 2 if 0 < core <= 3500 else 0, f'núcleo {core}')
    desc = len(entry['description'].get('pt', ''))
    add('context', 1 if desc <= 600 else 0, f'descrição {desc} caracteres')

    # Errors (5)
    errs = len(re.findall(r'(?m)^[-*] |^\d+\. ', parts.get('errors', '')))
    add('errors', 2 if errs >= 3 else 0, f'{errs} erros tratados')
    recov = found(r'rollback|revert|restaur|desfa|recuper', low)
    add('errors', 2 if recov else 0, 'recuperação ou rollback' if recov else 'sem recuperação')
    limit = found(r'(ate|no maximo|maximo de) \d+ tentativas|\d+ tentativas', caps or low)
    add('errors', 1 if limit else 0, 'limite de tentativas' if limit else 'sem limite de tentativas')

    # Docs (5) and maintenance (5)
    add('docs', 2 if len(links) >= 2 else 0, f'{len(links)} fontes oficiais')
    add('docs', 1 if rec['popularity']['points'] >= 5 or 'comparada' in rec['popularity']['evidence'] else 0, 'linha em research.md')
    add('docs', 1 if entry['description'].get('en') and entry['description'].get('pt') else 0, 'descrições pt e en')
    dated = found(r'consultad[oa] em \d{4}-\d{2}-\d{2}|\(\d{4}-\d{2}-\d{2}\)', low)
    add('docs', 1 if dated else 0, 'fontes datadas' if dated else 'fontes sem data')
    m = rec['maintenance']
    add('maintenance', 4 if m['points'] >= 10 else 2 if m['points'] >= 5 else 0, m['evidence'])
    add('maintenance', 1 if entry.get('license') == 'MIT' else 0, 'licença MIT')

    for cat, (auto, ext) in WEIGHTS.items():
        out[cat]['points'] = min(out[cat]['points'], auto+ext)
    total = sum(v['points'] for v in out.values())
    external = bool(review or live or clients)
    return dict(points=total, categories=out, lab=ex, scenarios={k: sum(v) for k, v in cover.items()},
                certified=False, external_evidence=external)


def evaluate(today=None):
    old = skillaudit.audit(today)['skills']
    catalog = {e['name']: e for e in json.loads((ROOT/'catalog.json').read_text('utf-8'))}
    cases = json.loads(CASES.read_text('utf-8'))['skills']
    notes = json.loads(AUDIT.read_text('utf-8'))['skills'] if AUDIT.exists() else {}
    extra = json.loads(EVIDENCE.read_text('utf-8')) if EVIDENCE.exists() else {}
    deps = json.loads((ROOT/'orchestration'/'departments.json').read_text('utf-8'))
    regulated = {d['id']: d['regulated'] for d in deps['departments']}
    result = {}
    for name, o in old.items():
        entry = catalog[name]
        dep = entry.get('department')
        text = (ROOT/entry['path']).read_text('utf-8')
        q = rate(name, o, text, entry, cases.get(name, {}), notes.get(name), extra.get(name, {}),
                 dep, regulated.get(dep, False))
        note = notes.get(name, {})
        result[name] = dict(department=dep, score_6=o['points'], label_6=o['label'], score_7=q['points'],
                            categories={k: v['points'] for k, v in q['categories'].items()},
                            evidence={k: v['evidence'] for k, v in q['categories'].items()},
                            lab=q['lab']['status'], scenarios=q['scenarios'],
                            audit=note.get('status', 'pending'), priority=note.get('priority'),
                            findings=note.get('findings', []), improvements=note.get('improvements', []),
                            external_evidence=q['external_evidence'])
    return result


def dashboard(inv, today):
    by = defaultdict(list)
    for n, r in inv.items():
        by[r['department']].append(r)
    total = len(inv)
    read = sum(r['audit'] == 'read' for r in inv.values())
    improved = sum(any(f.get('fixed') for f in r['findings']) for r in inv.values())
    tested = sum(len(r['scenarios']) == 5 for r in inv.values())
    approved = sum(r['score_7'] >= 75 for r in inv.values())
    proven = sum(r['score_7'] >= 90 and r['external_evidence'] for r in inv.values())
    labs = Counter(r['lab'] for r in inv.values())
    open_f = Counter(f['severity'] for r in inv.values() for f in r['findings'] if not f.get('fixed'))
    fixed_f = sum(1 for r in inv.values() for f in r['findings'] if f.get('fixed'))
    avg = lambda rows, k: round(sum(r[k] for r in rows)/len(rows), 1) if rows else 0
    lines = [
        '# Painel de qualidade 7.0 · Quality dashboard', '',
        f'Gerado por `python3 scripts/quality7.py --write` em {today}. Não edite à mão. '
        'Generated file; do not edit by hand.', '',
        'Nota 7.0 automatizada (100 pontos, máximo automático 79). Notas de 90 a 100 exigem revisão independente, '
        'benchmark real e carregamento em clientes, registrados por uma pessoa em `docs/skills/evidence.json`. '
        'Avaliação automatizada não é certificação humana. A nota 6.0 (`skillaudit.py`, teto 83) segue inalterada.', '',
        '| Indicador | Valor |', '|---|---:|',
        f'| Total de skills | {total} |',
        f'| Auditadas individualmente (leitura) | {read} |',
        f'| Com achados corrigidos | {improved} |',
        f'| Com os 5 tipos de cenário | {tested} |',
        f'| Nota 7.0 ≥ 75 (aprovadas na avaliação automatizada) | {approved} |',
        f'| Nota 7.0 < 75 (reprovadas na avaliação automatizada) | {total-approved} |',
        f'| Nota 90–100 comprovada com evidência independente | {proven} |',
        f'| Aguardando revisão independente | {total-proven} |',
        f'| Exemplos validados no laboratório | {labs.get("validated", 0)} (parciais {labs.get("partial", 0)}, '
        f'sem verificador {labs.get("not tested", 0)}, falhos {labs.get("failed", 0)}, sem código {labs.get("no code", 0)}) |',
        f'| Achados corrigidos | {fixed_f} |',
        f'| Achados abertos (crítico/alto/médio/baixo) | {open_f.get("critical", 0)}/{open_f.get("high", 0)}/'
        f'{open_f.get("medium", 0)}/{open_f.get("low", 0)} |', '',
        '## Por departamento · By department', '',
        '| Departamento | Skills | Lidas | Nota 6.0 média | Nota 7.0 média | Mín. 7.0 | Cenários completos | Exemplos validados |',
        '|---|---:|---:|---:|---:|---:|---:|---:|']
    for dep in sorted(by):
        rows = by[dep]
        lines.append(f'| {dep} | {len(rows)} | {sum(r["audit"] == "read" for r in rows)} | {avg(rows, "score_6")} | '
                     f'{avg(rows, "score_7")} | {min(r["score_7"] for r in rows)} | '
                     f'{sum(len(r["scenarios"]) == 5 for r in rows)} | {sum(r["lab"] == "validated" for r in rows)} |')
    lines += ['', '## Média por critério · Average by criterion', '',
              '| Critério | Máximo automático | Máximo com evidência externa | Média |', '|---|---:|---:|---:|']
    for cat, (auto, ext) in WEIGHTS.items():
        lines.append(f'| {LABELS[cat]} | {auto} | {auto+ext} | '
                     f'{round(sum(r["categories"][cat] for r in inv.values())/total, 2)} |')
    lines += ['', '## Compatibilidade por plataforma · Platform compatibility', '',
              'Classificação: validada, simulada, parcialmente compatível, não testada ou incompatível. '
              'Nenhum cliente foi testado com modelo real nesta fase (exige credenciais e orçamento autorizados).', '',
              '| Plataforma | Situação | Evidência |', '|---|---|---|']
    for p in PLATFORMS:
        if p in ('Claude Code', 'Codex'):
            lines.append(f'| {p} | parcialmente compatível | formato Agent Skills e empacotamento verificados por testes estruturais; carregamento real não testado |')
        else:
            lines.append(f'| {p} | não testada | instruções neutras e capacidades declaradas; sem execução registrada |')
    lines += ['', '## Pior nota 7.0 · Lowest 7.0 scores', '', '| Skill | Departamento | 6.0 | 7.0 | Leitura | Prioridade |',
              '|---|---|---:|---:|---|---|']
    for n, r in sorted(inv.items(), key=lambda x: (x[1]['score_7'], x[0]))[:25]:
        lines.append(f'| `{n}` | {r["department"]} | {r["score_6"]} | {r["score_7"]} | {r["audit"]} | {r["priority"] or "—"} |')
    lines += ['', 'Inventário completo, com evidências por critério: `skills-inventory.json`, nesta mesma pasta.', '']
    return '\n'.join(lines)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write', action='store_true')
    p.add_argument('--date')
    args = p.parse_args()
    today = datetime.date.fromisoformat(args.date) if args.date else datetime.date.today()
    inv = evaluate(today)
    if args.write:
        INVENTORY.parent.mkdir(parents=True, exist_ok=True)
        rows = ',\n'.join(json.dumps(n, ensure_ascii=False)+': '+json.dumps(r, ensure_ascii=False) for n, r in sorted(inv.items()))
        INVENTORY.write_text('{"date": "%s", "skills": {\n%s\n}}\n' % (today, rows), 'utf-8')  # one skill per line
        DASHBOARD.write_text(dashboard(inv, today), 'utf-8')
    scores = [r['score_7'] for r in inv.values()]
    print(json.dumps(dict(total=len(inv), mean=round(sum(scores)/len(scores), 1), min=min(scores), max=max(scores),
                          read=sum(r['audit'] == 'read' for r in inv.values())), ensure_ascii=False))


if __name__ == '__main__':
    main()
