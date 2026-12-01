#!/usr/bin/env python3
"""detectionsai_check.py - guard for site/data/detectionsai.json (CLAUDE.md 5ic).

Links and metadata only: refuses any query text, links that are not https://detections.ai/detections/<id> (queries)
or https://detections.ai/intel-exchange/<id> of the Community group (5ih: public intel reports - a hunt-package report
is 404 without sign-in), descriptions over 160 characters and untrusted-data markers. Exit 1 = do not commit.
"""
import json, os, re, sys

P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site", "data", "detectionsai.json")
KEYS = {"id", "title", "author", "ws", "created", "copies", "platforms", "desc", "url"}
KQL = re.compile(r"\|\s*(where|summarize|project|extend|join|union)\b|\bago\(\d|\blet\s+\w+\s*=", re.I)


def main():
    try:
        d = json.load(open(P, encoding="utf-8"))
    except Exception as e:
        print("FAIL cannot read:", e); return 1
    bad = []
    items = list(d.get("daily", [])) + list(d.get("popular", [])) + [x for v in (d.get("stories") or {}).values() for x in v] + [x for v in (d.get("cves") or {}).values() for x in v]
    INTEL = re.compile(r"https://detections\.ai/intel-exchange/[A-Za-z0-9-]+")
    IKEYS = {"id", "title", "author", "ws", "created", "desc", "url"}
    # 5ih: intel reports - Community only, public page link, short description
    for k, v in (d.get("intel") or {}).items():
        for x in v:
            if set(x) - IKEYS: bad.append("intel %s: fields not allowed" % k)
            if x.get("ws") != "Community": bad.append("intel %s: %s is not a Community report (not public)" % (k, x.get("id")))
            if not INTEL.fullmatch(x.get("url", "")): bad.append("intel %s: bad url" % k)
            if len(str(x.get("desc") or "")) > 160 or "untrusted_data" in json.dumps(x) or KQL.search(json.dumps(x)): bad.append("intel %s: desc too long, markers or query text" % k)
    # 5id: leads and iocs carry no query text; 5ih: their only link is the public Intel Exchange page
    for ld in d.get("leads", []):
        if set(ld) - {"title", "created", "summary", "keywords", "source", "related", "verdict", "url"}: bad.append("lead %s: fields not allowed" % ld.get("title"))
        if "url" in ld and not INTEL.fullmatch(ld["url"]): bad.append("lead %s: url is not an Intel Exchange page" % ld.get("title"))
        ld = {k2: v2 for k2, v2 in ld.items() if k2 != "url"}
        vd = ld.get("verdict")   # 5ig: what the morning analysis decided about the lead
        if vd is not None and (set(vd) - {"on", "kind", "text", "story"} or vd.get("kind") not in ("covered", "noted", "open") or len(str(vd.get("text") or "")) > 240): bad.append("lead %s: verdict not {on, kind covered|noted|open, text <= 240, story}" % ld.get("title"))
        if "http" in json.dumps(ld) or KQL.search(json.dumps(ld)): bad.append("lead %s: a link or query text" % ld.get("title"))
        if len(ld.get("summary", "")) > 220: bad.append("lead %s: summary over 220 characters" % ld.get("title"))
    for k, v in (d.get("iocs") or {}).items():
        if set(v) - {"checked", "found", "reports"}: bad.append("iocs %s: fields not allowed" % k)
        for r in v.get("reports") or []:
            if isinstance(r, dict) and (set(r) - {"title", "url"} or not INTEL.fullmatch(r.get("url", ""))): bad.append("iocs %s: report link is not an Intel Exchange page" % k)
            elif not isinstance(r, dict) and "http" in str(r): bad.append("iocs %s: a link in a title" % k)
    for it in items:
        extra = set(it) - KEYS
        if extra: bad.append("%s: fields not allowed %s" % (it.get("id"), sorted(extra)))
        if not re.fullmatch(r"https://detections\.ai/detections/[A-Za-z0-9-]+", it.get("url", "")): bad.append("%s: bad url" % it.get("id"))
        for f in ("title", "desc", "author", "ws"):
            v = str(it.get(f) or "")
            if "untrusted_data" in v: bad.append("%s: %s keeps <untrusted_data> markers" % (it.get("id"), f))
            if KQL.search(v): bad.append("%s: %s looks like query text" % (it.get("id"), f))
        if len(str(it.get("desc") or "")) > 160: bad.append("%s: desc over 160 characters" % it.get("id"))
    cv = d.get("coverage") or {}
    if set(cv) - {"stories", "withQueries", "cves", "cvesWithQueries"}: bad.append("coverage: fields not allowed")
    for b in bad: print("FAIL", b)
    # 5ig: an old list is not an error here (the routine may be about to refresh it) but it is said out loud
    try:
        import datetime as dt
        age = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(str(d.get("read")).replace("Z", "+00:00"))).total_seconds() / 3600
        if age > 36: print("WARN read %s is %.0f h old - the morning analysis did not refresh detections.ai" % (d.get("read"), age))
    except Exception:
        print("WARN read missing or not a time:", d.get("read"))
    if cv: print("coverage: %s of %s active stories with queries, %s of %s MSRC CVEs with queries" % (cv.get("withQueries"), cv.get("stories"), cv.get("cvesWithQueries"), cv.get("cves")))
    print("detectionsai_check: %d items, %d problems" % (len(items), len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
