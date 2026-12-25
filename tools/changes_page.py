#!/usr/bin/env python3
"""changes_page.py - the "What changed" page (/diff/) and its 7-day view (/week/), CLAUDE.md 5eq (21 X 2026).

  python3 tools/changes_page.py [SITE]          # SITE = site (default)

Owner, 21 X 2026: "the diff and week pages show the data far worse and less approachably than the main page; it is very
hard to catch any change - in Graph API, components, roles; rethink both pages tab by tab, section by section" -
decisions: one page with a period switch (since the previous brief | last 7 days), technology as a filter, build it all.

What it does (code only, run by the "Code refresh" workflow after every published run):
  1. site/data/changes-7d.json - the last 7 days of the change register (site/data/changelog.json, written by
     make_diff.py in both routines) cut to what a reader acts on: bookkeeping is dropped (version counters, "changed"
     dates, link checks, rows leaving a rolling list, the watch list itself), the fields of one item are merged into ONE
     record (a Graph permission's endpoints, privilege level and consent in one row), plus the dated events of the
     portal's own data files that the register does not carry: first-party apps (state `fpa.chg`), campaigns
     (campaigns.json), baselines (baselines.json), Threat Research (threats.json), preview-to-GA (doc-ga.json),
     Graph API Radar (graph-radar.json, 5ft), M365 endpoints (m365-endpoints.json, 5fu), M365 Roadmap (roadmap.json, 5hw).
  2. site/diff/index.html and site/week/index.html - the page itself, from tools/changes_app.html (same file; /week/
     opens on "Last 7 days" and offers printing). A page a routine wrote there before (make_diff.py's full comparison,
     write_week()'s summary) is moved aside first: site/diff/full.html, site/week/print.html - both stay linked.
Exit 0 always; prints one line.
"""
import datetime as dt, glob, gzip, json, os, re, shutil, sys

MARK = "data-changes-app"
DAYS = 7
DROP_FIELDS = {"version", "changed", "kind", "Link status", "Link", "Source link", "Newest article", "Note",
               "left the list", "watched", "page", "baseline"}
DROP_KIND_FIELD = {("removed", "what's new"), ("removed", "dated"), ("removed", "left the list")}
PRODUCT = {"Graph API": "Microsoft Graph", "Roles": "Entra"}
TAB_ALIAS = {"Graph endpoints": "Graph API", "Source text": "Microsoft Learn"}


def load(p, default=None):
    try:
        if p.endswith(".gz"):
            return json.load(gzip.open(p, "rt", encoding="utf-8"))
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


def newest_state(site):
    days = sorted(f for f in os.listdir(os.path.join(site, "data")) if re.match(r"^\d{4}-\d{2}-\d{2}\.json(\.gz)?$", f))
    for f in reversed(days):
        d = load(os.path.join(site, "data", f))
        if d:
            return f[:10], (d.get("soc-brief-state") or d.get("state") or {})
    return "", {}


def clip(s, n):
    s = "" if s is None else str(s)
    return s if len(s) <= n else s[: n - 1] + "…"


MON = {m: n for n, m in enumerate("january february march april may june july august september october november december".split(), 1)}


def reread_whatsnew(entries):
    """CLAUDE.md 5js-d (25 XII 2026): positions of "what's new" records that are not new. A re-read of Microsoft's what's-new
    pages registers old entries again (25 XII: 304 "added", among them March 2026). Dropped: an entry whose month is older
    than the month before the day we saw it, and one whose opening words the register already holds for that product."""
    bad, seen = set(), set()
    for n, e in sorted(enumerate(entries), key=lambda x: x[1].get("seen", "")):
        if e.get("field") != "what's new" or e.get("kind") != "added":
            continue
        m = re.match(r"(\w+) (\d{4})", str(e.get("after") or ""))
        d = str(e.get("seen") or "")
        old = bool(m and m[1].lower() in MON and len(d) >= 7 and int(m[2]) * 12 + MON[m[1].lower()] < int(d[:4]) * 12 + int(d[5:7]) - 1)
        k = (e.get("product"), e.get("after"), re.sub(r"\W+", " ", str(e.get("title") or "").lower()).strip()[:28])
        if old or k in seen:
            bad.add(n)
        seen.add(k)
    return bad


