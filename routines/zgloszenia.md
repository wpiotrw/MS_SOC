# Zgłoszenia do naprawiacza - wspólna reguła wszystkich routine (CLAUDE.md §5ik)

Owner, 20 XII 2026: "I want you to talk to each other and hand tasks over yourselves, and only inform me about
errors and deployed fixes". The hourly guard sees GitHub Actions and the page, but it cannot see what a routine
(morning, evening, after-morning analyses) reported. So every routine reports its own failures to the fixer.

**When:** a step of yours ends `FAILED` (or a part of the work did not happen: a source unreachable, a push refused,
a check that failed twice), and it is not already fixed in this run.

**What:**

1. Look for an open issue first:
   `gh api "repos/wpiotrw/MS_SOC/issues?labels=straznik&state=open" -q '.[]|"\(.number) \(.title)"'`
   Title `[straznik] <routine>: <step>` (e.g. `[straznik] analizy po porannym: Threat Research`).
   Exists → add a comment with today's date and what happened. New →
   `gh api repos/wpiotrw/MS_SOC/issues -f title='…' -f body='…' -f 'labels[]=straznik'`
   with: which routine and step, date and time, what failed in your own words, what you tried, your hypothesis.
   The repository is public: no raw logs, tenant IDs, accounts or secrets.
2. Start the fixer: `fire_trigger`, `trigger_id` `trig_01VWoqJRwSjAvRo1NbXhJciT`, `text` `Zgłoszenie #<n>: <one line>`.
   If the tool is missing or fails, the issue is enough: the hourly guard hands untouched issues to the fixer
   (at most about an hour later), and the fixer also sweeps open issues four times a day.
3. Add `zgłoszenie #<n> dla naprawiacza` to the line of that step in your reply.

Do not open an issue for `NOTHING TO DO` or for a source that simply had nothing new.
