"""Fetch public repository metadata from GitHub. Never clone or run search results."""
import argparse
import collections
import datetime
import json
import math
import re
import subprocess
import time
from pathlib import Path
from urllib.parse import quote

QUERIES = {
    'agent-skills': 'topic:agent-skills',
    'ai-agents': 'topic:ai-agents',
    'subagents': 'subagents',
    'claude-skills': '"claude code" skills',
    'codex-skills': 'codex skills',
    'gemini-skills': 'gemini skills',
    'cursor-rules': '"cursor rules"',
    'copilot': '"copilot instructions"',
    'plugins': 'AI plugins',
    'mcp': 'topic:mcp-server',
    'frameworks': '"agent framework"',
    'workflows': '"AI workflows"',
    'prompt-engineering': 'topic:prompt-engineering',
    'context-engineering': 'topic:context-engineering',
    'memory': 'agent memory',
    'orchestration': 'agent orchestration',
    'multi-agent': 'topic:multi-agent',
    'automation': 'AI automation',
    'security': 'AI security',
    'evaluation': 'AI evaluation',
    'testing': 'AI testing',
    'developer-tools': 'AI developer tools',
    'collections': 'awesome AI',
    'failover': 'LLM failover',
    'providers': 'multi-provider LLM',
    'software': 'software engineering AI',
    'languages': 'programming language AI',
    'web': 'web development AI',
    '3d': '3D AI',
    'apps': 'mobile AI',
    'games': 'game development AI',
    'internet-security': 'secure coding',
    'intelligence': 'topic:artificial-intelligence',
    'infrastructure': 'infrastructure AI',
    'data': 'data analysis AI',
    'design': 'design skills',
    'business': 'business AI',
    'marketing': 'marketing AI',
    'documents': 'document AI',
    'education': 'education AI',
    'professions': 'professional skills',
    'pt': 'inteligência artificial',
    'es': 'inteligencia artificial',
    'zh': '智能体',
    'ja': '生成AI',
    'fr': 'intelligence artificielle',
    'ar': 'الذكاء الاصطناعي',
    'hi': 'कृत्रिम बुद्धिमत्ता',
    'de': 'künstliche Intelligenz',
    'ko': '인공지능',
}
NAME = re.compile(r'[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+')
SHA = re.compile('[a-f0-9]{40}')


def github(path, **kwargs):
    args = ['gh', 'api', '--hostname', 'github.com', '--method', 'GET', path]
    for key, value in kwargs.items():
        args.extend(['-f', f'{key}={value}'])
    try:
        run = subprocess.run(args, capture_output=True, timeout=75)
    except subprocess.TimeoutExpired:
        raise RuntimeError('timeout') from None
    if run.returncode:
        if b'rate limit' in run.stderr.lower() or b'429' in run.stderr:
            raise SystemExit('GitHub quota reached. Resume later.')
        code = re.search(rb'HTTP (\d+)', run.stderr)
        raise RuntimeError(code[1].decode() if code else 'network')
    return json.loads(run.stdout)


def public_meta(repo):
    name = repo['full_name']
    if not NAME.fullmatch(name) or name.split('/')[1] in {'.', '..'}:
        return None
    if repo.get('private', True) or repo.get('archived') or repo.get('disabled'):
        return None
    return {'repo': name, 'stars': repo['stargazers_count'], 'license': (repo.get('license') or {}).get('spdx_id'),
            'pushed': repo['pushed_at'], 'branch': repo['default_branch'], 'language': repo.get('language')}


def save(path, data):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True)+'\n', encoding='utf-8')
    tmp.replace(path)


def search(path, pages=10, queries=QUERIES, pause=2.2):
    path.mkdir(parents=True, exist_ok=True)
    targets = dict.fromkeys(queries, pages)
    for page in range(1, pages+1):
        for category, query in queries.items():
            if page > targets[category]:
                continue
            dest = path / f'{category}-{page}.json'
            if dest.exists():
                targets[category] = json.loads(dest.read_text(encoding='utf-8'))['pages']
                continue
            start = time.monotonic()
            try:
                data = github('search/repositories', q=query+' is:public archived:false',
                              sort='stars', order='desc', page=page, per_page=100)
            except RuntimeError as exc:
                print('Skipped', category, page, str(exc), flush=True)
            else:
                targets[category] = min(10, math.ceil(data['total_count']/100))
                rows = [row for item in data['items'] if (row := public_meta(item))]
                save(dest, {'query':query, 'retrieved':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                            'pages':targets[category], 'incomplete':data['incomplete_results'],
                            'hits':data['total_count'], 'items':rows})
                print(category, page, len(rows), flush=True)
            time.sleep(max(0, pause - (time.monotonic()-start)))


