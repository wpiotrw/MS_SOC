#!/usr/bin/env python3
"""deploy_needed.py - does the live site already carry exactly this content? (CLAUDE.md 5ju, 30 XII 2026)

    python3 tools/deploy_needed.py site _deploy api     # after deploy_prep.py; writes _deploy/deployed.json
    -> prints "deploy=yes|no" and appends it to $GITHUB_OUTPUT

Why: "Code refresh" follows seven data workflows and uploaded ~243 MB to Azure every time, also when nothing had changed.
The fingerprint is a SHA-256 over every file of site/ and api/ and over deploy_prep.py; the deployed copy carries it as
/deployed.json. Same fingerprint live = nothing to upload. Anything unclear (no file, not JSON, an error) = deploy."""
import datetime as dt, hashlib, json, os, sys, urllib.request

LIVE = "https://guardzilla.azureme.pl/deployed.json"


def fingerprint(roots):
    h = hashlib.sha256()
    for root in roots:
        if os.path.isfile(root):
            h.update(b"F" + os.path.basename(root).encode() + b"\0" + hashlib.sha256(open(root, "rb").read()).digest())
            continue
        for dp, dn, fn in os.walk(root):
            dn[:] = sorted(d for d in dn if d not in ("node_modules", "__pycache__"))
            for f in sorted(fn):
                p = os.path.join(dp, f)
                h.update(os.path.relpath(p, os.path.dirname(os.path.abspath(root)) or ".").encode() + b"\0")
                h.update(hashlib.sha256(open(p, "rb").read()).digest())
    return h.hexdigest()


def live(url=LIVE):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MS_SOC deploy", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return str(json.loads(r.read().decode("utf-8")).get("content") or "")
    except Exception as ex:
        print("live fingerprint not readable (%s) - deploying" % str(ex)[:100])
        return ""


def main(a):
    site, out, api = a[0], a[1], a[2]
    fp = fingerprint([site, api, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deploy_prep.py")])
    json.dump({"content": fp, "at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
              open(os.path.join(out, "deployed.json"), "w", encoding="utf-8"))
    ans = "no" if live() == fp else "yes"
    print("deploy=%s (content %s)" % (ans, fp[:12]))
    if os.environ.get("GITHUB_OUTPUT"):
        open(os.environ["GITHUB_OUTPUT"], "a").write("deploy=%s\n" % ans)


if __name__ == "__main__":
    main(sys.argv[1:])
