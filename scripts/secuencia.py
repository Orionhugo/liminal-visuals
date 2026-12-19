# SECUENCIA · montaje con intención: cada plano tiene cámara, velocidad y una transición orgánica.
# Uso: python scripts/secuencia.py <banco> <salida.mp4> [ancho alto]
# Transiciones: 'luz' (aparece primero lo luminoso del plano nuevo), 'sombra' (aparece primero lo oscuro),
#               'niebla' (todo se funde en niebla blanca y de ella sale el siguiente), 'negro'.
import sys, os, subprocess, math
import numpy as np
from PIL import Image, ImageFilter

BANCO, OUT = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 540
H = int(sys.argv[4]) if len(sys.argv) > 4 else 960
FPS, BPM = 30, 128
BAR = FPS * 60 / BPM * 4
SW, SH = 720, 1280

# ---------- guion de "I · LA ENTRADA" ----------
# clip, compases, velocidad, inicio(s), cámara (escala ini→fin, centro x ini→fin, centro y ini→fin), niebla delante, transición AL SIGUIENTE (tipo, compases)
SHOTS = [
    dict(c='vela_15667292',  bars=3, sp=.6, t0=0.0, s=(1.00, 1.45), x=(.47, .49), y=(.50, .47), fog=0,  tr=('luz', 1.0), born=1.5),
    dict(c='manos_7698679',  bars=3, sp=.5, t0=1.0, s=(1.02, 1.12), x=(.52, .50), y=(.62, .68), fog=0,  tr=('sombra', 1.0)),
    dict(c='figura_11349329', bars=3.5, sp=.7, t0=0.5, s=(1.10, 1.55), x=(.30, .38), y=(.66, .62), fog=.25, tr=('luz', 1.0)),
    dict(c='figura_16600664', bars=3.5, sp=.6, t0=1.2, s=(1.25, 1.10), x=(.40, .58), y=(.42, .45), fog=.35, tr=('niebla', 1.25)),
    dict(c='caballo_13642605', bars=3.5, sp=.5, t0=0.3, s=(1.05, 1.40), x=(.55, .62), y=(.62, .60), fog=.45, tr=('sombra', 1.0)),
    dict(c='danza_6221341',  bars=3, sp=.45, t0=1.5, s=(1.35, 1.20), x=(.55, .50), y=(.30, .35), fog=0,  tr=('negro', 1.0), smoke=True),
]

def load(c):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(BANCO, c + '.mp4'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, SH, SW, 3)
CL = {s['c']: load(s['c']) for s in SHOTS}
SMOKE = load('humo_6071224')

def ease(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def ease_io(t): t = min(max(t, 0), 1); return .5 - .5 * math.cos(math.pi * t)
def lerp(a, b, t): return a + (b - a) * t

def sample(arr, pos):
    pos = min(max(pos, 0), len(arr) - 1.001); a = int(pos); f = pos - a
    return arr[a].astype(np.float32) * (1 - f) + arr[min(a + 1, len(arr) - 1)].astype(np.float32) * f

def camera(img, s, cx, cy):
    w, h = SW / s, SH / s
    x0 = min(max(cx * SW - w / 2, 0), SW - w); y0 = min(max(cy * SH - h / 2, 0), SH - h)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)), np.float32) / 255

def blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255

def noise(seed, gw, gh):
    g = np.random.default_rng(seed).random((gh, gw)).astype(np.float32)
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
def field(t, seed, gw, gh, sp):
    p = t * sp; k = int(math.floor(p)); f = ease(p - k)
    return noise(seed * 977 + k, gw, gh) * (1 - f) + noise(seed * 977 + k + 1, gw, gh) * f
def fog(t, dens):
    f = field(t, 3, 3, 5, .12) * .7 + field(t + 5, 4, 6, 10, .2) * .3
    f = blur(np.clip((f - .2) * 1.25, 0, 1)[..., None].repeat(3, 2), W * .04)[..., 0]
    return f * dens

