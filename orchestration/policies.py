"""Explicit file selection, trusted catalog lookup and deterministic routing."""
import hashlib
from scripts.trust import screen
import json
import math
import os
import re
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SECRET = re.compile(
    r'-----BEGIN [^\n]*PRIVATE KEY|gh[pousr]_[\w]{20,}|github_pat_[\w]{20,}|'
    r'AKIA[A-Z0-9]{16}|AIza[\w-]{35}|sk-[A-Za-z0-9_-]{16,}|'
    r'(?i:bearer\s+[\w.-]{8,}|(?:password|secret|api[_-]?key|access[_-]?token)["\x27]?\s*[:=]\s*\S+)'
    r'|[\w.+-]+@[\w.-]+\.\w{2,}')


def check(text):
    if SECRET.search(text) or '\x00' in text:
        raise ValueError('Blocked sensitive or binary data')
    return text


def git(root, *args):
    result = subprocess.run(['git', '-C', str(root), '-c', 'core.hooksPath=' + os.devnull,
                             *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            timeout=60, check=False)
    if result.returncode:
        raise RuntimeError('Git operation failed')
    return result.stdout.decode('utf-8').strip()


def safe_path(root, name):
    if not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*(/[A-Za-z0-9_-][A-Za-z0-9_.-]*)*', name):
        raise ValueError('Unsafe relative path')
    if re.search(r'(?i)(^|/)(credentials|id_rsa|google-services|secrets?)\b|\.(pem|key|jks|p12|env|sqlite)$', name):
        raise ValueError('Private path')
    path = root / name
    if path.resolve() != path or (path.exists() and not path.is_file()):
        raise ValueError('Unsafe target')
    return path


def read_files(root, names):
    result = {}
    for name in names:
        path = safe_path(root, name)
        if path.exists() and path.stat().st_size > 256000:
            raise ValueError('Use a smaller file scope')
        result[name] = check(path.read_text('utf-8')) if path.exists() else None
    return result


def fingerprint(files):
    return {k: hashlib.sha256(v.encode()).hexdigest() if v is not None else None
            for k, v in files.items()}


def skills(names):
    entries = json.loads((BASE/'catalog.json').read_text('utf-8'))
    selected = {}
    for name in names:
        item = next((e for e in entries if e['category'] == 'skills'
                     and e['path'].startswith('skills/') and name == e['name']), None)
        if not item:
            raise ValueError('Unknown skill')
        doc = (BASE/item['path']).resolve()
        if not doc.is_relative_to(BASE/'skills') or doc.name != 'SKILL.md':
            raise ValueError('Invalid skill path')
        if doc != BASE/'skills'/name/'SKILL.md':
            raise ValueError('Unexpected skill location')
        raw=doc.read_bytes()
        screen(item,raw)
        selected[item['name']] = raw.decode('utf-8')
    return selected


def positive(x):
    return type(x) in (float, int) and math.isfinite(x) and x > 0


def validate(config, providers):
    for key in ('timeout', 'max_attempts', 'max_chars'):
        if type(config[key]) is not int or config[key] <= 0:
            raise ValueError(key)
    if not positive(config['budget']) and config['budget'] != 0:
        raise ValueError('budget')
    sections = config.get('skill_sections', 'core')
    if not isinstance(sections, str) or not re.fullmatch(r'core|all|[a-z]+(?:,[a-z]+){0,10}', sections):
        raise ValueError('skill_sections')
    if not isinstance(config['routes'], dict):
        raise ValueError('routes')
    for name, options in config['routes'].items():
        if name not in providers or not positive(options.get('reserve')):
            raise ValueError('Unknown provider or missing positive USD reserve')
        if not all(positive(options.get(k, 1)) for k in ('priority','quality','speed','context')):
            raise ValueError('Invalid routing weights')


def order(routes, selected, role, size):
    def ranking(name):
        r = routes[name]
        return (name != selected, r.get('priority', 1),
                -r.get('quality', 1), -r.get('speed', 1), r['reserve'])
    return sorted((n for n,r in routes.items() if r.get('authorized') is True
                   and role in r.get('roles', ['develop', 'review'])
                   and r.get('context', size) >= size), key=ranking)
