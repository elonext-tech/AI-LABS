"""Structural audit of first-party skills, scored with scripts/review.py.

Every point carries the evidence that earned it. Points that need an
independent reviewer or a live-model run are only granted when a record for
them exists in docs/skills/evidence.json; the script never awards them itself.
The result measures structure, coverage and selection, not model quality.
"""
import argparse
import datetime
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT/'scripts'))
from review import WEIGHTS, score  # noqa: E402
from trust import screen  # noqa: E402
from orchestration.skillparts import CORE, plain, sections  # noqa: E402

CASES = ROOT/'orchestration'/'skill_cases.json'
EVIDENCE = ROOT/'docs'/'skills'/'evidence.json'
NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
OFFICIAL = re.compile(r'https://(?:[\w-]+\.)*(?:w3\.org|cmu\.edu|developer\.mozilla\.org|web\.dev|owasp\.org|'
                      r'developer\.android\.com|source\.android\.com|support\.google\.com|'
                      r'firebase\.google\.com|cloud\.google\.com|developers\.google\.com|'
                      r'developers\.cloudflare\.com|threejs\.org|gsap\.com|docs\.github\.com|'
                      r'github\.com/(?:KhronosGroup|google|mrdoob|pmndrs|ocrmypdf|tesseract-ocr|ossf|github)|'
                      r'github\.khronos\.org|registry\.khronos\.org|khronos\.org|gpuweb\.github\.io|'
                      r'webrtc\.org|datatracker\.ietf\.org|rfc-editor\.org|www\.rfc-editor\.org|'
                      r'playwright\.dev|react\.dev|nextjs\.org|semver\.org|keepachangelog\.com|'
                      r'slsa\.dev|cyclonedx\.org|spdx\.dev|osv\.dev|openssf\.org|endoflife\.date|'
                      r'nodejs\.org|python\.org|docs\.python\.org|postgresql\.org|sqlite\.org|'
                      r'mongodb\.com|debezium\.io|testcontainers\.com|github\.com/pgvector|docs\.djangoproject\.com|'
                      r'docs\.sqlalchemy\.org|opensearch\.org|docs\.citusdata\.com|vitess\.io|patroni\.readthedocs\.io|'
                      r'docs\.timescale\.com|docs\.tigerdata\.com|microservices\.io|dev\.mysql\.com|'
                      r'gov\.uk|m3\.material\.io|help\.figma\.com|designtokens\.org|html\.spec\.whatwg\.org|'
                      r'lottie\.github\.io|dotlottie\.io|gltf-transform\.dev|'
                      r'docs\.flutter\.dev|capacitorjs\.com|first\.org|cisa\.gov|sigstore\.dev|zaproxy\.org|'
                      r'docs\.unity3d\.com|docs\.unity\.com|learn\.unity\.com|docs\.godotengine\.org|dev\.epicgames\.com|docs\.phaser\.io|pixijs\.com|docs\.rs/bevy|'
                      r'developer\.valvesoftware\.com|partner\.steamgames\.com|gameaccessibilityguidelines\.com|globalratings\.com|'
                      r'docs\.livekit\.io|mediasoup\.org|ffmpeg\.org|xmpp\.org|itu\.int|github\.com/coturn|'
                      r'developer\.hashicorp\.com|opentofu\.org|letsencrypt\.org|argo-cd\.readthedocs\.io|opengitops\.dev|ubuntu\.com|'
                      r'reactnative\.dev|developer\.apple\.com|schema\.org|ogp\.me|'
                      r'modelcontextprotocol\.io|agentskills\.io|docs\.anthropic\.com|'
                      r'platform\.openai\.com|developers\.openai\.com|ai\.google\.dev|'
                      r'learn\.microsoft\.com|nngroup\.com|gov\.br|anpd\.gov\.br|'
                      r'creativecommons\.org|opensource\.org|unicode\.org|fonts\.google\.com|'
                      r'docs\.docker\.com|git-scm\.com|cheatsheetseries\.owasp\.org|'
                      r'csswg\.org|drafts\.csswg\.org|html\.spec\.whatwg\.org|whatwg\.org|'
                      r'webaudio\.github\.io|wicg\.github\.io|chromium\.org|webkit\.org|'
                      r'mozilla\.org|libreoffice\.org|support\.microsoft\.com|'
                      r'pymupdf\.readthedocs\.io|pypdf\.readthedocs\.io|'
                      r'stripe\.com/docs|docs\.stripe\.com|json-schema\.org|spec\.openapis\.org|'
                      r'openapis\.org|cloudevents\.io|opentelemetry\.io|developer\.chrome\.com|nist\.gov|'
                      r'reproducible-builds\.org|sre\.google|reactjs\.org|kotlinlang\.org|android-developers\.googleblog\.com|'
                      r'huggingface\.co|platform\.claude\.com|anthropic\.com/engineering|arxiv\.org|github\.com/open-telemetry|'
                      r'mlflow\.org|scikit-learn\.org|'
                      r'martinfowler\.com|refactoring\.com|adr\.github\.io|c4model\.com|builder\.aws\.com|clig\.dev|'
                      r'no-color\.org|typescriptlang\.org|mypy\.readthedocs\.io|import-linter\.readthedocs\.io|archunit\.org|'
                      r'docs\.semgrep\.dev|eslint\.org|docs\.astral\.sh|api-extractor\.com|go\.dev|clang\.llvm\.org|'
                      r'google\.aip\.dev|iso\.org|cucumber\.io|github\.com/sverweij|'
                      r'vite\.dev|stylelint\.io|tus\.io|github\.com/GoogleChrome|github\.com/browserslist|'
                      r'kubernetes\.io|12factor\.net|protobuf\.dev|grpc\.io|buf\.build|graphql\.org|github\.com/graphql|'
                      r'standardwebhooks\.com|kafka\.apache\.org|redis\.io|aws\.amazon\.com|docs\.aws\.amazon\.com|'
                      r'pcisecuritystandards\.org|brendangregg\.com|github\.com/brettwooldridge|grafana\.com/docs|'
                      r'spiffe\.io|samnewman\.io|'
                      r'docs\.n8n\.io|airflow\.apache\.org|docs\.temporal\.io|docs\.celeryq\.dev|shellcheck\.net|gnu\.org|'
                      r'docs\.slack\.dev|just\.systems|omg\.org|docs\.npmjs\.com|'
                      r'docs\.pact\.io|hypothesis\.readthedocs\.io|fast-check\.dev|stryker-mutator\.io|factoryboy\.readthedocs\.io|'
                      r'schemathesis\.readthedocs\.io|istqb\.org|coverage\.readthedocs\.io|vitest\.dev|istanbul\.js\.org|'
                      r'principlesofchaos\.org|wiremock\.org|mswjs\.io|dora\.dev|'
                      r'scrumguides\.org|kanbanguides\.org|prokanban\.org|pmi\.org|openfeature\.dev|'
                      r'atlassian\.com/team-playbook|prosci\.com|rework\.withgoogle\.com|'
                      r'nbme\.org|vanderbilt\.edu|aacu\.org|educationendowmentfoundation\.org\.uk|ies\.ed\.gov|'
                      r'udlguidelines\.cast\.org|cast\.org|docs\.moodle\.org|github\.com/adlnet|github\.com/AICC|adlnet\.gov|'
                      r'1edtech\.org|imsglobal\.org|solaresearch\.org|studentprivacy\.ed\.gov|pblworks\.org|'
                      r'academicintegrity\.org|unesco\.org|opm\.gov|kirkpatrickpartners\.com|'
                      r'ftc\.gov|conar\.org\.br|facebook\.com/business|styleguide\.mailchimp\.com|sebrae\.com\.br|iso\.org|strategyzer\.com|balancedscorecard\.org|asq\.org|bain\.com|netpromotersystem\.com|pandas\.pydata\.org|docs\.scipy\.org|statsmodels\.org|aapor\.org|jupyter\.org|jupyterlab\.readthedocs\.io|code\.claude\.com|reuse\.software|agilealliance\.org|nowpublishers\.com|cfc\.org\.br|cpc\.org\.br|ifrs\.org|fgc\.org\.br|febraban\.org\.br)\S*')