def merge_register(entries, lo):
    """one record per (day, tab, kind, id); bookkeeping fields dropped; a change left with no field is dropped"""
    out, idx, dropped = [], {}, 0
    bad = reread_whatsnew(entries)
    for n, e in enumerate(entries):
        if e.get("seen", "") < lo:
            continue
        if n in bad:
            dropped += 1
            continue
        f = e.get("field")
        if f in DROP_FIELDS or (e.get("kind"), f) in DROP_KIND_FIELD:
            dropped += 1
            continue
        tab = TAB_ALIAS.get(e.get("tab"), e.get("tab"))
        k = (e["seen"], tab, e.get("kind"), e.get("id"))
        r = idx.get(k)
        if not r:
            r = {"d": e["seen"], "tab": tab, "k": e.get("kind"), "id": clip(e.get("id"), 200),
                 "t": clip(e.get("title") or "", 220), "u": e.get("url") or "", "p": e.get("product") or PRODUCT.get(tab, ""),
                 "w": e.get("weight"), "t0": bool(e.get("tier0")), "ms": e.get("msDate") or "", "f": []}
            if e.get("tab") == "Source text":
                r["src"] = "page text"
            idx[k] = r
            out.append(r)
        if f and f not in ("dated", "published", "what's new", "grantable here"):
            r["f"].append([clip(f, 80), clip(e.get("before"), 300), clip(e.get("after"), 300), clip(e.get("detail") or "", 400)])
        elif f:
            r.setdefault("x", clip(f + (": " + str(e.get("after")) if e.get("after") else ""), 120))
    out = [r for r in out if r["k"] != "changed" or r["f"]]
    return out, dropped


