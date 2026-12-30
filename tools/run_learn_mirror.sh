#!/usr/bin/env bash
# §5cf (29 IX 2026): jeden przebieg wlasnej kopii stron Learn dla wszystkich grup mirror/learn/*.
# Uzywa go workflow learn-mirror.yml i mozna go uruchomic recznie z katalogu repozytorium.
#   tools/run_learn_mirror.sh [minuty na grupe] [plik na opis commita]
# Nie commituje — robi to wywolujacy. Kod wyjscia != 0 tylko gdy WSZYSTKIE grupy zawiodly
# albo wykryto kolizje sciezek; pojedyncza nieudana grupa jest wypisana i zostaje na nastepny raz.
set -u
REPO="$(cd "$(dirname "$0")/.." && pwd)"
MIN="${1:-6}"
MSG="${2:-$REPO/.git/learn-mirror-message.txt}"
TOOL="$REPO/tools/learn-mirror/learn-mirror.js"

python3 "$REPO/tools/mirror_scope.py" "$REPO" || exit 1

: > "$MSG.body"
ok=0; failed=0; changed=0; bad=""; ERR="$(mktemp)"
for d in "$REPO"/mirror/learn/*/; do
  g="$(basename "$d")"
  [ -f "$d/learn-mirror.config.json" ] || continue
  m="$(mktemp)"
  if (cd "$d" && node "$TOOL" --max-minutes="$MIN" --message-file="$m" >"$m.log" 2>&1); then
    ok=$((ok+1))
    if [ -s "$m" ] && grep -q '^Mirror Learn:' "$m" && ! grep -q '^Mirror Learn: metadata only' "$m"; then
      changed=$((changed+1))
      { echo "## $g"; sed -n '1p;/^[AMD] /p' "$m"; echo; } >> "$MSG.body"
    fi
    echo "OK   $g: $(grep -E '^📥|No content changes' "$m.log" | tr '\n' ' ')"
  else
    failed=$((failed+1)); bad="$bad $g"
    echo "FAIL $g: $(tail -3 "$m.log" | tr '\n' ' ')"
  fi
  # 5jv: "group: errors pages" - a group passes with up to half of its pages unread, so the count is kept
  python3 - "$g" "$m.log" >> "$ERR" <<'PY'
import json, re, sys
m = re.search(r"📥 (\{.*?\})", open(sys.argv[2], encoding="utf-8", errors="replace").read())
c = json.loads(m[1]) if m else {}
if c.get("error"): print(sys.argv[1], c["error"], sum(c.values()))
PY
  rm -f "$m" "$m.log"
done

{ echo "mirror: Learn pages $(date -u +%F) - $changed of $((ok+failed)) groups changed, $failed failed"; echo;
  cat "$MSG.body"; } > "$MSG"
rm -f "$MSG.body"
echo "groups ok=$ok failed=$failed changed=$changed"
# 5ju (30 XII 2026): 18 of 54 groups failed in every run from about 5 XII and nobody saw it, because the job stays green.
# The guard reads this file (tools/github_usage.py).
python3 - "$REPO" "$ok" "$changed" "$ERR" $bad <<'PY'
import datetime, json, sys
json.dump({"at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "ok": int(sys.argv[2]),
           "changed": int(sys.argv[3]), "failed": sys.argv[5:],
           "errors": {l.split()[0]: [int(x) for x in l.split()[1:]] for l in open(sys.argv[4])}}, open(sys.argv[1] + "/mirror/status.json", "w"), indent=1)
PY

python3 "$REPO/tools/mirror_scope.py" "$REPO" --check || exit 3
[ "$ok" -gt 0 ] || exit 2
