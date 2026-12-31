#!/usr/bin/env python3
"""github_usage.py - do we stay a light, legitimate user of GitHub? (CLAUDE.md 5ju, 30 XII 2026)

    python3 tools/github_usage.py [--repo wpiotrw/MS_SOC] [--json]      # called by guard_runs.py twice a day
    python3 tools/github_usage.py --accept-policy                       # after a person or the fixer READ the changed text

Owner, 30 XII 2026: another repository of his was disabled by GitHub; the guard must watch Actions minutes, the load on
their servers and the policy itself. Read-only, about 12 API requests. Limits: tools/github_limits.json.
Minutes are wall time of the runs (run_started_at -> updated_at); long and cancelled runs are measured by their jobs, so
waiting for a free machine does not count."""
import collections, datetime as dt, glob, hashlib, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIM = os.path.join(ROOT, "tools", "github_limits.json")


def gh(path):
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=90)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout).strip().splitlines()[0][:200] if (p.stderr or p.stdout).strip() else "gh api failed")
    return json.loads(p.stdout)


def iso(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def field(expr, lo, hi):
    out = set()
    for part in expr.split(","):
        rng, _, step = part.partition("/")
        a, b = (lo, hi) if rng == "*" else ([int(x) for x in rng.split("-")] if "-" in rng else (int(rng), hi if step else int(rng)))
        out |= set(range(a, b + 1, int(step or 1)))
    return sorted(out)


def schedules(folder):
    """planned runs a day per workflow and the smallest gap between two starts of the same workflow"""
    plan = {}
    for f in sorted(glob.glob(os.path.join(folder, "*.yml"))):
        t = "\n".join(l for l in open(f, encoding="utf-8").read().splitlines() if not l.lstrip().startswith("#"))
        times, n = set(), 0.0
        for c in re.findall(r"cron:\s*['\"]([^'\"]+)['\"]", t):
            mi, ho, dom, mon, dow = c.split()
            ts = {h * 60 + m for h in field(ho, 0, 23) for m in field(mi, 0, 59)}
            n += len(ts) * (1 if dow == "*" else len(field(dow, 0, 7)) / 7.0) * (1 if dom == "*" else len(field(dom, 1, 31)) / 30.0)
            if dow == "*" and dom == "*":
                times |= ts
        ts = sorted(times)
        gap = min([b - a for a, b in zip(ts, ts[1:])] + [ts[0] + 1440 - ts[-1]]) if len(ts) > 1 else 1440
        if n:
            plan[os.path.basename(f)] = (n, gap)
    return plan


def policy(lim):
    with urllib.request.urlopen(urllib.request.Request(lim["policy"]["url"], headers={"User-Agent": "MS_SOC guard"}), timeout=30) as r:
        t = r.read().decode("utf-8")
    i = t.index(lim["policy"]["section"])
    j = t.find("\n## ", i + 5)
    txt = re.sub(r"\s+", " ", t[i:j if j > 0 else None]).strip()
    return hashlib.sha256(txt.encode()).hexdigest()


def check(repo="wpiotrw/MS_SOC", now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    lim = json.load(open(LIM, encoding="utf-8"))
    our, theirs, out, facts = lim["ours"], lim["github"], [], {}

    def add(name, ok, detail):
        out.append({"check": "GitHub: " + name, "ok": bool(ok), "detail": detail, "info": False})

    r = gh("repos/%s" % repo)        # a blocked repository answers 403/451 here: the caller reports it first
    gb = r.get("size", 0) / 1e6
    add("repository active", not r.get("disabled") and not r.get("archived"), "disabled=%s archived=%s" % (r.get("disabled"), r.get("archived")))
    add("repository size", gb <= our["repo_gb"], "%.2f GB (ours %s GB, GitHub recommends under %s GB)" % (gb, our["repo_gb"], theirs["repo_gb"]))
    off = [w["name"] + ": " + w["state"] for w in gh("repos/%s/actions/workflows?per_page=100" % repo)["workflows"] if w["state"] != "active"]
    add("workflows active", not off, "; ".join(off) or "all active")

    since, runs = now - dt.timedelta(days=7), []
    for page in range(1, 11):
        b = gh("repos/%s/actions/runs?per_page=100&page=%d&created=%%3E%%3D%s" % (repo, page, since.strftime("%Y-%m-%dT%H:%M:%SZ")))["workflow_runs"]
        runs += b
        if len(b) < 100:
            break
    def wall(x):
        return max(0.0, (iso(x["updated_at"]) - iso(x.get("run_started_at") or x["created_at"])).total_seconds() / 60)

    # 5jz (31 XII 2026): waiting for a machine is not load. On 30 XII a queue of 4.5 h made 963 "minutes" of a normal
    # evening. A run that looks long or was cancelled is measured by its jobs, from the start on a runner to the end.
    real, asked = {}, 0
    for x in runs:
        w = wall(x)
        if (w > 28 or (x.get("conclusion") == "cancelled" and w > 2)) and asked < 30:
            asked += 1
            try:
                J = gh("repos/%s/actions/runs/%d/jobs?per_page=50" % (repo, x["id"]))["jobs"]
                w = min(w, sum(max(0.0, (iso(j["completed_at"]) - iso(j["started_at"])).total_seconds() / 60) for j in J if j.get("runner_name") and j.get("completed_at") and j.get("started_at")))
            except Exception:
                pass
        real[x["id"]] = w
    mins = lambda x: real[x["id"]]
    day = [x for x in runs if iso(x["created_at"]) >= now - dt.timedelta(hours=24)]
    m1, m7 = sum(map(mins, day)), sum(map(mins, runs))
    by = collections.Counter()
    for x in runs:
        by[x["name"]] += mins(x)
    top = ", ".join("%s %d min" % (k, v) for k, v in by.most_common(3))
    facts.update(runs_24h=len(day), minutes_24h=round(m1), runs_7d=len(runs), minutes_7d=round(m7), top_7d=dict((k, round(v)) for k, v in by.most_common(6)), repo_gb=round(gb, 2))
    add("runs in 24 h", len(day) <= our["runs_24h"], "%d (ours %d)" % (len(day), our["runs_24h"]))
    add("minutes in 24 h", m1 <= our["minutes_24h"], "%d min (ours %d)" % (m1, our["minutes_24h"]))
    add("minutes in 7 days", m7 <= our["minutes_7d"], "%d min (ours %d); most: %s" % (m7, our["minutes_7d"], top))
    long = ["%s %d min" % (x["name"], mins(x)) for x in day if mins(x) > our["one_run_minutes"]]
    add("no very long run", not long, "; ".join(long[:4]) or "none over %d min" % our["one_run_minutes"])
    canc = sum(1 for x in day if x.get("conclusion") == "cancelled")
    add("cancelled runs in 24 h", canc <= our["cancelled_24h"], "%d (ours %d)" % (canc, our["cancelled_24h"]))
    loop = []
    for name in {x["name"] for x in day}:
        ts = sorted(iso(x["created_at"]) for x in day if x["name"] == name)
        k = max(sum(1 for u in ts if t <= u < t + dt.timedelta(hours=3)) for t in ts)
        if k > our["same_workflow_3h"]:
            loop.append("%s started %d times in 3 h" % (name, k))
    add("no workflow in a loop", not loop, "; ".join(loop) or "at most %d starts in 3 h" % our["same_workflow_3h"])
    c, page = 0, 1
    while page <= 3:
        b = gh("repos/%s/commits?per_page=100&page=%d&since=%s" % (repo, page, (now - dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")))
        c += sum(1 for x in b if "[bot]" in x["commit"]["author"]["name"])
        if len(b) < 100:
            break
        page += 1
    facts["bot_commits_24h"] = c
    add("automatic commits in 24 h", c <= our["bot_commits_24h"], "%d (ours %d)" % (c, our["bot_commits_24h"]))

    plan = schedules(os.path.join(ROOT, ".github", "workflows"))
    tot = sum(n for n, _ in plan.values())
    tight = ["%s every %d min" % (f, g) for f, (n, g) in plan.items() if g < our["min_gap_minutes"]]
    facts["planned_runs_day"] = round(tot, 1)
    add("schedules", tot <= our["planned_runs_day"] and not tight, "%.0f planned runs a day (ours %d)%s" % (tot, our["planned_runs_day"], "; too often: " + ", ".join(tight) if tight else ""))
    try:                             # sizes from the tree API - works in a partial clone too
        tree = gh("repos/%s/git/trees/main?recursive=1" % repo)["tree"]
        width = collections.Counter(os.path.dirname(x["path"]) for x in tree).most_common(1)[0]
        big = max((x for x in tree if x["type"] == "blob"), key=lambda x: x.get("size", 0))
        add("folder and file limits", width[1] <= 0.9 * theirs["directory_entries"] and big["size"] <= 0.5e6 * theirs["file_mb"],
            "largest folder %s: %d entries (GitHub %d); largest file %s: %.1f MB (GitHub %d)" % (width[0], width[1], theirs["directory_entries"], big["path"], big["size"] / 1e6, theirs["file_mb"]))
    except Exception as ex:
        add("folder and file limits", False, str(ex)[:160])
    try:
        s = json.load(open(os.path.join(ROOT, "mirror", "status.json"), encoding="utf-8"))
        age = (now - iso(s["at"])).total_seconds() / 3600
        add("Learn copy does useful work", len(s["failed"]) <= our["learn_groups_failed"] and age <= 40,
            "%d of %d groups failed%s; run %.0f h ago" % (len(s["failed"]), s["ok"] + len(s["failed"]), ": " + ", ".join(s["failed"][:6]) if s["failed"] else "", age))
    except Exception as ex:
        add("Learn copy does useful work", False, "mirror/status.json: %s" % str(ex)[:120])
    try:
        h = policy(lim)
        add("Actions terms unchanged", h == lim["policy"]["sha256"], "as read on %s" % lim["policy"]["read"] if h == lim["policy"]["sha256"] else "the text changed since %s - read it: %s" % (lim["policy"]["read"], lim["policy"]["url"]))
    except Exception as ex:          # their page unreachable is not our problem
        out.append({"check": "GitHub: Actions terms unchanged", "ok": False, "detail": "not readable: %s" % str(ex)[:120], "info": True})
    return out, facts


def main(a):
    if "--accept-policy" in a:
        lim = json.load(open(LIM, encoding="utf-8"))
        lim["policy"].update(sha256=policy(lim), read=dt.date.today().isoformat())
        open(LIM, "w", encoding="utf-8").write(json.dumps(lim, ensure_ascii=False, indent=1) + "\n")
        print("policy text accepted", lim["policy"]["sha256"][:12]); return 0
    out, facts = check(a[a.index("--repo") + 1] if "--repo" in a else "wpiotrw/MS_SOC")
    if "--json" in a:
        print(json.dumps({"checks": out, "facts": facts}, ensure_ascii=False, indent=1)); return 0
    for s in out:
        print("%-5s %s: %s" % ("OK" if s["ok"] else "INFO" if s["info"] else "CHECK", s["check"], s["detail"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
