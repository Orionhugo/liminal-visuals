# RESPIRA · render "todo respira, todo se deshace y se hace" (visión de Hugo, 19 dic 2026)
# Uso: python scripts/respira.py <carpeta_imagenes> <salida.mp4> [ancho alto]
# Determinista: todo el ruido sale de semillas fijas por índice (sin aleatoriedad libre).
import sys, glob, os, subprocess, math
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import map_coordinates

SRC, OUT = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 540
H = int(sys.argv[4]) if len(sys.argv) > 4 else 960
FPS = 30
BPM = 128
BAR = FPS * 60 / BPM * 4            # 56.25 frames por compás
SEG = 2 * BAR                       # cada imagen vive 2 compases
TRANS = 0.45                        # la última parte del segmento es la disolución

def load(f):
    im = Image.open(f).convert('RGB')
    s = max(W * 1.15 / im.width, H * 1.15 / im.height)   # margen para el empuje
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x, y = (im.width - int(W * 1.15)) // 2, (im.height - int(H * 1.15)) // 2
    return np.asarray(im.crop((x, y, x + int(W * 1.15), y + int(H * 1.15))), np.float32) / 255

files = sorted(f for f in glob.glob(os.path.join(SRC, '*')) if f.lower().endswith(('.jpg', '.jpeg', '.png')))
IMGS = [load(f) for f in files]
N = len(IMGS)
TOTAL = int(round(SEG * N))

def smooth_noise(seed, gw, gh):
    g = np.random.default_rng(seed).random((gh, gw)).astype(np.float32)
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255

def field(t, seed, gw, gh, speed):
    # ruido 3D barato: mezcla de dos campos fijos que avanza con el tiempo
    p = t * speed; k = int(math.floor(p)); f = p - k
    f = f * f * (3 - 2 * f)
    return smooth_noise(seed * 1000 + k, gw, gh) * (1 - f) + smooth_noise(seed * 1000 + k + 1, gw, gh) * f

def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

def frame_of(img, t_local, t, seed):
    # empuje lento + ondulación (respira)
    s = 1.0 + 0.10 * t_local                       # 1.00 → 1.10 a lo largo del segmento
    ih, iw = img.shape[:2]
    cx, cy = iw / 2, ih / 2
    dx = (field(t, seed + 11, 5, 9, 0.25) - 0.5) * 14
    dy = (field(t, seed + 23, 5, 9, 0.25) - 0.5) * 14 - 4 * math.sin(t * 0.7)
    X = cx + (xx - W / 2) / s + dx
    Y = cy + (yy - H / 2) / s + dy
    return np.stack([map_coordinates(img[..., c], [Y, X], order=1, mode='reflect') for c in range(3)], -1)

def blur(a, r):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255

def grade(c, fr):
    l = c @ np.array([.299, .587, .114], np.float32)
    hi = blur(np.clip(c - 0.55, 0, 1), W * 0.02)            # halo cálido en altas luces
    c = c + hi * np.array([1.0, .45, .18], np.float32) * 1.3
    lw = sstep(.12, .7, l)[..., None]
    c = c * np.array([.86, 1.03, .98], np.float32) * (1 - lw) + c * np.array([1.08, .98, .84], np.float32) * lw
    c = c * .92 + np.array([.022, .032, .028], np.float32)   # negros con color (verde profundo)
    g = np.random.default_rng(100000 + fr).standard_normal((H, W)).astype(np.float32)
    c = c + (g * (0.045 + 0.05 * (1 - l)))[..., None]       # grano, más en sombras
    v = ((xx / W - .5) ** 2 + (yy / H - .5) ** 2)
    c = c * (1 - 0.9 * v)[..., None]
    return np.clip(c, 0, 1)

ff = os.path.join(os.path.dirname(OUT), '')
proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                         '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', OUT],
                        stdin=subprocess.PIPE)
state = np.zeros((H, W, 3), np.float32)
for fr in range(TOTAL):
    t = fr / FPS
    seg = min(int(fr / SEG), N - 1); tl = (fr - seg * SEG) / SEG
    a = frame_of(IMGS[seg], tl, t, seg)
    # disolución: la imagen se deshace en humo y de ahí nace la siguiente
    if seg < N - 1 and tl > 1 - TRANS:
        p = (tl - (1 - TRANS)) / TRANS                       # 0 → 1
        b = frame_of(IMGS[seg + 1], tl - 1, t, seg + 1)
        humo = field(t, 7, 6, 11, 0.6) * 0.6 + field(t, 9, 14, 25, 0.9) * 0.4
        m = sstep(p * 1.3 - 0.3, p * 1.3 - 0.05, humo)[..., None]
        m = 1 - m                                           # donde hay humo "denso" aparece la nueva antes
        cur = a * (1 - m) + b * m
        # en mitad de la disolución la luz baja (se apaga y se enciende)
        cur = cur * (1 - 0.55 * math.sin(math.pi * p) ** 2)
    else:
        cur = a
    # respiración común (unísono): ciclo de 2 compases
    breath = 0.82 + 0.18 * (0.5 - 0.5 * math.cos(2 * math.pi * fr / (2 * BAR)))
    cur = cur * breath
    # memoria lumen print: la huella sube como humo y se apaga despacio
    st = blur(state, 2.5)
    st = np.roll(st, -1, axis=0) * 0.955
    state = 1 - (1 - st) * (1 - cur * 0.12)                 # exposición en modo screen
    out = np.maximum(cur, state * 0.75) * 0.85 + (cur + state * 0.35) * 0.15
    proc.stdin.write((grade(out, fr) * 255).astype(np.uint8).tobytes())
    if fr % 100 == 0: print(f'{fr}/{TOTAL}', flush=True)
proc.stdin.close(); proc.wait()
print('LISTO', OUT, TOTAL, 'frames')
