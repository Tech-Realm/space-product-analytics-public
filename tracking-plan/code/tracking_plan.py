#!/usr/bin/env python3
"""Tracking plan check: every event in an NDJSON export (Plausible/Umami/PostHog style) must be in the plan, carry its
required props with the right types, and no prop may look like personal data (emails, phone numbers).
usage: tracking_plan.py <plan.json> <events.ndjson>      exit 1 on violations   (MIT)"""
import json
import re
import sys

TYPES = {"string": str, "number": (int, float), "boolean": bool}
PII = re.compile(r"[^@\s]+@[^@\s]+\.\w+|\+?\d[\d\s-]{9,}\d")


def check(plan, lines):
    ev = {e["name"]: e for e in plan["events"]}
    probs, n = [], 0
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        n += 1
        e = json.loads(line)
        spec = ev.get(e.get("event"))
        if not spec:
            probs.append("line %d: unknown event %r" % (i, e.get("event")))
            continue
        props = e.get("props") or {}
        for p, t in spec.get("required", {}).items():
            if p not in props:
                probs.append("line %d: %s lacks %s" % (i, e["event"], p))
            elif not isinstance(props[p], TYPES[t]) or (t == "number" and isinstance(props[p], bool)):
                probs.append("line %d: %s.%s should be %s" % (i, e["event"], p, t))
        allowed = set(spec.get("required", {})) | set(spec.get("optional", {}))
        for p, v in props.items():
            if p not in allowed:
                probs.append("line %d: %s has undeclared prop %s" % (i, e["event"], p))
            if isinstance(v, str) and PII.search(v):
                probs.append("line %d: %s.%s looks like personal data" % (i, e["event"], p))
    return n, probs


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    n, probs = check(json.load(open(a[0])), open(a[1]).read().splitlines())
    for p in probs:
        print("PROBLEM " + p)
    print("TRACKING %s: %d events, %d problem(s)" % ("OK" if not probs else "FAIL", n, len(probs)))
    sys.exit(1 if probs else 0)
