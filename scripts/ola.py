# OLA · montaje con el método estudiado en Pangea (refs/pangea/MODUS-OPERANDI.md), en paleta Liminal.
# - Una sola rampa de color para todo (negro verdoso -> musgo -> liquen -> cera; ámbar solo en las luces cálidas).
# - La luz respira en olas de 2 tiempos (128 BPM). Cada plano vive N olas.
# - Los cambios de plano se esconden en el valle de la ola (o en la cresta, si se marca).
# - Con poca luz, la imagen se ve solo por sus contornos: se revela como una foto en la cubeta.
# Uso: python scripts/ola.py <banco> <salida.mp4> [ancho alto]
import sys, os, subprocess, math
import numpy as np
from PIL import Image, ImageFilter

BANCO, OUT = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 540
H = int(sys.argv[4]) if len(sys.argv) > 4 else 960
FPS, BPM = 30, 128
OLA = FPS * 60 / BPM * 2          # 2 tiempos = 28.125 frames
SW, SH = 720, 1280

# clip, olas, velocidad, inicio(s), cámara: escala ini->fin, x ini->fin, y ini->fin, [cambio en cresta], [negativo]
PLANOS = [
    dict(c='vela_15667292',    olas=3, sp=.6, t0=0.0, s=(1.15, 1.45), x=(.47, .49), y=(.50, .47)),
    dict(c='manos_7698679',    olas=2, sp=.5, t0=1.0, s=(1.02, 1.12), x=(.52, .50), y=(.62, .68)),
    dict(c='figura_11349329',  olas=3, sp=.7, t0=0.5, s=(1.15, 1.55), x=(.30, .36), y=(.66, .62)),
    dict(c='figura_16600664',  olas=4, sp=.6, t0=1.2, s=(1.25, 1.10), x=(.42, .58), y=(.42, .45)),
    dict(c='caballo_13642605', olas=3, sp=.5, t0=0.3, s=(1.05, 1.35), x=(.55, .62), y=(.62, .60)),
    dict(c='humo_6071224',     olas=2, sp=.6, t0=0.0, s=(1.10, 1.25), x=(.50, .45), y=(.55, .50), neg=True),
    dict(c='danza_6221341',    olas=4, sp=.55, t0=1.5, s=(1.30, 1.18), x=(.55, .50), y=(.32, .36), cresta=True),
    dict(c='agua_20608173',    olas=3, sp=.6, t0=0.0, s=(1.20, 1.45), x=(.45, .50), y=(.55, .50)),
    dict(c='niebla_20087585',  olas=2, sp=.7, t0=0.0, s=(1.05, 1.20), x=(.50, .55), y=(.45, .45)),
    dict(c='vela_35133765',    olas=6, sp=.45, t0=0.5, s=(1.10, 1.60), x=(.50, .50), y=(.58, .60)),
]

def load(c):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(BANCO, c + '.mp4'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, SH, SW, 3)
CL = {p['c']: load(p['c']) for p in PLANOS}

def ease_io(t): t = min(max(t, 0), 1); return .5 - .5 * math.cos(math.pi * t)
def lerp(a, b, t): return a + (b - a) * t
def h1(n): return (math.sin(n * 127.1 + 311.7) * 43758.5453) % 1.0   # hash determinista

def sample(arr, pos):
    pos = min(max(pos, 0), len(arr) - 1.001); a = int(pos); f = pos - a
    return arr[a].astype(np.float32) * (1 - f) + arr[min(a + 1, len(arr) - 1)].astype(np.float32) * f

def camera(img, s, cx, cy):
    w, h = SW / s, SH / s
    x0 = min(max(cx * SW - w / 2, 0), SW - w); y0 = min(max(cy * SH - h / 2, 0), SH - h)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)), np.float32) / 255