PROVIDER_SPECIFIC = re.compile(r'\b(?:TodoWrite|apply_patch|Bash tool|Read tool|Edit tool|'
                               r'\$ARGUMENTS|allowed-tools)\b')
TOKEN = re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|'
                   r'sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{35}')


def frontmatter(text):
    """Strict reader for the Agent Skills subset used here (no YAML library)."""
    if not text.startswith('---\n'):
        raise ValueError('missing frontmatter')
    head, _, body = text[4:].partition('\n---\n')
    meta, current = {}, None
    for line in head.splitlines():
        if not line.strip():
            continue
        if line.startswith('  ') and current == 'metadata':
            key, _, value = line.strip().partition(':')
            meta['metadata'][key.strip()] = unquote(value.strip())
            continue
        key, sep, value = line.partition(':')
        if not sep or line[0] == ' ':
            raise ValueError('unsupported frontmatter line')
        current = key.strip()
        meta[current] = {} if current == 'metadata' and not value.strip() else unquote(value.strip())
    return meta, body


def unquote(value):
    if len(value) > 1 and value[0] == value[-1] and value[0] in '"\'':
        return json.loads(value) if value[0] == '"' else value[1:-1]
    return value


def spec_errors(name, meta):
    errors = []
    if meta.get('name') != name or not NAME.fullmatch(name) or len(name) > 64:
        errors.append('name')
    if not 1 <= len(meta.get('description', '')) <= 1024:
        errors.append('description')
    if 'compatibility' in meta and not 1 <= len(meta['compatibility']) <= 500:
        errors.append('compatibility')
    if 'metadata' in meta and not (isinstance(meta['metadata'], dict) and
                                   all(isinstance(v, str) for v in meta['metadata'].values())):
        errors.append('metadata')
    unknown = set(meta) - {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
    return errors + sorted('field:'+k for k in unknown)


def collaborators(section):
    return sorted(set(re.findall(r'`([a-z0-9-]+)`', section or '')))


def cycles(graph):
    state, loops = {}, []
    def visit(node, path):
        state[node] = 1
        for nxt in graph.get(node, ()):
            if state.get(nxt) == 1:
                loops.append(path[path.index(nxt):]+[nxt] if nxt in path else [node, nxt])
            elif nxt in graph and not state.get(nxt):
                visit(nxt, path+[nxt])
        state[node] = 2
    for node in sorted(graph):
        if not state.get(node):
            visit(node, [node])
    return loops


def coverage(text, concepts):
    low = text.casefold()
    hits = [c[0] for c in concepts if any(alt.casefold() in low for alt in c)]
    return hits


def selection(name, queries):
    from orchestration.retrieval import rank
    found = []
    for query, accepted in queries:
        rows = rank(query, method='bm25')[:3]
        found.append(name in rows)
    return found


def audit(today=None):
    today = today or datetime.date.today()
    catalog = json.loads((ROOT/'catalog.json').read_text('utf-8'))
    own = {e['name']: e for e in catalog if e['category'] == 'skills'
           and e['path'] == f"skills/{e['name']}/SKILL.md"}
    cases = json.loads(CASES.read_text('utf-8'))['skills']
    extra = json.loads(EVIDENCE.read_text('utf-8')) if EVIDENCE.exists() else {}
    changelog = (ROOT/'CHANGELOG.md').read_text('utf-8')
    research = ROOT/'docs'/'skills'/'research.md'
    research = research.read_text('utf-8') if research.exists() else ''
    graph, reports = {}, {}
    for name, entry in sorted(own.items()):
        raw = (ROOT/entry['path']).read_bytes()
        text = raw.decode('utf-8')
        try:
            screen(entry, raw)
            screened = True
        except ValueError:
            screened = False
        meta, body = frontmatter(text)
        parts = sections(body)
        graph[name] = collaborators(parts.get('collaboration'))
        case = cases.get(name, dict(queries=[], concepts=[]))
        reports[name] = dict(entry=entry, text=text, meta=meta, parts=parts,
                             spec=spec_errors(name, meta), screened=screened,
                             hits=coverage(text, case['concepts']), concepts=len(case['concepts']),
                             selected=selection(name, case['queries']),
                             extra=extra.get(name, {}))
    loops = cycles(graph)
    unknown = {n: [c for c in graph[n] if c not in own or c == n] for n in graph}
    results = {}
    for name, r in reports.items():
        record = rate(name, r, changelog, research, today)
        points, label = score(record)
        results[name] = dict(points=points, label=label, record=record,
                             chars=len(r['text']),
                             core_chars=sum(len(r['parts'].get(k, '')) for k in CORE),
                             spec=r['spec'], collaborators=graph[name],
                             unknown_collaborators=unknown[name],
                             concept_hits=f"{len(r['hits'])}/{r['concepts']}",
                             selection=f"{sum(r['selected'])}/{len(r['selected'])}")
    return dict(skills=results, cycles=loops, total=len(results))


def item(points, evidence):
    return dict(points=points, evidence=evidence or 'nenhum elemento encontrado')


def rate(name, r, changelog, research, today):
    text, parts, low, meta = r['text'], r['parts'], plain(r['text']), r['meta']
    extra = r['extra']
    reviewed = extra.get('independent_review')  # dict(reviewer, date, notes) written by a person
    found = lambda pattern, where=low: re.search(pattern, where) is not None

    sec, ev = 0, []
    for label, ok in [('secao Seguranca', 'security' in parts),
                      ('permissoes', found(r'permiss|privilegi|autoriza')),
                      ('dados privados', found(r'privad|segredo|credencia|dados pessoais|sigil')),
                      ('validacao de entrada/saida', found(r'(valid|confira|verifique)\w*[^.\n]{0,40}(entrada|input|saida|output|resposta|payload)')),
                      ('acao destrutiva/rollback', found(r'destrutiv|rollback|revers|revert|backup|restaur'))]:
        if ok:
            sec += 4
            ev.append(label)
    if reviewed and reviewed.get('security'):
        sec += 5
        ev.append('revisao independente: '+reviewed['reviewer'])
    security = item(sec, ', '.join(ev))

    steps = len(re.findall(r'(?m)^\d+\. ', parts.get('procedure', '')))
    code = found(r'```|`[^`\n]{6,}`', parts.get('example', ''))
    hits, total = len(r['hits']), r['concepts'] or 1
    tech, ev = 0, []
    tech += 4 if steps >= 5 else 2 if steps >= 3 else 0
    ev.append(f'{steps} passos numerados')
    if 'example' in parts:
        tech += 4 if code else 2
        ev.append('exemplo com codigo/comando' if code else 'exemplo sem codigo')
    if 'errors' in parts:
        tech += 4
        ev.append('secao de erros')
    tech += 4 if hits/total >= .75 else 2 if hits/total >= .5 else 0
    ev.append(f'conceitos {hits}/{r["concepts"]}')
    if reviewed and reviewed.get('technical'):
        tech += 4
        ev.append('revisao tecnica independente: '+reviewed['reviewer'])
    technical = item(tech, ', '.join(ev))

    val = low[low.find('## valida'):] if '## valida' in low else ''
    sel = r['selected']
    tests, ev = 0, []
    if val and found(r'sucesso|passa|aprovad', val) and found(r'falh|reprov|recus', val):
        tests += 5
        ev.append('validacao com caso de sucesso e de falha')
    if sel:
        tests += 5 if all(sel) else 2 if sum(sel)*2 >= len(sel) else 0
        ev.append(f'selecao BM25 top-3 {sum(sel)}/{len(sel)} consultas')
    live = extra.get('live_benchmark')
    if live:
        tests += 5
        ev.append('benchmark com modelo real: '+live['report'])
    tests = item(tests, ', '.join(ev))

    comp, ev = 0, []
    if not r['spec']:
        comp += 4
        ev.append('frontmatter valido na especificacao Agent Skills')
    if not PROVIDER_SPECIFIC.search(text):
        comp += 3
        ev.append('sem ferramenta exclusiva de um provedor')
    if extra.get('client_tests'):
        comp += 3
        ev.append('carregado em cliente: '+', '.join(extra['client_tests']))
    compatibility = item(comp, ', '.join(ev))

    act = parts.get('activation', '')
    docs, ev = 0, []
    both = found(r'use quando|use para|quando usar', plain(act)) and found(r'nao use|evite|quando nao', plain(act))
    docs += 4 if both else 2 if act else 0
    ev.append('ativacao com uso e nao uso' if both else 'ativacao parcial' if act else 'sem secao de ativacao')
    if 'input' in parts:
        docs += 3
        ev.append('secao de entrada/requisitos')
    desc = r['entry']['description']
    if len(meta.get('description', '')) >= 80 and len(desc.get('en', '')) >= 40 and desc.get('pt'):
        docs += 3
        ev.append('descricoes pt/en especificas')
    docs = item(docs, ', '.join(ev))

    m = meta.get('metadata', {}) if isinstance(meta.get('metadata'), dict) else {}
    maint, ev = 0, []
    version = m.get('version') or r['entry'].get('version')
    if version:
        maint += 2
        ev.append('versao '+version)
    date = None
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', m.get('reviewed', '')):
        date = datetime.date.fromisoformat(m['reviewed'])
        maint += 2
        ev.append('revisado em '+m['reviewed'])
    if re.search(r'`?'+re.escape(name)+r'`?', changelog):
        maint += 3
        ev.append('citada no CHANGELOG')
    if date and (today-date).days <= 365:
        maint += 3
        ev.append('revisao com menos de 1 ano')
    maintenance = item(maint, ', '.join(ev))

    links = sorted(set(OFFICIAL.findall(text)))
    pop, ev = 0, []
    pop += 3 if len(links) >= 2 else 1 if links else 0
    ev.append(f'{len(links)} referencias oficiais')
    if re.search(r'`'+re.escape(name)+r'`', research):
        pop += 2
        ev.append('comparada em docs/skills/research.md')
    popularity = item(pop, ', '.join(ev))

    size = len(text)
    core = sum(len(parts.get(k, '')) for k in CORE)
    perf, ev = 0, []
    perf += 3 if size <= 6500 else 1 if size <= 9000 else 0
    ev.append(f'{size} caracteres')
    if core and core <= 3500:
        perf += 2
        ev.append(f'nucleo {core} caracteres')
    performance = item(perf, ', '.join(ev))

    privacy = not TOKEN.search(text) and not re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', text.replace('noreply@', ''))
    entry = r['entry']
    return dict(security=security, technical=technical, tests=tests, compatibility=compatibility,
                docs=docs, maintenance=maintenance, popularity=popularity, performance=performance,
                security_ok=r['screened'], privacy_ok=privacy,
                license_ok=entry['license'] == 'MIT' and entry['author'] == 'EloNext')


def table(report):
    rows = ['| Skill | Nota | Classe | Seg | Téc | Testes | Compat | Docs | Manut | Ref | Desemp | Conceitos | Seleção | Caracteres |',
            '|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|']
    for name, r in report['skills'].items():
        p = {k: r['record'][k]['points'] for k in WEIGHTS}
        rows.append(f"| `{name}` | {r['points'] if r['points'] is not None else '—'} | {r['label']} | "
                    + ' | '.join(str(p[k]) for k in WEIGHTS)
                    + f" | {r['concept_hits']} | {r['selection']} | {r['chars']} |")
    return '\n'.join(rows)


def distribution(report):
    counts = {}
    for r in report['skills'].values():
        counts[r['label']] = counts.get(r['label'], 0)+1
    return {k: counts.get(k, 0) for k in ('Elite', 'Professional', 'Approved', 'Experimental', 'Rejected')}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--json', type=Path, help='write the full report')
    p.add_argument('--date', help='evaluation date (YYYY-MM-DD), for reproducible output')
    p.add_argument('--strict', action='store_true', help='fail on spec, collaboration or cycle errors')
    args = p.parse_args()
    today = datetime.date.fromisoformat(args.date) if args.date else None
    report = audit(today)
    slim = dict(total=report['total'], cycles=report['cycles'], distribution=distribution(report),
                skills={n: {k: v for k, v in r.items()} for n, r in report['skills'].items()})
    if args.json:
        args.json.write_text(json.dumps(slim, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
    print(table(report))
    print(json.dumps(slim['distribution']), 'cycles:', report['cycles'])
    bad = {n: r['spec']+r['unknown_collaborators'] for n, r in report['skills'].items()
           if r['spec'] or r['unknown_collaborators']}
    if args.strict and (bad or report['cycles']):
        print('errors:', bad)
        sys.exit(1)


if __name__ == '__main__':
    main()
