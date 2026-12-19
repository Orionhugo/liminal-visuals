# MONTAJE · tráiler In Between a 128 BPM con la gramática del TRATAMIENTO
# Uso: python scripts/montaje.py <carpeta_banco> <salida.mp4> [ancho alto]
# Clips del banco: <categoria>_<id>.mp4 (720x1280, 30 fps). Determinista: semillas fijas.
import sys, os, glob, subprocess, math
import numpy as np
from PIL import Image, ImageFilter

BANCO, OUT = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 540
H = int(sys.argv[4]) if len(sys.argv) > 4 else 960
FPS, BPM = 30, 128
BEAT = FPS * 60 / BPM                      # 14.0625 frames
FF = 'ffmpeg'

clips = {}
for f in sorted(glob.glob(os.path.join(BANCO, '*.mp4'))):
    clips.setdefault(os.path.basename(f).split('_')[0], []).append(f)
CACHE = {}
def frames_of(f):
    if f not in CACHE:
        raw = subprocess.run([FF, '-v', 'error', '-i', f, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                             capture_output=True).stdout
        CACHE[f] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return CACHE[f]

rng = np.random.default_rng(1902)
def pick(cat, k):
    lst = clips.get(cat) or sum(clips.values(), [])
    return lst[k % len(lst)]

# ---- capítulos: (nombre, anclas, insertos, estado) ----
CAP = [
    ('I · LA ENTRADA',        ['vela', 'figura'],  ['fuego', 'hormigon', 'niebla', 'ciervo', 'humo', 'manos'],  'quieto'),
    ('II · EL DESPRENDIMIENTO', ['danza', 'figura'], ['tela', 'manos', 'lluvia', 'pajaros', 'danza', 'humo'],   'estela'),
    ('III · EL UMBRAL',       ['agua', 'lava'],    ['tinta', 'humo', 'fuego', 'lava', 'agua', 'tinta'],        'luz'),
    ('IV · EL REGRESO',       ['planta', 'flor'],  ['raices', 'hojas', 'flor', 'planta', 'tinta', 'raices'],   'reves'),
    ('V · LA SALIDA',         ['niebla', 'caballo'], ['pajaros', 'ciervo', 'hojas', 'niebla', 'vela', 'figura'], 'calido'),
]
# patrón por capítulo (en tiempos): ancla 4 · 4 insertos de 1 · 8 insertos de 1/2 · ancla 4  = 16 tiempos = 4 compases
EDL = []  # (frames, clip, velocidad, estado, flash_al_entrar)
k = 0
for ci, (nom, anc, ins, est) in enumerate(CAP):
    seq = [(4, anc[0], 0.5, False)]
    seq += [(1, ins[i % len(ins)], 1.0, i == 0) for i in range(4)]
    seq += [(0.5, ins[(i + 2) % len(ins)], 1.0, i % 4 == 0) for i in range(8)]
    seq += [(4, anc[1], 0.5, True)]
    for beats, cat, sp, fl in seq:
        EDL.append((beats, pick(cat, k), sp, est, fl, ci)); k += 1

def blur(a, r):
    return np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - 0.85 * ((xx / W - .5) ** 2 + (yy / H - .5) ** 2)

def scurve(c, k):
    # contraste en S alrededor de 0.45
    return np.clip(.45 + (c - .45) * k + np.sin((c - .45) * math.pi) * .0, 0, 1)

def grade(c, fr, est):
    # 1) contraste fuerte con negros profundos
    c = np.clip((c - .06) / .9, 0, 1)
    c = c * c * (3 - 2 * c) * .55 + c * .45            # S suave + lineal
    # 2) brillo en todo: glow ancho de toda la imagen + halo cálido en altas luces
    glow = blur(c, W * .03)
    c = 1 - (1 - c) * (1 - glow * .42)                  # screen del glow
    l = c @ np.array([.299, .587, .114], np.float32)
    hi = blur(np.clip(c - .6, 0, 1), W * .02)
    c = c + hi * np.array([1, .5, .22], np.float32) * ({'luz': 2.4, 'calido': 1.4}.get(est, 1.0))
    # 3) dos temperaturas
    lw = np.clip((l - .12) / .6, 0, 1)[..., None]
    warm = np.array([1.12, .98, .78] if est == 'calido' else [1.08, .98, .84], np.float32)
    c = c * np.array([.82, 1.04, .98], np.float32) * (1 - lw) + c * warm * lw
    c = c * .94 + np.array([.012, .024, .02], np.float32)
    # 4) grano FINO (casi invisible), cambia cada fotograma
    g = np.random.default_rng(10 ** 6 + fr).standard_normal((H, W)).astype(np.float32)
    c = c + (g * .018)[..., None]
    return np.clip(c * VIG[..., None], 0, 1)

# ---------------- GLITCH (de los tutoriales) ----------------
def rgb_split(c, px):
    o = c.copy(); px = int(px)
    if px: o[..., 0] = np.roll(c[..., 0], px, 1); o[..., 2] = np.roll(c[..., 2], -px, 1)
    return o

def franjas(c, seed, fuerza):
    # señal analógica: bandas horizontales desplazadas (receta crt-senal-analogica)
    r = np.random.default_rng(seed); o = c.copy(); y = 0
    while y < H:
        h = int(r.integers(4, 60))
        if r.random() < fuerza:
            o[y:y + h] = np.roll(c[y:y + h], int(r.integers(-W // 6, W // 6)), 1)
        y += h
    return o

def mosh(prev, cur, seed, p):
    # datamosh por bloques: los bloques viejos se quedan y se arrastran (receta datamosh-optical-flow)
    if prev is None: return cur
    B = 24; r = np.random.default_rng(seed)
    m = (r.random((H // B + 1, W // B + 1)) < p).repeat(B, 0).repeat(B, 1)[:H, :W, None]
    dx = int(r.integers(-6, 7)); dy = int(r.integers(-10, 3))
    return np.where(m, cur, np.roll(np.roll(prev, dy, 0), dx, 1))

SLIT = []
def slitscan(cur):
    # cada fila sale de un instante distinto (receta slit-scan-glsl)
    SLIT.append(cur)
    if len(SLIT) > 24: SLIT.pop(0)
    n = len(SLIT); idx = (np.arange(H) * (n - 1) // H)
    stack = np.stack(SLIT)
    return stack[idx, np.arange(H)]

proc = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
fr = 0; acc = 0.0; prev = None; mem = None; prev_out = None
for n, (beats, clip, sp, est, fl, ci) in enumerate(EDL):
    acc += beats * BEAT; nfr = int(round(acc)) - fr
    src = frames_of(clip)
    start = int(np.random.default_rng(n).integers(0, max(1, len(src) - int(nfr * sp) - 1)))
    for i in range(nfr):
        pos = start + i * sp
        if est == 'reves': pos = start + (nfr - 1 - i) * sp
        a = int(pos); b = min(a + 1, len(src) - 1); t = pos - a
        cur = (src[min(a, len(src) - 1)].astype(np.float32) * (1 - t) + src[b].astype(np.float32) * t) / 255
        # empuje lento en las anclas (respira)
        if beats >= 4:
            s = 1 + 0.06 * i / nfr
            cur = np.asarray(Image.fromarray((cur * 255).astype(np.uint8)).resize((int(W * s), int(H * s)), Image.BILINEAR)
                             .crop((int((W * s - W) / 2), int((H * s - H) / 2), int((W * s - W) / 2) + W, int((H * s - H) / 2) + H)), np.float32) / 255
        # estado del capítulo
        if est == 'estela':
            mem = cur if mem is None or mem.shape != cur.shape else np.maximum(cur, mem * .9)
            cur = cur * .55 + mem * .45
        elif est == 'luz':
            mem = cur if mem is None else 1 - (1 - blur(mem, 2) * .93) * (1 - cur * .25)
            cur = np.maximum(cur, mem * .8)
        else:
            mem = None
        # ---- glitch por capítulo, más fuerte en los cortes y en los tiempos ----
        on_beat = (fr % int(round(BEAT))) < 2
        cut = i < 3
        if est == 'estela' and beats >= 4:
            cur = slitscan(cur)
        elif est != 'estela':
            SLIT.clear()
        if est in ('luz', 'reves') and (cut or on_beat or (fr // 3) % 5 == 0):
            cur = mosh(prev_out, cur, fr, .35 if cut else .7)
        if cut or on_beat:
            cur = rgb_split(cur, {'quieto': 3, 'calido': 3}.get(est, 9) * (1.5 if cut else 1))
        if cut and est != 'quieto' or (est in ('estela', 'luz') and on_beat):
            cur = franjas(cur, fr * 7 + n, .25 if cut else .12)
        prev_out = cur
        # respiración común (unísono): 2 compases
        cur = cur * (.82 + .18 * (.5 - .5 * math.cos(2 * math.pi * fr / (8 * BEAT))))
        # destello al entrar: 2 fotogramas de luz ámbar o de negro
        if fl and i < 2:
            cur = cur * .15 if (n + ci) % 2 else np.clip(cur + np.array([1, .75, .45], np.float32) * (.9 - .4 * i), 0, 1)
        proc.stdin.write((grade(cur, fr, est) * 255).astype(np.uint8).tobytes()); fr += 1
    if n % 8 == 0: print(f'plano {n}/{len(EDL)}  frame {fr}', flush=True)
proc.stdin.close(); proc.wait()
print('LISTO', OUT, fr, 'frames', round(fr / FPS, 1), 's')
