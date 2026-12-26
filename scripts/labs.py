"""Offline library operations. Use from a reviewed, pinned checkout."""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __package__:
    from .trust import screen
else:
    from trust import screen
    sys.path.insert(1, str(ROOT))
from orchestration.retrieval import scores


def read():
    return json.loads((ROOT / 'catalog.json').read_text())


def words(s):
    return set(re.findall('[a-z0-9]+', unicodedata.normalize('NFKD', s.casefold()).encode('ascii','ignore').decode()))


def select(query, catalog, platform=None):
    """Keyword match for other entries; first-party skills use only the measured
    BM25 score (orchestration.retrieval), so the CLI and find_skills agree.
    2026-12-14, batch 11: the extra title and area keyword bonus let a shared
    word ("tela", "call") outrank BM25; removed after holdout8 was written,
    chosen on dev and holdout3, checked on holdout6 to holdout8."""
    # Explicit catalog aliases are addresses, like a slash command. Preserve
    # BM25 ordering for free text, department routing and all other requests.
    exact = query.strip().casefold()
    for item in catalog:
        aliases = item.get('commands', []) + item.get('specializations', [])
        if any(exact == label.casefold() for label in aliases):
            if item['status'] != 'Deprecated' and (not platform or platform.casefold() in item['platform'].casefold()):
                return [item]
    tokens = words(query)
    relevance = scores(query) if tokens else {}
    def rank(e):
        if e['category'] == 'skills' and e['path'] == f"skills/{e['name']}/SKILL.md":
            return relevance.get(e['name'], 0)
        name = words(e['name']+' '+e.get('title','')+' '+e.get('area',''))
        body = words(' '.join(e['description'].values()))
        return 10*len(name & tokens) + len(tokens & body)
    candidates = [e for e in catalog if (not platform or platform.casefold() in e['platform'].casefold())
                  and (not tokens or rank(e)) and e['status'] != 'Deprecated']
    return sorted(candidates, key=lambda e: (-rank(e), e['name']))


def verified(e):
    p = ROOT / e['path']
    if p.resolve() != p or not p.is_relative_to(ROOT) or '..' in p.parts:
        raise ValueError('Untrusted path')
    data = p.read_bytes()
    if hashlib.sha256(data).hexdigest() != e['sha256']:
        raise ValueError('Integrity failure')
    if e["category"]=="skills":
        screen(e,data)
    return data


def managed(e):
    name = e['name']
    if not re.fullmatch('[a-z0-9_-]+', name):
        raise ValueError('Invalid name')
    expected = {'agents': f'agents/{name}.toml', 'skills': f'skills/{name}/SKILL.md'}
    if expected.get(e['category']) != e['path'] or e['dependencies'] not in ([], ['Guard']):
        raise ValueError('Review manually')
    return Path(e['path'])


def change(home, e, action, apply):
    rel = managed(e)
    target = home / rel
    backup = home / 'history' / e['name']
    for p in (target, backup):
        if p.absolute() != p.resolve():
            raise ValueError('Refusing redirected path')
    source = verified(e)
    print(action, e['name'], e['version'], target, 'write local file only', e['dependencies'])
    if action == 'verify':
        if target.read_bytes() != source:
            raise ValueError('Installed version differs')
        return
    if not apply:
        return
    if action == 'install' and target.exists():
        raise FileExistsError('Use update to back up an existing version')
    if action == 'restore':
        versions = sorted(backup.glob('*.bak'))
        if not versions or versions[-1].is_symlink():
            raise ValueError('No safe previous version')
        source = versions[-1].read_bytes()
        if hashlib.sha256(source).hexdigest() != versions[-1].stem.split('-')[-1]:
            raise ValueError('Damaged backup')
    if target.exists():
        old = target.read_bytes()
        backup.mkdir(parents=True, exist_ok=True)
        with (backup / f'{time.time_ns()}-{hashlib.sha256(old).hexdigest()}.bak').open('xb') as f:
            f.write(old)
    elif action in ('remove','update'):
        raise FileNotFoundError(target)
    if action == 'remove':
        target.unlink()
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as f:
        f.write(source)
    os.replace(f.name, target)


def package(folder, catalog):
    """Create a standalone Codex marketplace without executing third-party code."""
    folder.mkdir(parents=True, exist_ok=False)
    plugin = folder/'plugins/elonext-labs'
    for e in catalog:
        if e['category']=='skills' and e['path'].startswith('skills/'):
            out = plugin/managed(e)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(verified(e))
    manifest = plugin/'.codex-plugin/plugin.json'
    manifest.parent.mkdir()
    manifest.write_bytes(verified(next(e for e in catalog if e['name']=='elonext-labs')))
    shutil.copyfile(ROOT/'LICENSE', plugin/'LICENSE')
    index = folder/'.agents/plugins/marketplace.json'
    index.parent.mkdir(parents=True)
    index.write_text(json.dumps(dict(name='elonext-local', interface={'displayName':'EloNext'},
        plugins=[dict(name='elonext-labs',source=dict(source='local',path='./plugins/elonext-labs'),
                      policy=dict(installation='AVAILABLE',authentication='ON_INSTALL'),category='Productivity')])))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('action', choices='search areas departments route show compose install update verify remove restore package'.split())
    p.add_argument('args',nargs='*')
    p.add_argument('--platform')
    p.add_argument('--department', help='limit search to one department id (see: departments)')
    p.add_argument('--home', type=Path, default=Path.home()/'.elonext')
    p.add_argument('--apply',action='store_true')
    opts=p.parse_args()
    entries=read()
    names={e['name']:e for e in entries}
    if opts.action=='areas':
        print(*sorted({e.get('area',e['category']) for e in entries}),sep='\n')
        return
    if opts.action=='departments':
        from orchestration.departments import summary
        for row in summary():
            print(f"{row['id']:<14}{row['skills']:>3} skills {row['agents']} agentes  {row['name']}")
        return
    if opts.action=='route':
        from orchestration.departments import route
        print(json.dumps(route(' '.join(opts.args)),ensure_ascii=False,indent=2))
        return
    if opts.action=='search':
        found=select(' '.join(opts.args),entries,opts.platform)
        if opts.department:
            found=[e for e in found if e.get('department')==opts.department]
        for e in found:
            print(e['name'], e['platform'], e['description']['pt'])
        return
    if not opts.args:
        p.error('Specify a name or package destination')
    if opts.action=='package':
        if len(opts.args)!=1:
            p.error('One destination required')
        print('Local Codex marketplace, EloNext skills only. No dependencies executed.')
        if opts.apply:
            package(Path(opts.args[0]),entries)
        return
    for name in dict.fromkeys(opts.args):
        if name not in names:
            p.error('Unknown resource')
        e=names[name]
        if opts.platform and opts.platform.casefold() not in e['platform'].casefold():
            p.error('Incompatible platform')
        if opts.action=='show':
            print(json.dumps(e,ensure_ascii=False,indent=2))
        elif opts.action=='compose':
            managed(e)
            print('---',name,'---',verified(e).decode(),sep='\n')
        else:
            change(opts.home.expanduser().absolute(),e,opts.action,opts.apply)


if __name__=='__main__':
    main()
