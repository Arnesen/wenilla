#!/usr/bin/env bash
# film.sh video out [args]: writes the edit and films it. A shot that fails is tried again; the others are kept.
. "$(dirname "$0")/env.sh"
[ -d "$WOW_DATA" ] || { echo "set WOW_DATA in settings.sh"; exit 1; }
n=$1; o=$2; shift 2; "$PY" $n/make.py </dev/null || exit 1
for t in 1 2 3 4; do
 "$STUDIO" edit $n/edit.toml $n/$o --film "$FILM" --jobs $JOBS "$@" > $n/ed.log 2>&1; x=$?; [ $x = 0 ] && break
 grep -q "not every cut" $n/ed.log || break; sleep 20
done
grep -v ": filmed" $n/ed.log | tail -8 | cut -c1-600; exit $x
