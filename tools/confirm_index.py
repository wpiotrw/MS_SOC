#!/usr/bin/env python3
"""confirm_index.py - "Confirmed by": who confirms each CVE and each Threat Research story (CLAUDE.md 5in).

  python3 tools/confirm_index.py [site]        # writes site/data/confirm.json

Owner, 21 XII 2026: "will the main search show in a rounded frame that it comes from CERT? or a toggle to compare
with CERT what we found in the KQLs and other sources" -> "yes": one row of rounded chips per CVE and per story, the
same chips in Ctrl K, and a toggle "only confirmed by 2 or more sources" in MSRC and Threat Research.

Reads only files other jobs already wrote - no network, no new workflow (a step of code-refresh.yml):
  msrc.json         exploited (MSRC), euKev (ENISA EUVD), epss (FIRST)
  threats.json      kev (CISA KEV, Microsoft entries), articles (source + CVEs - CERT-EU, CERT Polska, news, vendors),
                    stories (sources, CVEs, whether Microsoft described it, KQL count)
  kql-found.json    KQL queries naming a CVE
  detectionsai.json detections.ai hunting queries (cves) and public Intel Exchange reports (intel)
A chip is [kind, label, url]. Counted as an independent confirmation ("n"): MSRC exploited, CISA KEV, EU KEV, every
distinct article source, Microsoft's own description of a story, a detections.ai Intel report. Shown but not counted:
EPSS (a score), KQL and detections.ai queries (tools for hunting, not evidence). Exit 0 always.
"""
import datetime as dt, json, os, re, sys

RX = re.compile(r"\bCVE-\d{4}-\d{4,7}\b")


def load(p, d):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return d


def short(name):
    """'Cloud Securityblog (Anders Kristiansen, Azure ...)' -> 'Cloud Securityblog'"""
    n = re.sub(r"\s*\(.*\)$", "", name or "").strip()
    return {"FBI IC3 - cybersecurity advisories and FLASH alerts": "FBI IC3", "FBI IC3 - public service announcements": "FBI IC3",
            "CERT-EU Security Advisories": "CERT-EU"}.get(name, n) or name


def kind_of(name, sn):
    if sn.startswith("CERT"):
        return "cert"
    if (name or "").startswith("Microsoft ") or (name or "").startswith("MSRC"):
        return "ms"
    return "news"


def main():
    site = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
    data = os.path.join(site, "data")
    ms = load(os.path.join(data, "msrc.json"), {})
    th = load(os.path.join(data, "threats.json"), {})
    kq = load(os.path.join(data, "kql-found.json"), {})
    da = load(os.path.join(data, "detectionsai.json"), {})
    C = {}

    def cve(i):
        return C.setdefault(i, {"c": [], "keys": set(), "groups": set(), "n": 0})

    def chip(rec, kind, label, url, counts):
        key = kind + ":" + label
        if key in rec["keys"]:
            return
        rec["keys"].add(key)
        rec["c"].append([kind, label, url or ""])
        if counts:
            # one publisher counts once: Microsoft's blogs (Threat Intelligence, Security Blog, Incident Response...)
            # and "Microsoft described" are one confirmation, not four
            g = "microsoft" if kind == "ms" else key
            if g not in rec["groups"]:
                rec["groups"].add(g)
                rec["n"] += 1

    byid = {c.get("id"): c for c in ms.get("items") or []}
    for c in byid.values():
        if not (c.get("our") or c.get("exploited") == "Yes"):
            continue
        r = cve(c["id"])
        if c.get("exploited") == "Yes":
            chip(r, "msrc", "MSRC exploited", "https://msrc.microsoft.com/update-guide/vulnerability/" + c["id"], True)
        if c.get("euKev"):
            chip(r, "eukev", "EU KEV", "https://euvd.enisa.europa.eu/vulnerability/" + c["euvd"] if c.get("euvd") else "https://euvd.enisa.europa.eu", True)
    for k in th.get("kev") or []:
        if k.get("cve"):
            chip(cve(k["cve"]), "cisa", "CISA KEV", "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?search_api_fulltext=" + k["cve"], True)
    for a in th.get("articles") or []:
        ids = set(a.get("cves") or []) | set(RX.findall((a.get("title") or "") + " " + (a.get("summary") or "")))
        for i in ids:
            if i in C or i in byid:
                s = short(a.get("source"))
                chip(cve(i), kind_of(a.get("source"), s), s, a.get("link"), True)
    for i, L in (da.get("intel") or {}).items():
        if RX.fullmatch(i) and L:
            chip(cve(i), "daintel", "detections.ai Intel", (L[0] or {}).get("url"), True)
    # not counted: EPSS, KQL, detections.ai queries - added last so the counted chips come first
    for i, r in C.items():
        c = byid.get(i) or {}
        if c.get("epss") is not None:
            chip(r, "epss", "EPSS %s%%" % (("%.1f" % (c["epss"] * 100)) if c["epss"] >= 0.99 or c["epss"] < 0.1 else "%d" % round(c["epss"] * 100)), "", False)
    nk = {}
    for q in kq.get("queries") or []:
        for i in q.get("cves") or []:
            nk[i] = nk.get(i, 0) + 1
    for i, k in nk.items():
        if i in C:
            chip(C[i], "kql", "KQL · %d" % k, "#tab=hunting&q=" + i, False)
    for i, L in (da.get("cves") or {}).items():
        if i in C and L:
            chip(C[i], "daq", "detections.ai · %d" % len(L), "", False)
    S = {}
    for s in th.get("stories") or []:
        r = {"c": [], "keys": set(), "groups": set(), "n": 0}
        for name in s.get("sources") or []:
            sn = short(name)
            chip(r, kind_of(name, sn), sn, "", True)
        if ((s.get("microsoft") or {}).get("status")) == "described":
            chip(r, "ms", "Microsoft described", "", True)
        for i in s.get("cves") or []:
            for kind, label, url in (C.get(i) or {}).get("c", []):
                if kind in ("msrc", "cisa", "eukev"):
                    chip(r, kind, label, url, True)
        if (s.get("kql") or 0) > 0:
            chip(r, "kql", "KQL · %d" % s["kql"], "", False)
        S[s.get("id")] = r
    out = {"generated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
           "about": "Who confirms each CVE and Threat Research story (CLAUDE.md 5in). c = [kind, label, url]; n = independent confirmations "
                    "(MSRC exploited, CISA KEV, EU KEV, distinct article sources, Microsoft description, detections.ai Intel). "
                    "EPSS, KQL and detections.ai queries are shown but not counted.",
           "cves": {i: {"c": r["c"], "n": r["n"]} for i, r in sorted(C.items()) if r["c"]},
           "stories": {i: {"c": r["c"], "n": r["n"]} for i, r in S.items() if r["c"]}}
    p = os.path.join(data, "confirm.json")
    old = load(p, {})
    if {k: v for k, v in old.items() if k != "generated"} == {k: v for k, v in out.items() if k != "generated"}:
        print("confirm: no change (%d CVEs, %d stories)" % (len(out["cves"]), len(out["stories"])))
        return 0
    with open(p, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    two = sum(1 for v in out["cves"].values() if v["n"] >= 2)
    print("confirm: %d CVEs (%d with 2+ confirmations), %d stories (%d with 2+)" %
          (len(out["cves"]), two, len(out["stories"]), sum(1 for v in out["stories"].values() if v["n"] >= 2)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