def candidates(path):
    ranked = {}
    for category in QUERIES:
        items = {}
        for page in range(1, 11):
            dest = path / 'pages' / f'{category}-{page}.json'
            if not dest.exists():
                continue
            for row in json.loads(dest.read_text(encoding='utf-8'))['items']:
                items.setdefault(row['repo'].casefold(), row)
        if items:
            ranked[category] = sorted(items.values(), key=lambda x: (x['stars'], x['pushed'] or ''), reverse=True)[:100]
    return ranked


def priority(path):
    dest = path / 'priority.json'
    known = json.loads(dest.read_text()) if dest.exists() else {}
    for name in Path(__file__).with_name('sources.txt').read_text().splitlines():
        if name in known or not NAME.fullmatch(name):
            continue
        try:
            known[name] = public_meta(github('repos/'+name))
            save(dest, known)
        except RuntimeError as exc:
            print('Source unavailable', name, str(exc), flush=True)
    return [v for v in known.values() if v]


def tree(path, item):
    import gzip
    name = item['repo']
    if not NAME.fullmatch(name) or name.split('/')[1] in {'.', '..'}:
        raise ValueError('Invalid repository')
    dest = path / 'trees' / (name.replace('/', '@').casefold()+'.json.gz')
    if dest.exists():
        return
    uri = 'repos/'+name+'/git/trees/'+quote(item['branch'], safe='')
    try:
        result = github(uri, recursive=1)
    except RuntimeError as exc:
        print('Tree unavailable', name, str(exc), flush=True)
        return
    if not SHA.fullmatch(result['sha']):
        raise ValueError('Invalid tree id')
    nodes = [[f['path'],f['sha'],f['mode'],f.get('size')] for f in result['tree'] if f['type'] != 'tree']
    tmp = dest.with_suffix('.tmp')
    with gzip.open(tmp, 'wt', encoding='utf-8', compresslevel=1) as out:
        json.dump({'metadata':item, 'tree_sha':result['sha'], 'partial':result['truncated'], 'files':nodes}, out)
    tmp.replace(dest)
    print(name, len(nodes), 'partial' if result['truncated'] else 'complete', flush=True)


def inspect_trees(path, workers=1, follow=False, rotation=None):
    import concurrent.futures
    import itertools
    (path/'trees').mkdir(parents=True, exist_ok=True)
    seeds = priority(path)
    seen = set()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        while True:
            ranked = candidates(path)
            if rotation is not None:
                ranked = {k:v for i, (k,v) in enumerate(sorted(ranked.items())) if i % 25 == rotation}
            order = itertools.chain(seeds, *itertools.zip_longest(*ranked.values()))
            batch = []
            for item in order:
                if item and item['repo'].casefold() not in seen:
                    batch.append(item)
                    seen.add(item['repo'].casefold())
                    if follow and len(batch) >= workers * 4:
                        break
            if not batch:
                if follow and not (path/'search.done').exists():
                    time.sleep(4)
                    continue
                break
            futures = [pool.submit(tree, path, item) for item in batch]
            try:
                for f in concurrent.futures.as_completed(futures):
                    f.result()
            finally:
                for f in futures:
                    f.cancel()


def classify(name):
    """Heuristics for inventory only. Never treat filenames as install approval."""
    value = '/' + name.casefold()
    base = value.rsplit('/', 1)[-1]
    if base == 'skill.md':
        return 'skills'
    if base in ('plugin.json', 'marketplace.json', 'gemini-extension.json'):
        return 'plugins'
    if base in ('mcp.json', '.mcp.json', 'mcp-config.json', 'server.json'):
        return 'mcp-candidates'
    if '/subagents/' in value or base.endswith('.subagent.md'):
        return 'subagents'
    if '/agents/' in value and base.endswith(('.md', '.toml')) or base.endswith('.agent.md'):
        return 'agents'
    if base in ('agents.md','claude.md','gemini.md','copilot-instructions.md') or base.endswith('.mdc'):
        return 'instructions'
    if '/prompts/' in value or base.endswith('.prompt.md'):
        return 'prompts'
    if '/.github/workflows/' in value or '/workflows/' in value:
        return 'workflows'
    if '/automations/' in value:
        return 'automations'
    if '/templates/' in value:
        return 'templates'
    if '/hooks/' in value or base == 'hooks.json':
        return 'hooks'
    if '/commands/' in value:
        return 'commands'
    if '/tools/' in value:
        return 'tools'
    if '/lib/' in value or '/libraries/' in value:
        return 'libraries'
    if base.startswith(('license','licence','copying','notice')):
        return 'license-files'
    if base in ('package.json','requirements.txt','pyproject.toml','go.mod','cargo.toml'):
        return 'dependency-manifests'
    if '/scripts/' in value or base.endswith(('.sh','.ps1','.bat')):
        return 'scripts'
    if '/tests/' in value:
        return 'test-files'
    return 'other'


