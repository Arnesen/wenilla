#!/usr/bin/env bash
# restore.sh backup: brings in what git does not hold, from a copy of the old machine's folder: takes, props and voices
. "$(dirname "$0")/env.sh"; B=$1; [ -d "$B/takes" ] || { echo "no takes in $B"; exit 1; }
cp -rn "$B/takes/." takes/; cp -rn "$B/props/." props/
for d in */make.py; do k=${d%/make.py}; [ -d "$B/$k/voice" ] && mkdir -p $k/voice && cp -n "$B/$k/voice/"*.* $k/voice/; done
echo "$(ls takes/*.take | wc -l) takes, $(ls */voice/*.wav | wc -l) lines"
