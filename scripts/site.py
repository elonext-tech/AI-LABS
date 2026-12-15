"""Export only public web assets to a new directory for a static host."""
from pathlib import Path
import sys
from market import ROOT, build, ecosystem_json, index

ASSETS = ('index.html','branding/portal.png','catalog.json','discovery/references.json',
          'portal/style.css','portal/mark.svg','portal/font.css','portal/manrope-latin.woff2',
          'portal/Manrope-OFL.txt','portal/lights.js','portal/worker.js','portal/app.js',
          'portal/bm25.json','portal/eco.js','portal/ecosystem.json','robots.txt','sitemap.xml')

def export(folder):
    if (build() != (ROOT/'index.html').read_text(encoding='utf-8') or
            index() != (ROOT/'portal/bm25.json').read_text(encoding='utf-8') or
            ecosystem_json() != (ROOT/'portal/ecosystem.json').read_text(encoding='utf-8')):
        raise ValueError('Run scripts/market.py first')
    folder.mkdir(exist_ok=False)
    for name in ASSETS:
        src = ROOT/name
        if src.resolve() != src or not src.is_file():
            raise ValueError(name)
        dest = folder/name
        dest.parent.mkdir(exist_ok=True)
        dest.write_bytes(src.read_bytes())

if __name__ == '__main__':
    export(Path(sys.argv[1]))
