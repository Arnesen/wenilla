#!/usr/bin/env bash
# speak.sh video [ids]: says the lines that are not there yet, or these again. One at a time: it fills a graphics card.
. "$(dirname "$0")/env.sh"; k=$1; shift
for i in "$@"; do rm -f $k/voice/$i.wav; done
"$VOICE_PY" ../voices/speak.py $k/script.toml $k/voice "$@" > $k/speak.log 2>&1; x=$?; grep -E " words |Error|error" $k/speak.log; exit $x
