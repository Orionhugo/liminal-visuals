#!/usr/bin/env bash
# Uso: bash scripts/tutorial.sh <enlace-youtube> [segundos-entre-capturas=4]
# Saca de un tutorial: transcripción limpia (con tiempos), vídeo a 720p, una captura cada N s y hojas de contacto.
set -e
URL="$1"; CADA="${2:-4}"
[ -z "$URL" ] && { echo "Uso: bash scripts/tutorial.sh <enlace> [segundos]"; exit 1; }
export PATH="$(ls -d /c/Users/hugos/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin):$PATH"
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
ID=$(python -m yt_dlp --js-runtimes node --get-id "$URL" | head -1)
OUT="$RAIZ/tutoriales/$ID"; mkdir -p "$OUT/frames"; cd "$OUT"
# 1) ficha + subtítulos (solo inglés: pedir "es" traducido provoca el error 429 de YouTube)
python -m yt_dlp --js-runtimes node --no-playlist --skip-download --write-info-json --write-subs --write-auto-subs --sub-langs "en,en-orig" --sub-format vtt -o "video.%(ext)s" "$URL"
# 2) vídeo (puede fallar con 403 si YouTube exige "impersonation"; entonces seguimos solo con la transcripción)
python -m yt_dlp --js-runtimes node --no-playlist -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 -o "video.%(ext)s" "$URL" || echo "AVISO: vídeo no descargado (solo transcripción)"
# transcripción limpia: una línea por frase con su minuto
python - <<'PY'
import glob,re,json
info=json.load(open('video.info.json',encoding='utf-8'))
vtts=sorted(glob.glob('video.*.vtt'),key=lambda f:('orig' not in f, f))
out=[f"# {info.get('title')}\n# {info.get('uploader')} · {info.get('webpage_url')} · {int(info.get('duration',0))//60} min\n"]
if vtts:
    last=''
    for blk in open(vtts[0],encoding='utf-8').read().split('\n\n'):
        m=re.search(r'(\d+):(\d+):(\d+)\.\d+ -->',blk)
        if not m: continue
        txt=' '.join(l for l in blk.split('\n')[1:] if '-->' not in l)
        txt=re.sub(r'<[^>]+>','',txt).strip()
        if txt and txt!=last and not last.endswith(txt):
            h,mi,s=map(int,m.groups()); out.append(f"[{h*60+mi:02d}:{s:02d}] {txt}"); last=txt
else: out.append('(sin subtítulos: hará falta transcribir el audio)')
open('transcripcion.txt','w',encoding='utf-8').write('\n'.join(out))
print('transcripción:',len(out)-1,'líneas, de',vtts[0] if vtts else 'nada')
PY
[ -f video.mp4 ] || { echo "LISTO (sin capturas) → $OUT"; exit 0; }
ffmpeg -loglevel error -y -i video.mp4 -vf "fps=1/$CADA,scale=1280:-2" frames/%04d.jpg
python - "$CADA" <<'PY'
import glob,sys
from PIL import Image, ImageDraw
c=int(sys.argv[1]); fs=sorted(glob.glob('frames/*.jpg'))
for h in range(0,len(fs),12):
    g=fs[h:h+12]; W,H=640,360; s=Image.new('RGB',(3*W,4*H))
    for k,f in enumerate(g):
        im=Image.open(f).convert('RGB').resize((W,H)); t=(h+k)*c
        ImageDraw.Draw(im).text((6,6),f"{t//60:02d}:{t%60:02d}",fill=(255,255,0)); s.paste(im,((k%3)*W,(k//3)*H))
    s.save(f'hoja_{h//12+1:02d}.jpg',quality=85)
print('capturas:',len(fs),'· hojas:',(len(fs)+11)//12)
PY
echo "LISTO → $OUT"
