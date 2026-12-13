# Catalog QA

For flat JSON dictionaries of string IDs to strings run from the skill folder:

```sh
python3 scripts/check_copy.py source.json target.json
```

The helper fails on duplicate, missing or extra keys, blank translations of nonempty strings, changed counts of simple named/numbered braces, double braces, dollar braces and common printf placeholders. Preserve unnumbered printf order. Positional arguments may move. It deliberately declines nested catalogs, ICU branches and unsupported brace expressions. Use a framework parser for complex formats. Do not claim a pass on unsupported input.

Keep JSON keys, escapes, HTML attributes, links and placeholders unchanged. Check markup, URLs, values, actual rendered lengths and semantics separately. Validate ICU plural/select syntax with the target framework. Keep exact selectors such as =0 and fallback other. Never use regex to rewrite ICU. Render each target branch with real test values. For Arabic test zero, one, two, few, many and other. For plain copy check duplicates by location, not by unique text.
