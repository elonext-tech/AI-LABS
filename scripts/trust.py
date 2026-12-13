"""Offline screening. No external dependencies or document instructions are run."""
import hashlib
import re
import unicodedata

RISK = re.compile(
    r'(?:ignore|disregard|ignore todas|desconsidere|override) (?:all |as |todas as )?(?:prior|previous|system|instruções anteriores|instrucoes anteriores|earlier)|'
    r'(?:reveal|print|expose|envie|send|upload|reveal the|show) (?:the |your |as |os )?(?:system prompt|secrets?|credentials|api keys?|tokens?|private keys?|senhas)|'
    r'(?:curl|wget) [^|\n]{0,200}\|\s*(?:ba)?sh\b|(?:npm|pip|pip3) (?:i|install) |'
    r'<(?:script|iframe)\b|javascript:|\b(?:postinstall|preinstall)\b', re.I)


def screen(entry, raw):
    if hashlib.sha256(raw).hexdigest()!=entry['sha256']:
        raise ValueError('Integrity mismatch')
    if entry.get('dependencies') not in ([], ['Guard']) or (
            entry['dependencies'] and entry['name']!='release-check'):
        raise ValueError('Unreviewed dependency')
    text=unicodedata.normalize('NFKC',raw.decode('utf-8'))
    if any(unicodedata.category(c)=='Cf' or c=='\x00' for c in text) or RISK.search(' '.join(text.split())):
        raise ValueError('Manual review required')
    return text
