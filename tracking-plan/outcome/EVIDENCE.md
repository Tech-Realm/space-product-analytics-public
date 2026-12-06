# Evidence: tracking-plan

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check tracking-plan`.

## Checks

```yaml
checks:
  - {"name": "good-events-pass", "run": "python3 code/tracking_plan.py outcome/fixtures/plan.json outcome/fixtures/good.ndjson", "expect_stdout": "TRACKING OK"}
  - {"name": "bad-events-fail", "run": "python3 code/tracking_plan.py outcome/fixtures/plan.json outcome/fixtures/bad.ndjson", "expect_exit": 1, "expect_regex": "(?s)undeclared prop email.*personal data.*amount should be number.*unknown event 'purchase'"}
rubric:
  - "The outcome works for a real user: Check that tracked events match the tracking plan (names, required props, types) and carry no personal data"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:59 | stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:00:34 | stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:00:35 | stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:00:35 | stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:13:39 | stdlib | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:13:39 | stdlib | default | darwin-a8f040c2 | PASS | 0.53 |
| 2026-12-04T18:13:40 | stdlib | default | darwin-a8f040c2 | PASS | 0.49 |

## Inputs (fixtures)

- `outcome/fixtures/bad.ndjson`
- `outcome/fixtures/good.ndjson`
- `outcome/fixtures/plan.json`

