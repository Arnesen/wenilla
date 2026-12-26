#!/usr/bin/env bash
# check.sh name...: loudness and peak, jumps, cameras that stood still, missing scenery, and a sheet at scout/<name>.png
. "$(dirname "$0")/env.sh"
for n in "$@"; do f=$n/final.mp4
 echo "$n $(ffmpeg -hide_banner -i $f -af ebur128=peak=true -f null - 2>&1 </dev/null | grep -E "I:|Peak:" | tail -2 | tr -s ' ' | tr '\n' ' ') $(ffprobe -v error -show_entries stream=width,height,codec_name -show_entries format=duration -of csv=p=0 $f | tr '\n' ' ')"
 "$PY" glitch.py $f </dev/null; "$PY" frozen.py $f </dev/null | tail -3; echo "missing scenery: $(Q=.1 "$PY" blank.py $f </dev/null)"
 "$PY" sheet.py $n final.mp4 "" ".05,.5,.9" 200 12 </dev/null
done
