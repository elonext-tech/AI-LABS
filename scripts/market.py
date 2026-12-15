"""Generate a small entry point with integrity checks for local assets."""
import base64
import hashlib
import json
from labs import ROOT, read


def index():
    """Same BM25 index as the controller, MCP and labs.py, for the browser."""
    from orchestration.retrieval import export_index
    return json.dumps(export_index(), ensure_ascii=True, separators=(',', ':')) + '\n'


def metrics():
    """Static indicator section built from repository files only (no invented numbers)."""
    import html
    load=lambda rel:json.loads((ROOT/rel).read_text('utf-8'))
    catalog=load('catalog.json')
    own=[e for e in catalog if e.get('author')=='EloNext' and e['category']=='skills']
    agents=[e for e in catalog if e.get('author')=='EloNext' and e['category']=='agents']
    q7=load('docs/skills/quality/inventory.json')['skills']
    audit7=load('docs/skills/quality/audit.json')['skills']
    a8=load('docs/agents/inventory.json')
    lab=load('docs/lab/results.json')
    compat=load('docs/compatibility.json')['platforms']
    deps=load('orchestration/departments.json')['departments']
    mean=lambda xs:sum(xs)/len(xs)
    fmt=lambda x:f'{x:.1f}'.replace('.',',')
    suites=lab.get('suites',{})
    count=lambda r:sum(1 for s in suites.values() if s['result']==r)
    cards=[('Skills próprias',len(own),f'{sum(1 for s in audit7.values() if s.get("status")=="read")} lidas e auditadas; nota 7.0 média {fmt(mean([r["score_7"] for r in q7.values()]))} de 79 automáticos'),
           ('Agentes',len(agents),f'{sum(1 for r in a8["agents"].values() if not r["missing_8"])} no contrato 8.0; nota média {fmt(mean([r["score"] for r in a8["agents"].values()]))} de 80 automáticos'),
           ('Departamentos',len(deps),'cada um com planejador, executor, auditor e dois perfis temporários'),
           ('Funções centrais',6,'seletor, coordenador, memória, qualidade, recursos e gateway, com testes automatizados'),
           ('Suítes do laboratório',len(suites),f'{count("passed")} aprovadas, {count("failed")} reprovadas, {count("not run")} não executadas (em {lab.get("date","")})')]
    out=['<section id="indicadores" aria-labelledby="ind-title"><div class="eyebrow">Indicadores</div>',
         '<h2 id="ind-title">AI-LABS em números verificáveis</h2>',
         '<p class="note">Gerados dos arquivos do repositório a cada atualização. As notas são automáticas, sem revisão humana independente, e nenhum modelo foi executado nos testes.</p>',
         '<dl class="metrics">']
    for label,value,detail in cards:
        out.append(f'<div><dt>{html.escape(label)}</dt><dd><strong>{value}</strong><span>{html.escape(detail)}</span></dd></div>')
    out.append('</dl><h3>Compatibilidade por plataforma</h3><div id="compat" class="compat-wrap">'
               '<a href="https://github.com/elonext-tech/AI-LABS/blob/main/docs/compatibility.json">Tabela de compatibilidade →</a></div>'
               '<h3>Suítes do laboratório</h3><div id="suites"></div>'
               '<p class="note">Pendências: revisão humana independente, ensaio com modelos reais (exige credenciais e orçamento aprovados) e carregamento em cada cliente.</p>'
               '<div class="links"><a href="https://github.com/elonext-tech/AI-LABS/blob/main/docs/agents/quality.md">Qualidade dos agentes →</a>'
               '<a href="https://github.com/elonext-tech/AI-LABS/blob/main/docs/quality.md">Qualidade das skills →</a></div></section>')
    return '\n'.join(out)


CENTRAL = [
    ('01', 'Seletor de skills', 'select_skills, load_cores', 'Ordena as skills próprias por BM25 e carrega o núcleo de no máximo três por departamento.'),
    ('02', 'Coordenador de agentes', 'ready_steps, conflicts, duplicates', 'Libera etapas cujas dependências terminaram e aponta arquivos com dois editores.'),
    ('03', 'Memória de tarefas', 'TaskStore', 'Guarda registros de tarefa fora do Git, com campos travados, histórico e passagem de turno.'),
    ('04', 'Qualidade e evidências', 'VerificationLoop', 'Limita tentativas e exige aprovação de um auditor diferente do executor.'),
    ('05', 'Recursos e segurança', 'Budget, authorize', 'Aplica orçamento e pede decisão humana para gastos, credenciais e produção.'),
    ('06', 'Gateway entre plataformas', 'detect, export_agent', 'Detecta clientes instalados e exporta agentes para Claude Code e Gemini CLI.')]
LEVELS = [
    (1, 'Agente único', 'Pergunta, explicação ou revisão curta.'),
    (2, 'Time do departamento', 'Planejador, executor e auditor.'),
    (3, 'Time + um perfil temporário', 'Pesquisador ou testador, conforme o pedido.'),
    (4, 'Time + dois perfis', 'Escopo amplo: pesquisador e testador.'),
    (5, 'Vários departamentos', 'Times coordenados pelo planejador principal.')]


