"""Score documented evidence and prepare an opt-in local skill candidate."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from labs import ROOT, read, select
from guard import TOKEN

WEIGHTS = dict(security=25,technical=20,tests=15,compatibility=10,docs=10,
               maintenance=10,popularity=5,performance=5)


def score(record):
    if any(record.get(key) is not True for key in ('security_ok','license_ok','privacy_ok')):
        return None,'Rejected'
    total = 0
    for name, maximum in WEIGHTS.items():
        entry = record[name]
        value = entry['points']
        if type(value) is not int or not 0 <= value <= maximum or not entry['evidence'].strip():
            raise ValueError(name)
        total += value
    return total, next(label for limit,label in [
        (90,'Elite'),(80,'Professional'),(70,'Approved'),(50,'Experimental'),(0,'Rejected')
    ] if total >= limit)


def prepare(record, folder):
    name = record['name']
    if not re.fullmatch('[a-z][a-z0-9-]{1,60}',name):
        raise ValueError('Invalid name')
    if record['license']!='MIT' or record['own_work'] is not True:
        raise ValueError('Requires individual rights review')
    points, label = score(record)
    if points is None or points < 50:
        raise ValueError('Review failed')
    for k in ('description','steps','example','validation','limits','origin'):
        if not isinstance(record[k],str) or not record[k].strip():
            raise ValueError(k)
    if TOKEN.search(json.dumps(record).encode()):
        raise ValueError('Possible credential')
    digest = lambda t: hashlib.sha256(' '.join(t.casefold().split()).encode()).digest()
    for item in read():
        if item['name'].casefold()==name or (item['category']=='skills' and
            digest(item['description']['pt'])==digest(record['description'])):
            raise ValueError('Existing skill')
    if folder.resolve().is_relative_to(ROOT):
        raise ValueError('Draft outside repository required')
    out = folder/name
    out.mkdir(parents=True,mode=0o700,exist_ok=False)
    lines=['---','name: '+name,'description: '+json.dumps(record['description'],ensure_ascii=False),'---']
    for k in ('steps','example','validation','limits','origin'):
        lines.extend(['','## '+k.title(),'',record[k]])
    (out/'SKILL.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('Manual review required.',label,'Similar names:',[e['name'] for e in select(name, read())[:5]])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('record',type=Path)
    p.add_argument('--draft',type=Path)
    args=p.parse_args()
    data=json.loads(args.record.read_text('utf-8'))
    if args.draft:
        prepare(data,args.draft)
    else:
        print(score(data))
