#!/usr/bin/env python3
"""collect_msrc.py - the MSRC tab: Microsoft's security updates, release by release (CLAUDE.md 5if).

  python3 tools/collect_msrc.py            # writes site/data/msrc.json and data/msrc/

Why (30 XI 2026, owner: "a separate tab in the vertical menu just for MSRC - and the other tabs take us there?").
The portal knew only the CVEs its briefs named (tools/msrc_cves.py, msrc-cves.json, 370 CVEs). This reads every CVE
of the current and the previous release from the public MSRC Security Update Guide API (no credentials), leaves out
Azure Linux (Mariner) and Microsoft Edge (Chromium) - their own streams - and marks the products the portal tracks.

Between two reads: new CVE, exploited No -> Yes, publicly disclosed No -> Yes, severity changed, and a new revision
(MSRC re-publishes a CVE with a revision note). A release that cannot be read keeps its CVEs from the last read.
Exit 0 always.
"""
import datetime as dt, hashlib, html, json, os, re, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "data", "msrc.json")
MEM = os.path.join(ROOT, "data", "msrc")
SNAP = os.path.join(MEM, "snapshot.json")
API = "https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability?$filter="
KEEP_DAYS = 90
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
# the products this portal tracks (5if, tuned on the X-XI 2026 releases: 2 576 CVEs -> about 600): identity (Entra, AD,
# AD FS, Kerberos, NTLM, LSA, Netlogon, certificates, Windows Hello), device management and security (Intune / MDM,
# Defender, BitLocker, SmartScreen, Group Policy), remote access (Remote Desktop), Exchange, SharePoint, Teams, OneDrive,
# the Office and Microsoft 365 apps, Copilot for Microsoft 365, Purview, Power Platform. Not: the Windows kernel, drivers
# and other OS components - listed under All with no "ours" mark.
OUR = re.compile(r"(entra|azure active directory|active directory|kerberos|ntlm|\blsa|local security authority|netlogon|ldap|"
                 r"certificate|authentication|windows hello|bitlocker|smartscreen|defender|intune|device management|remote desktop|"
                 r"exchange|sharepoint|teams|outlook|onedrive|microsoft office|microsoft 365|m365 copilot|purview|authenticator|"
                 r"windows admin center|windows security|credential|group policy|dynamics 365|power automate|power apps|"
                 r"security account manager|edge for (ios|android))", re.I)
NOT_OURS = re.compile(r"github", re.I)


def log(m):
    print("[msrc] " + m, flush=True)


def load(p, d):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def save(p, o, indent=None):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False, indent=indent, separators=None if indent else (",", ":"), sort_keys=True)
        f.write("\n")
    os.replace(tmp, p)


def get_release(rel):
    q = "releaseNumber eq '%s' and isMariner eq false and tag ne 'Microsoft Edge (Chromium-based)'" % rel
    url, rows, pages = API + urllib.parse.quote(q, safe="") + "&$top=500", [], 0
    while url and pages < 12:
        req = urllib.request.Request(url, headers={"User-Agent": "MS_SOC portal (github.com/wpiotrw/MS_SOC)", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            j = json.load(r)
        rows += j.get("value") or []
        url, pages = j.get("@odata.nextLink"), pages + 1
    return rows


def strip(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h or ""))).strip()


def slim(x):
    prod = x.get("tag") or ""
    kbs = sorted({str(a.get("articleName")) for a in (x.get("articles") or []) if re.match(r"^\d{6,8}$", str(a.get("articleName") or ""))})[:6]
    return {"id": x.get("cveNumber"), "title": (x.get("cveTitle") or "")[:200], "product": prod,
            "our": bool(OUR.search(prod)) and not NOT_OURS.search(prod), "release": x.get("releaseNumber") or "",
            "released": (x.get("releaseDate") or "")[:10], "updated": (x.get("latestRevisionDate") or "")[:10],
            "revisions": len(x.get("revisions") or []), "severity": x.get("severity") or "", "impact": x.get("impact") or "",
            "cvss": x.get("baseScore") or "", "exploited": x.get("exploited") or "", "disclosed": x.get("publiclyDisclosed") or "",
            "action": bool(x.get("customerActionRequired")), "cwe": (x.get("cweList") or [])[:2], "kb": kbs,
            "cna": x.get("issuingCna") or "", "desc": strip(x.get("description"))[:280]}



