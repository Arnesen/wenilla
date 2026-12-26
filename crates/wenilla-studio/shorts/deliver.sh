#!/usr/bin/env bash
# deliver.sh name...: copies checked videos to OUT under the titles in titles.txt
. "$(dirname "$0")/env.sh"; mkdir -p "$OUT"
for n in "$@"; do f=$(sed -n "s/^$n //p" titles.txt); [ -n "$f" ] && [ -f $n/final.mp4 ] || { echo "no $n"; continue; }
 cp $n/final.mp4 "$OUT/$f.mp4" && cmp $n/final.mp4 "$OUT/$f.mp4" && echo "$f ok"; done
