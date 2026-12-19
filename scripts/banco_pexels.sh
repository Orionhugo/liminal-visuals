#!/bin/bash
# Descarga clips gratuitos de Pexels (licencia Pexels: uso libre) y los deja en 720x1280, 8 s, sin audio.
# Uso: bash scripts/banco_pexels.sh <carpeta_destino> categoria:id1,id2 categoria:id3 ...
export PATH="$(ls -d /c/Users/hugos/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin):$PATH"
DEST="$1"; shift; mkdir -p "$DEST/_tmp"
uno(){ cat=$1; id=$2; out="$DEST/${cat}_${id}.mp4"; [ -f "$out" ] && return
  curl -sL -A "Mozilla/5.0" -o "$DEST/_tmp/$id.mp4" "https://www.pexels.com/download/video/$id/" || { echo "FALLO $id"; return; }
  ffmpeg -v error -y -ss 1 -t 8 -i "$DEST/_tmp/$id.mp4" -an -vf "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30" -c:v libx264 -crf 18 -pix_fmt yuv420p "$out" && echo "ok $cat $id" || echo "FALLO ffmpeg $id"
  rm -f "$DEST/_tmp/$id.mp4"; }
for pair in "$@"; do cat=${pair%%:*}; for id in ${pair#*:}; do :; done; IFS=',' read -ra ids <<< "${pair#*:}"; for id in "${ids[@]}"; do uno "$cat" "$id" & while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 1; done; done; done
wait; rmdir "$DEST/_tmp" 2>/dev/null; echo "LISTO $(ls "$DEST"/*.mp4 | wc -l) clips"