def luma(c): return c @ np.array([.299, .587, .114], np.float32)
def sstep(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - .8 * ((xx / W - .5) ** 2 + (yy / H - .5) ** 2)

def grade(c, fr, glow_k=1.0):
    c = np.clip((c - .04) / .92, 0, 1); c = c * c * (3 - 2 * c) * .5 + c * .5      # contraste
    g = blur(c, W * .035); c = 1 - (1 - c) * (1 - g * .38 * glow_k)                 # brillo en todo
    hi = blur(np.clip(c - .62, 0, 1), W * .02); c = c + hi * np.array([1, .52, .24], np.float32) * 1.2
    l = luma(c); lw = np.clip((l - .12) / .6, 0, 1)[..., None]
    c = c * np.array([.83, 1.03, .98], np.float32) * (1 - lw) + c * np.array([1.08, .98, .84], np.float32) * lw
    c = c * .95 + np.array([.010, .020, .017], np.float32)
    c = c + (np.random.default_rng(7 * 10 ** 6 + fr).standard_normal((H, W)).astype(np.float32) * .014)[..., None]
    return np.clip(c * VIG[..., None], 0, 1)

# ---------- línea de tiempo con solapes ----------
starts = []; t = 0.0
for i, s in enumerate(SHOTS):
    starts.append(t)
    t += s['bars'] - (s['tr'][1] if i < len(SHOTS) - 1 else 0)
TOTAL = int(round((starts[-1] + SHOTS[-1]['bars']) * BAR))

def render_shot(i, fr):
    s = SHOTS[i]; local = fr - starts[i] * BAR; dur = s['bars'] * BAR; u = local / dur
    img = sample(CL[s['c']], s['t0'] * FPS + local * s['sp'])
    k = ease_io(u)
    c = camera(img, lerp(*s['s'], k), lerp(*s['x'], k), lerp(*s['y'], k))
    if s.get('born'):                                     # nace desde el negro
        c = c * ease(local / (s['born'] * BAR)) ** 1.5
    if s['fog']:
        f = fog(fr / FPS + i * 10, s['fog'])[..., None]
        c = c * (1 - f * .55) + f * np.array([.85, .86, .8], np.float32) * .55
    if s.get('smoke'):                                    # el cuerpo empieza a hacerse humo
        sm = camera(sample(SMOKE, local * .7), 1.0, .5, .5)
        a = ease((u - .35) / .5)
        c = 1 - (1 - c) * (1 - sm * a * .9)
        c = c * (1 - .25 * a) + blur(c, 6 * a + .1) * .25 * a
    return c

proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
breath_ph = 0
for fr in range(TOTAL):
    act = [i for i, s in enumerate(SHOTS) if starts[i] * BAR <= fr < (starts[i] + s['bars']) * BAR]
    glow_k = 1.0
    if len(act) == 1:
        out = render_shot(act[0], fr)
        i = act[0]
        if i == len(SHOTS) - 1:                           # final: se apaga
            end = (starts[i] + SHOTS[i]['bars']) * BAR
            out = out * ease((end - fr) / BAR) ** 1.3
    else:
        i, j = act[0], act[1]
        typ, tb = SHOTS[i]['tr']
        p = ease_io((fr - starts[j] * BAR) / (tb * BAR))
        a, b = render_shot(i, fr), render_shot(j, fr)
        if typ in ('luz', 'sombra'):
            L = blur(luma(b)[..., None].repeat(3, 2), 8)[..., 0]
            if typ == 'sombra': L = 1 - L
            thr = 1.15 - 1.3 * p
            m = sstep(thr - .18, thr + .18, L)[..., None]
            out = a * (1 - m) + b * m
            glow_k = 1 + 1.4 * math.sin(math.pi * p) if typ == 'luz' else 1.0
        elif typ == 'niebla':
            w = math.sin(math.pi * p) ** 1.2
            f = np.clip(fog(fr / FPS, 1.0) * .18 + .8, 0, 1)[..., None]
            out = (a * (1 - p) + b * p) * (1 - w) + f * np.array([.92, .92, .88], np.float32) * w
        else:
            out = a * (1 - p) * (1 - p) + b * p * p
    # respiración común muy leve (2 compases)
    out = out * (.9 + .1 * (.5 - .5 * math.cos(2 * math.pi * fr / (2 * BAR))))
    proc.stdin.write((grade(out, fr, glow_k) * 255).astype(np.uint8).tobytes())
    if fr % 150 == 0: print(f'{fr}/{TOTAL}', flush=True)
proc.stdin.close(); proc.wait()
print('LISTO', OUT, TOTAL, 'frames', round(TOTAL / FPS, 1), 's')
