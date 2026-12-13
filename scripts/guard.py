"""Check staged Git blobs without printing private paths or matched values."""
import argparse
import collections
import hashlib
import re
import subprocess
from pathlib import Path

PRIVATE = re.compile(
    rb'(^|/)(\.env[^/]*|google-services\.json|service.account[^/]*\.json|'
    rb'[^/]*firebase-adminsdk[^/]*|credentials\.json|id_(rsa|ed25519)|'
    rb'[^/]+\.(pem|key|p12|jks|keystore|apk|aab|rules|log|zip|sqlite3?|db|jks|pfx))$', re.I)
INTERNAL = re.compile(rb'(^|/)(\.agents|\.codex|\.claude|private|internal|node_modules|elonext-private|private-core|checkpoints|elo-state)(/|$)', re.I)
TOKEN = re.compile(rb'-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|'
                   rb'gh[pousr]_[a-zA-Z0-9]{36,}|github_pat_[a-zA-Z0-9_]{60,}|'
                   rb'AKIA[A-Z0-9]{16}|AIza[\w-]{35}')


def inspect(root, product=False):
    def git(*args):
        return subprocess.check_output(['git', '-C', str(root), *args])

    findings = collections.Counter()
    if git('rev-parse', '--show-prefix').strip():
        raise ValueError('Run at repository root')
    for record in git('ls-files', '--stage', '-z').split(b'\0'):
        if not record:
            continue
        meta, name = record.split(b'\t', 1)
        mode, oid, stage = meta.split()
        if PRIVATE.search(name) or INTERNAL.search(name):
            findings['private-path'] += 1
        if product and (name.lower().endswith(b'skill.md') or
                        set(name.lower().split(b'/')[:-1]) & {b'skills', b'agents', b'plugins', b'prompts', b'orchestration'}):
            findings['embedded-tool'] += 1
        if mode not in (b'100644', b'100755') or stage != b'0':
            findings['unsupported-entry'] += 1
            continue
        if int(git('cat-file', '-s', oid)) > 4 * 1024 * 1024:
            findings['manual-review'] += 1
            continue
        blob = git('cat-file', 'blob', oid)
        if TOKEN.search(blob) or b'ELONEXT' + b'_PRIVATE_ONLY' in blob:
            findings['credential-pattern'] += 1
        if (name == b'portal/manrope-latin.woff2' and
                hashlib.sha256(blob).hexdigest() == '292ea549a95526ab2e262142d011344e009ed846c1e76a214f48b8fb0a333a05'):
            continue
        if b'\0' in blob and not (name.startswith(b'branding/') and
                                   blob.startswith((b'\x89PNG\r\n\x1a\n', b'\xff\xd8\xff'))):
            findings['binary-review'] += 1
    return findings


def history(root):
    """Scan every blob reachable from any local ref. Removing a file does not
    remove it from history, so a clean index is not enough before publishing."""
    listing = subprocess.check_output(['git', '-C', str(root), 'rev-list', '--all', '--objects'])
    names = {}
    for line in listing.splitlines():
        oid, _, name = line.partition(b' ')
        if name:
            names.setdefault(oid, name)
    findings = collections.Counter()
    # One batch process instead of one subprocess per object.
    query = b''.join(oid + b'\n' for oid in names)
    output = subprocess.run(['git', '-C', str(root), 'cat-file', '--batch'], input=query,
                            stdout=subprocess.PIPE, check=True).stdout
    position = 0
    while position < len(output):
        end = output.index(b'\n', position)
        oid, kind, size = output[position:end].split()
        size = int(size)
        blob = output[end + 1:end + 1 + size]
        position = end + 2 + size
        if kind != b'blob':
            continue
        name = names[oid]
        if PRIVATE.search(name) or INTERNAL.search(name):
            findings['history-private-path'] += 1
        if size > 4 * 1024 * 1024:
            findings['history-manual-review'] += 1
        elif TOKEN.search(blob):
            findings['history-credential-pattern'] += 1
    return findings


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('root', nargs='?', default='.', type=Path)
    parser.add_argument('--product', action='store_true')
    parser.add_argument('--history', action='store_true',
                        help='also scan all reachable commits (counts only, no values)')
    args = parser.parse_args()
    issues = inspect(args.root, args.product)
    if args.history:
        issues.update(history(args.root))
    print(dict(issues))
    raise SystemExit(int(bool(issues)))