def extras(site, state, lo, hi):
    X = []
    # first-party apps: state fpa.chg {d, t: added|renamed|redirects|scopes|foci, id, n, a/b or add/rem, na/nr, src}
    FPA = {"added": "new app", "renamed": "name", "redirects": "redirect URIs", "scopes": "delegated scopes", "foci": "family of client IDs (FOCI)"}
    for c in ((state.get("fpa") or {}).get("chg") or []):
        d = str(c.get("d") or "")[:10]
        if not (lo <= d <= hi):
            continue
        t = c.get("t") or "change"
        lst = lambda L: ", ".join(str(x[1] if isinstance(x, list) and len(x) > 1 else x) for x in (L or [])[:4])
        if t == "added":
            f = [["first seen", "", "in " + (c.get("src") or "tenant"), ""]]
        elif t in ("redirects", "scopes"):
            na, nr = c.get("na") or len(c.get("add") or []), c.get("nr") or len(c.get("rem") or [])
            f = [[FPA[t], "", ("+%d" % na if na else "") + (" −%d" % nr if nr else ""),
                  clip(("+ " + lst(c.get("add")) if c.get("add") else "") + (" − " + lst(c.get("rem")) if c.get("rem") else ""), 400)]]
        else:
            f = [[FPA.get(t, t), clip(c.get("b"), 160), clip(c.get("a"), 160), ""]]
        X.append({"d": d, "tab": "First-party apps", "k": "added" if t == "added" else "changed", "id": c.get("id") or "",
                  "t": clip(c.get("n") or c.get("id"), 160), "u": "", "p": "Entra", "w": None, "t0": t in ("scopes", "foci"), "f": f})
    camp = load(os.path.join(site, "data", "campaigns.json"), {}) or {}
    names = {c.get("id"): c for c in camp.get("campaigns") or []}
    for e in camp.get("events") or []:
        d = str(e.get("day") or "")[:10]
        if lo <= d <= hi:
            cc = names.get(e.get("cid")) or {}
            X.append({"d": d, "tab": "Campaigns", "k": "added" if e.get("type") in ("new", "created") else "changed",
                      "id": e.get("cid") or "", "t": clip(e.get("name") or cc.get("name"), 200), "u": "", "p": cc.get("tech") or "",
                      "w": None, "t0": False, "f": [[e.get("type") or "event", "", clip(e.get("now") or "", 80), clip(e.get("text") or "", 300)]]})
    base = load(os.path.join(site, "data", "baselines.json"), {}) or {}
    for e in base.get("events") or []:
        d = str(e.get("day") or "")[:10]
        if lo <= d <= hi:
            ty = e.get("type") or ""
            X.append({"d": d, "tab": "Security baselines", "k": "added" if ty.endswith(("added", "-new", "-version")) or ty in ("release", "new") else "removed" if ty.endswith(("removed", "-gone")) else "changed",   # 5fq: test-new / policy-new are additions
                      "id": e.get("id") or "", "t": clip(e.get("title"), 200), "u": e.get("url") or "", "p": e.get("tech") or e.get("src") or "",
                      "w": None, "t0": False, "f": [[ty, "", ", ".join(e.get("what") or []), e.get("src") or ""]]})
    # 5ft (30 X 2026, owner: "Graph radar in /week too"): settings our tenant returned before $metadata knew them (one record
    # each), and the $metadata changes grouped per day, version and type (a weekly schema sync holds hundreds of properties)
    rad = load(os.path.join(site, "data", "graph-radar.json"), {}) or {}
    ST5 = {"new": "undocumented", "learn": "on Learn, not in $metadata", "v1": "in v1.0, missing from beta $metadata"}
    for u in ((rad.get("tenant") or {}).get("undocumented") or []):
        d = str(u.get("first") or "")[:10]
        if lo <= d <= hi:
            nm = (u.get("type") or "") + "." + (u.get("leaf") or str(u.get("prop") or "").split(".")[-1])
            X.append({"d": d, "tab": "Graph API Radar", "k": "added", "id": nm, "t": clip(u.get("human") or nm, 200), "u": "", "p": u.get("cat") or "Microsoft Graph",
                      "w": None, "t0": False,
                      "f": [["our tenant returns it · " + ST5.get(u.get("status") or "new", ""), "", nm, clip((u.get("note") or {}).get("what") or "", 300)]]})
    KL = {"type-new": "new type", "prop-new": "new property", "nav-new": "new navigation", "op-new": "new action / function", "member-new": "new enum value",
          "root-new": "new entity set", "prop-type": "property type changed", "type-removed": "type removed", "prop-removed": "property removed",
          "nav-removed": "navigation removed", "op-removed": "action / function removed", "member-removed": "enum value removed"}
    grp = {}
    for e in rad.get("events") or []:
        d = str(e.get("day") or "")[:10]
        if e.get("kind") == "tenant-undocumented" or not (lo <= d <= hi):
            continue
        g = grp.setdefault((d, e.get("ver") or "", e.get("type") or ""), {"kinds": {}, "cat": e.get("cat") or "", "prom": False})
        g["kinds"].setdefault(e.get("kind"), []).append(e.get("name") or "")
        g["prom"] = g["prom"] or bool(e.get("promoted"))
    for (d, ver, ty), g in grp.items():
        ks = set(g["kinds"])
        k = "added" if all(x.endswith("-new") for x in ks) else "removed" if all(x.endswith("-removed") for x in ks) else "changed"
        X.append({"d": d, "tab": "Graph API Radar", "k": k, "id": ty, "t": clip(ty + " (Graph " + ver + (", promoted to v1.0" if g["prom"] else "") + ")", 200), "u": "",
                  "p": g["cat"] or "Microsoft Graph", "w": None, "t0": False,
                  "f": [[KL.get(kd, kd), "", "%d" % len(v), clip(", ".join(v[:10]) + (" …" if len(v) > 10 else ""), 300)] for kd, v in sorted(g["kinds"].items())]})
    # 5fu (30 X 2026): Microsoft 365 URLs and IP address ranges - one record per change record of a version in the window
    mep = load(os.path.join(site, "data", "m365-endpoints.json"), {}) or {}
    MK = {k: v for k, v in (mep.get("impact") or {}).items()}
    for c in mep.get("changes") or []:
        d = str(c.get("day") or "")[:10]
        if not (lo <= d <= hi):
            continue
        kinds = [(MK.get(i) or [i, "none"])[1] for i in c.get("impact") or []]
        k = "added" if "act" in kinds else "removed" if "tidy" in kinds else "changed"
        labs = ", ".join((MK.get(i) or [i])[0] for i in c.get("impact") or []) or (c.get("disposition") or "change")
        f = []
        for lab, key in (("added URLs", "addUrls"), ("added IP ranges", "addIps"), ("removed URLs", "remUrls"), ("removed IP ranges", "remIps")):
            if c.get(key):
                f.append([lab, "", "%d" % len(c[key]), clip(", ".join(c[key][:12]) + (" …" if len(c[key]) > 12 else ""), 400)])
        if c.get("effective"):
            f.append(["effective date", "", c["effective"], "allow it before this day"])
        X.append({"d": d, "tab": "M365 endpoints", "k": k, "id": "set %s · version %s" % (c.get("set"), c.get("version")),
                  "t": clip("%s · endpoint set %s · %s" % (c.get("areaName") or c.get("area") or "Microsoft 365", c.get("set"), labs), 220),
                  "u": mep.get("list") or "", "p": "Microsoft 365 network", "w": None, "t0": False, "f": f or [[labs, "", "", ""]]})
    # 5hw (28 XI 2026): Microsoft 365 Roadmap - one record per change the Roadmap reader saw in the window (new item,
    # status, planned month later / earlier, preview, phase, title, removed), only the tracked technologies
    rmd = load(os.path.join(site, "data", "roadmap.json"), {}) or {}
    rby = {i.get("id"): i for i in rmd.get("items") or []}
    RK = {"new": "added", "removed": "removed"}
    RL = {"status": "status", "date": "planned month", "preview": "preview month", "phase": "release phase", "title": "title"}
    for e in rmd.get("events") or []:
        d = str(e.get("day") or "")[:10]
        if not (lo <= d <= hi):
            continue
        it = rby.get(e.get("id")) or {}
        val = lambda v: ", ".join(v) if isinstance(v, list) else (v or "")
        if e.get("kind") == "new":
            f = [["new item", "", val(e.get("after")), "planned %s" % (it.get("when") or "—")]]
        elif e.get("kind") == "removed":
            f = [["removed from Microsoft's Roadmap", val(e.get("before")), "", ""]]
        else:
            f = [[RL.get(e.get("kind"), e.get("kind")), val(e.get("before")), val(e.get("after")), {"later": "later than planned", "earlier": "earlier than planned"}.get(e.get("move") or "", "")]]
        X.append({"d": d, "tab": "M365 Roadmap", "k": RK.get(e.get("kind"), "changed"), "id": "RM%s" % e.get("id"),
                  "t": clip("RM%s · %s" % (e.get("id"), e.get("title") or it.get("title") or ""), 220),
                  "u": it.get("url") or "https://www.microsoft.com/microsoft-365/roadmap?id=%s" % e.get("id"),
                  "p": ", ".join(e.get("tech") or it.get("tech") or []) or "Microsoft 365", "w": None, "t0": False, "f": f})
    # 5ie (30 XI 2026, owner: "are all tabs and functions detected and reported in the afternoon diff?"): the sources
    # added after the diff was built - In development (indev.json, 5hy), the KQL library (kql/index.json) with
    # detections.ai (detectionsai.json, 5ic: links only) and the portal's own updates (portal-updates.json, 5hz)
    ivd = load(os.path.join(site, "data", "indev.json"), {}) or {}
    IK = {"new": "added", "removed": "removed"}
    IL = {"text": "description changed", "title": "renamed", "area": "moved to another area", "shipped": "left the page - now on What's new"}
    ipn = {"intune": "Intune", "w365-enterprise": "Windows 365 Enterprise", "w365-business": "Windows 365 Business", "w365-agents": "Windows 365 for Agents"}
    iby = {i.get("id"): i for i in (ivd.get("items") or []) + (ivd.get("gone") or [])}
    for e in ivd.get("events") or []:
        d = str(e.get("day") or "")[:10]
        if not (lo <= d <= hi):
            continue
        it = iby.get(e.get("id")) or {}
        if e.get("kind") == "new":
            f = [["new on the page", "", e.get("area") or "", ""]]
        elif e.get("kind") == "removed":
            f = [["left the page", "", "", "not found on What's new"]]
        elif e.get("kind") in ("area", "title"):
            f = [[IL[e["kind"]], e.get("before") or "", e.get("after") or "", ""]]
        else:
            f = [[IL.get(e.get("kind"), e.get("kind")), "", (e.get("shipped") or {}).get("section", ""), ""]]
        X.append({"d": d, "tab": "In development", "k": IK.get(e.get("kind"), "changed"), "id": e.get("id"),
                  "t": clip("%s · %s" % (ipn.get(e.get("page"), e.get("product") or ""), e.get("title") or it.get("title") or ""), 220),
                  "u": ((e.get("shipped") or {}).get("url") if e.get("kind") == "shipped" else it.get("url")) or "",
                  "p": e.get("product") or "", "w": None, "t0": False, "f": f})
    kix = load(os.path.join(site, "kql", "index.json"), []) or []
    for q in kix if isinstance(kix, list) else []:
        d = str(q.get("date") or "")[:10]
        if not (lo <= d <= hi):
            continue
        X.append({"d": d, "tab": "KQL", "k": "added", "id": q.get("file"), "t": clip(q.get("title") or q.get("file"), 220),
                  "u": q.get("link") or "", "p": q.get("product") or "", "w": None, "t0": False,
                  "f": [["new query in the KQL library", "", {"brief": "from the brief", "incident-note": "our incident analysis", "article": "from an article", "repo": "community repository"}.get(q.get("kind"), q.get("kind") or ""), q.get("author") or ""]]})
    dai = load(os.path.join(site, "data", "detectionsai.json"), {}) or {}
    seen = set()
    for q in (dai.get("daily") or []):
        d = str(q.get("created") or "")[:10]
        if not (lo <= d <= hi) or q.get("url") in seen:
            continue
        seen.add(q.get("url"))
        X.append({"d": d, "tab": "KQL", "k": "added", "id": q.get("id"), "t": clip(q.get("title"), 220), "u": q.get("url") or "",
                  "p": ", ".join(q.get("platforms") or []), "w": None, "t0": False,
                  "f": [["new on detections.ai (link only)", "", q.get("author") or "", "%s copies" % q.get("copies", 0)]]})
    # 5if (30 XI 2026): the MSRC tab - new CVEs of the tracked technologies, every exploited / publicly disclosed flag,
    # severity change and revision (msrc.json); a new CVE outside the tracked products is left to the tab itself
    msd = load(os.path.join(site, "data", "msrc.json"), {}) or {}
    mby = {c.get("id"): c for c in msd.get("items") or []}
    MK = {"new": "added"}
    ML = {"new": "new CVE", "exploited": "exploited", "disclosed": "publicly disclosed", "severity": "severity", "revised": "revised"}
    for e in msd.get("events") or []:
        d = str(e.get("day") or "")[:10]
        c = mby.get(e.get("id")) or {}
        if not (lo <= d <= hi) or (e.get("kind") == "new" and not e.get("our") and c.get("exploited") != "Yes"):
            continue
        k = e.get("kind")
        f = [[ML.get(k, k), e.get("before") or ("No" if k in ("exploited", "disclosed") else ""),
              e.get("after") or ("Yes" if k in ("exploited", "disclosed") else c.get("release") or ""),
              "%s · CVSS %s" % (c.get("severity") or e.get("severity") or "", c.get("cvss") or "—")]]
        X.append({"d": d, "tab": "MSRC", "k": MK.get(k, "changed"), "id": e.get("id"),
                  "t": clip("%s · %s" % (e.get("id"), e.get("title") or c.get("title") or ""), 220),
                  "u": "https://msrc.microsoft.com/update-guide/vulnerability/%s" % e.get("id"), "p": e.get("product") or c.get("product") or "",
                  "w": None, "t0": k == "exploited", "f": f})
    # 5ij (17 XII 2026): Graph permission changes our tenant saw (graph-sp-history.json, read every 3 h) - the briefs of
    # 16-17 XII missed nine names that became grantable, so /diff takes the tenant's own record too
    TK = {"added": ("added", "became grantable"), "removed": ("removed", "removed from the service"), "type-added": ("changed", "type added"),
          "type-removed": ("changed", "type removed"), "consent": ("changed", "consent"), "enabled": ("changed", "enabled"), "text": ("changed", "consent text")}
    gsh = load(os.path.join(site, "data", "graph-sp-history.json"), {}) or {}
    for e in gsh.get("events") or []:
        d = str(e.get("day") or "")[:10]
        if e.get("surface") != "permission" or e.get("change") not in TK or not (lo <= d <= hi):
            continue
        k, lab = TK[e.get("change")]
        X.append({"d": d, "tab": "Graph API", "k": k, "id": e.get("name"), "t": clip("%s · %s in our tenant" % (e.get("name"), lab), 200), "u": "",
                  "p": "Microsoft Graph", "f": [[lab, clip(str(e.get("before") or ""), 80), clip(str(e.get("after") or ""), 120), "seen %s UTC" % str(e.get("seen") or "")[11:16]]]})
    pud = load(os.path.join(site, "data", "portal-updates.json"), {}) or {}
    for u in pud.get("updates") or []:
        d = str(u.get("date") or "")[:10]
        if not (lo <= d <= hi):
            continue
        X.append({"d": d, "tab": "Portal", "k": {"new": "added", "fixed": "changed"}.get(u.get("type"), "changed"), "id": u.get("id"),
                  "t": clip(u.get("title"), 220), "u": "", "p": "Guardzilla portal", "w": None, "t0": False,
                  "f": [[u.get("type") or "", "", clip(u.get("text") or "", 200), ""]]})
    thr = load(os.path.join(site, "data", "threats.json"), {}) or {}
    arts = {a["id"]: a for a in thr.get("articles") or []}
    for s in thr.get("stories") or []:
        fs = str(s.get("firstSeen") or "")[:10]
        news = [arts[i] for i in s.get("articles") or [] if i in arts and lo <= str(arts[i].get("firstSeen") or "")[:10] <= hi]
        if lo <= fs <= hi or news:
            X.append({"d": max([fs] + [str(a.get("firstSeen"))[:10] for a in news]) if news else fs, "tab": "Threat Research",
                      "k": "added" if lo <= fs <= hi else "changed", "id": s.get("id"), "t": clip(s.get("title"), 220), "u": "", "p": ", ".join(s.get("areas") or [])[:80],
                      "w": None, "t0": True if s.get("curated") else False,
                      "f": [["new article" if not (lo <= fs <= hi) else "reported", "", (s.get("microsoft") or {}).get("status", ""),
                             clip("; ".join(a.get("source", "") + ": " + a.get("title", "") for a in news[:3]), 400)]]})
    ga = load(os.path.join(site, "data", "doc-ga.json"), {}) or {}
    for e in ga.get("events") or []:
        if lo <= e.get("date", "") <= hi:
            X.append({"d": e["date"], "tab": "Microsoft Learn", "k": "changed", "id": e["url"], "t": clip("Preview → GA: " + e.get("title", ""), 220),
                      "u": e["url"], "p": "Documentation", "w": 2, "t0": False,
                      "f": [["preview label", e.get("before", ""), e.get("title", ""), ("announced in What's new" if e.get("announced") else "not announced in What's new")]]})
    return X