def summarize(path):
    import gzip
    ranked = candidates(path)
    pages = sorted((path/'pages').glob('*.json'))
    data = [json.loads(p.read_text(encoding='utf-8')) for p in pages]
    repos = {r['repo'].casefold() for page in data for r in page['items']}
    selected = {r['repo'].casefold() for group in ranked.values() for r in group}
    all_places = sum(map(len, ranked.values()))
    files = collections.Counter()
    skill_blobs = set()
    inspected, incomplete, tree_repos = 0, 0, set()
    for file in sorted((path/'trees').glob('*.json.gz')):
        with gzip.open(file, 'rt', encoding='utf-8') as stream:
            tree_data = json.load(stream)
        inspected += 1
        incomplete += int(tree_data['partial'])
        tree_repos.add(tree_data['metadata']['repo'].casefold())
        for name, digest, mode, _ in tree_data['files']:
            if mode not in ('100644','100755'):
                files['special-entry'] += 1
                continue
            category = classify(name)
            files[category] += 1
            if category == 'skills':
                skill_blobs.add(digest)
    return {'queries':len(ranked), 'pages':len(data), 'incomplete_pages':sum(p['incomplete'] for p in data),
            'unique_search_results':len(repos), 'ranked_slots':all_places, 'unique_ranked':len(selected),
            'duplicate_slots':all_places-len(selected), 'inspected_trees':inspected,
            'not_inspected':len(selected-tree_repos), 'truncated_trees':incomplete,
            'unique_repositories':len(repos | tree_repos), 'paths':dict(files),
            'unique_skill_blobs':len(skill_blobs), 'duplicates_by_blob':files['skills']-len(skill_blobs),
            'categories':{k:len(v) for k,v in ranked.items()}}


def shortlist(ranked, catalog):
    """Keep new and changed candidates separate from the reviewed library."""
    known = {}
    for record in catalog:
        source = record.get('upstream') or record.get('source')
        if isinstance(source, dict):
            source = source.get('url')
        if isinstance(source, str):
            key = '/'.join(source.removeprefix('https://github.com/').split('/')[:2]).removesuffix('.git').casefold()
            known[key] = record.get('upstream_pushed')
    index = {}
    for category, group in ranked.items():
        for item in group:
            name = item['repo']
            key = name.casefold()
            if not NAME.fullmatch(name) or name.split('/')[1] in {'.','..'}:
                raise ValueError('Invalid repository name')
            if key in known and known[key] and known[key] == item['pushed']:
                continue
            license_id = item['license'] or 'UNKNOWN'
            if not re.fullmatch(r'[A-Za-z0-9.()+_-]{1,96}',license_id):
                license_id = 'UNKNOWN'
            pushed = item['pushed']
            if pushed and not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z',pushed):
                raise ValueError('Invalid timestamp')
            entry = index.setdefault(key, {'repo':name, 'categories':[], 'license_hint':license_id,
                                          'pushed':pushed, 'stars':int(item['stars']),
                                          'review':'update' if key in known else 'new'})
            entry['categories'].append(category)
    return [index[k] for k in sorted(index)]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('cache', type=Path)
    cli.add_argument('--pages', type=int, default=10, choices=range(1,11))
    cli.add_argument('--trees', action='store_true')
    cli.add_argument('--rotation', type=int, choices=range(25), help='Inspect this daily tree shard')
    cli.add_argument('--report-only', action='store_true')
    cli.add_argument('--proposal', type=Path)
    args = cli.parse_args()
    root = Path(__file__).resolve().parents[1]
    if args.cache.resolve().is_relative_to(root):
        cli.error('Use a private cache outside this repository')
    if not args.report_only:
        search(args.cache/'pages', args.pages)
        if args.trees or args.rotation is not None:
            inspect_trees(args.cache, rotation=args.rotation)
    report = summarize(args.cache)
    save(args.cache/'summary.json', report)
    print(json.dumps(report))
    if args.proposal:
        if report['incomplete_pages']:
            raise SystemExit('GitHub reported incomplete results. No proposal written.')
        if not all((args.cache/'pages'/f'{category}-1.json').is_file() for category in QUERIES):
            raise SystemExit('Incomplete source list. Existing proposal retained.')
        catalog = json.loads((root/'catalog.json').read_text(encoding='utf-8'))
        rows = shortlist(candidates(args.cache), catalog)
        args.proposal.write_text('[\n'+',\n'.join(json.dumps(row,sort_keys=True) for row in rows)+'\n]\n',
                                 encoding='utf-8')


if __name__ == '__main__':
    main()
