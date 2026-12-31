#!/usr/bin/env python3
"""guard_runs.py - the GuardZilla guard: what went wrong in MS_SOC and what to do about it (CLAUDE.md 5ik).

  python3 tools/guard_runs.py [--hours 3] [--repo wpiotrw/MS_SOC] [--json]

Why (18 XII 2026, owner): "a routine - not a scheduled task - like the one we have for azure pulse, a guard of such
errors and others about guardzilla, that lets you as an agent catch and auto-repair them". That evening M365 Roadmap
and Code refresh failed at `actions/checkout` (GitHub's own network: "Could not connect to server", "bad pack header");
on 14 XII three deploys hung in Azure Static Web Apps ("Upload Timed Out") - both cured by re-running the job.

It needs `gh` (authenticated) and network. It reads; it never reruns, edits or pushes - the routine
(`routines/straznik.md`) decides that from this report. Exit 0 always; the JSON has `ok`.

A failed run counts only when NO later run of the same workflow on the same branch succeeded (that later run already
did the work). Each one is classified from its failed-step log:
  transient - GitHub / network / Azure SWA hiccup: rerun it (at most 2 attempts in total)
  gate      - the page gate (gate.py) said BRAK: read the items, fix the cause
  code      - a Python / shell / YAML error in our tools: read the traceback, fix, test, push
  unknown   - none of the above: read the log
Site checks (owner, 21:15: "not only GitHub but anomalies and problems on the guardzilla page"): the live page answers
and is not older than the last successful deploy; today's brief is on main after 09:00 Warsaw and on the page; the page
loads in Chrome with 0 JavaScript errors, nothing stuck on "Loading", no sideways scrolling; 18 data files are fresh
(a workflow that "succeeds" but writes nothing - `timeout ... || true` - shows up only here: ioc-watch.json was
13 days old on 18 XII); site/ stays under 95 % of the Azure SWA Free limit; detections.ai < 36 h; evening /diff.
"""
import datetime as dt, json, os, re, subprocess, sys, urllib.request

TRANSIENT = [r"Could not connect to server", r"bad pack header", r"RPC failed", r"Connection (reset|timed out|refused)",
             r"Upload Timed Out", r"Unsure if deployment was successful", r"\b50[234]\b.*(Bad Gateway|Service Unavailable|Gateway)",
             r"secondary rate limit", r"API rate limit exceeded", r"TLS connection was non-properly terminated",
             r"The operation was canceled", r"Received request to deprovision", r"runner.*lost communication",
             r"Failed to (connect|download action)", r"Couldn't resolve host", r"HTTP/2 stream \d+ was not closed cleanly",
             r"fatal: unable to access 'https://github\.com"]
GATE = [r"\bBRAK\b", r"KLASA A", r"gate\.py.*exit (code )?1", r"PRZEBIEG NIEUDANY"]
CODE = [r"Traceback \(most recent call last\)", r"SyntaxError", r"(Type|Key|Value|Attribute|Index|Name)Error:",
        r"command not found", r"yaml\.scanner", r"jq: error", r"No such file or directory"]


