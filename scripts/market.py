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
    out.append('</dl><h3>Compatibilidade por plataforma</h3><table class="compat"><thead><tr><th scope="col">Plataforma</th><th scope="col">Situação</th><th scope="col">Evidência</th></tr></thead><tbody>')
    for row in compat:
        out.append(f'<tr><td>{html.escape(row["name"])}</td><td>{html.escape(row["status"])}</td><td>{html.escape(row["evidence"])}</td></tr>')
    out.append('</tbody></table><p class="note">Pendências: revisão humana independente, ensaio com modelos reais (exige credenciais e orçamento aprovados) e carregamento em cada cliente. '
               '<a href="https://github.com/elonext-tech/AI-LABS/blob/main/docs/agents/quality.md">Qualidade dos agentes →</a> '
               '<a href="https://github.com/elonext-tech/AI-LABS/blob/main/docs/quality.md">Qualidade das skills →</a></p></section>')
    return '\n'.join(out)


def build():
    page=(ROOT/'scripts/market.html').read_text('utf8')
    page=page.replace('<!--METRICS-->',metrics())
    for name in ('style.css','app.js','lights.js','font.css'):
        data=(ROOT/'portal'/name).read_bytes()
        page=page.replace('HASH_'+name,base64.b64encode(hashlib.sha384(data).digest()).decode())
        if name=="app.js":
            # The worker and its index share the app version for cache busting.
            data+=(ROOT/"portal/worker.js").read_bytes()+(ROOT/"portal/bm25.json").read_bytes()
        page=page.replace('portal/'+name+'"','portal/'+name+'?v='+hashlib.sha256(data).hexdigest()[:16]+'"')
    return page


if __name__=='__main__':
    (ROOT/'portal/bm25.json').write_text(index(),encoding='utf-8')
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
