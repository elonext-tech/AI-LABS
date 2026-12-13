"""Generate a small entry point with integrity checks for local assets."""
import base64
import hashlib
import json
from labs import ROOT, read


def index():
    """Same BM25 index as the controller, MCP and labs.py, for the browser."""
    from orchestration.retrieval import export_index
    return json.dumps(export_index(), ensure_ascii=True, separators=(',', ':')) + '\n'


def build():
    page=(ROOT/'scripts/market.html').read_text('utf8')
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
