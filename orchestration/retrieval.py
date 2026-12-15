"""Local concept matching. No network, model download or untrusted skill execution."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
import math
import re
import unicodedata

from .policies import BASE, skills

GROUPS = (
    'webrtc videoconferencia chamada videoconference rtc',
    'accessibility acessibilidade a11y screenreader contraste',
    'responsive responsivo responsividade breakpoint responsiva tablet tablets navbar',
    'threejs three 3d tridimensional',
    'shader shaders glsl fragment',
    'android apk gradle',
    'pdf ocr digitalizado escaneado',
    'spreadsheet planilha excel xlsx',
    'regression regressao',
    'typography tipografia fontes',
    'handoff transferencia transicao',
    'firebase firestore',
    'performance desempenho latencia lento lentidao slow demora demorado',
    'payment pagamento pagamentos pagou pagar pago cobranca cobrado cobrar checkout',
    'authorization autorizacao permissao permissoes papel papeis rbac',
    'webhook webhooks callback callbacks parceiro parceiros',
)
ALIASES = {word: group.split()[0] for group in GROUPS for word in group.split()}


def vector(text, concepts=True):
    words = re.findall('[a-z0-9]+', unicodedata.normalize('NFKD', text.lower())
                       .encode('ascii', 'ignore').decode())
    counts = Counter(w for w in words if len(w) > 2 or w == '3d')
    if concepts:
        for word in list(counts):
            if word in ALIASES:
                counts['@' + ALIASES[word]] += 4
    length = math.sqrt(sum(n*n for n in counts.values())) or 1
    return {w: n/length for w, n in counts.items()}


def score(query, doc):
    return sum(n * doc.get(w, 0) for w, n in query.items())


def _catalog():
    raw = (BASE/'catalog.json').read_bytes()
    return raw, sha256(raw).hexdigest()


def _entries(raw):
    for item in json.loads(raw.decode('utf-8')):
        name = item['name']
        if item['category'] == 'skills' and item['path'] == f'skills/{name}/SKILL.md':
            yield item


def stems(text):
    """Bilingual light stemming: 'testes', 'tests' and 'teste' share 'test'."""
    words = re.findall('[a-z0-9]+', unicodedata.normalize('NFKD', text.lower())
                       .encode('ascii', 'ignore').decode())
    out = []
    for word in words:
        if len(word) < 3 and word != '3d':
            continue
        stem = word[:-1] if len(word) > 3 and word.endswith('s') else word
        stem = stem[:-1] if len(stem) > 3 and stem[-1] in 'aeo' else stem
        out.append(stem[:7])
        if word in ALIASES:
            out.append('@' + ALIASES[word])
    return out


HANDOFF = re.compile(r'\s*(?:Não use|Nao use|Do not use|Don\'t use)\b.*$', re.I | re.S)


def handoff(description):
    """Drop the trailing 'Não use … (other-skill)' clause of a description."""
    return HANDOFF.sub('', description)


def own_text(body):
    """Skill text minus the parts that point to *other* skills: legacy scope
    notes ('> ...'), 'Não use …' lines and the '## Colaboração' section.
    The standardized '## Capacidades e verificação' section (phase 7.0) is
    skipped too: the same boilerplate in every skill flattened the IDF of
    real topic words such as API, navegador and tentativas.
    Indexing them would rank a skill for the work it explicitly hands off."""
    out, skip = [], False
    for line in body.splitlines():
        stripped = line.lstrip()
        if stripped.startswith('## '):
            skip = stripped[3:].strip().lower() in ('colaboração', 'colaboracao', 'collaboration',
                                                    'capacidades e verificação', 'capabilities and verification')
        if skip or stripped.startswith('>') or HANDOFF.match(stripped):
            continue
        out.append(line)
    return '\n'.join(out)


@lru_cache(maxsize=2)
def _index(digest):
    """Hash-verified skill names, descriptions and procedure text (BM25 fields)."""
    raw, current = _catalog()
    if current != digest:
        raise RuntimeError('Catalog changed during indexing')
    items = list(_entries(raw))
    bodies = skills([item['name'] for item in items])
    docs = []
    for item in items:
        name = item['name']
        head = ' '.join((name.replace('-', ' '),) * 2 + (handoff(item['description']['pt']),
                                                       handoff(item['description']['en'])))
        body = own_text(bodies[name])
        docs.append((name, Counter(stems(head)), Counter(stems(body))))
    frequency = Counter(term for _, head, body in docs for term in set(head) | set(body))
    size = len(docs)
    idf = {t: math.log(1 + (size - n + 0.5) / (n + 0.5)) for t, n in frequency.items()}
    lengths = [sum(body.values()) for _, _, body in docs]
    average = sum(lengths) / max(1, size)
    return docs, idf, lengths, average


def export_index():
    """Inverted BM25 index for the static portal: term -> [[doc, weight]].
    Summing a query's term weights reproduces _bm25 exactly."""
    docs, idf, lengths, average = _index(_catalog()[1])
    terms = {}
    for i, ((_, head, body), length) in enumerate(zip(docs, lengths)):
        for term in sorted(set(head) | set(body)):
            weight = 3 * idf[term] if head[term] else 0.0
            n = body[term]
            if n:
                weight += idf[term] * n * 2.2 / (n + 1.2 * (0.25 + 0.75 * length / average))
            terms.setdefault(term, []).append([i, round(weight, 4)])
    return dict(names=[name for name, _, _ in docs], aliases=ALIASES,
                terms=dict(sorted(terms.items())))


