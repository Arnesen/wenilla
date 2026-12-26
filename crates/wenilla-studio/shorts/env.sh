# Sourced by the scripts here: goes to this folder and reads settings.sh.
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
_jobs=${JOBS:-}
[ -f settings.sh ] && { set -a; . ./settings.sh; set +a; }
[ -n "$_jobs" ] && JOBS=$_jobs
BUILT=../../../target/release
case "$(uname -s)" in MINGW*|MSYS*) EXE=.exe;; *) EXE=;; esac
export FILM=${FILM:-$PWD/$BUILT/wenilla-film$EXE} STUDIO=${STUDIO:-$PWD/$BUILT/wenilla-studio$EXE}
export PY=${PY:-python3} VOICE_PY=${VOICE_PY:-${PY:-python3}} JOBS=${JOBS:-3} OUT=${OUT:-./out}
REALM_ENV=${REALM_ENV:-../../../../wenilla-realm/studio/.env}
mkdir -p scout sg sp sd takes props/dbc props/fonts props/tmp props/snd props/gd props/item