def ecosystem():
    """Public data for the portal demos, read from repository files only.
    'docs' is the department BM25 index of orchestration/orchestrator.py, so the
    browser planner (portal/worker.js) reproduces plan() exactly."""
    import tomllib
    from orchestration.departments import registry
    from orchestration.orchestrator import PROFILES, _department_docs
    docs, _, _ = _department_docs()
    deps = []
    for dep_id, dep in registry().items():
        agents = []
        for name, role in dep['agents'].items():
            data = tomllib.loads((ROOT/'agents'/f'{name}.toml').read_text('utf-8'))
            agents.append(dict(name=name, role=role, description=data['description']))
        deps.append(dict(id=dep_id, pt=dep['pt'], en=dep['en'], regulated=dep['regulated'],
                         agents=agents, profiles=dep.get('profiles', {}), skills=dep['skills']))
    lab = json.loads((ROOT/'docs/lab/results.json').read_text('utf-8'))
    compat = json.loads((ROOT/'docs/compatibility.json').read_text('utf-8'))
    return dict(
        source='Gerado por scripts/market.py a partir de orchestration/, agents/, docs/lab/results.json e docs/compatibility.json.',
        departments=deps, duties=PROFILES,
        central=[dict(id=i, name=n, api=a, text=t) for i, n, a, t in CENTRAL],
        levels=[dict(level=l, name=n, text=t) for l, n, t in LEVELS],
        lab=dict(date=lab.get('date'), suites={k: dict(result=v['result'], reason=v.get('reason', ''), command=v.get('command', ''),
                                                               evidence=v.get('evidence', ''), runner=v.get('runner', ''))
                                              for k, v in lab.get('suites', {}).items()}),
        compat=compat['platforms'], compat_about=compat['about'],
        docs={d: dict(sorted(c.items())) for d, c in docs.items()})


def ecosystem_json():
    return json.dumps(ecosystem(), ensure_ascii=False, separators=(',', ':')) + '\n'


def counts():
    """Ecosystem totals counted from repository files."""
    catalog=json.loads((ROOT/'catalog.json').read_text('utf-8'))
    deps=json.loads((ROOT/'orchestration/departments.json').read_text('utf-8'))['departments']
    own=lambda kind:sum(1 for e in catalog if e.get('author')=='EloNext' and e['category']==kind)
    return dict(SKILLS=own('skills'),AGENTS=own('agents'),PROFILES=sum(len(d.get('profiles',{})) for d in deps),
                DEPS=len(deps),CENTRAL=len(CENTRAL))


def facts(n):
    rows=[(n['SKILLS'],'skills próprias'),(n['AGENTS'],'agentes'),(n['PROFILES'],'perfis temporários'),
          (n['DEPS'],'departamentos'),(n['CENTRAL'],'funções centrais')]
    return ('<dl class="facts">'
            +''.join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for value,label in rows)+'</dl>')


def build():
    page=(ROOT/'scripts/market.html').read_text('utf8')
    n=counts()
    page=page.replace('<!--METRICS-->',metrics()).replace('<!--FACTS-->',facts(n))
    for key,value in n.items():
        page=page.replace('%'+key+'%',str(value))
    for name in ('style.css','app.js','eco.js','lights.js','font.css'):
        data=(ROOT/'portal'/name).read_bytes()
        page=page.replace('HASH_'+name,base64.b64encode(hashlib.sha384(data).digest()).decode())
        if name=="app.js":
            # The worker and its index share the app version for cache busting.
            data+=(ROOT/"portal/worker.js").read_bytes()+(ROOT/"portal/bm25.json").read_bytes()+(ROOT/"portal/ecosystem.json").read_bytes()
        if name=="eco.js":
            # eco.js also starts the planner worker, which loads both indexes.
            data+=(ROOT/"portal/ecosystem.json").read_bytes()+(ROOT/"portal/worker.js").read_bytes()+(ROOT/"portal/bm25.json").read_bytes()
        page=page.replace('portal/'+name+'"','portal/'+name+'?v='+hashlib.sha256(data).hexdigest()[:16]+'"')
    return page


if __name__=='__main__':
    (ROOT/'portal/bm25.json').write_text(index(),encoding='utf-8')
    (ROOT/'portal/ecosystem.json').write_text(ecosystem_json(),encoding='utf-8')
    (ROOT/'index.html').write_text(build())


def markdown():
    import itertools
    rows = ['# EloNext • Índice por área / Topic index','',
            '[Como usar / How to use](ai-guide.md) · [Instalação / Install](library.md) · [Créditos / Credits](../upstream/README.md)','',
            'Use a busca do navegador. Confira a licença e os requisitos antes de executar uma ferramenta.',
            'Search with your browser. Review license and requirements before running a tool.','']
    by_area=lambda item:item['area']
    groups=itertools.groupby(sorted(read(),key=by_area),key=by_area)
    for area,entries in groups:
        rows.extend(['## '+area,'','Recurso / Resource | Tipo / Type | Uso / Purpose','---|---|---'])
        for e in entries:
            title=e.get('title',e['name'])
            info=e['description']['pt'].replace('|','/').replace('\n',' ')
            rows.append(f"[{title}](../{e['path']}) | {e['category']} | {info}")
        rows.append('')
    return '\n'.join(rows)


if __name__=='__main__':
    (ROOT/'docs/catalog.md').write_text(markdown(),encoding='utf-8')
