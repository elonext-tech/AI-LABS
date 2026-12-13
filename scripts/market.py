"""Build a standalone searchable catalog without remote JavaScript."""
import json
from labs import ROOT, read, verified


def build():
    items=read()
    for e in items:
        if e['path'].startswith(('skills/','agents/')):
            e['body']=verified(e).decode()
    data=json.dumps(items,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    return (ROOT/'scripts/market.html').read_text().replace('DATA_HERE',data)


if __name__=='__main__':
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
