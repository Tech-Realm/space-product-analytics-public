# tracking-plan

## Goal

Check that tracked events match the tracking plan (names, required props, types) and carry no personal data.

## Steps

1. Write the plan: every event, its required and optional props with types.
2. Export a day of raw events as NDJSON (PostHog/Umami API or Plausible custom events).
3. `python3 code/tracking_plan.py plan.json events.ndjson`; fix code that sends unknown events, missing/mistyped props or personal data.

## Edge cases

- Numbers sent as strings fail on purpose (they break sums).

## Don'ts

- Never send emails, phone numbers or names as event props.

## Check

`lp pack check product-analytics/tracking-plan` runs outcome/checks.yaml.