def blur1(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255

# ---- rampa Liminal: suelo verde muy oscuro -> musgo -> liquen apagado -> cera ----
def hexc(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
STOPS = [(0.00, hexc('#0E1211')), (0.18, hexc('#1D2823')), (0.42, hexc('#3F4731')),
         (0.70, hexc('#7F8C6A')), (0.90, hexc('#C9C8B4')), (1.00, hexc('#E4DFCC'))]
CALIDO = [(0.00, hexc('#1D2823')), (0.35, hexc('#733128')), (0.65, hexc('#C9591D')),
          (0.85, hexc('#CB8A2C')), (1.00, hexc('#F0D9A0'))]
def lut(stops):
    xs = np.linspace(0, 1, 256); out = np.zeros((256, 3), np.float32)
    for k in range(3): out[:, k] = np.interp(xs, [s[0] for s in stops], [s[1][k] for s in stops])
    return out
LUT_F, LUT_C = lut(STOPS), lut(CALIDO)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - .55 * ((xx / W - .5) ** 2 * 1.2 + (yy / H - .5) ** 2)

def revela(c, luz, neg=False):
    """De color a luz revelada: con luz baja solo contornos; con luz alta, la imagen entera."""
    L = c @ np.array([.299, .587, .114], np.float32)
    if neg: L = 1 - L
    warm = np.clip((c[..., 0] - c[..., 2] - .08) * 4, 0, 1) * np.clip((L - .35) * 2.5, 0, 1)
    edge = np.abs(L - blur1(L[..., None].repeat(3, 2), 3)[..., 0]) * 5
    edge = np.clip(edge, 0, 1)
    # umbral que baja con la luz: la imagen se "revela"
    thr = .75 * (1 - luz)
    body = np.clip((L - thr) / max(1 - thr, .05), 0, 1) ** .8 * (.3 + 1.0 * luz)
    lines = edge * (L ** .4) * (1 - luz * .7) * 1.3
    return np.clip(np.maximum(body, lines), 0, 1), warm

def colorea(L, warm, fr):
    g = np.random.default_rng(10 ** 7 + fr).standard_normal((H, W)).astype(np.float32) * .012
    L = np.clip(L + g, 0, 1)
    i = (L * 255).astype(np.int32)
    c = LUT_F[i] * (1 - warm[..., None]) + LUT_C[i] * warm[..., None]
    hi = blur1(np.clip(c - .55, 0, 1), W * .025)                       # brillo suave en las luces
    c = 1 - (1 - c) * (1 - hi * .9)
    return np.clip(c * VIG[..., None], 0, 1)

# ---- línea de tiempo en olas ----
inicio = []; o = 0
for p in PLANOS: inicio.append(o); o += p['olas']
TOTAL_OLAS = o; TOTAL = int(round(TOTAL_OLAS * OLA))

def luz_de(fr):
    """Ola de luz: valle en cada múltiplo de OLA; cada ola con su propia altura (no todas iguales)."""
    k = fr / OLA; n = int(k); f = k - n
    alt = .75 + .25 * h1(n + 3)
    w = (math.sin(math.pi * f)) ** 1.3 * alt
    return w, n, f

def plano_en(n):
    for i in range(len(PLANOS) - 1, -1, -1):
        if n >= inicio[i]: return i
    return 0

def imagen(i, fr):
    p = PLANOS[i]; local = fr - inicio[i] * OLA; u = local / (p['olas'] * OLA)
    k = ease_io(u)
    img = sample(CL[p['c']], p['t0'] * FPS + local * p['sp'])
    return camera(img, lerp(*p['s'], k), lerp(*p['x'], k), lerp(*p['y'], k))

proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
for fr in range(TOTAL):
    w, n, f = luz_de(fr)
    i = plano_en(n)
    p = PLANOS[i]
    # cambio en cresta: el plano siguiente entra en el pico de la última ola del plano marcado
    if p.get('cresta') and i + 1 < len(PLANOS) and n == inicio[i + 1] - 1 and f >= .5:
        i = i + 1; p = PLANOS[i]
    # primera ola de la pieza más baja (nace del fondo); la última se apaga del todo
    if n == 0: w *= ease_io(f) ** .5
    if n >= TOTAL_OLAS - 2: w *= max(0, 1 - (fr - (TOTAL_OLAS - 2) * OLA) / (2 * OLA)) ** 1.2
    c = imagen(i, fr)
    L, warm = revela(c, w, p.get('neg', False))
    # doble exposición breve al cruzar el valle: el plano que se va deja su contorno
    if i > 0 and n == inicio[i] and f < .25:
        Lp, _ = revela(imagen(i - 1, fr), .15, PLANOS[i - 1].get('neg', False))
        L = np.maximum(L, Lp * (1 - f / .25) * .6)
    # descuadre de fotograma muy puntual, solo en el frame del cambio en cresta
    out = colorea(L, warm, fr)
    if PLANOS[plano_en(n)].get('cresta') and i != plano_en(n) and f < .55:
        out = np.roll(out, int(H * .04), 0)
    proc.stdin.write((out * 255).astype(np.uint8).tobytes())
    if fr % 150 == 0: print(f'{fr}/{TOTAL}', flush=True)
proc.stdin.close(); proc.wait()
print('LISTO', OUT, TOTAL, 'frames', round(TOTAL / FPS, 1), 's')
