# Copy to settings.sh, which stays out of git. Plain KEY="value" lines: Python reads them too.

# The Data folder of a 1.12.1 client. The only one that has no default.
WOW_DATA="/home/you/wow/Data"

# Python with pillow and numpy, and Python with qwen-tts, faster-whisper and librosa. May be one.
PY="python3"
VOICE_PY="python3"

# How many shots to film at once. Each is a whole client: about four fit in 32 GB of memory.
JOBS="3"

# Where finished videos go, and where the studio realm's settings are, for new recordings.
OUT="./out"
REALM_ENV="../../../../wenilla-realm/studio/.env"
