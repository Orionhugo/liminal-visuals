#!/usr/bin/env bash
# Saca fotogramas y hojas de contacto de un vídeo para revisarlo.
# Uso:
#   bash scripts/frames.sh <video.mp4> sheet          # hoja de contacto: 1 frame por segundo (máx. 24)
#   bash scripts/frames.sh <video.mp4> all [fps]      # TODOS los frames (o a <fps>) en PNG
#   bash scripts/frames.sh <video.mp4> range <ini> <fin> [fps]   # frames entre dos segundos
#   bash scripts/frames.sh <video.mp4> info           # duración, resolución, fps
#   bash scripts/frames.sh <video.mp4> stats          # brillo y salto de CADA frame + lista de saltos
# Salida: frames/<nombre-del-video>/
set -euo pipefail

FFBIN=$(ls -d /c/Users/hugos/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin 2>/dev/null | head -1 || true)
[ -n "$FFBIN" ] && export PATH="$FFBIN:$PATH"

VIDEO="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; MODE="${2:-sheet}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
NAME="$(basename "${VIDEO%.*}")"
OUT="$ROOT/frames/$NAME"
mkdir -p "$OUT"

case "$MODE" in
  info)
    ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames:format=duration -of default=nw=1 "$VIDEO"
    ;;
  sheet)
    DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO")
    N=$(python -c "import math;print(min(24,max(4,math.ceil(float('$DUR')))))")
    FPS=$(python -c "print($N/float('$DUR'))")
    ffmpeg -v error -y -i "$VIDEO" -vf "fps=$FPS,scale=360:-1,tile=6x$(( (N+5)/6 )):padding=6:margin=6:color=0x111213" -frames:v 1 "$OUT/sheet.png"
    echo "$OUT/sheet.png"
    ;;
  all)
    FPS="${3:-}"
    if [ -n "$FPS" ]; then VF="-vf fps=$FPS"; else VF=""; fi
    ffmpeg -v error -y -i "$VIDEO" $VF "$OUT/f_%04d.png"
    ls "$OUT"/f_*.png | wc -l | xargs echo "frames en $OUT:"
    ;;
  range)
    INI="$3"; FIN="$4"; FPS="${5:-30}"
    ffmpeg -v error -y -ss "$INI" -to "$FIN" -i "$VIDEO" -vf "fps=$FPS" "$OUT/r_${INI}_%03d.png"
    ffmpeg -v error -y -ss "$INI" -to "$FIN" -i "$VIDEO" -vf "fps=$FPS,scale=270:-1,tile=8x4:padding=4:color=0x111213" -frames:v 1 "$OUT/range_${INI}-${FIN}.png"
    echo "$OUT/range_${INI}-${FIN}.png"
    ;;
  stats)
    # Brillo medio (YAVG) y diferencia con el frame anterior (YDIF) de CADA frame.
    # Marca saltos: YDIF > 3x la mediana y > 4, o cambios de brillo > 12 en un frame.
    ( cd "$OUT" && ffmpeg -v error -y -i "$VIDEO" -vf "signalstats,metadata=print:file=stats.txt" -f null - )
    python - "$OUT/stats.txt" "$OUT/stats.csv" <<'PY'
import re,sys,statistics
src,dst=sys.argv[1],sys.argv[2]
rows=[];cur={}
for line in open(src,encoding='utf-8'):
    m=re.match(r'frame:(\d+)\s+pts:\S+\s+pts_time:([\d.]+)',line)
    if m:
        if cur: rows.append(cur)
        cur={'f':int(m.group(1)),'t':float(m.group(2))}
        continue
    m=re.match(r'lavfi\.signalstats\.(YAVG|YDIF|SATAVG)=([\d.]+)',line)
    if m: cur[m.group(1)]=float(m.group(2))
if cur: rows.append(cur)
with open(dst,'w') as o:
    o.write('frame,t,yavg,ydif,sat\n')
    for r in rows: o.write(f"{r['f']},{r['t']:.3f},{r.get('YAVG',0):.2f},{r.get('YDIF',0):.2f},{r.get('SATAVG',0):.2f}\n")
d=[r.get('YDIF',0) for r in rows[1:]] or [0]
med=statistics.median(d)
print(f"frames={len(rows)}  brillo medio={statistics.mean(r.get('YAVG',0) for r in rows):.1f}/255  YDIF mediana={med:.2f}  max={max(d):.2f}")
flag=0
for a,b in zip(rows,rows[1:]):
    jump=b.get('YDIF',0); dl=abs(b.get('YAVG',0)-a.get('YAVG',0))
    if (jump>3*max(med,0.5) and jump>4) or dl>12:
        flag+=1
        if flag<=40: print(f"  SALTO frame {b['f']} t={b['t']:.3f}s  YDIF={jump:.1f}  dBrillo={dl:.1f}")
print(f"saltos marcados: {flag}  (csv: {dst})")
PY
    ;;
  *) echo "modo desconocido: $MODE"; exit 1;;
esac
