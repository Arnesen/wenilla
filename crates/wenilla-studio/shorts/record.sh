#!/usr/bin/env bash
# record.sh scene [seconds]: records scenes/<scene>.toml as takes/<scene>.take. The studio realm must be up.
. "$(dirname "$0")/env.sh"; rm -f takes/$1.part
timeout ${2:-170} "$STUDIO" --env "$REALM_ENV" record scenes/$1.toml takes/$1.part > $1.log 2>&1; x=$?
grep -v "is ready\|You have\|Welcome\|Ticket" $1.log | tail -25; [ $x = 0 ] && mv takes/$1.part takes/$1.take; exit $x
