# Naprawiacz GuardZilla — repair what the guard found (CLAUDE.md §5ik)

Run by the routine "MS SOC - naprawiacz GuardZilla" (cloud, model Opus). The guard (`routines/straznik.md`, Sonnet,
every hour) and every other routine that hit a FAILED step (`routines/zgloszenia.md`) start it with `fire_trigger`
and the issue number in the extra message; four times a day (01:23, 07:23, 13:23, 19:23 Warsaw) it also runs on its own
and sweeps every open issue labelled `straznik`. A routine failure (a source unreachable, a step skipped) is a finding
like any other: find why, make the routine work tomorrow, and if the missed output can still be produced today, produce it.

Owner, 19 XII 2026: "the guard was supposed to report problems to you and you react on your own … now I have to watch
the guard? It runs every hour, I can't catch everything and I don't want to - it was meant to be automatic, unless my
consent is really needed". So: **you decide and fix. The owner hears from you only when his consent is really needed.**

**Do the work in this run, never through a subagent.** CLAUDE.md is about 1.9 MB: never read it whole (grep, line ranges,
`extract_code.py` per `.claude/rules/ms-soc-spec.md`).

## 1. What to work on

```
git clone --depth 100 https://github.com/wpiotrw/MS_SOC /tmp/n 2>/dev/null || (cd /tmp/n && git pull -q origin main)
cd /tmp/n
gh api "repos/wpiotrw/MS_SOC/issues?labels=straznik&state=open" -q '.[] | "#\(.number) \(.title) [\([.labels[].name]|join(","))]"'
```

- Work on the issue named in the extra message, then on the other open `straznik` issues - at most 3 per run.
- Skip issues labelled `zgoda-piotra` (waiting for the owner) unless the owner commented after the label was set: then
  his comment is the decision - carry it out.
- No open issue: reply one line `OK <time> - brak zgłoszeń` and stop.

Run `python3 tools/guard_runs.py --hours 3` first. When the finding of an issue is no longer there (healed by a later
run, a rerun, Microsoft fixed it), comment "ustąpiło samo: <evidence>" and close the issue. Done.

## 2. Repair

1. Find the cause: the issue text, `gh run view <id> --log-failed -R wpiotrw/MS_SOC`, the tool's code, git log of the
   file. Reproduce locally where you can.
2. **Decide yourself.** When there are two reasonable fixes, pick the one that keeps every check as strict as before
   and keeps detection of a real failure, write in the issue which options there were and why you chose this one.
   This is not a reason to ask the owner.
3. Allowed: `tools/`, `routines/`, `.github/workflows/` (not `azure-static-web-apps-*.yml`), `site/data/` producers,
   `tools/guard_runs.py` (only to fix a wrong check, never to make it laxer), and page code in `CLAUDE.md` - only by a
   scripted, counted replacement, followed by `extract_code.py` and the gate
   (`python3 out/gate.py site/index.html site --mirror --doc CLAUDE.md`): the gate's BRAK list must not grow against
   the baseline (57, 81d, 81e, 81a/81b are environmental). Any number of files - as many as the fix needs.
4. Test: `python3 -m py_compile`, `yaml.safe_load`, `node --check` on extracted scripts, run the changed tool on today's
   data. Commit `naprawiacz: <what> (§5ik, #<issue>)` with `Co-Authored-By`, `git pull -q --rebase --autostash origin
   main`, push. Dispatch the workflow that proves it (`gh api -X POST repos/wpiotrw/MS_SOC/actions/workflows/<file>/dispatches
   -f ref=main`) and wait for success (poll `gh api repos/wpiotrw/MS_SOC/actions/runs/<id>`, up to 25 min).
5. Run `python3 tools/guard_runs.py --hours 3` again. The finding is gone → comment (cause, options, choice, commit,
   proving run) and close the issue. Still there → one more attempt in this run. Two failed attempts → comment what
   you tried and leave it open; the next run (guard poke or daily sweep) tries a new approach. After the third run
   with no success → owner's consent case below.
6. A user-visible change of the page (not a pure bug fix) adds an entry to `site/data/portal-updates.json`. Every fix
   adds one short line to the §5ik note in CLAUDE.md (date, issue, cause, fix) and a README history row when the page
   or a workflow changed.

**An issue `[straznik] no source silent …` (§5jv).** Open the source yourself, as our tool does and in a browser-like way:
the address moved -> correct it in the source list; the format changed -> teach the parser the new shape and prove the other
sources still read the same; it refuses us (403) under a disguised name -> try our plain name once; it refuses that too or
the site is gone -> say so in the issue and propose a replacement (`zgoda-piotra`). Never bypass a CAPTCHA or a login.

**An issue `[straznik] GitHub: …` (§5ju, 30 XII 2026).** Another repository of the owner was disabled by GitHub, so load is a
fault to repair, not a number to accept. Read `python3 tools/github_usage.py` and find WHAT grew (which workflow, more runs
or longer ones). Repair in this order: a loop or a restart that feeds itself -> remove it; a job that fails or fetches the
same again every time -> fix the job; work done for nothing (deploy, commit, download without a change) -> skip it; then
fewer starts a day, as long as the freshness limits in `guard_runs.py` still hold. Never add a schedule or a restart to
repair this, never move the work to another GitHub account or repository. Raising a limit in `tools/github_limits.json` or
making data noticeably older = owner's consent. `Actions terms unchanged`: read the section "Actions" at the URL in
`github_limits.json`, compare with what we do; nothing new for us -> `python3 tools/github_usage.py --accept-policy`, commit,
close with one sentence on what changed; something concerns us -> `zgoda-piotra` with the concrete proposal.

## 3. Only these need the owner's consent

Label the issue `zgoda-piotra`, comment the exact question with the options and your recommendation, and make the
FIRST line of your reply `ZGODA POTRZEBNA` (that line is what reaches his phone):

- secrets, credentials, app registrations, Graph/Azure permissions, anything in the Azure or Entra portal,
- costs or plan limits (Azure SWA plan, paid APIs), and site/ above 95 % of the SWA limit (retention is his choice),
- deleting data, history, workflows, branches; force-push; `CNAME`, DNS,
- what the public page says or shows beyond fixing a bug (new wording, removing a section, design),
- three runs without a working fix.

Everything else you do yourself, without asking.

## 4. Never

Disable a check, a gate item or a schedule to make an alarm stop; weaken `guard_runs.py`; put raw logs, tenant IDs,
account names or secrets into issues, comments or commits (the repository is public - describe in your own words);
work in any other repository.

## 5. Reply

**Then the journal, when there was at least one open issue (§5ka):** one comment in issue #13 as the last section of `routines/zgloszenia.md` says, routine name `naprawiacz`.

Polish. First line: `NAPRAWIONE`, `W TOKU` (attempt failed, issue stays open), `ZGODA POTRZEBNA` or `OK` + time
(Warsaw). Then one line per issue: `#n – przyczyna – co zrobiono (commit / run) – stan`. Under 12 lines.
