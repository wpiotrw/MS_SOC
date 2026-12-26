#!/usr/bin/env python3
"""run_workflow.py - runs the GitHub workflows of this repository outside GitHub (Azure Pipelines, a server, a laptop).

CLAUDE.md 5jt (26 XII 2026, owner: "move the tool step by step to another tenant, from GitHub to Azure and back"). The
workflows in .github/workflows stay the ONLY description of the jobs: nothing is rewritten for Azure, so moving back is
only a git push. Supported is what our files use: run steps, env, `if`, step outputs, GITHUB_ENV, secrets.*, vars.*.

  python3 tools/run_workflow.py m365-endpoints.yml roadmap.yml          # by file name, in this order
  python3 tools/run_workflow.py --list "Data 05:15: baselines.yml"      # names inside a text (cron display name)
  python3 tools/run_workflow.py --dry-run fpa-tenant.yml                # show the steps, run nothing

When a job moved HEAD, code-refresh.yml follows once at the end (on GitHub: workflow_run). Deployment actions are not run:
the program prepares _deploy and reports DEPLOY=yes (Azure Pipelines variable), the pipeline or the owner deploys.
secrets.X and vars.X come from environment variables X; steps see only what their own env names, as on GitHub.
Entra sign-in: the tools ask ACTIONS_ID_TOKEN_REQUEST_URL for a token; here a listener on 127.0.0.1 answers with a token
of the Azure DevOps service connection (OIDC_SC_MAIN, or OIDC_SC_DEV when the step uses DEV_CLIENT_ID). No secret."""
import argparse, http.server, json, os, re, secrets, subprocess, sys, tempfile, threading, urllib.parse, urllib.request
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WF = os.path.join(ROOT, ".github", "workflows")
SKIP = ("actions/checkout", "actions/setup-node", "actions/setup-python", "actions/upload-artifact")
DEPLOY = "Azure/static-web-apps-deploy"
NOT_HERE = {"ms-health.yml", "publish.yml", "collector-check.yml"}   # need a branch push or a loop of their own on GitHub


def val(name):
    v = os.environ.get(name, "")
    return "" if re.fullmatch(r"\$\([\w.]+\)", v) else v     # Azure leaves $(NAME) when a variable is not defined


def names():
    out = set()
    for f in os.listdir(WF):
        out |= set(re.findall(r"(?:secrets|vars)\.([A-Z0-9_]+)", open(os.path.join(WF, f), encoding="utf-8").read()))
    return out


def lookup(path, ctx):
    p = path.split(".")
    if p[0] in ("secrets", "vars"):
        return val(p[1])
    if p[0] == "steps":
        s = ctx["steps"].get(p[1], {})
        return s.get("outcome", "") if p[2] == "outcome" else s.get(p[3], "")
    if p[0] == "github":
        return ctx["github"].get(".".join(p[1:]), "")
    raise ValueError("expression not supported: " + path)


def evaluate(expr, ctx):
    vals, py = [], []
    for m in re.finditer(r"\s*(?:('(?:[^']|'')*')|(&&|\|\||==|!=|\(|\))|([A-Za-z_][\w.\-]*)|(\S))", expr):
        lit, op, name, bad = m.groups()
        if bad:
            raise ValueError("expression not supported: " + expr)
        if op:
            py.append({"&&": " and ", "||": " or "}.get(op, op))
        else:
            vals.append(lit[1:-1].replace("''", "'") if lit else {"true": True, "false": False}.get(name) if name in ("true", "false") else lookup(name, ctx))
            py.append("v[%d]" % (len(vals) - 1))
    return eval("".join(py), {"__builtins__": {}}, {"v": vals})   # only v[n], and/or, ==, != and brackets reach this line


def text(s, ctx):
    r = lambda m: (lambda x: "" if x is None else str(x).lower() if isinstance(x, bool) else str(x))(evaluate(m[1], ctx))
    return re.sub(r"\$\{\{(.*?)\}\}", r, str(s))


