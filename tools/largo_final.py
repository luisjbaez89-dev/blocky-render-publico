"""Une los capítulos mudos y mezcla: voz + sonidos puntuales + música al abrir y al cerrar.
Sin ruido de cuarto ni colchón grave bajo la voz: el usuario los oyó como ruido y vibración (2026-12-28).
Uso: python tools/largo_final.py largos/<id> <carpeta con mudo-XX.mp4 y sonidos-XX.json> musica.mp3 salida.mp4"""
import glob, importlib.util, json, os, re, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
d, tr, mus, out = sys.argv[1:5]; SR = 48000


def ff(*a): subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *a], check=True)
def dur(f, s="v:0"): return float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", f]).split()[0])
def lee(f):
    ff("-i", f, "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", "/tmp/x.wav")
    with wave.open("/tmp/x.wav") as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


from largo_sonidos import son


mudos = sorted(glob.glob(os.path.join(tr, "**", "mudo-*.mp4"), recursive=True), key=lambda f: int(re.search(r"mudo-(\d+)", f)[1]))
voz, fx, marcas, t0 = [], [], [], 0.0
for f in mudos:
    k = re.search(r"mudo-([\d-]+)\.mp4", f)[1]; caps = [int(x) for x in k.split("-")]; D = dur(f)
    v = np.concatenate([lee(os.path.join(d, "voz", f"cap{c:02d}.wav")) for c in caps]); n = round(D * SR)
    print(k, f"video {D:.2f} s · voz {len(v)/SR:.2f} s"); assert n - len(v) > -SR * .12, "el video es más corto que la voz"
    voz.append(np.pad(v, (0, max(0, n - len(v))))[:n]); a = t0
    for c in caps:
        j = json.load(open(os.path.join(d, "voz", f"cap{c:02d}.json"), encoding="utf-8")); marcas.append((a, j["titulo"], c)); a += j["duracion"]; fin_cap = a
    s = f.replace("mudo-", "sonidos-").replace(".mp4", ".json")
    fx += [(n_, t0 + t, vol) for n_, t, vol in (json.load(open(s)) if os.path.exists(s) else [])]; t0 += D
V = np.concatenate(voz); N = len(V); X = np.zeros(N, np.float32)


def al_silencio(t):
    """La gota se oye mejor sola: si cae sobre la voz, se mueve al silencio más cercano (hasta 0.6 s)."""
    n = SR // 50; i = int(t * SR); r = [np.sqrt(np.mean(V[max(0, i + k * n):i + (k + 11) * n + 1] ** 2) + 1e-12) for k in range(-30, 31)]
    ok = [k for k, x in zip(range(-30, 31), r) if x < 10 ** (-48 / 20)]; k = min(ok, key=abs) if ok else 0
    if k: print(f"gota {t:.1f} s → {k * n / SR:+.2f} s")
    return t + k * n / SR


for n_, t, vol in fx:
    if n_ == "tension": continue
    if n_ == "tic": t = al_silencio(t)
    s = son(n_) * vol * .32; i = int(t * SR); X[i:i + len(s)] += s[:max(0, N - i)]
def guarda(x, f):
    with wave.open(f, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
guarda(V, "/tmp/v0.wav"); ff("-i", "/tmp/v0.wav", "-af", "loudnorm=I=-16.5:TP=-2.5:LRA=9", "-ar", str(SR), "-ac", "1", "/tmp/v1.wav"); V = np.pad(lee("/tmp/v1.wav"), (0, SR))[:N]
M = np.zeros(N, np.float32)
if os.path.exists(mus):
    m = lee(mus); m = m / np.sqrt(np.mean(m ** 2)) * 10 ** (-37 / 20)
    def pon(a, z, ent, sal):
        n = int((z - a) * SR); x = np.tile(m, n // len(m) + 1)[:n].copy(); g = np.ones(n); e, s_ = int(ent * SR), int(sal * SR); g[:e] = np.linspace(0, 1, e); g[-s_:] *= np.linspace(1, 0, s_); i = int(a * SR); M[i:i + n] += (x * g)[:N - i]
    ini = {c: a for a, _, c in marcas}; T = N / SR
    _p = importlib.util.spec_from_file_location("direccion", os.path.join(d, "direccion.py")); _m = importlib.util.module_from_spec(_p); _p.loader.exec_module(_m); g = np.ones(N, np.float32)
    if hasattr(_m, "MUSICA"):                                                 # tramos propios: [(cap, párrafo), (cap, párrafo o "fin"), entrada, salida]
        def seg(c, q): j = json.load(open(os.path.join(d, "voz", f"cap{c:02d}.json"), encoding="utf-8")); return ini[c] + (j["duracion"] + getattr(_m, "COLA", {}).get(c, 0) if q == "fin" else j["parrafos"][q]["t0"])
        for (c1, q1), (c2, q2), e_, s_ in _m.MUSICA:
            if c1 in ini and c2 in ini: a, z = (0 if (c1, q1) == (0, 0) else seg(c1, q1)), seg(c2, q2); pon(a, z, e_, s_); print(f"música {a:.1f}-{z:.1f} s")
    else:
        pon(0, ini.get(1, 60), 2.5, 7)
        ULT = max(c["n"] for c in json.load(open(os.path.join(d, "narracion.json"), encoding="utf-8"))["capitulos"])
        if ULT in ini:                                                            # cierre del video completo; una muestra no lo lleva
            pon(ini[ULT], T, 5, 5); i = int(fin_cap * SR); r = int(3 * SR)
            if i + r < N: g[i:i + r] = np.linspace(1, 2.6, r); g[i + r:] = 2.6     # solo si queda pantalla final después de la voz
    M *= g                                                                    # sube apenas cuando ya no se habla
else: print("sin música")
Y = V + X + M; p = np.abs(Y).max(); lim = 10 ** (-1.5 / 20); print("pico antes de limitar", round(20 * np.log10(p), 2)); Y = np.where(np.abs(Y) > lim, np.sign(Y) * lim, Y)
guarda(Y, "/tmp/mezcla.wav")
open("/tmp/l.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in mudos))
ff("-f", "concat", "-safe", "0", "-i", "/tmp/l.txt", "-i", "/tmp/mezcla.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", out)
open(os.path.join(os.path.dirname(out), "capitulos.txt"), "w", encoding="utf-8").write("".join(f"{int(a)//60:02d}:{int(a)%60:02d} {x}\n" for a, x, _ in marcas))
print("OK", out, f"{N/SR/60:.2f} min · {len(fx)} sonidos")
