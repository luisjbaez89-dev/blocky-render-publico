"""Une los capítulos mudos y mezcla: voz + ambiente de cuarto + sonidos puntuales + música al abrir y al cerrar.
Uso: python tools/largo_final.py largos/<id> <carpeta con mudo-XX.mp4 y sonidos-XX.json> musica.mp3 salida.mp4"""
import glob, json, os, re, subprocess, sys, wave
import numpy as np
d, tr, mus, out = sys.argv[1:5]; SR = 48000


def ff(*a): subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *a], check=True)
def dur(f, s="v:0"): return float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", f]).split()[0])
def lee(f):
    ff("-i", f, "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", "/tmp/x.wav")
    with wave.open("/tmp/x.wav") as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def son(n):
    r = np.random.default_rng(3)
    t = np.arange(int(SR * .5)) / SR; s = lambda f, k: np.sin(2 * np.pi * f * t) * np.exp(-t * k); ru = r.normal(size=t.size)
    if n == "seco": x = .7 * s(2350, 130) + .4 * s(3900, 190) + .25 * ru * np.exp(-t * 420)
    elif n == "hueco": x = .9 * s(215, 17) + .5 * s(355, 24) + .25 * s(1500, 110) + .15 * ru * np.exp(-t * 300)
    elif n == "gota": f = 780 + 900 * np.clip(t / .05, 0, 1); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 34) * np.clip(t / .004, 0, 1)
    elif n == "tic":                                                           # gota dentro del muro, con un eco corto
        f = 1150 + 500 * np.clip(t / .03, 0, 1); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 55) * np.clip(t / .002, 0, 1) + .35 * s(2600, 160)
        for q, v in ((.085, .32), (.17, .16), (.26, .08)): x = x + v * np.pad(x, (int(q * SR), 0))[:t.size]
    elif n == "clic": x = .6 * s(1700, 170) + .5 * s(620, 90) + .3 * ru * np.exp(-t * 500)
    else: x = .8 * s(140, 26) + .3 * ru * np.exp(-t * 90)                     # golpe apagado de martillo
    return (x / np.abs(x).max()).astype(np.float32)


mudos = sorted(glob.glob(os.path.join(tr, "**", "mudo-*.mp4"), recursive=True), key=lambda f: int(re.search(r"mudo-(\d+)", f)[1]))
voz, fx, marcas, t0 = [], [], [], 0.0
for f in mudos:
    k = re.search(r"mudo-([\d-]+)\.mp4", f)[1]; caps = [int(x) for x in k.split("-")]; D = dur(f)
    v = np.concatenate([lee(os.path.join(d, "voz", f"cap{c:02d}.wav")) for c in caps]); n = round(D * SR)
    print(k, f"video {D:.2f} s · voz {len(v)/SR:.2f} s"); assert n - len(v) > -SR * .12, "el video es más corto que la voz"
    voz.append(np.pad(v, (0, max(0, n - len(v))))[:n]); a = t0
    for c in caps:
        j = json.load(open(os.path.join(d, "voz", f"cap{c:02d}.json"), encoding="utf-8")); marcas.append((a, j["titulo"], c)); a += j["duracion"]
    s = f.replace("mudo-", "sonidos-").replace(".mp4", ".json")
    fx += [(n_, t0 + t, vol) for n_, t, vol in (json.load(open(s)) if os.path.exists(s) else [])]; t0 += D
V = np.concatenate(voz); N = len(V); X = np.zeros(N, np.float32)
def tension(dur):
    """Colchón grave y lento para las escenas de miedo: entra y sale sin que se note."""
    n = int(dur * SR); t = np.arange(n) / SR; x = sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in ((55, 1, 0), (55.4, .9, 1), (82.5, .5, 2), (110.7, .28, .5), (116.6, .16, 0))) * (.7 + .3 * np.sin(2 * np.pi * t / 7.3))
    e = min(int(4 * SR), n // 2); g = np.ones(n); g[:e] = np.linspace(0, 1, e) ** 2; g[-e:] *= np.linspace(1, 0, e) ** 1.5
    return (x / np.abs(x).max() * g).astype(np.float32)


for n_, t, vol in fx:
    if n_ == "tension":                                                       # aquí «vol» es la duración
        s = tension(vol) * 10 ** (-27 / 20); i = int(t * SR); X[i:i + len(s)] += s[:max(0, N - i)]; continue
    s = son(n_) * vol * .32; i = int(t * SR); X[i:i + len(s)] += s[:max(0, N - i)]
def guarda(x, f):
    with wave.open(f, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
guarda(V, "/tmp/v0.wav"); ff("-i", "/tmp/v0.wav", "-af", "loudnorm=I=-16.5:TP=-2.5:LRA=9", "-ar", str(SR), "-ac", "1", "/tmp/v1.wav"); V = np.pad(lee("/tmp/v1.wav"), (0, SR))[:N]
b = np.cumsum(np.random.default_rng(7).normal(size=N).astype(np.float32)); k = 800; cs = np.cumsum(np.insert(b, 0, 0)); lento = np.convolve(b, np.ones(k, np.float32) / k, "same") if N < 1e6 else (np.pad(cs, (k // 2, k - k // 2), "edge")[k:k + N] - np.pad(cs, (k // 2, k - k // 2), "edge")[:N]) / k
amb = b - lento; amb = amb / (np.sqrt(np.mean(amb ** 2)) + 1e-9) * 10 ** (-52 / 20)
M = np.zeros(N, np.float32)
if os.path.exists(mus):
    m = lee(mus); m = m / np.sqrt(np.mean(m ** 2)) * 10 ** (-37 / 20)
    def pon(a, z, ent, sal):
        n = int((z - a) * SR); x = np.tile(m, n // len(m) + 1)[:n].copy(); g = np.ones(n); e, s_ = int(ent * SR), int(sal * SR); g[:e] = np.linspace(0, 1, e); g[-s_:] *= np.linspace(1, 0, s_); i = int(a * SR); M[i:i + n] += (x * g)[:N - i]
    ini = {c: a for a, _, c in marcas}; T = N / SR
    pon(0, ini.get(1, 60), 2.5, 7); g = np.ones(N, np.float32)
    if 10 in ini:                                                             # cierre del video completo; una muestra no lo lleva
        pon(ini[10], T, 5, 5); fin_voz = T - 16; i = int(fin_voz * SR); r = int(3 * SR); g[i:i + r] = np.linspace(1, 2.6, r); g[i + r:] = 2.6
    M *= g                                                                    # sube apenas cuando ya no se habla
else: print("sin música")
Y = V + X + amb.astype(np.float32) + M; p = np.abs(Y).max(); lim = 10 ** (-1.5 / 20); print("pico antes de limitar", round(20 * np.log10(p), 2)); Y = np.where(np.abs(Y) > lim, np.sign(Y) * lim, Y)
guarda(Y, "/tmp/mezcla.wav")
open("/tmp/l.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in mudos))
ff("-f", "concat", "-safe", "0", "-i", "/tmp/l.txt", "-i", "/tmp/mezcla.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", out)
open(os.path.join(os.path.dirname(out), "capitulos.txt"), "w", encoding="utf-8").write("".join(f"{int(a)//60:02d}:{int(a)%60:02d} {x}\n" for a, x, _ in marcas))
print("OK", out, f"{N/SR/60:.2f} min · {len(fx)} sonidos")