# CLAUDE.md 5im (21 XII 2026, owner: "all of them, but filtered to the technologies GuardZilla supports"): two scores
# next to each CVE of the products we track (c["our"]) and every exploited one - the same filter as the rest of the tab.
#   epss / epssPct - FIRST EPSS (https://www.first.org/epss): probability of exploitation in the next 30 days and its
#                    percentile; free, no registration, attribution asked. Batches of 100 CVEs (the API is for lookups,
#                    not a full copy - about 6 calls a run).
#   euKev          - ENISA EUVD: the day the EU Known Exploited Vulnerabilities catalogue lists it as exploited
#                    (search vendor=Microsoft, exploited=true - 3 pages of 100).
# A source that fails keeps the previous run's values. Runs inside roadmap.yml (twice a day) - no new workflow.
EPSS_API = "https://api.first.org/data/v1/epss?cve="
EUVD_API = "https://euvdservices.enisa.europa.eu/api/search?vendor=Microsoft&exploited=true&size=100&page="


def _getjson(url):
    req = urllib.request.Request(url, headers={"User-Agent": "MS_SOC-portal (github.com/wpiotrw/MS_SOC)", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))


def enrich(items, prev_items):
    prev = {c.get("id"): c for c in prev_items or []}
    want = [c for c in items if c.get("our") or c.get("exploited") == "Yes"]
    st = {"epss": "ok", "euKev": "ok"}
    epss = {}
    try:
        ids = [c["id"] for c in want]
        for i in range(0, len(ids), 100):
            for row in _getjson(EPSS_API + ",".join(ids[i:i + 100])).get("data") or []:
                epss[row["cve"]] = (round(float(row["epss"]), 4), round(float(row["percentile"]), 4))
    except Exception as e:
        st["epss"] = "failed: " + str(e)[:120]
        epss = None
    eu = {}
    try:
        for page in range(0, 10):
            rows = (_getjson(EUVD_API + str(page)) or {}).get("items") or []
            for x in rows:
                since = x.get("exploitedSince") or ""
                try:
                    d = dt.datetime.strptime(since.split(",")[0] + "," + since.split(",")[1], "%b %d, %Y").strftime("%Y-%m-%d")
                except Exception:
                    d = None
                for a in (x.get("aliases") or "").split():
                    if a.startswith("CVE-"):
                        eu[a] = {"since": d, "euvd": x.get("id")}
            if len(rows) < 100:
                break
    except Exception as e:
        st["euKev"] = "failed: " + str(e)[:120]
        eu = None
    n_e = n_k = 0
    for c in want:
        p = prev.get(c["id"], {})
        if epss is not None:
            if c["id"] in epss:
                c["epss"], c["epssPct"] = epss[c["id"]]
        elif p.get("epss") is not None:
            c["epss"], c["epssPct"] = p.get("epss"), p.get("epssPct")
        k = (eu or {}).get(c["id"]) if eu is not None else ({"since": p.get("euKev"), "euvd": p.get("euvd")} if p.get("euKev") else None)
        if k:
            c["euKev"], c["euvd"] = k["since"] or "listed", k["euvd"]
        n_e += c.get("epss") is not None
        n_k += bool(c.get("euKev"))
    st.update({"withEpss": n_e, "euKev": st["euKev"], "inEuKev": n_k, "checked": len(want)})
    log("epss %s (%d), EU KEV %s (%d of %d)" % (st["epss"], n_e, st["euKev"], n_k, len(want)))
    return st


