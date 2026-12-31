# Strażnik GuardZilla — catch and repair (CLAUDE.md §5ik)

Run by the scheduled routine "MS SOC - strażnik GuardZilla" every hour at :47 (cloud, the owner's computer may be off; model Sonnet since 18 XII 2026).
What it cannot repair safely it hands to "MS SOC - naprawiacz GuardZilla" (Opus, `routines/naprawiacz.md`) through a GitHub issue - never to the owner.
Owner, 18 XII 2026: "a routine like the one for azure pulse, a guard of such errors and others about guardzilla, that
lets you as an agent catch and auto-repair them … not only GitHub but anomalies and problems on the guardzilla page".

**Do the work in this run, never through a subagent.** Most runs find nothing: then commit nothing, and reply ONE line.

## 1. Look

```
# §5ju: a PARTIAL clone (8 MB instead of 174 MB every hour - load on GitHub counts here too). A file you need that is not
# on the disk: `git show HEAD:<path>` fetches just that one (CLAUDE.md: `git show HEAD:CLAUDE.md > /tmp/CLAUDE.md`, then grep).
git clone -q --depth 50 --filter=blob:none --sparse https://github.com/wpiotrw/MS_SOC /tmp/g 2>/dev/null || (cd /tmp/g && git pull -q origin main)
cd /tmp/g && git sparse-checkout set --no-cone '/tools/' '/routines/' '/.github/' '/site/data/*.json' '!/site/data/2*.json' '!/site/data/changelog*.json' '/site/data/fresh/' '/site/diff/full.html' '/mirror/status.json'
pip install -q --break-system-packages playwright >/dev/null 2>&1
python3 tools/guard_runs.py --hours 3            # add --json for the excerpts
```

Then, every run, also when the line above says OK - hand over issues that other routines opened (the morning and
evening routines cannot start the fixer themselves, owner 20 XII 2026):

```
gh api "repos/wpiotrw/MS_SOC/issues?labels=straznik&state=open" -q '.[]|select(.comments==0)|select([.labels[].name]|index("zgoda-piotra")|not)|"\(.number) \(.created_at) \(.title)"'
```

Each issue listed (nobody has worked on it yet) and older than 5 minutes → `fire_trigger` `trig_01VWoqJRwSjAvRo1NbXhJciT`
with `text` `Zgłoszenie #<n>: <title>`, then comment on it `przekazane naprawiaczowi <time>` (so the next run does not
start it again). Put `PRZEKAZANO #n` in the reply.

**When `gh` itself is refused** (`403`/`451`, "repository access blocked", "disabled", "account suspended" - not a network
error; repeat once after a minute): GitHub may have blocked the repository. Issues and the fixer do not work then, so this
is the one case you tell the owner directly: FIRST line `GITHUB ZABLOKOWANY`, the exact message, the time. Change nothing,
never recreate or copy the repository elsewhere on GitHub (a second violation); the way out is `docs/PRZENOSZENIE.md`.

`OK` and nothing handed over → reply `OK <time> - nothing to do` and stop.

## 2. Act — in this order, each at most once per run

| Finding | What you do |
|---|---|
| `OPEN … transient -> rerun` | `gh run rerun <id> -R wpiotrw/MS_SOC --failed`; wait up to 12 min (`gh run watch <id> --exit-status` with `timeout 720`). A run already at attempt 3 goes to the fixer (issue), not rerun. |
| `OPEN … code -> fix` | Read the excerpt / `gh run view <id> --log-failed`. Fix the cause in `tools/*.py`, `routines/*.md` or `.github/workflows/*.yml` (never `azure-static-web-apps-*.yml`, never `publish.yml`). Test locally (`python3 -m py_compile`, run the tool on today's data, `yaml.safe_load`). Commit `guard: <what> (§5ik)`, push, `gh workflow run <file>` to prove it, wait for success. |
| `OPEN … gate -> fix` | Read the BRAK items. Data problem → fix the data producer as above. Page code (CLAUDE.md SCRIPT) problem → do NOT edit CLAUDE.md here: issue for the fixer with the item numbers. |
| `OPEN … unknown` | Read the log; if the cause is clear and inside the table's allowed files, treat it as `code`; otherwise issue for the fixer. |
| `SITE data files fresh` | Find the workflow that writes the file (`grep -l <file> .github/workflows/*.yml`), read its last run's log: a step that "succeeded" but wrote nothing (`timeout … || true`, `No change.` after a silent kill) is a `code` finding — fix the tool (e.g. a time budget, fewer pages per run) and dispatch the workflow. |
| `SITE GitHub starts our jobs` (§5jz) | GitHub gives us no machine. Never rerun, dispatch, cancel or push because of it: that only lengthens the queue, and the queue catches up by itself. `GitHub reports: …` with an Actions incident -> one issue (or a comment on the open one), nothing else. `GitHub reports no incident` and still waiting after 3 h -> tell the owner in the FIRST line `GITHUB NIE URUCHAMIA ZADAŃ`: it may be a limit on the account, which only he can see. |
| `SITE no source silent for over 2 days` (§5jv) | Every job is green, but a source has given nothing since the date in the line. Issue for the fixer with the line as printed; never drop the source from its list. |
| `SITE page loads without JavaScript errors`, `Loading`, sideways scrolling | Reproduce in Playwright, find the IIFE (`grep -n` the message in CLAUDE.md). Issue for the fixer with the exact error, the § and the line - page code is changed by the fixer, not here. |
| `SITE live page as new as the last deploy` | The deploy did not land: rerun the newest `Code refresh` once. |
| `SITE site/ under 95 %` | Issue for the fixer (it asks the owner: retention is his decision). |
| `SITE GitHub: …` (08 and 20 Warsaw, `tools/github_usage.py`, §5ju) | Our load on GitHub and its terms. Never raise a limit in `tools/github_limits.json` and never rerun anything because of it. `no workflow in a loop`: cancel the queued runs of that workflow (`gh run cancel <id>`), then an issue. Every other one: issue for the fixer with the line as printed. |
| `INFO …` | Never acted on; listed once a day (first run after 08:00 Warsaw) in the reply. |

**Caution rule (owner, 18 XII 2026 - the routine runs on Sonnet):** you change code yourself ONLY when both hold:
(a) the log names the cause unambiguously (a traceback line in our file, a missing key, a time limit hit, a typo in a
workflow), and (b) the fix is in ONE file and under about 30 changed lines, with only one reasonable way to do it.
Never silence an alarm by weakening the check in `tools/guard_runs.py` (dropping a file from FRESH, raising a limit,
switching what a check reads); fix `guard_runs.py` only when the check itself is plainly wrong and stays as strict.

**Everything else goes to the fixer, not to the owner (owner, 19 XII 2026: "it was meant to be automatic, unless my
consent is really needed").** Page code, several files, a guess, two possible fixes, a failed first attempt, a full
site/ - hand it over:

1. Issue, one per finding (the repository is public: your own words, no raw logs, tenant IDs or accounts):
   `gh api "repos/wpiotrw/MS_SOC/issues?labels=straznik&state=open" -q '.[]|"\(.number) \(.title) \(.updated_at)"'`.
   Title `[straznik] <check name or workflow>`. Exists → add a comment only if something new was learned.
   New → `gh api repos/wpiotrw/MS_SOC/issues -f title='[straznik] …' -f body='…' -f 'labels[]=straznik'`
   with: what failed, since when, evidence (run URL, file, time), your hypothesis, the options you see.
2. Start the fixer: `fire_trigger` with `trigger_id` `trig_01VWoqJRwSjAvRo1NbXhJciT` and `text` `Zgłoszenie #<n>: <one line>`.
   Do NOT start it again for the same issue when it was updated less than 3 hours ago (the fixer is working or
   waiting for its proving run), nor for an issue labelled `zgoda-piotra` (waiting for the owner).
3. If `fire_trigger` is not available or fails, the issue alone is enough: the fixer sweeps open issues four times a day.

**Never:** force-push, delete branches or workflows, edit secrets or `CNAME`, change `CLAUDE.md`, rerun the same run twice
in one hour, or "fix" by disabling a check, a gate item or a schedule.

After acting, run `python3 tools/guard_runs.py --hours 3` again and put its first line in the reply.

## 3. Reply

**Then the journal, only when the first line is not `OK` (§5ka):** one comment in issue #13 as the last section of `routines/zgloszenia.md` says, routine name `strażnik`.

First line `OK`, `REPAIRED`, `PRZEKAZANO` (handed to the fixer: issue numbers) or `W NAPRAWIE` (an open issue is
already with the fixer) + time (Warsaw). Then, per finding, one line in Polish: what was wrong, what you did
(rerun / commit `<sha>` / issue #n), the evidence. The owner is not asked anything by the guard - questions that
really need him are asked by the fixer. Keep it under 10 lines.
