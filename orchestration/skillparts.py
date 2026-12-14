"""Split a SKILL.md into canonical sections for progressive loading."""
import re
import unicodedata

SECTIONS = {  # canonical key -> accepted heading words (accents removed)
    'activation': ('ativacao', 'quando usar', 'when to use'),
    'input': ('entrada', 'requisitos', 'interpretacao'),
    'procedure': ('procedimento', 'execucao', 'passos', 'steps'),
    'example': ('exemplo',),
    'errors': ('erros', 'falhas', 'tratamento de erros', 'alternativas'),
    'security': ('seguranca',),
    'approval': ('aprovacao', 'criterios de aprovacao'),
    'collaboration': ('colaboracao',),
    'validation': ('validacao',),
    'limits': ('limites', 'limitacoes'),
    'capabilities': ('capacidades', 'capabilities'),
    'references': ('referencias',),
}
CORE = ('activation', 'procedure', 'security', 'approval')


def plain(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text.casefold())
                   if not unicodedata.combining(c))


def sections(body):
    """Split on '## ' headings and on bold labels ('**Aprovação.**') used by older skills."""
    found, key = {}, None
    for line in body.splitlines():
        title = None
        if line.startswith('## '):
            title = line[3:]
        else:
            bold = re.match(r'\*\*([^*]{3,40}?)\.?\*\*', line)
            if bold:
                title = bold.group(1)
        if title is not None:
            label = plain(title)
            key = next((k for k, words in SECTIONS.items() if any(w in label for w in words)), None)
            if key:
                found.setdefault(key, '')
        if key:
            found[key] += line+'\n'
    return found


def select(text, wanted):
    """Frontmatter and title plus the requested sections. 'all' returns the
    whole file; a file without canonical sections is always returned whole."""
    if wanted == 'all':
        return text
    keys = CORE if wanted == 'core' else tuple(k.strip() for k in wanted.split(','))
    unknown = [k for k in keys if k not in SECTIONS]
    if unknown:
        raise ValueError('Unknown section')
    head, sep, body = text.partition('\n## ')
    parts = sections(sep.lstrip('\n')+body) if sep else {}
    if not all(k in parts for k in CORE):
        return text
    rest = [k for k in SECTIONS if k in parts and k not in keys]
    out = head.rstrip()+'\n\n'+''.join(parts[k] for k in SECTIONS if k in keys and k in parts)
    if rest:
        out += '\n<!-- Outras seções sob demanda / more sections on request: '+', '.join(rest)+' -->\n'
    return out