# 5eq: "technology" is a filter over every tab (owner, 21 X: decision B). The register's `product` is a technology on some
# tabs and a SOURCE on others (Community Articles: "MC - Merill", "Hacker News"), so one family is derived per record:
# the product when it names one, else the first family named in the title / id.
TECH = [("Entra", r"\bentra\b|azure ad\b|azure active directory|conditional access|\bmfa\b|passkey|authenticator|cloud sync|entra id|\bpim\b|first-party app"),
        ("Microsoft Graph", r"\bgraph\b"),
        ("Defender", r"defender|\bmde\b|\bmdi\b|\bmdo\b|\bxdr\b"),
        ("Sentinel", r"sentinel"), ("Purview", r"purview|\bdlp\b|sensitivity label|insider risk|ediscovery"),
        ("Intune", r"intune|endpoint manager|autopilot"), ("Exchange", r"exchange|outlook|\bews\b"),
        ("Teams", r"\bteams\b"), ("SharePoint & OneDrive", r"sharepoint|onedrive"), ("Copilot", r"copilot|security copilot"),
        ("Windows", r"windows|\bad fs\b|\badfs\b|active directory|kerberos|bitlocker|\bwsus\b"), ("Azure", r"azure|\barc\b|foundry"),
        ("Threat intelligence", r"threat intel|storm-\d+|threat actor")]


