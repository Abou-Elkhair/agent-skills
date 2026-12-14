"""Run python3 scripts/contrast.py '#777777' '#FFFFFF' text|large|nontext."""
import argparse
import re


def luminance(color):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        raise ValueError("Use opaque sRGB #RRGGBB. Resolve transparency first.")
    def linear(i):
        value = int(color[i:i+2], 16) / 255
        return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
    return sum(w * linear(i) for i, w in zip((1, 3, 5), (0.2126, 0.7152, 0.0722)))


def check(a, b, kind):
    low, high = sorted((luminance(a), luminance(b)))
    ratio = (high + 0.05) / (low + 0.05)
    threshold = {"text": 4.5, "large": 3, "nontext": 3}[kind]
    return ratio, threshold, ratio >= threshold


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("foreground")
    parser.add_argument("background")
    parser.add_argument("kind", choices=["text", "large", "nontext"])
    args = parser.parse_args()
    try:
        ratio, threshold, passed = check(args.foreground, args.background, args.kind)
    except ValueError as error:
        parser.error(str(error))
    print(f"{ratio:.6f}:1 / {threshold}:1", "PASS" if passed else "FAIL")
