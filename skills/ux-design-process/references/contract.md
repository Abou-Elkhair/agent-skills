# Stage handoff

Save UTF-8 JSON next to stage artifacts. Replace all illustrative values.

```json
{
  "stage": "scope",
  "revision": 2,
  "upstream": {"strategy": 1},
  "inputs": ["POLICY-7"],
  "status": "review",
  "approval": "",
  "artifacts": ["prd.md", "backlog.csv", "permissions.csv"],
  "records": [
    {"id":"R1","parents":["N1","POLICY-7"],"summary":"Author reads a return reason","evidence":["prd.md section 2"]}
  ],
  "deferred": {"N2":"Later release per decision D4"},
  "open": ["R1 — owner to confirm visibility for archived versions"]
}
```

- Supply one handoff per included stage. Each adjacent step records its predecessor revision. Pass the predecessor file to the checker. For a standalone start omit upstream and declare any external IDs in inputs. Each subsequent record links to at least one immediate parent. A new requirement may need a new parent decision.
- Keep unique project-wide record IDs, e.g. N1, R1, F1, W1, V1. Link many-to-many with parents. Each previous record must be mapped or explicitly deferred with a reason. Keep unresolved questions visible. Real approvals require a decision reference. Release mode requires five accepted stages with no open blockers.
- Use local relative paths only. Reference remote artifacts through a saved manifest with URL, role, revision, access and verification state. Do not include private credentials. Keep validation scripts outside client data. Review links and content manually.
