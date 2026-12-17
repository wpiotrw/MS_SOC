#!/usr/bin/env python3
"""tenant_new_check.py - a permission that became grantable in our tenant is NEW in the brief (CLAUDE.md 5ii).

  python3 tools/tenant_new_check.py <brief.html | site/data/YYYY-MM-DD.json> [site/data/graph-sp-history.json]

Why (17 XII 2026, owner): AppRegistration.Create, .EnableDisable.All and .DeleteRestore.All became grantable in our
tenant on 16 XII 2026 (graph-sp-history.json, change "added", 17:09 UTC; developer tenant 05:56 UTC). The briefs of 16
and 17 XII filed them as "Newly inventoried" because the names had been in Microsoft's deployment map since 2025-12-01,
so changeSummary.graph.added did not list them, and no sentence or e-mail named them. Only the Overview card and the
Graph tab panels, which read the tenant file themselves, showed them.

Rule: every permission with a tenant event `added` (or `type-added`) from the day of the previous brief
(soc-brief-state.comparedWith) to the brief day must be an `origin: "microsoft"` graph entry whose `kind` is
"New permission" (documented) or "New in service, not yet documented", dated with the tenant day; when the tenant
saw it after the previous brief's day it must also be in changeSummary.graph.added. Exit 1 lists what is missing; exit 0 says OK. Exit 2 = input unreadable.
"""
import json, os, re, sys


def load_state(p):
    s = open(p, encoding="utf-8").read()
    if p.endswith(".json"):
        d = json.loads(s)
        return d.get("soc-brief-state") or {}, d.get("soc-catalog") or {}
    def block(i):
        m = re.search(r'<script[^>]*id="%s"[^>]*>(.*?)</script>' % i, s, re.S)
        return json.loads(m.group(1)) if m else {}
    return block("soc-brief-state"), block("soc-catalog")


def main(a):
    if not a:
        print(__doc__); return 2
    hist = a[1] if len(a) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "data", "graph-sp-history.json")
    try:
        st, cat = load_state(a[0]); h = json.load(open(hist, encoding="utf-8"))
    except Exception as e:
        print("tenant_new_check: cannot read input: %s" % e); return 2
    day = str(st.get("briefDate") or "")[:10]
    cw = st.get("comparedWith") or ""
    prev = str(cw.get("date") if isinstance(cw, dict) else cw)[:10]
    if not day:
        print("tenant_new_check: no briefDate in soc-brief-state"); return 2
    want = {}
    for e in h.get("events") or []:
        d = str(e.get("day") or e.get("seen") or "")[:10]
        if e.get("surface") == "permission" and e.get("change") in ("added", "type-added") and (d >= prev if prev else d == day) and d <= day:
            want.setdefault(e.get("name"), d)
    added = {r.get("name") for r in ((cat.get("changeSummary") or {}).get("graph") or {}).get("added") or []}
    ents = {}
    for g in cat.get("graph") or []:
        ents.setdefault(g.get("name"), []).append(g)
    bad = []
    for n, d in sorted(want.items()):
        ms = [g for g in ents.get(n, []) if g.get("origin") == "microsoft" and g.get("kind") in ("New permission", "New in service, not yet documented")]
        # the catalog entry must say "new at Microsoft" on every brief of the window; changeSummary (since the
        # previous brief) must list it when the tenant saw it after the previous brief's day
        if not ms or (d > prev and n not in added):
            have = ", ".join(sorted({"%s/%s" % (g.get("origin"), g.get("kind")) for g in ents.get(n, [])})) or "no entry"
            bad.append("MISSING %s - became grantable in our tenant on %s (graph-sp-history.json); catalog has: %s; in changeSummary.graph.added: %s" % (n, d, have, "yes" if n in added else "no"))
    for b in bad:
        print(b)
    print("tenant_new_check: %d permissions became grantable in our tenant since %s, %d missing as new in the brief of %s" % (len(want), prev or day, len(bad), day))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
