#!/usr/bin/env python3
"""source_watch.py - which source has gone silent, and since when (CLAUDE.md 5jv, 30 XII 2026)

    python3 tools/source_watch.py [site]     # in code-refresh.yml after the data steps; no network
    -> site/data/source-watch.json           # rewritten only when a source changes its state

Why: every collector survives a failed source by design ("a degraded source is never a stopped run") - the job is green
and the failure is one word in a data file. On 30 XII that had hidden: 18 of 54 Learn groups (25 days), Huntress (403) and
Invictus IR (404), both for four weeks or more. This file remembers since when; the guard (tools/guard_runs.py) raises
what lasts longer than two days. A source is silent when: its own report says failed; a what's-new page that used to give
entries gives none, or fewer than half of its best; a group of the Learn copy failed or lost over a fifth of its pages."""
import datetime as dt, glob, json, os, re, sys


def load(p, d=None):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def main(a):
    site = a[0] if a else "site"
    data, out = os.path.join(site, "data"), os.path.join(site, "data", "source-watch.json")
    old = load(out, {}) or {}
    best, now, seen = dict(old.get("best") or {}), {}, set()
    for f in ("threats.json", "ioc-watch.json", "baselines.json", "roadmap.json", "graph-radar.json", "mc-coverage.json", "doc-ga.json"):
        s = (load(os.path.join(data, f), {}) or {}).get("sources")
        for k, x in (s.items() if isinstance(s, dict) else ((None, y) for y in s or [])):
            if not isinstance(x, dict):
                continue
            key = "%s: %s" % (f[:-5], x.get("name") or x.get("source") or x.get("id") or k)
            seen.add(key)
            st = str(x.get("state") or x.get("status") or ("failed" if x.get("ok") is False else "ok")).lower()
            if re.match(r"fail|error|unread|blocked", st):
                now[key] = str(x.get("error") or x.get("note") or st)[:140]
    days = sorted(glob.glob(os.path.join(data, "20??-??-??.json")))
    st = load(days[-1], {}) if days else {}
    nt = ((st or {}).get("soc-brief-state") or st or {}).get("nt") or {}
    for w in nt.get("wnMeta") or []:
        key = "what's new: " + str(w.get("area", "")).replace("Microsoft Learn - ", "")
        n = int(w.get("entries") or 0) if w.get("status") == "ok" else 0
        seen.add(key)
        if w.get("status") == "same page":
            continue
        b = best.get(key, 0)
        if b >= 5 and n < b / 2:
            now[key] = "%d entries, was %d (%s)" % (n, b, w.get("status"))
        elif n > b:
            best[key] = n
    m = load(os.path.join(os.path.dirname(os.path.abspath(site)), "mirror", "status.json"), {}) or {}
    for g in m.get("failed") or []:
        now["Learn copy: " + g] = "the group failed"
    for g, (e, n) in (m.get("errors") or {}).items():
        if e > max(5, n / 5):
            now["Learn copy: " + g] = "%d of %d pages not read" % (e, n)
    was = {x["source"]: x for x in old.get("silent") or []}
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    silent = [{"source": k, "since": (was.get(k) or {}).get("since") or today, "why": (was.get(k) or {}).get("why") or v} for k, v in sorted(now.items())]
    new = {"note": "CLAUDE.md 5jv: sources that gave nothing in their last reading, and since when", "silent": silent, "best": dict(sorted(best.items()))}
    if new != old:
        json.dump(new, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("source_watch: %d sources, %d silent%s" % (len(seen), len(silent), " - " + "; ".join(x["source"] for x in silent[:6]) if silent else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
