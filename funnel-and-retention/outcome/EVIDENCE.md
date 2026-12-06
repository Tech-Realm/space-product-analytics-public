# Evidence: funnel-and-retention

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check funnel-and-retention`.

## Checks

```yaml
checks:
  - {"name": "reference-flow", "run": "python3 code/refflow.py scenario code/schema.json outcome/fixtures/scenario.json --out outcome/out", "expect_stdout": "FLOW OK"}
  - {"name": "export-readable", "run": "python3 -c \"import glob,os;fs=glob.glob('outcome/out/*.csv')+glob.glob('outcome/out/*.json');assert fs and all(os.path.getsize(f)>20 for f in fs);print('EXPORTS',len(fs))\"", "expect_regex": "EXPORTS [1-9]"}
rubric:
  - "The outcome works for a real user: Compute a signup-to-pay funnel and day-N retention from raw events"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:59 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:00:34 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:00:34 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:00:34 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:13:38 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.33 |
| 2026-12-04T18:13:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.43 |
| 2026-12-04T18:13:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.5 |

## Inputs (fixtures)

- `outcome/fixtures/scenario.json`