def sh(args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    return r.returncode, r.stdout, r.stderr


def gh_json(args):
    rc, out, err = sh(["gh"] + args)
    if rc != 0:
        raise RuntimeError((err or out).strip()[:300])
    return json.loads(out or "null")


def classify(log):
    tail = "\n".join(log.splitlines()[-400:])
    for k, P in (("transient", TRANSIENT), ("gate", GATE), ("code", CODE)):
        for p in P:
            m = re.search(p, tail, re.I)
            if m:
                i = m.start()
                return k, p, tail[max(0, i - 600): i + 900]
    return "unknown", "", tail[-1500:]


def iso(s):
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def on_main(root, path):
    """the file is in the commit - also true in a partial clone, where it is not on the disk"""
    return os.path.exists(os.path.join(root, path)) or bool(sh(["git", "-C", root, "ls-tree", "--name-only", "HEAD", path])[1].strip())


def main(a):
    hours = 3
    repo = "wpiotrw/MS_SOC"
    for i, x in enumerate(a):
        if x == "--hours": hours = float(a[i + 1])
        if x == "--repo": repo = a[i + 1]
    now = dt.datetime.now(dt.timezone.utc)
    rep = {"checked": now.strftime("%Y-%m-%dT%H:%MZ"), "repo": repo, "window_h": hours, "runs": [], "site": [], "errors": []}
    try:
        R = gh_json(["run", "list", "-R", repo, "-L", "120", "--json",
                     "databaseId,name,workflowName,status,conclusion,createdAt,updatedAt,headBranch,headSha,event,attempt,url"])
    except Exception as e:
        rep["errors"].append("gh run list: %s" % e); R = []
    since = now - dt.timedelta(hours=hours)
    for r in R:
        if r.get("conclusion") not in ("failure", "timed_out", "startup_failure") or iso(r["createdAt"]) < since:
            continue
        later_ok = [x for x in R if x["workflowName"] == r["workflowName"] and x.get("headBranch") == r.get("headBranch")
                    and iso(x["createdAt"]) > iso(r["createdAt"]) and x.get("conclusion") == "success"]
        running = [x for x in R if x["workflowName"] == r["workflowName"] and x.get("headBranch") == r.get("headBranch")
                   and iso(x["createdAt"]) >= iso(r["createdAt"]) and x.get("status") in ("queued", "in_progress", "waiting", "pending")]
        e = {"id": r["databaseId"], "workflow": r["workflowName"], "branch": r.get("headBranch"), "sha": (r.get("headSha") or "")[:7],
             "created": r["createdAt"], "attempt": r.get("attempt") or 1, "url": r.get("url"), "event": r.get("event")}
        if later_ok:
            e.update(state="healed", note="a later run succeeded: %s" % later_ok[-1]["databaseId"])
        elif running:
            e.update(state="running", note="run %s is %s" % (running[0]["databaseId"], running[0]["status"]))
        else:
            rc, out, err = sh(["gh", "run", "view", str(r["databaseId"]), "-R", repo, "--log-failed"], timeout=180)
            log = "\n".join(l for l in (out or err).splitlines() if "agent-proxy" not in l)
            kind, pat, ex = classify(log)
            act = ("rerun" if e["attempt"] < 3 else "report: still failing after %d attempts" % e["attempt"]) if kind == "transient" else \
                  "fix" if kind in ("gate", "code") else "read the log"
            e.update(state="open", kind=kind, matched=pat, action=act, excerpt=ex[-2500:])
        rep["runs"].append(e)
    # --- the site itself ---
    def site(name, ok, detail, info=False):   # info: said in the report, never makes the run ATTENTION
        rep["site"].append({"check": name, "ok": bool(ok), "detail": detail, "info": info})
    try:
        req = urllib.request.Request("https://guardzilla.azureme.pl/", method="HEAD", headers={"User-Agent": "MS_SOC guard"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            lm = resp.headers.get("Last-Modified") or ""
        site("live page answers", True, "Last-Modified " + lm)
        # 5ju (30 XII 2026): a deploy job may now skip the upload (same content), so its success says nothing. The live
        # fingerprint file says when the site was last uploaded; every commit to site/ older than 2 h must be in it.
        # "mirror:" commits are left out - they only stamp site/data/fresh and wait for the next deploy by design.
        with urllib.request.urlopen(urllib.request.Request("https://guardzilla.azureme.pl/deployed.json",
                                    headers={"User-Agent": "MS_SOC guard", "Cache-Control": "no-cache"}), timeout=30) as resp:
            dep = iso(json.loads(resp.read().decode("utf-8"))["at"])
        C = [c for c in gh_json(["api", "repos/%s/commits?path=site&per_page=20" % repo]) if not c["commit"]["message"].startswith("mirror:")]
        late = [c for c in C if dep < iso(c["commit"]["committer"]["date"]) <= now - dt.timedelta(hours=2)]
        site("live page as new as the last deploy", not late,
             "last upload %s; %d commit(s) to site/ older than 2 h not live" % (dep.strftime("%d %b %H:%M"), len(late)))
    except Exception as ex:
        site("live page answers", False, str(ex)[:200])
    try:
        import zoneinfo
        waw = now.astimezone(zoneinfo.ZoneInfo("Europe/Warsaw"))
    except Exception:
        waw = now + dt.timedelta(hours=1)
    day = waw.strftime("%Y-%m-%d")
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if waw.hour >= 9:
        site("today's brief on main", on_main(root, "site/data/%s.json" % day), "site/data/%s.json (after git pull)" % day)
    try:
        da = json.load(open(os.path.join(root, "site", "data", "detectionsai.json"), encoding="utf-8"))
        age = (now - iso(str(da.get("read")).replace("Z", "+00:00") if str(da.get("read")).endswith("Z") else da.get("read"))).total_seconds() / 3600
        site("detections.ai refreshed in 36 h", age <= 36, "read %s (%.0f h)" % (da.get("read"), age))
    except Exception as ex:
        site("detections.ai refreshed in 36 h", False, str(ex)[:160])
    if waw.hour == 23 and waw.minute >= 30 or waw.hour == 0:
        p = os.path.join(root, "site", "diff", "full.html")
        try:
            t = open(p, encoding="utf-8").read()
            prev = (waw - dt.timedelta(days=1)).strftime("%Y-%m-%d") if waw.hour == 0 else day  # after midnight the evening diff still carries yesterday's date
            site("evening /diff page dated today", day in t or prev in t, "site/diff/full.html")
        except Exception as ex:
            site("evening /diff page dated today", False, str(ex)[:120])
    # --- data freshness: a workflow that "succeeds" but writes nothing (e.g. `timeout ... || true`) shows up here ---
    # 5ik 19 XII: graph-sp.json is written only on change; fresh/graphsp.json is stamped after every good graph_sp read
    # 5ik 19 XII (#2): the same for graph-sp-dev.json - fresh/graphsp-dev.json is stamped after every good developer-tenant read
    # 5ik 23 XII (#6): the same for api-surfaces.json (was "read" 80 h) - fresh/apisurfaces.json after every good api_surfaces read
    # 5ik 27 XII (#7): the same for kql-found.json (was "generated" 30 h while threats.py ran fine) - fresh/threats.json
    #   after every good threats.py run (threats.py now exits 1 on an exception, so a failed run leaves no stamp)
    FRESH = [("fresh/tenant.json", "at", 8), ("fresh/graphsp.json", "at", 8), ("fresh/graphsp-dev.json", "at", 8),
             ("fresh/apisurfaces.json", "at", 8), ("fresh/threats.json", "at", 8),
             ("roadmap.json", "read", 14), ("indev.json", "read", 14), ("msrc.json", "read", 14), ("msrc-cves.json", "generated", 30),
             ("threats.json", "generated", 30), ("campaigns.json", "generated", 30),
             ("baselines.json", "generated", 30), ("graph-radar.json", "generated", 30), ("changes-7d.json", "generated", 30),
             ("mc-coverage.json", "generated", 30), ("doc-ga.json", "generated", 30), ("ioc-watch.json", "generated", 30),
             ("m365-endpoints.json", "generated", 24 * 45)]
    stale = []
    for f, k, mx in FRESH:
        try:
            v = str(json.load(open(os.path.join(root, "site", "data", f), encoding="utf-8")).get(k) or "")
            t = dt.datetime.fromisoformat(v.replace("Z", "+00:00")) if "T" in v else dt.datetime.fromisoformat(v[:10] + "T00:00:00+00:00")
            if t.tzinfo is None: t = t.replace(tzinfo=dt.timezone.utc)
            h = (now - t).total_seconds() / 3600
            if h > mx: stale.append("%s %s=%s (%.0f h, limit %d h)" % (f, k, v, h, mx))
        except Exception as ex:
            stale.append("%s unreadable: %s" % (f, str(ex)[:80]))
    site("data files fresh (%d checked)" % len(FRESH), not stale, "; ".join(stale) or "all within limits")
    # --- a source that is silent for over two days although every job is green (5jv, tools/source_watch.py) ---
    try:
        W = json.load(open(os.path.join(root, "site", "data", "source-watch.json"), encoding="utf-8"))
        old = [x for x in W.get("silent") or [] if (now - iso(x["since"])).total_seconds() > 48 * 3600]
        site("no source silent for over 2 days", not old, "; ".join("%s since %s (%s)" % (x["source"], x["since"][:10], x["why"]) for x in old[:6]) or
             "%d silent for a shorter time" % len(W.get("silent") or []))
    except Exception as ex:
        site("no source silent for over 2 days", False, "source-watch.json: %s" % str(ex)[:120])
    # --- size against the Azure Static Web Apps Free limit (262 144 000 B, gate 103) ---
    tot = 0
    if sh(["git", "-C", root, "config", "core.sparseCheckout"])[1].strip() == "true":
        # 5ju: the guard's own clone is partial (8 MB instead of 174 MB every hour) - sizes come from GitHub's tree API
        try:
            T = gh_json(["api", "repos/%s/git/trees/main?recursive=1" % repo])
            tot = sum(x.get("size", 0) for x in T["tree"] if x["path"].startswith("site/")) if not T.get("truncated") else 0
        except Exception as ex:
            rep["errors"].append("tree sizes: %s" % str(ex)[:120])
        if not tot: rep["errors"].append("size of site/ not measured")
    else:
        for dp, dn, fn in os.walk(os.path.join(root, "site")):
            for x in fn:
                try: tot += os.path.getsize(os.path.join(dp, x))
                except OSError: pass
    site("site/ under 95 % of the SWA limit", tot <= 0.95 * 262144000, "%.1f MB of 262.1 MB (%.0f %%)" % (tot / 1e6, 100.0 * tot / 262144000))
    # --- GitHub gives us no machine (5jz, 31 XII 2026): on 30 XII jobs waited 4.5 h and no check said so ---
    if R:
        wait = [x for x in R if x.get("status") in ("queued", "pending", "waiting", "requested") and (now - iso(x["createdAt"])).total_seconds() > 45 * 60]
        last = max([iso(x["createdAt"]) for x in R if x.get("event") == "schedule"] or [None], key=lambda t: t or now)
        quiet = (now - last).total_seconds() / 3600 if last else 99
        if wait or quiet > 9:
            try:
                with urllib.request.urlopen(urllib.request.Request("https://www.githubstatus.com/api/v2/summary.json", headers={"User-Agent": "MS_SOC guard"}), timeout=20) as resp:
                    inc = [i["name"] for i in json.loads(resp.read().decode("utf-8")).get("incidents") or []]
                gst = "GitHub reports: " + "; ".join(inc) if inc else "GitHub reports no incident"
            except Exception as ex:
                gst = "githubstatus.com not readable (%s)" % str(ex)[:60]
            site("GitHub starts our jobs", False, "%d run(s) waiting over 45 min%s; last scheduled run %.1f h ago; %s" % (
                len(wait), " (oldest %.1f h: %s)" % (max((now - iso(x["createdAt"])).total_seconds() for x in wait) / 3600, wait[-1]["workflowName"]) if wait else "", quiet, gst))
        else:
            site("GitHub starts our jobs", True, "nothing waits over 45 min; last scheduled run %.1f h ago" % quiet)
    # --- GitHub: load, limits and terms (5ju) - twice a day, or with --github ---
    if waw.hour in (8, 20) or "--github" in a:
        try:
            import github_usage
            checks, rep["github"] = github_usage.check(repo, now)
            rep["site"] += checks
        except Exception as ex:
            site("GitHub: usage check", False, str(ex)[:200])
    # --- the page as a reader sees it (only where Playwright and Chrome exist) ---
    if "--no-browser" not in a:
        try:
            from playwright.sync_api import sync_playwright
            exe = next((x for x in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser") if os.path.exists(x)), None)
            with sync_playwright() as pw:
                b = pw.chromium.launch(executable_path=exe, args=["--no-sandbox"]) if exe else pw.chromium.launch(args=["--no-sandbox"])
                ctx = b.new_context(viewport={"width": 1440, "height": 900})
                ctx.add_init_script("try{localStorage.setItem('soc-hz-seen','9999');}catch(e){}")
                pg = ctx.new_page(); errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
                pg.on("console", lambda m: errs.append("console: " + m.text[:200]) if m.type == "error" and "favicon" not in m.text else None)
                pg.goto("https://guardzilla.azureme.pl/", timeout=90000); pg.wait_for_timeout(12000)
                info = pg.evaluate("""()=>{const st=document.getElementById('soc-brief-state');let bd='';try{bd=JSON.parse(st.textContent).briefDate||''}catch(e){}
                  const P=[...document.querySelectorAll('.wrap > .tabpanel')];
                  const stuck=[...document.querySelectorAll('.wrap > .tabpanel:not([hidden]) *')].filter(x=>x.children.length==0&&/^Loading\b/.test((x.textContent||'').trim())).length;
                  return {briefDate:bd, tabs:P.length, code:(document.body.textContent.match(/Page code §(\\w+)/)||[])[1]||'', stuck:stuck,
                          hscroll: document.documentElement.scrollWidth > innerWidth + 4}}""")
                b.close()
            csp = [x for x in errs if "Content Security Policy" in x or "violates the following" in x or x.startswith("console: Loading the ")]
            hard = [x for x in errs if x not in csp]
            site("page loads without JavaScript errors", not hard, "; ".join(hard[:4]) or "0 errors, %d tabs, code §%s" % (info["tabs"], info["code"]))
            if csp:
                site("content blocked by the page's CSP", False, "%d: %s" % (len(csp), csp[0][:220]), info=True)
            site("page carries today's brief", waw.hour < 9 or str(info["briefDate"])[:10] == day, "briefDate %s, today %s" % (info["briefDate"], day))
            site("nothing stuck on Loading after 12 s", info["stuck"] == 0, "%d elements still say Loading" % info["stuck"])
            site("no sideways scrolling", not info["hscroll"], "page wider than the window" if info["hscroll"] else "OK")
        except ImportError:
            rep["errors"].append("Playwright not installed - page checks skipped (pip install playwright)")
        except Exception as ex:
            site("page loads in a browser", False, str(ex)[:200])
    rep["open"] = [x for x in rep["runs"] if x.get("state") == "open"]
    rep["ok"] = not rep["open"] and all(s["ok"] or s.get("info") for s in rep["site"]) and not rep["errors"]
    if "--json" in a:
        print(json.dumps(rep, ensure_ascii=False, indent=1))
    else:
        print("guard %s: %s - %d open failed runs, %d healed, %d running; site checks %d/%d OK%s" % (
            rep["checked"], "OK" if rep["ok"] else "ATTENTION", len(rep["open"]),
            sum(1 for x in rep["runs"] if x.get("state") == "healed"), sum(1 for x in rep["runs"] if x.get("state") == "running"),
            sum(1 for s in rep["site"] if s["ok"] or s.get("info")), len(rep["site"]), "; errors: " + "; ".join(rep["errors"]) if rep["errors"] else ""))
        for x in rep["open"]:
            print("  OPEN %s #%s attempt %s (%s, %s) -> %s\n    matched: %s\n    %s" % (x["workflow"], x["id"], x["attempt"], x["created"], x["kind"], x["action"], x["matched"], x["url"]))
        for s in rep["site"]:
            if not s["ok"]:
                print("  %s %s: %s" % ("INFO" if s.get("info") else "SITE", s["check"], s["detail"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
