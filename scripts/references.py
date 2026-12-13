"""Read manifests from local bare or no-checkout Git clones. Never execute them."""
import collections
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {'cursor/plugins':'Cursor','openai/plugins':'Codex',
           'anthropics/claude-plugins-official':'Claude Code',
           'anthropics/knowledge-work-plugins':'Claude Code',
           'wshobson/agents':'Claude Code','alirezarezvani/claude-skills':'Claude Code',
           'mohitagw15856/pm-claude-skills':'Claude Code','microsoft/skills':'Agent Skills',
           'jeremylongshore/tons-of-skills-marketplace':'Claude Code',
           'davepoon/buildwithclaude':'Claude Code','ccplugins/awesome-claude-code-plugins':'Claude Code'}
FORMATS = {'.cursor-plugin':'Cursor','.codex-plugin':'Codex','.claude-plugin':'Claude Code'}
EXCLUDE = re.compile(r'exploit|malware|phish|payload|pentest|offensive|bypass|hacking|red.team|weapon|nsfw|jailbreak|fixture|example|template|sample|credential|inject|osint|vuln|reconnaissance|ransom|(^|/)(tests?|demo|vendor|node_modules)/',re.I)
TOPICS = {
    'Dados e pesquisa':'data|sql|analytics|research|metrics|excel|survey|database|warehouse',
    'Design e mídia':'figma|illustrat|typography|creative|animation|design|image|figma|video|photo|render|animation|audio|canvas|adobe|graphics',
    'Cloud e infraestrutura':'ci-cd|datadog|sentry|vercel|netlify|grafana|serverless|kube|nginx|digitalocean|devops|terraform|hosting|container|cloud|azure|aws|infra|docker|deploy|kubernetes|devops|gcp',
    'Produto e negócios':'product|growth|sales|market|customer|strategy|pricing|startup|business|finance|brand|pm-',
    'Engenharia':'code|git|api|test|debug|web|app-|frontend|backend|python|android|react|typescript|ios|developer|programming',
    'Comunicação e escrita':'messaging|article|newsletter|email|chat|slack|write|writing|mail|document|meeting|content|blog|social|copywriting|teams|zoom'}
def generate(folder):
    rows = []
    names, blobs = set(), set()
    for repo, default in SOURCES.items():
        directory = folder / repo
        def git(*args):
            return subprocess.check_output(['git','-C',str(directory),*args])
        if git('remote','get-url','origin').decode().strip().removesuffix('.git') != 'https://github.com/'+repo:
            raise ValueError(repo)
        rev = git('rev-parse','HEAD').decode().strip()
        for line in git('ls-tree','-r',rev).decode().splitlines():
            meta, path = line.split('\t',1)
            mode, _, digest = meta.split()
            if mode!='100644' or digest in blobs or EXCLUDE.search(path) or not re.fullmatch('[a-zA-Z0-9._/-]+',path):
                continue
            f = Path(path)
            if f.name=='plugin.json' and f.parent.name in FORMATS:
                kind, platform = 'plugins', FORMATS[f.parent.name]
                try:
                    manifest = json.loads(git('cat-file','blob',digest))
                    name = manifest.get('name','')
                    body = str(manifest.get('description',''))
                except (ValueError,AttributeError):
                    continue
            elif f.name=='SKILL.md':
                body=git('cat-file','blob',digest).decode('utf8','replace').strip()
                if not body.startswith('---') or not re.search('(?m)^description:',body[:4000]):
                    continue
                kind, platform, name = 'skills', default, f.parent.name
                if '/.codex/' in '/'+path:
                    platform='Codex'
            else:
                continue
            if not isinstance(name,str) or not re.fullmatch('[A-Za-z0-9][A-Za-z0-9_. -]{1,95}',name) or EXCLUDE.search(name):
                continue
            if EXCLUDE.search(body[:450]) or '..' in f.parts:
                continue
            key=(kind,platform,name.lower())
            if key in names:
                continue
            names.add(key)
            blobs.add(digest)
            topic=next((k for text in (name,body[:240]) for k,v in TOPICS.items()
                        if re.search(v,text,re.I)),'Outras integrações')
            rows.append([name,kind,platform,topic,repo,rev,path])
    return rows

if __name__=='__main__':
    if sys.argv[1]=='build':
        rows=generate(Path(sys.argv[2]))
        (ROOT/'discovery/references.json').write_text('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n]\n')
        print(collections.Counter((r[2],r[1]) for r in rows))
    else:
        for row in json.loads((ROOT/'discovery/references.json').read_text()):
            if all(term.casefold() in ' '.join(row[:5]).casefold() for term in sys.argv[1:]):
                print(*row[:4],f'https://github.com/{row[4]}/blob/{row[5]}/{row[6]}')
