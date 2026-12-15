"""EloNext Testing Lab: one entry point for the reproducible suites and the team comparison.

python3 -m orchestration.lab list            suites and whether this machine can run them
python3 -m orchestration.lab run [names]     runs local suites and records real results
python3 -m orchestration.lab teams           compares the 7 configurations of the 8.0 brief
                                             on what can be measured without a model

Results go to the private records (orchestration/private.py), never to this repository.
Suites that need Docker, a browser, credentials or a paid model are reported as
not run, never as passed. Nothing here calls a model or the network.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time
import tomllib

from .departments import registry
from .orchestrator import plan
from .policies import BASE, skills as verified
from .skillparts import select

from .private import private_path

# Suite results are private engineering records (docs/governance.md, section 7).
RESULTS = private_path('lab', 'results.json')
PY = sys.executable
SUITES = {
    'unit': dict(cmd=[PY, '-m', 'unittest', 'discover', '-s', 'tests'], needs=[], timeout=900,
                 what='Testes unitários e de regressão de skills, agentes, busca, orquestrador e portal (estrutura).'),
    'guard': dict(cmd=[PY, 'scripts/guard.py', '--history'], needs=['git'], timeout=300,
                  what='Vazamento de segredos no índice e no histórico do Git.'),
    'catalog': dict(cmd=[PY, 'scripts/check.py'], needs=[], timeout=120,
                    what='Hashes do catálogo, links locais e índice Git.'),
    'skills-audit': dict(cmd=[PY, 'scripts/skillaudit.py', '--strict'], needs=[], timeout=600,
                         what='Auditoria 6.0 das 400 skills (teto 83).'),
    'agents-audit': dict(cmd=[PY, 'scripts/agentaudit.py'], needs=[], timeout=120,
                         what='Auditoria 8.0 dos 60 agentes (máximo automático 80).'),
    'mcp': dict(cmd=[PY, '-m', 'tests.runtime_integrations', '--mcp-only'], needs=['mcp'], timeout=300,
                what='Servidor MCP por stdio com o SDK oficial: ferramentas, validação de nomes e plan_task.'),
    'isolation': dict(cmd=[PY, '-m', 'tests.runtime_integrations'], needs=['mcp', 'docker'], timeout=900,
                      what='Validadores em contêiner sem rede, somente leitura (exige imagem revisada).'),
    'portal-browser': dict(cmd=[PY, 'tests/portal_browser.py'], needs=['chromium', 'playwright'], timeout=600,
                           serve=8086,
                           what='Portal no Chromium: navegação, busca, teclado e telas pequenas.'),
    'portal-firefox': dict(cmd=[PY, 'tests/portal_browser.py'], needs=['playwright', 'browser:firefox'], timeout=600,
                           serve=8086, env={'PORTAL_BROWSER': 'firefox'},
                           what='Mesma suíte do portal no Firefox (build do Playwright).'),
    'portal-webkit': dict(cmd=[PY, 'tests/portal_browser.py'], needs=['playwright', 'browser:webkit'], timeout=600,
                          serve=8086, env={'PORTAL_BROWSER': 'webkit'},
                          what='Mesma suíte do portal no WebKit, o motor do Safari (build do Playwright).'),
    'portal-devices': dict(cmd=[PY, 'tests/portal_devices.py'], needs=['playwright', 'browser:chromium', 'browser:webkit'],
                           timeout=600, serve=8086,
                           what='Portal em celulares e tablet emulados (Pixel 7, Galaxy S9+, iPhone 15, iPhone SE, iPad Mini); emulação, não aparelho real.'),
    'clients': dict(cmd=[PY, 'scripts/clients.py'], needs=['gemini', 'codex'], timeout=900,
                    what='Carregamento das skills em clientes reais sem credenciais: validador oficial Agent Skills, Gemini CLI e Codex CLI.'),
    'live-models': dict(cmd=None, needs=['credentials', 'budget'], timeout=1800,
                        what='Ensaio com modelos reais (benchmark --authorize-live-usd). Exige credenciais e orçamento aprovados.'),
}


def available(need):
    if need == 'git':
        return bool(shutil.which('git'))
    if need == 'docker':  # the binary alone is not enough: the daemon must answer
        try:
            return shutil.which('docker') is not None and subprocess.run(
                ['docker', 'info'], capture_output=True, timeout=15).returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            return False
    if need == 'mcp':
        import importlib.util
        return importlib.util.find_spec('mcp') is not None
    if need == 'playwright':
        import importlib.util
        return importlib.util.find_spec('playwright') is not None
    if need == 'chromium':
        return bool(os.environ.get('CHROMIUM_PATH') or shutil.which('chromium')) or available('browser:chromium')
    if need.startswith('browser:'):  # a Playwright browser build installed with `playwright install`
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as pw:
                return os.path.exists(getattr(pw, need.split(':')[1]).executable_path)
        except Exception:
            return False
    if need in ('gemini', 'codex'):
        return bool(os.environ.get(need.upper() + '_BIN') or shutil.which(need))
    if need == 'credentials':  # both CLIs of the benchmark, with keys set by the maintainer
        from .providers import available as provider
        return provider('codex') and provider('claude')
    if need == 'budget':  # explicit spending limit approved by the maintainer
        try:
            return float(os.environ.get('ELONEXT_LIVE_USD', '0')) > 0
        except ValueError:
            return False
    return False


def status():
    return {name: dict(what=s['what'], runnable=all(available(n) for n in s['needs']),
                       missing=[n for n in s['needs'] if not available(n)]) for name, s in SUITES.items()}


def run(names):
    out = {}
    for name in names:
        spec, st = SUITES[name], status()[name]
        if not st['runnable']:
            out[name] = dict(result='not run', reason='missing: ' + ', '.join(st['missing']))
            continue
        start = time.time()
        server = None
        cmd = spec['cmd'] or [PY, '-m', 'orchestration.benchmark', '--authorize-live-usd', os.environ['ELONEXT_LIVE_USD']]
        env = dict(os.environ, **spec.get('env', {}))
        if spec.get('serve'):  # local static server for the portal, stopped afterwards
            server = subprocess.Popen([PY, '-m', 'http.server', str(spec['serve']), '--bind', '127.0.0.1'],
                                      cwd=BASE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            import urllib.request
            for _ in range(40):  # wait until the server answers (slow runners need more than 1 s)
                try:
                    urllib.request.urlopen(f"http://127.0.0.1:{spec['serve']}/", timeout=2).close()
                    break
                except OSError:
                    time.sleep(0.5)
        try:
            proc = subprocess.run(cmd, cwd=BASE, capture_output=True, text=True, timeout=spec['timeout'], env=env)
            text, code = proc.stdout + proc.stderr, proc.returncode
        except subprocess.TimeoutExpired:
            text, code = '', 'timeout'
        finally:
            if server:
                server.terminate()
                server.wait(timeout=10)
        m = re.search(r'Ran (\d+) tests?', text)
        out[name] = dict(result='passed' if code == 0 else 'failed', exit=code,
                         seconds=round(time.time() - start, 1), tests=int(m.group(1)) if m else None,
                         command=' '.join(f'{k}={v}' for k, v in spec.get('env', {}).items()).strip() + (' ' if spec.get('env') else '')
                         + ' '.join(c.replace(PY, 'python3') for c in cmd))
        if os.environ.get('GITHUB_RUN_ID'):  # evidence: the public CI run that produced the result
            out[name]['evidence'] = '{}/{}/actions/runs/{}'.format(os.environ.get('GITHUB_SERVER_URL', 'https://github.com'),
                                                                 os.environ.get('GITHUB_REPOSITORY', ''), os.environ['GITHUB_RUN_ID'])
            out[name]['runner'] = os.environ.get('RUNNER_OS', '')
        if code != 0:  # where the suite stopped, then the end of its output
            where = [line.strip() for line in text.splitlines() if re.search(r'File ".*tests[/\\\\]', line)]
            out[name]['tail'] = '\n'.join(where[-3:]) + '\n' + text[-900:]
    return out


CONFIGS = (  # id, label, roles that each make one model call, temporary profiles, skills loaded
    ('A', 'IA sem skills', ['single'], 0, 0),
    ('B', 'IA com skills', ['single'], 0, 3),
    ('C', 'IA com skills e agente individual', ['agent'], 0, 3),
    ('D', 'Equipe de 3 agentes', ['planner', 'executor', 'auditor'], 0, 3),
    ('E', 'Equipe de 4 agentes', ['planner', 'executor', 'auditor'], 1, 3),
    ('F', 'Equipe de 5 agentes', ['planner', 'executor', 'auditor'], 2, 3),
    ('G', 'Sistema completo com orquestração dinâmica', None, None, None),
)


def _agent_chars(name):
    return len(tomllib.loads((BASE/'agents'/f'{name}.toml').read_text('utf-8'))['developer_instructions'])


def teams(cases):
    """Model calls and instruction context per configuration for the same tasks.
    Success rate, quality, time and cost need a live run and are reported as not measured."""
    core_cache = {}

    def cores(names):
        total = 0
        for n in names:
            if n not in core_cache:
                core_cache[n] = len(select(verified([n])[n], 'core'))
            total += core_cache[n]
        return total

    profile_chars = 400  # a temporary profile is a short duty line plus the task record
    rows = {cid: dict(label=label, calls=0, context_chars=0) for cid, label, *_ in CONFIGS}
    for query in cases:
        p = plan(query)
        primary = p.get('primary')
        if not primary:
            continue
        agents = registry()[primary]['agents']
        team = {r: a for a, r in agents.items()}
        dep_skills = p['skills'][primary][:3]
        for cid, _, roles, profiles, nskills in CONFIGS:
            if cid == 'G':
                calls = sum(len(t['agents']) + len(t['profiles']) for t in p['teams'].values())
                calls += 2 if len(p['teams']) > 1 else 0
                chars = 0
                for dep, t in p['teams'].items():
                    load = cores(p['skills'][dep])
                    chars += sum(_agent_chars(a) + load for a in t['agents'].values())
                    chars += len(t['profiles']) * (profile_chars + load)
            else:
                load = cores(dep_skills[:nskills])
                if roles == ['single']:
                    calls, chars = 1, load
                elif roles == ['agent']:
                    calls, chars = 1, _agent_chars(team['executor']) + load
                else:
                    calls = len(roles) + profiles
                    chars = sum(_agent_chars(team[r]) + load for r in roles) + profiles*(profile_chars + load)
            rows[cid]['calls'] += calls
            rows[cid]['context_chars'] += chars
    n = len(cases)
    for r in rows.values():
        r['calls_per_task'] = round(r.pop('calls')/n, 2)
        r['context_chars_per_task'] = round(r.pop('context_chars')/n)
        r['success_rate'] = r['quality'] = r['tokens'] = r['cost'] = r['time'] = 'não medido (exige execução com modelos)'
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('list')
    r = sub.add_parser('run')
    r.add_argument('names', nargs='*')
    r.add_argument('--write', action='store_true')
    r.add_argument('--notice', action='store_true', help='print each result as a GitHub Actions notice')
    t = sub.add_parser('teams')
    t.add_argument('--write', action='store_true')
    args = ap.parse_args()
    if args.cmd == 'list':
        print(json.dumps(status(), ensure_ascii=False, indent=1))
        return
    data = json.loads(RESULTS.read_text('utf-8')) if RESULTS.exists() else {}
    if args.cmd == 'run':
        names = args.names or [n for n in SUITES if n != 'unit']
        unknown = set(names) - set(SUITES)
        if unknown:
            ap.error(f'unknown suites: {sorted(unknown)}')
        result = run(names)
        print(json.dumps(result, ensure_ascii=False, indent=1))
        if args.notice:
            for key, value in result.items():
                value = {k: v for k, v in value.items() if k != 'tail'}
                print(f'::notice title=lab {key}::' + json.dumps(value, ensure_ascii=True).replace('%', '%25'))
                if result[key].get('tail'):
                    tail = result[key]['tail'].replace('%', '%25').replace('\r', '').replace('\n', '%0A')
                    print(f'::error title=lab {key} output::' + tail)
        data.setdefault('suites', {}).update(result)
        failed = any(v['result'] == 'failed' for v in result.values())
    else:
        cases = json.loads((BASE/'orchestration'/'plan_cases.json').read_text('utf-8'))
        result = teams([q for split in ('dev', 'holdout') for q, _, _ in cases[split]])
        print(json.dumps(result, ensure_ascii=False, indent=1))
        data['teams'] = result
        failed = False
    if args.write:
        data['date'] = datetime.date.today().isoformat()
        data['environment'] = dict(python=f'{sys.version_info.major}.{sys.version_info.minor}',
                                   platform=sys.platform)
        RESULTS.parent.mkdir(parents=True, exist_ok=True)
        RESULTS.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