def kv(path):
    d, lines = {}, open(path, encoding="utf-8").read().splitlines()
    for l in lines:
        if "=" in l:
            k, v = l.split("=", 1)
            d[k] = v
    return d


class Oidc:
    """GET /<main|dev>?key=..&audience=.. -> {"value": token}, from the Azure DevOps OIDC endpoint of the running job"""
    def __init__(self):
        self.uri, self.tok = val("SYSTEM_OIDCREQUESTURI"), val("SYSTEM_ACCESSTOKEN")
        self.sc = {"main": val("OIDC_SC_MAIN"), "dev": val("OIDC_SC_DEV")}
        self.key, self.port = secrets.token_urlsafe(24), 0
        if not (self.uri and self.tok and any(self.sc.values())):
            return
        me = self

        class H(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                u = urllib.parse.urlparse(self.path)
                sc = me.sc.get(u.path.strip("/"))
                if self.headers.get("Authorization") != "bearer " + me.key or not sc:
                    self.send_response(403); self.end_headers(); return
                try:
                    q = urllib.request.Request(me.uri + "?api-version=7.1&serviceConnectionId=" + urllib.parse.quote(sc), data=b"", method="POST",
                                               headers={"Authorization": "Bearer " + me.tok, "Content-Type": "application/json", "Content-Length": "0"})
                    body = json.dumps({"value": json.load(urllib.request.urlopen(q, timeout=60))["oidcToken"]}).encode()
                    self.send_response(200)
                except Exception as x:
                    print("OIDC: %s" % x, file=sys.stderr); body = b"{}"; self.send_response(502)
                self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(body)

            def log_message(self, *a):
                pass
        s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.port = s.server_address[1]
        threading.Thread(target=s.serve_forever, daemon=True).start()

    def env(self, client):
        which = "dev" if client and client == val("DEV_CLIENT_ID") else "main"
        if not self.port or not self.sc[which]:
            return {}
        return {"ACTIONS_ID_TOKEN_REQUEST_URL": "http://127.0.0.1:%d/%s?v=1" % (self.port, which), "ACTIONS_ID_TOKEN_REQUEST_TOKEN": self.key}


def head():
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def run(fn, a, oidc, base, hidden):
    wf = yaml.safe_load(open(os.path.join(WF, fn), encoding="utf-8"))
    wants = "write" in str((wf.get("permissions") or {}).get("id-token", ""))
    deploy = False
    for jid, job in wf["jobs"].items():
        ctx = {"steps": {}, "github": {"event_name": a.event, "repository": a.repo, "token": val("GITHUB_TOKEN")}}
        ctx["github"].update({"event.inputs." + k: v for k, v in (x.split("=", 1) for x in a.input)})
        tmp = tempfile.mkdtemp(prefix="wf-")
        carried = {}
        for n, st in enumerate(job["steps"]):
            title, sid = st.get("name") or st.get("uses") or "step %d" % n, st.get("id") or "_%d" % n
            uses = st.get("uses") or ""
            if uses.startswith(SKIP):
                continue
            ok = True
            if st.get("if") is not None:
                e = str(st["if"]).strip()
                ok = bool(evaluate(e[3:-2] if e.startswith("${{") else e, ctx)) if not a.dry_run else True
            if not ok:
                print("-- skipped: %s" % title, flush=True); continue
            if uses.startswith(DEPLOY):
                deploy, ctx["steps"][sid] = True, {"outcome": "success"}
                continue
            if uses:
                print("!! not supported here: %s" % uses, flush=True); return 1, False
            print("\n== %s | %s" % (fn, title), flush=True)
            if a.dry_run:
                continue
            env = {k: v for k, v in base.items() if k not in hidden}
            out, envf = os.path.join(tmp, "out%d" % n), os.path.join(tmp, "env%d" % n)
            for p in (out, envf):
                open(p, "w").close()
            env.update({"CI": "true", "GITHUB_OUTPUT": out, "GITHUB_ENV": envf, "GITHUB_STEP_SUMMARY": os.path.join(tmp, "summary.md"), "RUNNER_TEMP": tmp,
                        "GITHUB_WORKSPACE": ROOT, "GITHUB_WORKFLOW": wf.get("name", fn), "GITHUB_REF": "refs/heads/main", "GITHUB_REF_NAME": "main",
                        "GITHUB_SHA": head(), "GITHUB_RUN_ID": val("BUILD_BUILDID"), "GITHUB_REPOSITORY": a.repo, "GITHUB_EVENT_NAME": a.event})
            for block in (wf.get("env"), job.get("env"), st.get("env")):
                env.update({k: text(v, ctx) for k, v in (block or {}).items()})
            env.update(carried)
            if wants:
                env.update(oidc.env(env.get("AZURE_CLIENT_ID")))
            sh = os.path.join(tmp, "step%d.sh" % n)
            open(sh, "w", encoding="utf-8", newline="\n").write(text(st["run"], ctx))
            cwd = os.path.join(ROOT, st.get("working-directory") or ".")
            try:
                rc = subprocess.run(["bash", "-e", sh], cwd=cwd, env=env, timeout=60 * (st.get("timeout-minutes") or job.get("timeout-minutes") or 60)).returncode
            except subprocess.TimeoutExpired:
                rc = 124
            carried.update(kv(envf))
            ctx["steps"][sid] = dict(kv(out), outcome="success" if rc == 0 else "failure")
            if rc and not st.get("continue-on-error"):
                print("!! FAILED (%d): %s | %s" % (rc, fn, title), flush=True); return rc, False
    return 0, deploy


def main():
    p = argparse.ArgumentParser()
    p.add_argument("workflow", nargs="*"); p.add_argument("--list", default=""); p.add_argument("--dry-run", action="store_true")
    p.add_argument("--event", default="schedule"); p.add_argument("--repo", default="wpiotrw/MS_SOC"); p.add_argument("--input", action="append", default=[])
    a = p.parse_args()
    todo = a.workflow + re.findall(r"[\w\-]+\.yml", a.list)
    unknown = [f for f in todo if not os.path.exists(os.path.join(WF, f)) or f in NOT_HERE]
    if not todo or unknown:
        print("nothing to run" if not todo else "not available here: " + ", ".join(unknown)); return 2
    hooks = tempfile.mkdtemp(prefix="hooks-")      # commits of these jobs must not start the pipeline again
    h = os.path.join(hooks, "commit-msg")
    open(h, "w", newline="\n").write('#!/bin/sh\ngrep -q "skip ci" "$1" || printf "\\n[skip ci]\\n" >> "$1"\n'); os.chmod(h, 0o755)
    base = dict(os.environ, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.hooksPath", GIT_CONFIG_VALUE_0=hooks)
    hidden = names() | {"SYSTEM_ACCESSTOKEN", "SYSTEM_OIDCREQUESTURI", "AZURE_STATIC_WEB_APPS_API_TOKEN"}
    oidc, bad, deploy, start = Oidc(), [], False, head()
    i = 0
    while i < len(todo):
        rc, d = run(todo[i], a, oidc, base, hidden)
        deploy = deploy or d
        if rc:
            bad.append(todo[i])
        i += 1
        if i == len(todo) and "code-refresh.yml" not in todo and head() != start and not a.dry_run:
            todo.append("code-refresh.yml")
    print("\nDONE: %s%s" % (", ".join(todo), " | FAILED: " + ", ".join(bad) if bad else ""))
    if deploy and not a.dry_run:
        print("DEPLOY=yes (folder _deploy, API folder api)")
        if val("TF_BUILD"):
            print("##vso[task.setvariable variable=DEPLOY]yes")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
