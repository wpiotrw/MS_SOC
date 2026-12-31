# MS SOC BRIEF — analizy po porannym (CLAUDE.md §5ig)

Run by the scheduled task "MS SOC BRIEF - analizy po porannym" every day at 09:40 Warsaw, after the morning routine
("raport poranny v2", 07:15) has published the brief. Until 1 XII 2026 these steps were the tail of the morning routine
(PART B, STEP -1b, -1c, -1d and point 5a). From 26 XI 2026 that routine published the brief and ended without them:
no Threat Research note, Graph radar note or detections.ai refresh reached `main` for six days, and nothing said so.
A run of its own makes each of them visible and lets one fail without the others.

**Do the work in this run.** Never hand a step to a background agent, a subagent or a Task/Workflow tool.
Each step stands alone: when one fails, write one line about it in the reply and go on with the next.

## How to run

1. `date -u '+%Y-%m-%d %H:%M UTC'` and `TZ=Europe/Warsaw date '+%A %d %B %Y %H:%M %Z'`. The Warsaw date is the run date.
2. Work in a clone of `wpiotrw/MS_SOC` (`git clone --depth 50 https://github.com/wpiotrw/MS_SOC /tmp/rt` when there is
   none); `git pull --rebase origin main` before every step. Read every instruction file from the CURRENT `origin/main`.
3. Load the MCP tools you need with ToolSearch: `mcp__Detections_AI__*`, `mcp__Microsoft_Learn__*`, `mcp__KQL_Search__*`.
4. Only these files may change: `site/data/detectionsai.json`, `site/data/threat-notes.json`,
   `site/data/graph-radar-notes.json`, `site/data/mc-howto.json`, `site/data/mc-datecheck.json`. Never `site/index.html`,
   never anything outside `site/data/`.

## The steps, in this order

1. **detections.ai** — `routines/detectionsai.md` in full (steps 1-9, the licence rule, the guard, its own commit).
   It runs first because it is cheap (≤ 25 MCP calls) and the Threat Research notes of step 2 use its links.
2. **Threat Research notes** — `routines/poranny-B-publish.md`, section "STEP -1b — THREAT RESEARCH NOTES", points 1-6.
   When `tools/threat_todo.py todo` also lists the leads of detections.ai marked `noted` (§5ig), they are hints only:
   a note is written for a story of `site/data/threats.json`, never for a lead.
3. **Graph radar community examples** — the same file, section "STEP -1c".
4. **Message Center "use it" notes** — the same file, section "STEP -1d".

Every step commits and pushes its own file and proves it on `origin/main` (`BEFORE != AFTER`), as its section says.
A step with nothing to do commits nothing and says so.

## Reply

**Then the journal, in every run, also a good one (§5ka):** one comment in issue #13 as the last section of `routines/zgloszenia.md` says, routine name `analizy po porannym`.

**Failures go to the fixer, not only to the owner:** for every step that ends `FAILED`, follow `routines/zgloszenia.md` (issue `straznik` + start the fixer) before you reply.


Plain text, one block per step, first line of each block `OK`, `NOTHING TO DO` or `FAILED <reason>`:

- `detections.ai:` the line from `routines/detectionsai.md` plus the `coverage:` line of `tools/detectionsai_check.py`;
- `Threat Research:` the block point 6 of STEP -1b asks for;
- `Graph radar:` and `Message Center:` as their sections ask.

If no step pushed anything and at least one FAILED, the first line of the reply is `FAILED`.
