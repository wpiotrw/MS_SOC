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

# Dziennik zadań - the journal, for EVERY run (CLAUDE.md §5ka, 31 XII 2026)

Owner, 31 XII 2026: "why do you not get information from all the agents, so that we have one common summary: what is to be
repaired, or nothing is, or where I have to connect again". He cannot read every task's own conversation. So the LAST
action of every run, before the reply - also of a run that went well - is one comment in issue #13:

`gh api repos/wpiotrw/MS_SOC/issues/13/comments -f body='<routine> | <OK|PARTIAL|FAILED> | <what was done, one sentence> | DLA PIOTRA: <brak | what exactly only he can do>'`

- `<routine>` is exactly: `poranny`, `analizy po porannym`, `wieczorny`, `strażnik`, `naprawiacz`. Polish, one line, no `|` inside a field.
- `DLA PIOTRA` only for what no agent can do: reconnect a connector (name it), sign in, approve a permission or a cost,
  decide. Everything the fixer handles is `brak`.
- **A connector that is missing, or that answers with a sign-in error, always goes here**, even when the step could be skipped.
- One comment per run, both parts of a two-part run together. The guard writes only when its first line is not `OK`.
- Public repository: no accounts, tenant IDs, logs, secrets, client names. If the comment fails, go on; never retry in a loop.