def scores(query):
    """BM25 score per first-party skill with a positive match."""
    return {name: value for value, name in _bm25_pairs(query)}


def _bm25(query):
    return [name for _, name in _bm25_pairs(query)]


def _bm25_pairs(query):
    docs, idf, lengths, average = _index(_catalog()[1])
    terms = set(stems(query))
    results = []
    for (name, head, body), length in zip(docs, lengths):
        value = 0.0
        for term in terms:
            weight = idf.get(term, 0)
            if head[term]:
                value += 3 * weight
            n = body[term]
            if n:
                value += weight * n * 2.2 / (n + 1.2 * (0.25 + 0.75 * length / average))
        if value > 0:
            results.append((value, name))
    return sorted(results, key=lambda x: (-x[0], x[1]))


def rank(query, concepts=True, method=None, department=None):
    """method: 'literal', 'concepts' (name and description only) or 'bm25' (default).
    department: keep only skills of one department id (orchestration/departments.json)."""
    if department is not None:
        members = {item['name'] for item in _entries(_catalog()[0]) if item.get('department') == department}
        if not members:
            raise ValueError('Unknown or empty department')
        return [name for name in rank(query, concepts, method) if name in members]
    method = method or ('bm25' if concepts else 'literal')
    if method == 'bm25':
        return _bm25(query)
    concepts = method == 'concepts'
    q = vector(query, concepts)
    results = []
    for item in _entries(_catalog()[0]):
        name = item['name']
        desc = item['description']
        value = max(score(q, vector(text, concepts)) for text in
                    (name, desc['pt'], desc['en']))
        if value:
            results.append((value, name))
    return [name for _, name in sorted(results, key=lambda x: (-x[0], x[1]))]


def recall(entries, query):
    q = vector(query)
    matches = [(score(q, entry['vector']), i) for i, entry in enumerate(entries)]
    return [entries[i]['text'] for s, i in sorted(matches, reverse=True) if s > 0]


def advise(state):
    """Return a suggestion without mutating the locked plan."""
    status = state['status']
    if status == 'waiting' and state.get('resume_at'):
        return 'Provedor em pausa por limite de uso. Executar run de novo após resume_at'
    if status == 'waiting':
        return 'Revisar disponibilidade e orçamento antes de retomar'
    if status == 'failed-tests':
        return 'Inspecionar o teste que falhou e revisar a alteração'
    if status == 'proposal':
        return 'Pedir uma revisão independente da proposta'
    if status == 'reviewed':
        return 'Comparar a revisão com os critérios antes de aplicar'
    if status == 'staged':
        return 'Executar os testes do projeto e registrar evidências'
    return state['next_action']
