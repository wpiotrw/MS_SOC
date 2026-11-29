#!/usr/bin/env python3
"""collect_indev.py - Microsoft's "In development" pages, item by item (CLAUDE.md 5hy).

  python3 tools/collect_indev.py            # writes site/data/indev.json and data/indev/

Why (29 XI 2026, owner: "do we track pages such as Intune 'In development'? A separate section, news, overview - do we
count, do we report? ... inside the M365 Roadmap tab, with a note on top that we collect it now; which other 'in
development' pages does Microsoft publish?"): until now the portal saw only that the Intune page CHANGED (Sources and
Microsoft Learn tabs). This reads each page Microsoft publishes for features in development and keeps every feature
(an H3 under an area H2) as an item: first seen, text, area. Between two reads: new, text changed, moved to another
area, and gone - a gone item is looked up on the product's What's new page: found = "shipped" (with the link to it),
not found = "removed" (withdrawn or folded into another item).

Pages (checked on Microsoft Learn 29 XI 2026): Intune, Windows 365 Enterprise and Flex, Windows 365 Business,
Windows 365 for Agents. Intune for Education has the same page but is outside the tracked technologies.
Read live from learn.microsoft.com (the HTML carries the H3 anchors, so every item links to its own place);
a page that cannot be read keeps its items from the last read and is reported as failed - never counted as removed.
"""
import datetime, difflib, hashlib, html, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "data", "indev.json")
MEM = os.path.join(ROOT, "data", "indev")
SNAP = os.path.join(MEM, "snapshot.json")
KEEP_DAYS = 120
GONE_DAYS = 90
UA = {"User-Agent": "MS_SOC indev reader (+https://guardzilla.azureme.pl)"}

PAGES = [
    {"key": "intune", "name": "Intune - in development", "product": "Intune",
     "url": "https://learn.microsoft.com/en-us/intune/whats-new/in-development",
     "whatsnew": "https://learn.microsoft.com/en-us/intune/whats-new/"},
    {"key": "w365-enterprise", "name": "Windows 365 Enterprise and Flex - in development", "product": "Windows 365",
     "url": "https://learn.microsoft.com/en-us/windows-365/enterprise/in-development",
     "whatsnew": "https://learn.microsoft.com/en-us/windows-365/enterprise/whats-new"},
    {"key": "w365-business", "name": "Windows 365 Business - in development", "product": "Windows 365",
     "url": "https://learn.microsoft.com/en-us/windows-365/business/in-development",
     "whatsnew": "https://learn.microsoft.com/en-us/windows-365/business/whats-new"},
    {"key": "w365-agents", "name": "Windows 365 for Agents - in development", "product": "Windows 365",
     "url": "https://learn.microsoft.com/en-us/windows-365/agents/in-development",
     "whatsnew": "https://learn.microsoft.com/en-us/windows-365/agents/whats-new"},
]


def log(m):
    print("[indev] " + m, flush=True)


def load(p, d):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return d


