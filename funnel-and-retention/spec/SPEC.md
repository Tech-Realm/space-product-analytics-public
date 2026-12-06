# funnel-and-retention

## Goal

Compute a signup-to-pay funnel and day-N retention from raw events. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

## Steps

1. Events: user_id, event, time (export from PostHog/Umami).
2. Funnel counts users who did each step in order (visit -> signup -> activate -> pay).
3. Day-N retention = users active N days after their first day / all users.
4. Cross-check with the analytics space (GA4) numbers for the same days.

## Edge cases

- Users who skip a step don't count for later steps.
- Time zones change day boundaries; use the business zone consistently.

## Don'ts

- Don't mix test accounts into the numbers.

## Check

`lp pack check product-analytics/funnel-and-retention` runs outcome/checks.yaml.
