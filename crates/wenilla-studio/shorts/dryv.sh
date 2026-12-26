#!/usr/bin/env bash
# dryv.sh name: a silent rehearsal in <name>_dry with even words, to storyboard before the voices are made
. "$(dirname "$0")/env.sh"; n=$1; "$PY" dry.py $n </dev/null
for f in ${n}_dry/voice/*.toml; do s=$(sed -n 's/^seconds = //p' $f); [ -f ${f%.toml}.wav ] || ffmpeg -v error -y -f lavfi -i anullsrc=r=48000:cl=mono -t $s ${f%.toml}.wav </dev/null || exit 1; done
"$PY" ${n}_dry/make.py </dev/null 2>&1 | tail -3; "$PY" sounds.py ${n}_dry </dev/null
