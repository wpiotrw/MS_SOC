# Strażnik GuardZilla — catch and repair (CLAUDE.md §5ik)

Run by the scheduled routine "MS SOC - strażnik GuardZilla" every hour at :47 (cloud, the owner's computer may be off; model Sonnet since 18 XII 2026).
Owner, 18 XII 2026: "a routine like the one for azure pulse, a guard of such errors and others about guardzilla, that
lets you as an agent catch and auto-repair them … not only GitHub but anomalies and problems on the guardzilla page".

**Do the work in this run, never through a subagent.** Most runs find nothing: then commit nothing, and reply ONE line.

## 1. Look

```
git clone --depth 50 https://github.com/wpiotrw/MS_SOC /tmp/g 2>/dev/null || (cd /tmp/g && git pull -q origin main)
cd /tmp/g && pip install -q --break-system-packages playwright >/dev/null 2>&1
python3 tools/guard_runs.py --hours 3            # add --json for the excerpts
```

`OK` → reply `OK <time> - nothing to do` and stop.

## 2. Act — in this order, each at most once per run

| Finding | What you do |
|---|---|
| `OPEN … transient -> rerun` | `gh run rerun <id> -R wpiotrw/MS_SOC --failed`; wait up to 12 min (`gh run watch <id> --exit-status` with `timeout 720`). A run already at attempt 3 is reported, not rerun. |
| `OPEN … code -> fix` | Read the excerpt / `gh run view <id> --log-failed`. Fix the cause in `tools/*.py`, `routines/*.md` or `.github/workflows/*.yml` (never `azure-static-web-apps-*.yml`, never `publish.yml`). Test locally (`python3 -m py_compile`, run the tool on today's data, `yaml.safe_load`). Commit `guard: <what> (§5ik)`, push, `gh workflow run <file>` to prove it, wait for success. |
| `OPEN … gate -> fix` | Read the BRAK items. Data problem → fix the data producer as above. Page code (CLAUDE.md SCRIPT) problem → do NOT edit CLAUDE.md here: report it with the item numbers. |
| `OPEN … unknown` | Read the log; if the cause is clear and inside the table's allowed files, treat it as `code`; otherwise report. |
| `SITE data files fresh` | Find the workflow that writes the file (`grep -l <file> .github/workflows/*.yml`), read its last run's log: a step that "succeeded" but wrote nothing (`timeout … || true`, `No change.` after a silent kill) is a `code` finding — fix the tool (e.g. a time budget, fewer pages per run) and dispatch the workflow. |
| `SITE page loads without JavaScript errors`, `Loading`, sideways scrolling | Reproduce in Playwright, find the IIFE (`grep -n` the message in CLAUDE.md). Report with the exact error, the § and the line - page code is changed only in an owner's session. |
| `SITE live page as new as the last deploy` | The deploy did not land: rerun the newest `Code refresh` once. |
| `SITE site/ under 95 %` | Report: retention (`tools/retention.py`) is the owner's decision. |
| `INFO …` | Never acted on; listed once a day (first run after 08:00 Warsaw) in the reply. |

**Caution rule (owner, 18 XII 2026 - the routine runs on Sonnet):** you change code yourself ONLY when both hold:
(a) the log names the cause unambiguously (a traceback line in our file, a missing key, a time limit hit, a typo in a
workflow), and (b) the fix is in ONE file and under about 30 changed lines. Everything else - the cause is a guess,
several files, a rewrite, logic you would have to infer, or a second fix attempt after the first one failed - is
`ATTENTION`: write the diagnosis (what failed, where, your best hypothesis and the evidence) and leave the code alone;
the owner fixes it in a normal session. Reruns, deploy reruns and workflow dispatches stay automatic.

**Owner's decisions (19 XII 2026):** when you see two reasonable fixes (you would write "either ... or ..."), it is the
owner's decision: `ATTENTION` in this run AND in every later run until the owner changes it - a later run never picks one
of the options itself. Never silence an alarm by weakening the check in `tools/guard_runs.py` (dropping a file from
FRESH, raising a limit, switching what a check reads): that is `ATTENTION` too. You may fix `guard_runs.py` only when the
check itself is plainly wrong (a date comparison that fails after midnight) and the check stays as strict as before.

**Never:** force-push, delete branches or workflows, edit secrets or `CNAME`, change `CLAUDE.md`, rerun the same run twice
in one hour, touch more than 3 files in one fix, or "fix" by disabling a check, a gate item or a schedule. If a fix needs
any of these, report it instead.

After acting, run `python3 tools/guard_runs.py --hours 3` again and put its first line in the reply.

## 3. Reply

First line `OK`, `REPAIRED` or `ATTENTION` + time (Warsaw). Then, per finding, one line in Polish: what was wrong, what
you did (rerun / commit `<sha>` / reported), and the evidence (run URL, `gh run view` conclusion, file and time).
`ATTENTION` means the owner has to decide something - say exactly what. Keep it under 15 lines.
