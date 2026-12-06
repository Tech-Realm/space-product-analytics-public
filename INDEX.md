<!-- lp:generated:start -->
# Product analytics (public packs): pack index

Space `product-analytics-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### funnel-and-retention 1.0.0

Compute a signup-to-pay funnel and day-N retention from raw events

Goal: Compute a signup-to-pay funnel and day-N retention from raw events. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

- path: `funnel-and-retention/`
- keys: none
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib-reference · reliability 7/7

### tracking-plan 1.0.0

Check that tracked events match the tracking plan (names, required props, types) and carry no personal data

Goal: Check that tracked events match the tracking plan (names, required props, types) and carry no personal data.

- path: `tracking-plan/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib · reliability 7/7
<!-- lp:generated:end -->