def save(p, o):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, p)


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def text(h):
    h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
    h = re.sub(r"<(script|style)\b.*?</\1>", "", h, flags=re.S)
    h = re.sub(r"<li\b[^>]*>", "\n- ", h)
    h = re.sub(r"</(p|div|h\d|li|ul|ol|tr|table|blockquote)>", "\n", h)
    h = re.sub(r"<br\s*/?>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    h = re.sub(r"[ \t\r\f\v]+", " ", h)
    h = re.sub(r"\n\s*\n+", "\n", h)
    return h.strip()


def norm(t):
    t = re.sub(r"\((public |private )?preview\)|\(generally available\)|\bpublic preview\b", "", t.lower())
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def parse(page_html):
    """Items: H3 under an H2, text up to the next H2/H3. Returns (items, msDate, updated)."""
    md = re.search(r'<meta name="ms.date" content="([^"]+)"', page_html)
    up = re.search(r'<meta name="updated_at" content="([^"]+)"', page_html)
    m = re.search(r'<div class="content"[^>]*>(.*)', page_html, re.S)
    body = m.group(1) if m else page_html
    end = re.search(r'<div[^>]+id="(ms--content-footer|site-user-feedback-footer|article-header-page-actions)"|<h2[^>]*id="feedback"', body)
    if end:
        body = body[:end.start()]
    out, area = [], ""
    toks = list(re.finditer(r"<h([23])\b([^>]*)>(.*?)</h\1>", body, re.S))
    for i, t in enumerate(toks):
        level, attrs, inner = t.group(1), t.group(2), t.group(3)
        title = text(inner)
        if level == "2":
            area = title
            continue
        hid = re.search(r'id="([^"]+)"', attrs)
        ado = re.search(r"<!--\s*(\d{5,9})\s*-->", inner)
        nxt = toks[i + 1].start() if i + 1 < len(toks) else len(body)
        desc = text(body[t.end():nxt])
        desc = re.sub(r"^(Note|Important|Tip)\n", r"\1: ", desc, flags=re.M)
        if not title or not hid:
            continue
        out.append({"anchor": hid.group(1), "title": title, "area": area, "text": desc[:2000],
                    "ado": ado.group(1) if ado else None})
    return out, (md.group(1)[:10] if md else None), (up.group(1)[:10] if up else None)


def headings(page_html):
    """What's new page: every H3/H4 heading with its anchor and the week/month H2 above it."""
    out, sec = [], ""
    for t in re.finditer(r"<h([234])\b([^>]*)>(.*?)</h\1>", page_html, re.S):
        tt = text(t.group(3))
        if t.group(1) == "2":
            sec = tt
            continue
        hid = re.search(r'id="([^"]+)"', t.group(2))
        out.append({"title": tt, "n": norm(tt), "anchor": hid.group(1) if hid else "", "section": sec})
    return out


def shipped(item, heads, base):
    n0 = norm(item["title"])
    best, score = None, 0.0
    for h in heads:
        if not h["n"]:
            continue
        s = 1.0 if h["n"] == n0 else difflib.SequenceMatcher(None, n0, h["n"]).ratio()
        if s > score:
            best, score = h, s
    if best and score >= 0.86:
        return {"url": base.rstrip("/") + ("/" if base.endswith("/") else "") + "#" + best["anchor"] if best["anchor"] else base,
                "title": best["title"], "section": best["section"], "match": round(score, 2)}
    return None


def main():
    day = os.environ.get("SOC_DATE") or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    prev_out = load(OUT, {})
    snap = load(SNAP, {})
    base = not snap
    cur, pages = {}, []
    for p in PAGES:
        st = {"key": p["key"], "name": p["name"], "product": p["product"], "url": p["url"], "whatsnew": p["whatsnew"]}
        try:
            its, msd, upd = parse(get(p["url"]))
            st.update({"state": "ok", "msDate": msd, "updated": upd, "items": len(its)})
            for it in its:
                rid = p["key"] + ":" + it["anchor"]
                cur[rid] = {"id": rid, "page": p["key"], "product": p["product"], "area": it["area"], "title": it["title"],
                            "text": it["text"], "ado": it["ado"], "url": p["url"] + "#" + it["anchor"],
                            "notice": it["area"].lower().startswith("notice"),
                            "h": hashlib.sha1(it["text"].encode("utf-8")).hexdigest()[:12]}
        except Exception as e:
            st.update({"state": "failed", "error": str(e)[:200]})
            for rid, v in snap.items():          # a page that cannot be read keeps its items - never "removed"
                if v.get("page") == p["key"]:
                    cur[rid] = v
        log("%s: %s" % (p["key"], st.get("items", st.get("error"))))
        pages.append(st)
    if not any(s["state"] == "ok" for s in pages):
        log("no page could be read - nothing written")
        return 1

    first = {rid: (prev_out.get("first") or {}).get(rid) or (prev_out.get("baseline") or day) for rid in cur}
    for it in prev_out.get("items", []):
        if it.get("id") in first and it.get("first"):
            first[it["id"]] = it["first"]
    events = [e for e in prev_out.get("events", []) if e.get("day", "") >= (datetime.date.fromisoformat(day) - datetime.timedelta(days=KEEP_DAYS)).isoformat()]
    gone = [g for g in prev_out.get("gone", []) if g.get("day", "") >= (datetime.date.fromisoformat(day) - datetime.timedelta(days=GONE_DAYS)).isoformat()]
    if not base:
        events = [e for e in events if e.get("day") != day]   # a second read the same day replaces that day's events
        gone = [g for g in gone if g.get("day") != day]
        old = load(os.path.join(MEM, "snapshot.prev.json"), {}) if prev_out.get("read", "")[:10] == day else snap
        if not old:
            old = snap
        for rid, c in cur.items():
            o = old.get(rid)
            if o is None:
                first[rid] = day
                events.append({"day": day, "kind": "new", "id": rid, "page": c["page"], "product": c["product"], "area": c["area"], "title": c["title"]})
                continue
            if o.get("title") != c["title"]:
                events.append({"day": day, "kind": "title", "id": rid, "page": c["page"], "product": c["product"], "area": c["area"], "title": c["title"], "before": o.get("title"), "after": c["title"]})
            if o.get("area") != c["area"]:
                events.append({"day": day, "kind": "area", "id": rid, "page": c["page"], "product": c["product"], "area": c["area"], "title": c["title"], "before": o.get("area"), "after": c["area"]})
            if o.get("h") != c["h"] and o.get("title") == c["title"]:
                events.append({"day": day, "kind": "text", "id": rid, "page": c["page"], "product": c["product"], "area": c["area"], "title": c["title"]})
        lost = [rid for rid in old if rid not in cur]
        if lost:
            heads = {}
            for p in PAGES:
                if any(old[r].get("page") == p["key"] for r in lost):
                    try:
                        heads[p["key"]] = headings(get(p["whatsnew"]))
                    except Exception as e:
                        log("what's new %s not read: %s" % (p["key"], e))
            for rid in lost:
                o = old[rid]
                pk = next((p for p in PAGES if p["key"] == o.get("page")), None)
                sh = shipped(o, heads.get(o.get("page"), []), pk["whatsnew"]) if pk and o.get("page") in heads else None
                kind = "shipped" if sh else "removed"
                ev = {"day": day, "kind": kind, "id": rid, "page": o.get("page"), "product": o.get("product"), "area": o.get("area"), "title": o.get("title")}
                if sh:
                    ev["shipped"] = sh
                events.append(ev)
                g = dict(o); g.update({"day": day, "kind": kind, "first": first.get(rid) or (prev_out.get("baseline") or day)})
                if sh:
                    g["shipped"] = sh
                gone.append(g)
        if prev_out.get("read", "")[:10] != day:
            save(os.path.join(MEM, "snapshot.prev.json"), snap or cur)
    else:
        save(os.path.join(MEM, "snapshot.prev.json"), cur)
    events.sort(key=lambda e: (e["day"], e["kind"], e["id"]), reverse=True)

    items = []
    lastev = {}
    for e in sorted(events, key=lambda e: e["day"]):
        lastev[e["id"]] = {"day": e["day"], "kind": e["kind"]}
    for rid, c in sorted(cur.items(), key=lambda kv: (kv[1]["page"], kv[1]["area"], kv[1]["title"])):
        it = {k: c[k] for k in ("id", "page", "product", "area", "title", "text", "url", "notice", "ado")}
        it["first"] = first.get(rid) or day
        if rid in lastev:
            it["last"] = lastev[rid]
        items.append(it)
    out = {"read": now, "baseline": prev_out.get("baseline") or day, "pages": pages, "items": items,
           "events": events, "gone": sorted(gone, key=lambda g: g["day"], reverse=True),
           "counts": {"items": len(items), "notices": sum(1 for i in items if i["notice"]),
                      "byPage": {p["key"]: sum(1 for i in items if i["page"] == p["key"]) for p in PAGES}}}
    save(OUT, out)
    save(SNAP, cur)
    log("items %d (%s), events %d, gone %d, baseline %s" % (len(items), out["counts"]["byPage"], len(events), len(gone), out["baseline"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
