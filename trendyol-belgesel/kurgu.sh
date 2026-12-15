#!/usr/bin/env bash
# Kurgu hattı: bölümle -> grafikler -> sahne klipleri -> birleştir.
# Seslendirme ayrı adımdır: python scripts/tts.py (bkz. README).
#
#   ./kurgu.sh            # tüm video  -> out/trendyol.mp4
#   ./kurgu.sh 0          # yalnız Bölüm 0 deneme -> out/trendyol_bolum_0.mp4
#   MUZIK=audio/music/sakin.mp3 ./kurgu.sh
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
[ -x .venv/bin/python ] && PY=.venv/bin/python

BOLUM_ARG=()
[ $# -ge 1 ] && BOLUM_ARG=(--bolum "$1")
MUZIK_ARG=()
[ -n "${MUZIK:-}" ] && MUZIK_ARG=(--muzik "$MUZIK")

"$PY" scripts/bolumle.py
"$PY" scripts/charts.py
"$PY" scripts/illustrasyonlar.py
"$PY" scripts/build_scenes.py "${BOLUM_ARG[@]}"
"$PY" scripts/assemble.py "${BOLUM_ARG[@]}" "${MUZIK_ARG[@]}"
