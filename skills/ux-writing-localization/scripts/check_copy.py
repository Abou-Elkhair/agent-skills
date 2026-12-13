"""Compare flat source and target JSON string catalogs. Python 3.9+, no dependencies."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

FIELD = re.compile(r'\{\{[\w.-]+\}\}|\$?\{[\w.-]+\}|%%|%(?:\d+\$|\([\w.-]+\))?(?:\d+)?(?:\.\d+)?[sdif@]')
PLAIN = re.compile(r'%(?:\d+)?(?:\.\d+)?[sdif@]')


def unique(items):
    catalog = {}
    for key, value in items:
        if key in catalog:
            raise ValueError("duplicate key " + key)
        if not isinstance(value, str):
            raise ValueError("expected flat string values at " + key)
        catalog[key] = value
    return catalog


def read(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    if not isinstance(data, dict) or not data:
        raise ValueError("expected nonempty JSON object")
    return data


def signature(text):
    fields = FIELD.findall(text)
    remainder = FIELD.sub("", text)
    if "{" in remainder or "}" in remainder:
        raise ValueError("unsupported braces or ICU syntax")
    return Counter(fields), [x for x in fields if PLAIN.fullmatch(x)]


def compare(source, target):
    errors = []
    for key in sorted(source.keys() | target.keys()):
        if key not in target:
            errors.append("missing " + key)
        elif key not in source:
            errors.append("extra " + key)
        elif source[key].strip() and not target[key].strip():
            errors.append("blank " + key)
        else:
            try:
                if signature(source[key]) != signature(target[key]):
                    errors.append("placeholder mismatch " + key)
            except ValueError as exc:
                errors.append(f"{key} {exc}")
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: check_copy.py SOURCE.json TARGET.json")
    try:
        issues = compare(read(sys.argv[1]), read(sys.argv[2]))
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
    if issues:
        sys.exit("\n".join(issues))
    print("PASS — keys, nonblank translations and supported placeholders")
