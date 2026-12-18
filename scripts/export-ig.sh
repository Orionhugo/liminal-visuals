#!/usr/bin/env bash
# Exporta un render para Instagram (H.264, yuv420p, faststart, peso razonable conservando el grano).
# Uso: bash scripts/export-ig.sh renders/<pieza>.mp4      → renders/<pieza>_IG.mp4
set -euo pipefail
FFBIN=$(ls -d /c/Users/hugos/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin 2>/dev/null | head -1 || true)
[ -n "$FFBIN" ] && export PATH="$FFBIN:$PATH"
IN="$1"; OUT="${IN%.*}_IG.mp4"
# Si no hay pista de audio, se añade silencio (algunas apps la esperan).
if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$IN" | grep -q .; then
  ffmpeg -v error -y -i "$IN" -c:v libx264 -preset slow -crf 19 -maxrate 20M -bufsize 40M -pix_fmt yuv420p -profile:v high -c:a aac -b:a 320k -movflags +faststart "$OUT"
else
  ffmpeg -v error -y -i "$IN" -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -preset slow -crf 19 -maxrate 20M -bufsize 40M -pix_fmt yuv420p -profile:v high -c:a aac -b:a 128k -movflags +faststart "$OUT"
fi
ls -la "$OUT" | awk '{printf "%s  %.1f MB\n", $NF, $5/1048576}'
