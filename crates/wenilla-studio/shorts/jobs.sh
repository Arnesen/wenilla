#!/usr/bin/env bash
# jobs.sh video[:cuts[:fractions[:width[:cols]]]]...: a draft and its sheet, one after another
. "$(dirname "$0")/env.sh"
for j in "$@"; do IFS=: read n c f w k <<< "$j"; bash film.sh $n draft.mp4 --draft > $n/f.log 2>&1; echo "$n: $(tail -2 $n/f.log | cut -c1-300)"; "$PY" sheet.py $n draft.mp4 "$c" "$f" "$w" "$k" </dev/null; done