def tech_of(r):
    for v in (r.get("p") or "", (r.get("t") or "") + " " + (r.get("id") or "")):
        for name, rx in TECH:
            if re.search(rx, v, re.I):
                return name
    return ""


def carry(full):
    """what other pages read from /diff/ keeps working: the main page fetches /diff/ for `<div id="diff-meta">` (the
    afternoon pass's items, §5cj) and for the text "what changed YYYY-MM-DD" (the age of the changes page, §5bz) -
    both are copied from the routine's page into the app"""
    try:
        h = open(full, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""
    out = []
    m = re.search(r'<div id="diff-meta"[^>]*>\s*</div>', h) or re.search(r'<div id="diff-meta"[^>]*>', h)
    if m:
        out.append(m.group(0) if m.group(0).endswith("</div>") else m.group(0) + "</div>")
    w = re.search(r"what changed (\d{4}-\d{2}-\d{2})", h)
    if w:
        out.append("<!-- what changed %s -->" % w.group(1))
    return "\n".join(out)


def fix_archive(site, full):
    """the evening routine moves the page it finds at site/diff/index.html to site/history/...-diff.html before writing
    its own - since 5eq that page is this app; the comparison it meant to keep is full.html, so it is put back there"""
    if not os.path.exists(full):
        return
    hs = sorted(glob.glob(os.path.join(site, "history", "*-diff.html")))
    if not hs:
        return
    h = hs[-1]
    if MARK in open(h, encoding="utf-8", errors="replace").read(4000):
        shutil.copyfile(full, h)


def _dmy(d):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", d or "")
    return "%s/%s/%s" % (m.group(3), m.group(2), m.group(1)) if m else (d or "")


def xcheck_static(path, dc, home="../"):
    """CLAUDE.md 5gf (3 XI 2026, owner: "say that something was until X and now is until Y - check every piece of
    information that way; /diff and /week too"). The full comparison (diff/full.html) and the printable week
    (week/print.html) are static pages a routine wrote: every Message Center number on them that another post on the same
    change contradicts, moves or follows up (site/data/mc-datecheck.json) gets a filled flag, and the page gets a
    "Dates cross-checked" section before </body>. Idempotent: the previous flags and section are removed first."""
    if not dc or not os.path.exists(path):
        return False
    import html as _h
    h0 = open(path, encoding="utf-8", errors="replace").read()
    h = re.sub(r'<a class="xcflag-s"[^>]*>[^<]*</a>', "", h0)
    h = re.sub(r"<!--s5gf-->.*?<!--/s5gf-->", "", h, flags=re.S)
    E = lambda s: _h.escape(str(s or ""), quote=True)
    V = {"moved": ("DATE MOVED", "#c53030"), "differs": ("OTHER DATE", "#94600f"), "newer": ("NEWER POST", "#2b6cb0")}
    found = []

    def flag(m):
        i = m.group(2)
        if i not in dc:
            return m.group(0)
        if i not in found:
            found.append(i)
        v = V.get(dc[i].get("verdict"), V["differs"])
        return m.group(0) + ('<a class="xcflag-s" href="#xc-%s" style="margin-left:6px;padding:0 7px;border-radius:999px;background:%s;color:#fff;'
                             'font-weight:800;font-size:10.5px;text-decoration:none" title="Other posts on this change give another date">%s</a>' % (i, v[1], v[0]))
    # the number as the whole text of an element: <td>MC..</td>, <span class="mono">MC..</span>, <a ...>MC..</a>;
    # after </a> the flag goes outside the link (a link inside a link is invalid)
    h = re.sub(r"(>)(MC\d{6,8})(</a>)?(?=<)", flag, h)
    if found:
        rows = []
        for i in found:
            r = dc[i]
            v = V.get(r.get("verdict"), V["differs"])
            ln = ['<span style="display:inline-block;padding:1px 8px;border-radius:999px;background:%s;color:#fff;font-weight:800;font-size:11px">%s</span> '
                  '<b>Cross-check of <a href="%s#%s">%s</a></b>' % (v[1], v[0], home, i, i)]
            if r.get("says"):
                ln.append("This post: <b>%s</b>" % E(", ".join(_dmy(d) for d in r["says"])))
            for m in r.get("moved") or []:
                ln.append("Moved by Microsoft: <del>%s</del> &rarr; <b>%s</b>" % (E(m.get("was")), E(_dmy(m.get("now")))))
            for o in r.get("others") or []:
                ln.append('%s <a href="%s#%s">%s</a>%s: <b>%s</b> &mdash; %s' % ("Later date in" if o.get("later") else "Other date in", home, E(o.get("src")), E(o.get("src")),
                          (" (posted %s)" % E(_dmy(o.get("post")))) if o.get("post") else "", E(_dmy(o.get("date"))), E(o.get("text"))))
            for o in r.get("newer") or []:
                ln.append('Later post <a href="%s#%s">%s</a> (%s) %s' % (home, E(o.get("id")), E(o.get("id")), E(_dmy(o.get("date"))), E(o.get("title"))))
            for w in r.get("why") or []:
                ln.append("How they fit: %s" % E(w))
            rows.append('<li id="xc-%s" style="margin:0 0 10px;padding:8px 10px;border:2px solid #d69e2e;border-radius:10px;list-style:none">%s</li>' % (i, "<br>".join(ln)))
        sec = ('<!--s5gf--><section id="xcheck" style="max-width:1100px;margin:24px auto;padding:0 16px"><h2>Dates cross-checked &middot; %d</h2>'
               '<p>Message Center posts on this page whose date another post on the same change contradicts, moves or follows up '
               '(site/data/mc-datecheck.json, from the campaigns). Read both before acting on one.</p><ul style="padding:0">%s</ul></section><!--/s5gf-->' % (len(found), "".join(rows)))
        h = h.replace("</body>", sec + "</body>", 1) if "</body>" in h else h + sec
    if h != h0:
        open(path, "w", encoding="utf-8").write(h)
        return True
    return False


# ---------------------------------------------------------------- 5js (24 XII 2026): the change list at the top of a tab
# Owner: "Graph API has the newest changes on top - do the other tabs have it too?" -> one list, one period switch
# (since the previous brief | 3 | 7 | 14 days) in every tab. Built from the SAME records as /diff/, 14 days back, one small
# file per tab, read by the page only when the tab is opened; index.json carries the counts for the header and the rail.
TABCHG = {"learn": "Microsoft Learn", "deadlines": "Deadlines", "hunting": "KQL", "fpa": "First-party apps", "products": "New",
          "components": "Component versions", "mc": "Message Center", "roadmap": "M365 Roadmap", "radar": "Graph API Radar",
          "m365ep": "M365 endpoints", "campaigns": "Campaigns", "blogs": "Microsoft Blogs", "community": "Community Articles",
          "threats": "Threat Research", "msrc": "MSRC", "baselines": "Security baselines"}
TABCHG_DAYS, TABCHG_PER_DAY = 14, 80


def _what(r):
    """one plain sentence part per change: label, before -> after, note; nothing invented when the record has no field"""
    out = []
    if r["tab"] == "KQL":
        f = (list((r.get("f") or [[]])[0]) + ["", "", "", ""])[:4]
        return clip("New query \u00b7 " + ("our standing hunting pack" if f[2] == "pack" else " \u00b7 ".join(x for x in (f[2], f[3]) if x) or "KQL library"), 260)
    for f in (r.get("f") or []):
        lab, a, b, note = (list(f) + ["", "", "", ""])[:4]
        if r["tab"] == "Microsoft Learn" and lab == "text":
            lab, b = "page text edited, lines", b
        if r["tab"] == "Component versions" and str(lab).startswith("Version on"):
            lab = "version"
        v = ("%s \u2192 %s" % (a, b)) if a and b else (b or a or "")
        t = " ".join(x for x in ((str(lab) + ":") if lab and v else str(lab or ""), str(v)) if x)
        if note:
            t += (" \u00b7 " if t else "") + str(note)
        if t and t not in out:
            out.append(t)
    return clip("; ".join(out[:3]) or (r.get("x") or ""), 260)


def tab_changes(site, state, ents, hi, prev):
    far = (dt.date.fromisoformat(hi) - dt.timedelta(days=89)).isoformat()
    lo = (dt.date.fromisoformat(hi) - dt.timedelta(days=TABCHG_DAYS - 1)).isoformat()
    recs = merge_register(ents, far)[0] + [r for r in extras(site, state, far, hi) if r["tab"] != "Threat Research"]
    for i in range(TABCHG_DAYS):                       # a story is one record per DAY here, so 3 days never call an old story new
        d = (dt.date.fromisoformat(hi) - dt.timedelta(days=i)).isoformat()
        recs += [r for r in extras(site, state, d, d) if r["tab"] == "Threat Research"]
    if not any(r["tab"] == "Threat Research" for r in recs):
        recs += [r for r in extras(site, state, far, hi) if r["tab"] == "Threat Research"]
    out = os.path.join(site, "data", "tabchg")
    os.makedirs(out, exist_ok=True)
    idx, wrote = {}, 0
    comp = {c.get("id"): c.get("name") for c in state.get("components") or []}

    def put(name, body):
        p = os.path.join(out, name + ".json")
        if load(p) != body:
            json.dump(body, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
            return 1
        return 0
    for key, tab in TABCHG.items():
        R, seen = [], set()
        for r in sorted((r for r in recs if r["tab"] == tab and r["d"] <= hi), key=lambda r: r["d"], reverse=True):
            u = (r["d"], r["k"], r.get("id"), r.get("t"))
            if u not in seen:
                seen.add(u)
                R.append(r)
        last = R[0]["d"] if R else ""
        keep = [r for r in R if r["d"] >= lo or r["d"] == last]
        days = {}
        rows = []
        for r in keep:
            c = days.setdefault(r["d"], {"added": 0, "changed": 0, "removed": 0})
            c[r["k"]] = c.get(r["k"], 0) + 1
            if sum(c.values()) <= TABCHG_PER_DAY:
                rows.append({"d": r["d"], "k": r["k"], "t": clip(comp.get(r.get("id")) or r.get("t") or r.get("id") or "", 200), "id": clip(r.get("id") or "", 200),
                             "u": r.get("u") or "", "p": clip(r.get("p") or "", 60), "w": _what(r)})
        since = {"added": 0, "changed": 0, "removed": 0}
        for d, c in days.items():
            if d > prev:
                for k in since:
                    since[k] += c.get(k, 0)
        idx[key] = {"since": since, "last": last, "lastN": days.get(last) or {}}
        wrote += put(key, {"day": hi, "prev": prev, "from": lo, "last": last, "days": days, "rows": rows})
    wrote += put("index", {"day": hi, "prev": prev, "tabs": idx})
    return wrote


def main(site="site"):
    app_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "changes_app.html")
    app = open(app_src, encoding="utf-8").read()
    cl = load(os.path.join(site, "data", "changelog.json"), {}) or {}
    ents = cl.get("entries") or []
    runs = [r for r in (cl.get("runs") or []) if isinstance(r, dict)]
    hi = max([e.get("seen", "") for e in ents] + [""])
    if not hi:
        print("changes_page: no register - nothing written"); return 0
    lo = (dt.date.fromisoformat(hi) - dt.timedelta(days=DAYS - 1)).isoformat()
    sday, state = newest_state(site)
    recs, dropped = merge_register(ents, lo)
    recs += extras(site, state, lo, hi)
    for r in recs:
        r["tc"] = tech_of(r) or ("Entra" if r["tab"] in ("Roles", "First-party apps") else "")
    recs.sort(key=lambda r: (r["d"], r["tab"]), reverse=True)
    prev_day = sorted({r.get("date") for r in runs if r.get("date") and r.get("date") < hi})
    cw = state.get("comparedWith") or {}
    body = {"source": "tools/changes_page.py (CLAUDE.md 5eq)", "day": hi, "from": lo, "days": DAYS,
            "previousBrief": (cw if isinstance(cw, str) else cw.get("date")) or (prev_day[-1] if prev_day else ""),
            "runs": [r for r in runs if r.get("date", "") >= lo], "dropped": dropped, "records": recs}
    out = os.path.join(site, "data", "changes-7d.json")
    old = load(out, {}) or {}
    if {k: v for k, v in old.items() if k != "generated"} != body:
        body = dict(generated=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), **body)
        json.dump(body, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    wrote = []
    try:                                               # 5js: never stops the page the run came for
        nt = tab_changes(site, state, ents, hi, body["previousBrief"])
        if nt:
            wrote.append("%d tab lists" % nt)
    except Exception as ex:
        print("changes_page: tab lists skipped - %s" % ex)
    for sub, aside, rng in (("diff", "full.html", "brief"), ("week", "print.html", "week")):
        d = os.path.join(site, sub)
        os.makedirs(d, exist_ok=True)
        p, a = os.path.join(d, "index.html"), os.path.join(d, aside)
        if os.path.exists(p) and MARK not in open(p, encoding="utf-8", errors="replace").read(4000):
            if sub == "diff":
                fix_archive(site, a)
            shutil.move(p, a)                          # a routine's page: kept, linked from the app
            wrote.append(sub + "/" + aside)
        page = app.replace("@@RANGE@@", rng).replace("@@HOME@@", "../").replace("<!--@@META@@-->", carry(a))
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != page:
            open(p, "w", encoding="utf-8").write(page)
            wrote.append(sub + "/index.html")
    dc = (load(os.path.join(site, "data", "mc-datecheck.json"), {}) or {}).get("byMc") or {}   # 5gf
    for sub, aside in (("diff", "full.html"), ("week", "print.html")):
        try:
            if xcheck_static(os.path.join(site, sub, aside), dc):
                wrote.append(sub + "/" + aside + " (cross-check)")
        except Exception as ex:
            print("changes_page: cross-check of %s/%s skipped - %s" % (sub, aside, ex))
    print("changes_page: %d records (%s..%s, %d bookkeeping rows dropped)%s" % (
        len(recs), lo, hi, dropped, (" - wrote " + ", ".join(wrote)) if wrote else " - pages unchanged"))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(*(sys.argv[1:2])))
    except Exception as e:
        print("changes_page: skipped - %s" % e)
        sys.exit(0)
