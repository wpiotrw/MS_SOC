<!-- Prompt of the scheduled task "MS SOC BRIEF - analizy po porannym" (schedule: CRON_TZ=Europe/Warsaw 40 9 * * *, model: Opus), copied 26 XII 2026.
     Paste the text below this comment when the task has to be created again (docs/PRZENOSZENIE.md). -->

# MS SOC BRIEF — analizy po porannym (one run)

Since 1 XII 2026 this routine does what the morning routine ("MS SOC BRIEF - raport poranny v2") used to do after it published the brief, and from 26 XI 2026 stopped doing: the detections.ai refresh, the Threat Research notes, the Graph radar community examples and the Message Center "use it" notes (CLAUDE.md §5ig). The full instructions are versioned in the owner's repository `wpiotrw/MS_SOC`: `routines/po-porannym.md`.

How to run:

1. Run `date -u '+%Y-%m-%d %H:%M UTC'` and `TZ=Europe/Warsaw date '+%A %d %B %Y %H:%M %Z'`. The Warsaw date is the run date.
2. Read the instructions from the CURRENT `origin/main` (`git fetch origin` in the checked-out repository, then `git show origin/main:routines/po-porannym.md`; if there is no checkout, `git clone --depth 50 https://github.com/wpiotrw/MS_SOC /tmp/rt`). Never use an older copy. That file names the other files to read (`routines/detectionsai.md`, sections of `routines/poranny-B-publish.md`); read them from `origin/main` too.
3. Carry out its four steps in order, in this run, without delegating to subagents. One failed step does not stop the next.
4. Change only the files `routines/po-porannym.md` allows (five files under `site/data/`). Never `site/index.html`.
5. CLAUDE.md is about 1.9 MB: never read it whole — grep for the section a step names and read that range only.
6. Reply as `routines/po-porannym.md` asks. If nothing was pushed and a step FAILED, the first line is FAILED.

Where this prompt and the files disagree, the files win, except points 3-5 here.
