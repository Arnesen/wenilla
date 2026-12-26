#!/usr/bin/env bash
# worker.sh lane draft|final: films the names in queue_<lane>.txt one by one. Add names at any time; STOP ends it.
. "$(dirname "$0")/env.sh"; Q=queue_$1.txt; touch $Q
while :; do
 n=$(head -n1 $Q); [ -z "$n" ] && { sleep 3; continue; }; sed -i 1d $Q; [ "$n" = STOP ] && break
 if [ $2 = draft ]; then bash jobs.sh $n:::150:20; else rm -f $n/final.mp4; bash film.sh $n final.mp4; bash check.sh $n; fi
 echo "$(date +%T) $1 $n" >> done.log
done
