#!/usr/bin/env python3
"""exec_summary.py <site> - the "Executive summary by product" section (#exec, Products tab) from the day's state.

CLAUDE.md 5js (24 XII 2026): from 3 to 24 December the section carried the same 53 bullets and the sentence "19 November to
3 December 2026" every day - the morning run copied it with the previous page. The section is a pure function of
site/data/<briefDate>.json, so a script writes it: publish.yml runs it on every publication, no model is asked.
At most four bullets per product: the lowest socWeight first (1 = most important), then the newest. Identity first.
Never fails the job: on any surprise the page is left as it was."""
import datetime, glob, html, json, os, re, sys

ORDER = ["Entra", "Entra Connect", "Defender XDR", "MDI", "MDE", "Defender for Office 365", "MDA", "Defender", "Sentinel", "Graph", "Intune",
         "Purview", "Copilot", "Copilot Studio", "Power Platform", "Exchange Online", "Teams", "SharePoint", "M365 Apps", "M365 admin",
         "Windows", "Windows Server", "Azure", "Threat Intel"]
NAME = {"MDI": "Defender for Identity", "MDE": "Defender for Endpoint", "MDA": "Defender for Cloud Apps", "Graph": "Microsoft Graph", "Graph API": "Microsoft Graph",
        "M365 Apps": "Microsoft 365 Apps", "M365 admin": "Microsoft 365 admin center", "Threat Intel": "Threat intelligence", "Security": "Microsoft security"}
MAX = 4


def day(d):
    x = datetime.date.fromisoformat(d)
    return "%d %s %d" % (x.day, x.strftime("%B"), x.year)


def source(u):
    for k, n in (("deltapulse", "Message Center"), ("mc.merill", "Message Center"), ("learn.microsoft", "Microsoft Learn"), ("techcommunity", "Tech Community"),
                 ("azure.microsoft.com/updates", "Azure Updates"), ("microsoft.com/en-us/security/blog", "Microsoft Security Blog"), ("microsoft.com/security/blog", "Microsoft Security Blog"),
                 ("devblogs", "Microsoft Developer Blogs"), ("msrc.microsoft", "MSRC"), ("github.com", "GitHub"), ("roadmap", "Microsoft 365 Roadmap")):
        if k in u:
            return n
    return "Source"


def build(st):
    e = lambda s: html.escape(re.sub(r"\s+", " ", str(s or "")).strip(), quote=True)
    to = st["briefDate"]
    w = st.get("window") or {}
    frm = w["publishedFrom"] if isinstance(w, dict) and re.match(r"\d{4}-\d\d-\d\d$", str(w.get("publishedFrom"))) else (datetime.date.fromisoformat(to) - datetime.timedelta(days=14)).isoformat()
    G = {}
    for i in st["items"]:
        if frm <= (i.get("published") or "")[:10] <= to and i.get("title") and str(i.get("url", "")).startswith("https://"):
            G.setdefault(NAME.get(i["product"], i["product"]), []).append(i)
    if not G:
        return None
    rank = {NAME.get(p, p): n for n, p in enumerate(ORDER)}
    out = []
    for p in sorted(G, key=lambda p: (rank.get(p, 99), p)):
        L = sorted(G[p], key=lambda i: i["published"], reverse=True)
        L.sort(key=lambda i: i.get("socWeight") or 9)
        li = "".join('<li><b>%s</b>%s <a href="%s" target="_blank" rel="noopener">%s</a></li>' % (
            e(i["title"]), " &mdash; " + e(i["why"]) if i.get("why") else "", e(i["url"]), source(i["url"])) for i in L[:MAX])
        out.append('<h3>%s <span class="tw-n">%d of %d</span></h3><ul>%s</ul>' % (e(p), min(MAX, len(L)), len(L), li))
    note = ("At most four bullets per product, Entra-class identity first, and a product that published nothing in the %s to %s period is omitted "
            "rather than given an empty heading. <b>%d</b> products published something.") % (day(frm), day(to), len(G))
    return len(G), '<p class="sec-note">%s</p>%s' % (note, "".join(out))


def main(site):
    page = os.path.join(site, "index.html")
    src = open(page, encoding="utf-8", newline="").read()
    f = sorted(glob.glob(os.path.join(site, "data", "20??-??-??.json")))[-1]
    b = build(json.load(open(f, encoding="utf-8"))["soc-brief-state"])
    m = re.search(r'(<section id="exec"[^>]*>.*?<span class="sec-count">)\d+(</span></div><div class="sec-body">)(.*?)(</div></section>)(?=<section |</div>)', src, re.S)
    if not b or not m or m[3].count("<section") or len(re.findall(r'<section id="exec"', src)) != 1:
        print("exec_summary: section not recognised or no items - page left as it was"); return
    new = src[:m.start()] + m[1] + str(b[0]) + m[2] + b[1] + m[4] + src[m.end():]
    if new == src:
        print("exec_summary: no change"); return
    open(page, "w", encoding="utf-8", newline="").write(new)
    print("exec_summary: wrote %d products from %s" % (b[0], os.path.basename(f)))


if __name__ == "__main__":
    try:
        main(sys.argv[1] if len(sys.argv) > 1 else "site")
    except Exception as x:
        print("exec_summary: %s: %s - page left as it was" % (type(x).__name__, x))
