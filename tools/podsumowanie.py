#!/usr/bin/env python3
"""podsumowanie.py - what the routines reported, in one place (CLAUDE.md 5ka, 31 XII 2026)

    python3 tools/podsumowanie.py [--hours 25] [--json]     # read-only, 3-5 GitHub API requests

Reads the journal (issue #13, one comment per run, format in routines/zgloszenia.md), the open issues and the failed
runs. Used by the scheduled task "GuardZilla - podsumowanie dnia" (routines/podsumowanie.md) and by any conversation in
which the owner asks how things stand."""
import datetime as dt, json, re, subprocess, sys

REPO, JOURNAL = "wpiotrw/MS_SOC", 13
# routine -> longest silence in hours that is still normal (the guard writes only when it acted)
EXPECTED = {"poranny": 25, "analizy po porannym": 25, "wieczorny": 25}


def gh(path):
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=60)
    if p.returncode:
        raise SystemExit("GITHUB: " + (p.stderr or p.stdout).strip()[:200])
    return json.loads(p.stdout)


def main(a):
    hours = float(a[a.index("--hours") + 1]) if "--hours" in a else 25
    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = []
    for c in gh("repos/%s/issues/%d/comments?per_page=100&since=%s" % (REPO, JOURNAL, since)):
        if c["user"]["login"] != REPO.split("/")[0] and not c["user"]["login"].endswith("[bot]"):
            continue                      # the repository is public: a stranger's comment is not a report
        for line in c["body"].splitlines():
            p = [x.strip() for x in line.split("|")]
            if len(p) >= 4 and p[1].upper() in ("OK", "PARTIAL", "FAILED"):
                rows.append({"at": c["created_at"], "routine": p[0].strip("*- "), "state": p[1].upper(), "did": p[2],
                             "owner": re.sub(r"^DLA PIOTRA:\s*", "", " | ".join(p[3:]), flags=re.I)})
    seen = {r["routine"].lower() for r in rows}
    silent = [k for k in EXPECTED if hours >= EXPECTED[k] and k not in seen]
    issues = [{"n": i["number"], "title": i["title"], "labels": [l["name"] for l in i["labels"]], "since": i["created_at"][:10]}
              for i in gh("repos/%s/issues?state=open&per_page=50" % REPO) if "pull_request" not in i and i["number"] != JOURNAL]
    runs = gh("repos/%s/actions/runs?per_page=100&created=%%3E%%3D%s" % (REPO, since))["workflow_runs"]
    bad, ok = {}, {}
    for r in runs:                        # newest first: a later success heals an earlier failure
        if r["conclusion"] == "success":
            ok.setdefault(r["name"], r["created_at"])
        elif r["conclusion"] in ("failure", "timed_out") and r["name"] not in ok:
            bad.setdefault(r["name"], r["created_at"])
    out = {"from": since, "reports": rows, "no_report": silent, "issues": issues, "runs": len(runs), "failed_now": bad}
    if "--json" in a:
        print(json.dumps(out, ensure_ascii=False, indent=1)); return
    print("od %s: %d wpisow, %d przebiegow GitHub, nieudane teraz: %s" % (since, len(rows), len(runs), ", ".join(bad) or "brak"))
    for r in rows:
        print("%s  %-20s %-7s %s | DLA PIOTRA: %s" % (r["at"][5:16], r["routine"], r["state"], r["did"], r["owner"]))
    print("bez wpisu: %s" % (", ".join(silent) or "-"))
    for i in issues:
        print("#%d %s %s (od %s)" % (i["n"], i["labels"], i["title"], i["since"]))


if __name__ == "__main__":
    main(sys.argv[1:])
