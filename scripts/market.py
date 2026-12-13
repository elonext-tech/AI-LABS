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
