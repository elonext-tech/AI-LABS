"""Local concept matching. No network, model download or untrusted skill execution."""
from collections import Counter
import json
import math
import re
import unicodedata

from .policies import BASE

GROUPS = (
    'webrtc videoconferencia chamada videoconference rtc',
    'accessibility acessibilidade a11y screenreader contraste',
    'responsive responsivo responsividade breakpoint responsiva',
    'threejs three 3d tridimensional',
    'shader shaders glsl fragment',
    'android apk gradle',
    'pdf ocr digitalizado escaneado',
    'spreadsheet planilha excel xlsx',
    'regression regressao',
    'typography tipografia fontes',
    'handoff transferencia transicao',
    'firebase firestore',
    'performance desempenho latencia',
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


def rank(query, concepts=True):
    q = vector(query, concepts)
    results = []
    for item in json.loads((BASE/'catalog.json').read_text(encoding='utf-8')):
        name = item['name']
        if item['category'] != 'skills' or item['path'] != f'skills/{name}/SKILL.md':
            continue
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
