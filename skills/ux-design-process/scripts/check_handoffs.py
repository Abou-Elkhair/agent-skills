"""Check adjacent UX deliverables. No network or external dependencies."""
import argparse
import json
from pathlib import Path

STAGES = ('strategy', 'scope', 'structure', 'skeleton', 'surface')


def need(ok, message):
    if not ok:
        raise ValueError(message)


def strings(items, field, required=False):
    need(isinstance(items, list) and (items or not required)
         and all(isinstance(x, str) and x.strip() for x in items), 'Invalid ' + field)
    need(len(set(items)) == len(items), 'Duplicate ' + field)
    return set(items)


def check(paths, release=False):
    stages = {}
    for path in map(Path, paths):
        data = json.loads(path.read_text(encoding='utf-8'))
        name = data['stage']
        need(name in STAGES and name not in stages, f'Invalid or duplicate stage {name}')
        stages[name] = path, data
    need(stages and (not release or set(stages) == set(STAGES)), 'Missing stage')
    seen, external, prior = set(), set(), set()
    previous, revision = None, None
    for i, name in enumerate(STAGES):
        if name not in stages:
            continue
        path, d = stages[name]
        need(type(d['revision']) is int and d['revision'] > 0, f'{name}: invalid revision')
        need(previous is None or STAGES[i-1] == previous, f'{name}: skipped predecessor')
        expected = {previous: revision} if previous else {}
        need(d['upstream'] == expected, f'{name}: stale or missing upstream, expected {expected}')
        status = d['status']
        need(status in ('draft','review','approved','blocked'), f'{name}: invalid status')
        need(status != 'approved' or (isinstance(d['approval'],str) and d['approval'].strip()),
             f'{name}: approval evidence required')
        pending = strings(d['open'], 'open')
        need(not release or (status == 'approved' and not pending), f'{name}: not ready')
        root = path.resolve().parent
        for file in strings(d['artifacts'], 'artifacts', True):
            item = (root / file).resolve()
            need(not Path(file).is_absolute() and item.is_relative_to(root) and item != path.resolve()
                 and item.is_file() and item.stat().st_size, f'{name}: missing or invalid artifact {file}')
        inputs = strings(d['inputs'], 'inputs')
        need(not inputs & seen, f'{name}: internal ID declared external')
        external |= inputs
        current, covered = set(), set()
        need(isinstance(d['records'], list) and d['records'], f'{name}: no records')
        for row in d['records']:
            rid = row['id']
            need(isinstance(rid,str) and rid.strip() and rid not in seen | external | current,
                 f'{name}: invalid or duplicate ID {rid}')
            need(isinstance(row['summary'],str) and row['summary'].strip(), f'{rid}: missing summary')
            strings(row['evidence'], 'evidence', True)
            parents = strings(row['parents'], 'parents', i > 0)
            need(parents <= prior | inputs and (not prior or parents & prior), f'{rid}: incorrect parents')
            current.add(rid)
            covered |= parents & prior
        deferred = d['deferred']
        need(isinstance(deferred,dict) and set(deferred) == prior - covered
             and all(isinstance(v,str) and v.strip() for v in deferred.values()),
             f'{name}: check deferred or unmapped IDs {sorted(prior-covered)}')
        seen |= current
        prior, previous, revision = current, name, d['revision']
    return len(stages), len(seen)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('paths', nargs='+', type=Path)
    parser.add_argument('--release', action='store_true')
    args = parser.parse_args()
    try:
        count, records = check(args.paths, args.release)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise SystemExit('Check failed: ' + str(exc))
    print(f'Checked {count} stages and {records} linked records. Review content separately.')
