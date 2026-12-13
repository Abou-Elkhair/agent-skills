"""Check whole aliases and declared opaque sRGB contrast pairs. See foundations.md."""
import json
import math
import re
import sys
from pathlib import Path


def number(x):
    return type(x) in (float, int) and math.isfinite(x)


def luminance(value):
    if not isinstance(value, dict) or value.get("colorSpace") != "srgb" or value.get("alpha", 1) != 1:
        raise ValueError("Expected opaque sRGB")
    rgb = value.get("components")
    if not isinstance(rgb, list) or len(rgb) != 3 or not all(number(x) and 0 <= x <= 1 for x in rgb):
        raise ValueError("Invalid sRGB channels")
    linear = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
    return sum(x * w for x, w in zip(linear, (.2126, .7152, .0722)))


def check(tree, pairs):
    tokens, resolved = {}, {}

    def walk(node, path="", inherited=None):
        if not isinstance(node, dict) or "$extends" in node or "$ref" in node:
            raise ValueError("Unsupported node at " + path)
        kind = node.get("$type", inherited)
        if "$value" in node:
            if not path or not kind:
                raise ValueError("Missing name or type at " + path)
            tokens[path] = (kind, node["$value"])
            return
        for key, child in node.items():
            if key.startswith("$") and key != "$root":
                continue
            if not key or any(c in key for c in ".{}"):
                raise ValueError("Invalid key " + key)
            walk(child, path + "." + key if path else key, kind)

    def resolve(path, chain=()):
        if path in resolved:
            return resolved[path]
        if path in chain:
            raise ValueError("Alias cycle " + " -> ".join(chain + (path,)))
        if path not in tokens:
            raise ValueError("Unknown token " + path)
        kind, value = tokens[path]
        match = isinstance(value, str) and re.fullmatch(r"{([^{}]+)}", value)
        if match:
            target = match.group(1)
            value = resolve(target, chain + (path,))
            if tokens[target][0] != kind:
                raise ValueError("Type mismatch at " + path)
        elif isinstance(value, (list, dict)) and kind != "color":
            if isinstance(value, list) or "$ref" in value or "{" in str(list(value.values())):
                raise ValueError("Normalize composite at " + path)
        elif isinstance(value, str) and ("{" in value or "}" in value):
            raise ValueError("Unsupported alias at " + path)
        if kind == "color":
            luminance(value)
        resolved[path] = value
        return value

    walk(tree)
    if not tokens or not isinstance(pairs, list) or not pairs:
        raise ValueError("Provide tokens and at least one pair")
    for name in tokens:
        resolve(name)
    results = []
    for fg, bg, minimum in pairs:
        if not number(minimum) or not 1 <= minimum <= 21:
            raise ValueError("Invalid threshold")
        a, b = sorted(luminance(resolve(key)) for key in (fg, bg))
        ratio = (b + .05) / (a + .05)
        results.append((fg, bg, ratio, minimum, ratio >= minimum))
    return results


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: check_tokens.py TOKENS.json PAIRS.json")
    try:
        rows = check(*(json.loads(Path(p).read_text(encoding="utf8")) for p in sys.argv[1:]))
    except (ValueError, TypeError, OSError, RecursionError) as error:
        sys.exit("Invalid input: " + str(error))
    for fg, bg, ratio, minimum, passed in rows:
        print("PASS" if passed else "FAIL", fg, bg, f"{ratio:.5f}", "minimum", minimum)
    sys.exit(int(not all(row[-1] for row in rows)))