def main():
    now = dt.datetime.now(dt.timezone.utc)
    day = os.environ.get("SOC_DATE") or now.strftime("%Y-%m-%d")
    y, m = now.year, now.month
    rels = ["%d-%s" % (y, MON[m - 1]), "%d-%s" % (y if m > 1 else y - 1, MON[m - 2])]
    prev_out = load(OUT, {})
    snap = load(SNAP, {})
    base = not snap
    cur, R = {}, []
    for rel in rels:
        st = {"release": rel}
        try:
            rows = get_release(rel)
            for x in rows:
                s = slim(x)
                if s["id"]:
                    cur[s["id"]] = s
            st.update({"state": "ok", "cves": len(rows)})
        except Exception as e:
            st.update({"state": "failed", "error": str(e)[:200]})
            for k, v in snap.items():
                if v.get("release") == rel:
                    cur[k] = v
        log("%s: %s" % (rel, st.get("cves", st.get("error"))))
        R.append(st)
    if not any(r["state"] == "ok" for r in R):
        log("no release read - nothing written")
        return 0
    cut = (dt.date.fromisoformat(day) - dt.timedelta(days=KEEP_DAYS)).isoformat()
    events = [e for e in prev_out.get("events", []) if e.get("day", "") >= cut]
    if not base:
        events = [e for e in events if e.get("day") != day]
        old = load(os.path.join(MEM, "snapshot.prev.json"), {}) if prev_out.get("read", "")[:10] == day else snap
        if not old:
            old = snap
        for k, c in cur.items():
            o = old.get(k)
            ev = {"day": day, "id": k, "title": c["title"], "product": c["product"], "our": c["our"], "severity": c["severity"]}
            if o is None:
                events.append(dict(ev, kind="new"))
                continue
            if o.get("exploited") != "Yes" and c["exploited"] == "Yes":
                events.append(dict(ev, kind="exploited"))
            if o.get("disclosed") != "Yes" and c["disclosed"] == "Yes":
                events.append(dict(ev, kind="disclosed"))
            if o.get("severity") and c["severity"] and o.get("severity") != c["severity"]:
                events.append(dict(ev, kind="severity", before=o.get("severity"), after=c["severity"]))
            if (c.get("revisions") or 0) > (o.get("revisions") or 0) and c.get("updated") != o.get("updated"):
                events.append(dict(ev, kind="revised", before=o.get("updated"), after=c.get("updated")))
        if prev_out.get("read", "")[:10] != day:
            save(os.path.join(MEM, "snapshot.prev.json"), snap or cur)
    else:
        save(os.path.join(MEM, "snapshot.prev.json"), cur)
    events.sort(key=lambda e: (e["day"], e["kind"], e["id"]), reverse=True)
    items = sorted(cur.values(), key=lambda c: (c["released"], c["id"]), reverse=True)
    enr = enrich(items, prev_out.get("items"))
    cnt = lambda f: sum(1 for c in items if f(c))
    out = {"read": now.strftime("%Y-%m-%dT%H:%MZ"), "baseline": prev_out.get("baseline") or day, "source": "https://api.msrc.microsoft.com/sug/v2.0 (public MSRC Security Update Guide API)",
           "releases": R, "items": items, "events": events, "enrich": enr,
           "enrichSources": {"epss": "https://www.first.org/epss", "euKev": "https://euvd.enisa.europa.eu"},
           "counts": {"cves": len(items), "our": cnt(lambda c: c["our"]), "exploited": cnt(lambda c: c["exploited"] == "Yes"),
                      "disclosed": cnt(lambda c: c["disclosed"] == "Yes"), "critical": cnt(lambda c: c["severity"] == "Critical"),
                      "ourCritical": cnt(lambda c: c["our"] and c["severity"] == "Critical")}}
    save(OUT, out)
    save(SNAP, cur)
    log("cves %d (ours %d, exploited %d, critical %d), events %d, baseline %s" % (len(items), out["counts"]["our"], out["counts"]["exploited"], out["counts"]["critical"], len(events), out["baseline"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
