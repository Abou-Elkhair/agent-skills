"""Offline evidence checks and transparent aggregates."""
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

SCHEMA = {
    'sources': 'id kind url date locator',
    'products': 'id name scope profile refs',
    'features': 'id product feature market platform status analysis flow screen_gap refs',
    'screens': 'item file date kind step caption refs',
    'reviews': 'item review date theme sentiment note refs',
    'ratings': 'product criterion score reason refs',
    'decisions': 'priority proposal reason test refs',
}
MOODS = ('positive', 'mixed', 'neutral', 'negative')


def require(value, message):
    if not value:
        raise ValueError(message)


def local(root, name):
    path = (Path(root) / name).resolve()
    require(not Path(name).is_absolute() and path.is_relative_to(Path(root).resolve())
            and path.is_file(), 'Missing or unsafe file ' + name)
    return path


def unique(rows, *keys):
    ids = {tuple(r[k] for k in keys) for r in rows}
    require(len(ids) == len(rows), 'Duplicate ' + ', '.join(keys))


def validate(d, root):
    for k in 'title lang method limits summary date'.split():
        require(isinstance(d.get(k), str) and d[k].strip(), 'Missing ' + k)
    cutoff = date.fromisoformat(d['date'])
    require(d['brief'] and all(isinstance(x, str) and x.strip() for x in d['brief'].values()), 'Incomplete brief')
    w = d['weights']
    require(all(type(x) in (int, float) and x > 0 for x in w.values())
            and abs(sum(w.values()) - 100) < 1e-7, 'Weights must total 100')
    for table, columns in SCHEMA.items():
        require(isinstance(d[table], list), 'Expected array ' + table)
        if table in ('products', 'sources', 'features', 'decisions'):
            require(d[table], 'Empty ' + table)
        for i, row in enumerate(d[table]):
            for k in columns.split():
                if k == 'score':
                    require(type(row[k]) is int and 1 <= row[k] <= 5, 'Invalid score')
                elif k == 'refs':
                    require(isinstance(row[k], list) and set(row[k]) <= refs, 'Invalid refs')
                    require(row[k] or (table == 'features' and row['status'] == 'unknown'), 'Missing evidence')
                else:
                    require(isinstance(row.get(k), str) and (k == 'screen_gap' or row[k].strip()),
                            f'{table} row {i+1} missing {k}')
            if 'date' in row:
                require(date.fromisoformat(row['date']) <= cutoff, 'Date after study cutoff')
            if 'product' in row:
                require(row['product'] in products, 'Unknown product')
            if 'item' in row:
                require(row['item'] in items, 'Unknown feature')
        if 'id' in columns.split():
            unique(d[table], 'id')
        if table == 'sources':
            refs = {r['id'] for r in d[table]}
            for r in d[table]:
                u = urlsplit(r['url'])
                if u.scheme:
                    require(u.scheme in ('http','https') and u.hostname and not u.username, 'Invalid source')
                else:
                    local(root, r['url'])
        elif table == 'products':
            products = {r['id'] for r in d[table]}
        elif table == 'features':
            items = {r['id'] for r in d[table]}
            unique(d[table], 'product', 'feature', 'market', 'platform')
    captured = set()
    for r in d['screens']:
        p = local(root, r['file'])
        require(p.suffix.lower() in ('.png','.jpg','.jpeg','.webp'), 'Unsupported screenshot')
        captured.add(r['item'])
    for r in d['features']:
        require(r['status'] in ('available','partial','unavailable','unknown'), 'Invalid availability')
        require(r['id'] in captured or r['screen_gap'].strip(), 'Explain missing screenshot ' + r['id'])
    unique(d['reviews'], 'item', 'review')
    for r in d['reviews']:
        require(r['sentiment'] in MOODS, 'Invalid sentiment')
    unique(d['ratings'], 'product', 'criterion')
    for r in d['ratings']:
        require(r['criterion'] in w, 'Unknown criterion')


def aggregate(d):
    scores, feedback = [], []
    for p in d['products']:
        rows = [r for r in d['ratings'] if r['product'] == p['id']]
        weights = d['weights']
        coverage = sum(weights[r['criterion']] for r in rows)
        total = sum(weights[r['criterion']] * r['score'] for r in rows)
        scores.append(dict(product=p['name'], coverage=f'{coverage:g}%',
                           score=round(total / coverage, 2) if coverage else '—',
                           criterion=', '.join(r['criterion'] for r in rows) or '—'))
    for f in d['features']:
        counts = Counter(r['sentiment'] for r in d['reviews'] if r['item'] == f['id'])
        n = sum(counts.values())
        row = dict(item=f['id'], feature=f['feature'], n=n)
        for mood in MOODS:
            x = counts[mood]
            row[mood] = f'{x} ({100*x/n:.1f}%)' if n >= 10 else x if n else '—'
        feedback.append(row)
    return scores, feedback
