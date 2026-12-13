# Delivery contract

Copy assets/study.json into a fresh research directory. Replace placeholders. Use UTF-8, ISO dates, stable unique IDs and arrays of source IDs for refs. Localize all prose, brief keys, feature names and theme labels. The renderer supplies Arabic and English interface labels. For other languages translate the label dictionary in a working copy and check layout. Use one record per row. Do not put secrets, personal data or raw customer exports into reports.

| Array | Fields and rules |
| --- | --- |
| sources | id, kind, url (public HTTP/S or relative local file), date accessed, locator including publisher and publication date if known |
| products | id, name, scope (relationship and geography), profile (eligibility, positioning, metrics, SWOT), refs |
| features | id, product ID, feature (same canonical label across products), market, platform, status, analysis, flow, screen_gap if no embedded capture, refs |
| screens | item (feature ID), file (relative PNG, JPEG or WebP), date, kind, step, caption, refs |
| reviews | item, review (stable original ID), date, theme, sentiment (positive, mixed, neutral, negative), note (paraphrase and locale), refs |
| ratings | product, criterion (weight key), score (integer 1–5), reason, refs |
| decisions | priority, proposal, reason (include impact, effort, risk and confidence), test, refs |

Use method for search, cohort, exclusions, task protocol and review sampling. Use limits for unknowns and missing checks. Put next steps, MVP, IA, roadmap, copy and flows in brief with inline evidence IDs. Keep summary short. Unverified rows alone may have no refs. Leave unsupported reviews, screens or ratings as empty lists. Use plain language in each field. For example:

```json
{"item":"F1","review":"R1","date":"2026-04-02","theme":"Search","sentiment":"mixed","note":"Illustration only — fast search, filters lost","refs":["S2"]}
```

Run from the skill directory using Python 3.9+ with openpyxl for Excel and WeasyPrint for PDF (or Playwright with Chromium). Use an isolated environment if dependencies are missing. For Playwright install Chromium with python -m playwright install chromium if needed and permitted.

```sh
python3 -m pip install -r scripts/requirements.txt
python3 scripts/report.py /path/to/study.json --check
python3 scripts/report.py /path/to/study.json
```

The helper checks structure and local paths, never live source authenticity. It aggregates human-coded sentiment and ratings. Outputs go beside the JSON in report/. HTML embeds approved images, filters feature rows and links evidence. The print PDF shows unfiltered content. Excel preserves all tables and image paths. Keep local evidence alongside the study when sharing. If PDF generation is unavailable, open HTML and print all rows to PDF. Missing dependencies must be disclosed. Inspect all deliverables including long RTL text, empty tables and image captions before delivery.

Optional on request: use the same evidence ledger for slides, FigJam boards, annotated screenshot folders, Markdown or JSON. Respect access limits. For a focused response in chat, preserve the same traceability without requiring a full dataset.
