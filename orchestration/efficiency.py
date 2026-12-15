"""Efficiency engine (program 9.2) on top of the central functions.

It decides how much of the library, the repository and the model a task needs,
and records what was actually spent:

resources(query)        complexity tier, model tier, skill and subagent limits, test scope
context_pack(query)     core text of the selected skills only, with its size against naive loading
RepoMap                 file map cached by Git blob hash, so unchanged files are never read twice
ResultCache             reuse a check result while the working tree fingerprint is unchanged
resume_text(brief)      provider-neutral continuation text from TaskStore.handoff()
Metrics                 local JSON lines: time, success, attempts, characters, tokens and cost

Everything is local and deterministic. Nothing here calls a model, a paid service
or the network. Token numbers are estimates (characters / 4) unless a provider
reported them; a cost is recorded only when a provider reported it.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import subprocess
import time

from .central import Budget, _outside_git, load_cores
from .departments import registry
from .orchestrator import plan
from .policies import BASE
from .retrieval import rank, stems

CHARS_PER_TOKEN = 4
TIERS = {
    'simple': dict(model='small', max_skills=1, subagents=0, tests='none',
                   tokens=4000, seconds=120),
    'standard': dict(model='medium', max_skills=2, subagents=0, tests='targeted',
                     tokens=16000, seconds=900),
    'complex': dict(model='large', max_skills=3, subagents=2, tests='full',
                    tokens=48000, seconds=3600),
}


def estimate_tokens(text_or_chars):
    chars = text_or_chars if isinstance(text_or_chars, int) else len(text_or_chars)
    return math.ceil(chars/CHARS_PER_TOKEN)


CREDENTIALS = re.compile(r'\b(api keys?|chaves? de api|chaves?|keys|secrets?|segredos?|credenciais|credentials?|'
                         r'senhas?|passwords?|(?<!design )tokens?(?! de design)|vazad[ao]s?|leak(ed)?)\b')


def tier_of(p):
    """Complexity tier from an orchestrator plan: questions and reviews are simple,
    a single-department delivery is standard, research, testing, sensitive data,
    broad scope or several departments are complex."""
    if p.get('credentials'):
        return 'complex'
    if p['level'] <= 1:
        return 'simple'
    if p['level'] == 2 and not p.get('human_review'):
        return 'standard'
    return 'complex'


def resources(query):
    """Smallest resource envelope for a task. Paid calls stay disabled (usd=0)
    until a person sets a spending limit."""
    p = plan(query)
    from .orchestrator import normalize
    if CREDENTIALS.search(normalize(query)) and p['departments']:
        # Credentials are never routine: full tests and a recorded human review.
        p = dict(p, credentials=True, human_review=sorted(set(p.get('human_review', [])) | {'credentials'}))
    name = tier_of(p)
    t = TIERS[name]
    # Global ranking, not the per-department picks of plan(): it contained an
    # accepted skill more often on the labeled queries, on the splits used to
    # choose it and on the later holdouts (measurements in the private log).
    skills = rank(query)[:t['max_skills']] if p['departments'] else []
    profiles = [x['id'] for team in p['teams'].values() for x in team['profiles']][:t['subagents']]
    return dict(tier=name, level=p['level'], departments=p['departments'], model=t['model'],
                skills=skills, subagents=profiles, tests=t['tests'],
                human_review=p.get('human_review', []),
                budget=dict(tokens=t['tokens'], usd=0.0, seconds=t['seconds']),
                note=p.get('note', ''))


def budget_for(envelope, usd=0.0):
    """Budget for one task; usd stays 0 unless a person approves spending."""
    b = envelope['budget']
    return Budget(tokens=b['tokens'], usd=usd, seconds=b['seconds'])


def _skill_text(name):
    return (BASE/'skills'/name/'SKILL.md').read_text('utf-8')


def context_pack(query):
    """Core sections of the selected skills, and how much smaller it is than
    loading the full skills, the whole department or the whole library."""
    env = resources(query)
    cores = load_cores(env['skills']) if env['skills'] else {}
    chars = sum(len(v) for v in cores.values())
    full = sum(len(_skill_text(n)) for n in env['skills'])
    dep = env['departments'][0] if env['departments'] else None
    dep_chars = sum(len(_skill_text(n)) for n in registry()[dep]['skills']) if dep else 0
    return dict(resources=env, cores=cores, chars=chars, tokens_estimate=estimate_tokens(chars),
                baseline=dict(selected_full=full, department_full=dep_chars,
                              library_full=library_chars()))


_LIBRARY = None


def library_chars():
    global _LIBRARY
    if _LIBRARY is None:
        _LIBRARY = sum(len(p.read_text('utf-8')) for p in (BASE/'skills').glob('*/SKILL.md'))
    return _LIBRARY


# Repository map ---------------------------------------------------------------

SYMBOL = re.compile(r'^\s*(?:export\s+)?(?:async\s+)?(?:def|class|function)\s+([A-Za-z_]\w*)'
                    r'|^\s*(?:export\s+)?(?:const|let)\s+([A-Za-z_]\w*)\s*=\s*(?:async\s*)?\(', re.M)
TEXT = {'.py', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.md', '.json', '.html', '.css',
        '.toml', '.yml', '.yaml', '.sh', '.kt', '.java', '.swift', '.rules'}


def _git(repo, *args):
    return subprocess.run(['git', '-C', str(repo), *args], capture_output=True, check=True).stdout


def summarize(path, data):
    """Size, lines, first heading and declared symbols of one file."""
    if Path(path).suffix.lower() not in TEXT or b'\0' in data[:4096]:
        return dict(bytes=len(data), binary=True)
    text = data.decode('utf-8', 'replace')
    head = next((line.strip('# ').strip() for line in text.splitlines() if line.strip()), '')[:120]
    names = [a or b for a, b in SYMBOL.findall(text)][:40]
    return dict(bytes=len(data), lines=text.count('\n') + 1, head=head, symbols=names)


class RepoMap:
    """Map of tracked files keyed by Git blob hash. Only new or changed blobs are
    read; the cache lives outside every repository."""

    def __init__(self, repo, cache_dir):
        self.repo = Path(repo).resolve()
        cache = Path(cache_dir).resolve()
        _outside_git(cache)
        cache.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.cache_file = cache/'blobs.json'

    def build(self):
        cache = json.loads(self.cache_file.read_text('utf-8')) if self.cache_file.exists() else {}
        files, read, reused = {}, 0, 0
        for entry in _git(self.repo, 'ls-files', '-s', '-z').split(b'\0'):
            if not entry:
                continue
            meta, path = entry.decode('utf-8', 'replace').split('\t', 1)
            mode, blob = meta.split()[:2]
            if mode == '160000':
                continue
            # A blob may appear both as source code and as an opaque asset.
            # Include the classification in the cache key.
            key = f'{blob}:{"text" if Path(path).suffix.lower() in TEXT else "opaque"}'
            if key not in cache:
                cache[key] = summarize(path, _git(self.repo, 'cat-file', 'blob', blob))
                read += 1
            else:
                reused += 1
            files[path] = dict(blob=blob, **cache[key])
        live = {f'{f["blob"]}:{"text" if Path(path).suffix.lower() in TEXT else "opaque"}'
                for path, f in files.items()}
        cache = {k: v for k, v in cache.items() if k in live}
        tmp = self.cache_file.with_suffix('.tmp')
        tmp.write_text(json.dumps(cache, ensure_ascii=False), 'utf-8')
        os.replace(tmp, self.cache_file)
        self.files = files
        return dict(files=len(files), read=read, reused=reused,
                    bytes=sum(f['bytes'] for f in files.values()))

    def relevant(self, query, limit=10):
        """Files whose path, heading or symbols share stems with the task."""
        terms = set(stems(query))
        scored = []
        for path, f in self.files.items():
            words = set(stems(' '.join([path.replace('/', ' ').replace('_', ' ').replace('-', ' '),
                                        f.get('head', ''), ' '.join(f.get('symbols', []))])))
            hit = len(terms & words)
            if hit:
                scored.append((-hit, f['bytes'], path))
        return [p for _, _, p in sorted(scored)[:limit]]


def fingerprint(repo):
    """Fingerprint Git-visible inputs in a quiescent checkout.

    Include non-ignored untracked file contents, not only their paths. Do not
    dereference symlinks. Ignored inputs, environment, external dependencies
    and the check implementation must be unchanged for cache reuse; callers
    must run a fresh check when those inputs can affect its result.
    """
    root = Path(repo).resolve()
    h = hashlib.sha256(b'elonext-result-cache-v2\0')
    # A cached result must belong to the same checkout and commit.
    index = _git(root, 'ls-files', '-s', '-z')
    # A superproject diff cannot distinguish two edits inside a dirty submodule.
    # Refuse caching submodule repositories rather than return a false pass.
    if any(entry.startswith(b'160000 ') for entry in index.split(b'\0')):
        raise ValueError('Submodules require fresh checks; result caching is disabled')
    for chunk in (os.fsencode(root), _git(root, 'rev-parse', 'HEAD'),
                  index,
                  _git(root, 'diff', '--no-ext-diff', '--no-textconv',
                       '--ignore-submodules=none', '--binary', 'HEAD')):
        h.update(hashlib.sha256(chunk).digest())
    untracked = _git(root, 'ls-files', '--others', '--exclude-standard', '-z')
    for name in untracked.split(b'\0'):
        if not name:
            continue
        path = root / os.fsdecode(name)
        if not path.parent.resolve().is_relative_to(root):
            raise ValueError('Untracked path escapes the checkout')
        mode = path.lstat().st_mode
        digest = hashlib.sha256()
        if stat.S_ISLNK(mode):
            digest.update(os.fsencode(os.readlink(path)))
        elif stat.S_ISREG(mode):
            with path.open('rb') as file:
                for chunk in iter(lambda: file.read(1024 * 1024), b''):
                    digest.update(chunk)
        else:
            raise ValueError('Unsupported untracked file; run a fresh check')
        h.update(hashlib.sha256(name).digest())
        h.update(stat.S_IMODE(mode).to_bytes(4, 'big'))
        h.update(stat.S_IFMT(mode).to_bytes(4, 'big'))
        h.update(digest.digest())
    return h.hexdigest()


class ResultCache:
    """Earlier results of named checks, reused only for the same fingerprint."""

    def __init__(self, cache_dir):
        cache = Path(cache_dir).resolve()
        _outside_git(cache)
        cache.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.file = cache/'results.json'

    def _load(self):
        return json.loads(self.file.read_text('utf-8')) if self.file.exists() else {}

    def get(self, check, fp):
        hit = self._load().get(check)
        return hit if hit and hit['fingerprint'] == fp else None

    def put(self, check, fp, passed, detail=''):
        if type(passed) is not bool:
            raise ValueError('Cached test result must be a boolean')
        data = self._load()
        data[check] = dict(fingerprint=fp, passed=passed, detail=str(detail)[:2000], at=time.time())
        tmp = self.file.with_suffix('.tmp')
        tmp.write_text(json.dumps(data, ensure_ascii=False), 'utf-8')
        os.replace(tmp, self.file)


def resume_text(brief):
    """Plain-text continuation for Claude, Codex, Gemini or a person, from
    TaskStore.handoff(). Skill names only: the next AI loads cores on demand."""
    lines = [f"Tarefa {brief['id']}: {brief['objective']}",
             f"Estado: {brief.get('state', '')}. Próxima ação: {brief.get('next_action', '')}"]
    for key, label in (('done', 'Feito'), ('pending', 'Pendente'), ('errors', 'Erros'),
                       ('criteria', 'Critérios'), ('files', 'Arquivos autorizados'), ('skills', 'Skills')):
        if brief.get(key):
            lines.append(f"{label}: " + '; '.join(brief[key]))
    for e in brief.get('evidence', []):
        lines.append(f"Evidência ({e['kind']}): {e['detail']} {e.get('result', '')}".rstrip())
    lines.append(brief['rules'])
    return '\n'.join(lines)


# Metrics ----------------------------------------------------------------------

class Metrics:
    """Append-only JSON lines outside Git. tokens and usd are None unless a
    provider reported them; estimates are kept apart."""

    FIELDS = ('task', 'tier', 'agent', 'seconds', 'success', 'attempts', 'chars',
              'tokens_estimate', 'tokens', 'usd', 'reused')

    def __init__(self, path):
        self.path = Path(path).resolve()
        _outside_git(self.path.parent)
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)

    def record(self, **row):
        unknown = set(row) - set(self.FIELDS)
        if unknown:
            raise ValueError(f'Unknown metric fields: {sorted(unknown)}')
        for key in ('success', 'reused'):
            if row.get(key) is not None and type(row[key]) is not bool:
                raise ValueError(f'{key} must be a boolean or absent')
        row = {k: row.get(k) for k in self.FIELDS} | dict(at=time.time())
        with self.path.open('a', encoding='utf-8') as f:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')

    def rows(self):
        if not self.path.exists():
            return []
        return [json.loads(x) for x in self.path.read_text('utf-8').splitlines() if x.strip()]

    def summary(self):
        out = {}
        for row in self.rows():
            out.setdefault(row['tier'] or 'unknown', []).append(row)
        report = {}
        for name, rows in out.items():
            secs = sorted(r['seconds'] for r in rows if r['seconds'] is not None)
            measured = [r['tokens'] for r in rows if r['tokens'] is not None]
            costs = [r['usd'] for r in rows if r['usd'] is not None]
            verified = [r['success'] for r in rows if type(r['success']) is bool]
            report[name] = dict(
                tasks=len(rows), success_measured=len(verified),
                success_rate=round(sum(verified)/len(verified), 3) if verified else None,
                seconds_median=secs[len(secs)//2] if secs else None,
                seconds_p95=secs[min(len(secs)-1, math.ceil(.95*len(secs))-1)] if secs else None,
                attempts_mean=round(sum(r['attempts'] or 0 for r in rows)/len(rows), 2),
                chars_mean=round(sum(r['chars'] or 0 for r in rows)/len(rows)),
                tokens_measured=len(measured), tokens_total=sum(measured) if measured else None,
                usd_measured=len(costs), usd_total=sum(costs) if costs else None,
                reused=sum(r['reused'] is True for r in rows))
        return report


if __name__ == '__main__':
    import sys
    if len(sys.argv) != 2:
        raise SystemExit('usage: python3 -m orchestration.efficiency "task description"')
    pack = context_pack(sys.argv[1])
    pack['cores'] = {k: len(v) for k, v in pack['cores'].items()}
    print(json.dumps(pack, ensure_ascii=False, indent=1))

