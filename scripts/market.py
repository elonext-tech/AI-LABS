"""Generate a small entry point with integrity checks for local assets."""
from html import escape
import base64
import hashlib
import json
from labs import ROOT, read


def index():
    """Same BM25 index as the controller, MCP and labs.py, for the browser."""
    from orchestration.retrieval import export_index
    return json.dumps(export_index(), ensure_ascii=True, separators=(',', ':')) + '\n'


AREAS = [  # public grouping of the departments, rendered by portal/eco.js
    ('Produtos digitais', 'Sites, sistemas, APIs, bancos de dados e aplicativos móveis.',
     ['software', 'frontend', 'backend', 'database', 'mobile']),
    ('Inteligência artificial e dados', 'IA aplicada, orquestração de agentes, análise de dados e pesquisa de mercado.',
     ['ai', 'data']),
    ('Design e experiências', 'Interfaces, identidade visual, 3D, animação e jogos.', ['design', 'graphics', 'games']),
    ('Infraestrutura e segurança', 'Cloud, cibersegurança defensiva, automação e comunicação em tempo real.',
     ['cloud', 'security', 'automation', 'communication']),
    ('Qualidade e entrega', 'Testes, desempenho, gestão de projetos e publicação.', ['quality', 'delivery']),
    ('Negócios e conhecimento', 'Gestão empresarial, finanças, marketing e educação.',
     ['business', 'finance', 'marketing', 'education'])]
PUBLIC_STATUS = {'validada': 'verified', 'parcialmente validada': 'verified',
                 'simulada': 'developing', 'não testada': 'developing', 'incompatível': None}


def public_compat(rows):
    """Integrations for the portal: verified ones with a short summary, the rest as in development.
    Evidence, run links and limitations stay in docs/compatibility.md (technical documentation)."""
    out = []
    for r in rows:
        group = PUBLIC_STATUS[r['status']]
        if group:
            out.append(dict(name=r['name'], group=group, full=r['status'] == 'validada', summary=r['summary'], proof=r.get('proof', '')))
    return out


def compatibility_md():
    """Technical documentation: every platform with status, evidence and limitations."""
    data = json.loads((ROOT/'docs/compatibility.json').read_text('utf-8'))
    rows = ['# Compatibilidade por plataforma · Platform compatibility', '',
            'Gerado por `scripts/market.py` a partir de [compatibility.json](compatibility.json). Não edite à mão.', '',
            data['about'], '',
            'Requisitos e limitações para quem vai usar o AI-LABS em cada cliente. The status is backed by the evidence column; '
            'platforms without evidence are listed as not tested.', '',
            'Plataforma / Platform | Situação / Status | Evidência e limitações / Evidence and limitations', '---|---|---']
    for r in data['platforms']:
        rows.append(f"{r['name']} | {r['status']} | {r['evidence'].replace('|', '/')}")
    rows += ['', 'Guias por cliente: [docs/platforms](platforms/).', '']
    return '\n'.join(rows)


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
    compat = json.loads((ROOT/'docs/compatibility.json').read_text('utf-8'))
    # Public layer only: test results, scores and pending work are private records
    # (docs/governance.md, section 7) and never reach the portal.
    return dict(
        source='Gerado por scripts/market.py a partir de orchestration/, agents/ e docs/compatibility.json.',
        departments=deps, duties=PROFILES,
        central=[dict(id=i, name=n, api=a, text=t) for i, n, a, t in CENTRAL],
        levels=[dict(level=l, name=n, text=t) for l, n, t in LEVELS],
        areas=[dict(name=n, text=x, departments=d) for n, x, d in AREAS],
        compat=public_compat(compat['platforms']),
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
    rows=[(n['DEPS'],'departamentos tecnológicos'),(n['SKILLS'],'skills especializadas'),
          (n['AGENTS']+n['PROFILES'],'perfis de agentes')]
    return ('<div class="band"><dl class="facts">'
            +''.join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for value,label in rows)+'</dl>'
            '<ul class="pillars"><li>Orquestração inteligente</li><li>Infraestrutura integrada de qualidade</li>'
            '</ul></div>')


def highlights():
    names = ('technical-seo', 'accessibility-engineering', 'library-api-design',
             'android-engineer', 'firebase-engineering', 'release-check')
    catalog = {e['name']: e for e in read() if e['category']=='skills' and e['author']=='EloNext'}
    links = []
    for name in names:
        item = catalog[name]
        folder = (ROOT/'skills'/name)
        if not (folder/'SKILL.md').is_file():
            raise ValueError(name)
        links.append(f'<a href="https://github.com/elonext-tech/AI-LABS/tree/main/skills/{name}">{escape(item["title"])} ↗</a>')
    return '<nav class="highlights" aria-label="Skills em destaque">'+''.join(links)+'</nav>'


def build():
    page=(ROOT/'scripts/market.html').read_text('utf8')
    n=counts()
    page=page.replace('<!--FACTS-->',facts(n)).replace('<!--HIGHLIGHTS-->',highlights())
    functions = ''.join(
        f'<li><span class="num">{escape(number)}</span><b>{escape(name)}</b><span>{escape(description)}</span></li>'
        for number, name, _, description in CENTRAL
    )
    page=page.replace('<!--CENTRAL-->',functions)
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
    (ROOT/'docs/compatibility.md').write_text(compatibility_md(),encoding='utf-8')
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
            if e.get('commands'):
                info += f" [Comandos internos / Internal commands](../{e['docs']})"
            rows.append(f"[{title}](../{e['path']}) | {e['category']} | {info}")
        rows.append('')
    return '\n'.join(rows)


if __name__=='__main__':
    (ROOT/'docs/catalog.md').write_text(markdown(),encoding='utf-8')
