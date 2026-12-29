"""Voz «misterio» (Qwen3-TTS, corre en la nube). Mismo formato que largo_voz.py: voz/capNN.wav y capNN.json con tiempos por palabra.
La referencia es una voz inventada con VoiceDesign (largos/voces/misterio.*), no la de una persona.
Graba tramos de varios párrafos seguidos para que la entonación fluya, compara lo dicho contra el guion y repite lo que salga mal.
Uso: python tools/voz_qwen.py largos/<id> <capítulo>"""
import difflib, json, os, re, sys, time, unicodedata, wave
import numpy as np
import torch
from faster_whisper import WhisperModel
from qwen_tts import Qwen3TTSModel
d, cap = sys.argv[1], int(sys.argv[2]); SR = 48000
N = json.load(open(os.path.join(d, "narracion.json"), encoding="utf-8")); c = next(x for x in N["capitulos"] if x["n"] == cap)
P = [x if isinstance(x, dict) else {"t": x, "pausa": None} for x in c["parrafos"]]
V = os.path.join(d, "voz"); os.makedirs(V, exist_ok=True); R = "largos/voces/misterio"
norm = lambda w: re.sub(r"[^a-z0-9]", "", "".join(k for k in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(k) != "Mn"))
NUM = {"911": "nueveonce", "11": "once", "1": "uno", "2": "dos", "3": "tres", "4": "cuatro", "5": "cinco", "7": "siete"}
plano = lambda s: "".join(NUM.get(norm(w), norm(w)) for w in s.split())
torch.set_num_threads(os.cpu_count())
m = Qwen3TTSModel.from_pretrained("modelo", device_map="cpu", dtype=torch.float32)
ref = m.create_voice_clone_prompt(ref_audio=R + ".wav", ref_text=open(R + ".txt", encoding="utf-8").read().strip())
W = WhisperModel("small", device="cpu", compute_type="int8")


def lineal(x, a, b):
    n = int(len(x) * b / a); return np.interp(np.arange(n) * a / b, np.arange(len(x)), x).astype(np.float32)


def a48(x, sr):
    """24 → 48 kHz por espectro, sin rizos agudos."""
    if sr == SR: return x
    n = int(len(x) * SR / sr); X = np.fft.rfft(x); Y = np.zeros(n // 2 + 1, complex); k = min(len(X), len(Y)); Y[:k] = X[:k]; return (np.fft.irfft(Y, n) * n / len(x)).astype(np.float32)


def recorta(x):
    n = SR // 100; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); on = np.where(e > max(e.max() * .012, 1e-4))[0]
    a, b = max(0, on[0] * n - int(.05 * SR)), min(len(x), (on[-1] + 1) * n + int(.14 * SR)); x = x[a:b].copy(); f = int(.012 * SR); x[:f] *= np.linspace(0, 1, f); f = int(.06 * SR); x[-f:] *= np.linspace(1, 0, f); return x


def acorta(x, tope):
    """Ningún silencio más largo que «tope» segundos (se quita del centro, donde no hay voz)."""
    n = SR // 100; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); q = e < max(e.max() * .012, 1e-4); o, i, h = [], 0, int(tope / 2 * SR)
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        s = x[i * n:j * n]; o.append(np.concatenate([s[:h], s[-h:]]) if q[i] and len(s) > 2 * h else s); i = j
    return np.concatenate(o)


def alinea(toks, x):
    """Tiempo de cada palabra del guion, a partir de lo que oye Whisper."""
    s, _ = W.transcribe(lineal(x, SR, 16000), language="es", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    w = [(q.word.strip(), q.start, q.end) for k in s for q in k.words]; oido = " ".join(q[0] for q in w)
    igual = difflib.SequenceMatcher(None, plano(" ".join(toks)), plano(oido), autojunk=False).ratio()
    A, B = [norm(k) for k in toks], [norm(q[0]) for q in w]; T = [None] * len(toks)
    for i, j, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(n): T[i + k] = [w[j + k][1], w[j + k][2]]
    D = len(x) / SR; i = 0
    while i < len(T):                                    # lo que no coincide se reparte entre sus vecinas, por letras
        if T[i]: i += 1; continue
        j = i
        while j < len(T) and not T[j]: j += 1
        a = T[i - 1][1] if i else 0.05; b = T[j][0] if j < len(T) else D - .1; b = max(b, a + .05); L = [len(k) + 1 for k in toks[i:j]]; t = a
        for k, l in zip(range(i, j), L): u = t + (b - a) * l / sum(L); T[k] = [t, u]; t = u
        i = j
    return igual, oido, T


fc = os.path.join(d, "cortes.json"); CORTE = (json.load(open(fc, encoding="utf-8")) if os.path.exists(fc) else {}).get(str(cap), [1, 0])      # párrafos que no se graban; los demás conservan su número
tramos, g = [], []
for i, x in enumerate(P):                                # tramos de hasta ~230 letras
    if CORTE[0] <= i <= CORTE[1]: continue
    if g and sum(len(P[k]["t"]) for k in g) + len(x["t"]) > 230: tramos.append(g); g = []
    g.append(i)
tramos.append(g)
t = 0.8 if cap == 0 else 1.2; X = [np.zeros(int(t * SR), np.float32)]; info = []; t0 = time.time(); malos = 0
for q, g in enumerate(tramos):
    txt = " ".join(P[i]["t"] for i in g); toks = txt.split(); mejor = None
    for intento in range(5):
        torch.manual_seed(1000 * cap + 10 * q + intento)
        y, sr = m.generate_voice_clone(text=txt, language="Spanish", voice_clone_prompt=ref, max_new_tokens=int(len(txt) * 1.9 + 60)); x = acorta(recorta(a48(np.asarray(y[0], np.float32), sr)), N.get("silencio_max", .9))
        ig, oido, T = alinea(toks, x); rit = len(txt) / (len(x) / SR); ok = ig > .955 and 7 < rit < 19
        if mejor is None or ig - (0 if 7 < rit < 19 else .5) > mejor[0]: mejor = (ig - (0 if 7 < rit < 19 else .5), oido, T, x, rit)
        print(f"cap {cap} tramo {q + 1}/{len(tramos)} intento {intento + 1}: {ig:.3f} · {rit:.1f} letras/s · {time.time() - t0:.0f} s", flush=True)
        if ok: break
    ig, oido, T, x, rit = mejor; x = x * (10 ** (-19 / 20) / (np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) + 1e-6)); x = np.clip(x, -.95, .95)
    if ig <= .955: malos += 1; print("REVISAR", ig, "| GUION:", txt, "| OÍDO:", oido, flush=True)
    corte, j = 0, 0                                      # corte: hasta dónde del tramo ya se copió (muestras)
    for k, i in enumerate(g):
        n = len(P[i]["t"].split()); z = T[j:j + n]; j += n; a, b = z[0][0], z[-1][1]; base = t - corte / SR
        info.append({"i": i, "t0": round(base + a, 3), "fin": round(base + b, 3), "texto": P[i]["t"], "palabras": [[w, round(base + u, 3), round(base + v, 3)] for w, (u, v) in zip(P[i]["t"].split(), z)]})
        quiere = P[i]["pausa"] if P[i].get("pausa") is not None else N.get("pausa", .4)
        if k < len(g) - 1:                               # respeta la pausa natural; solo la alarga si el guion pide más
            hueco = T[j][0] - b; e = int((b + hueco / 2) * SR); X.append(x[corte:e]); t += (e - corte) / SR; corte = e; falta = quiere - hueco
            if falta > .08: X.append(np.zeros(int(falta * SR), np.float32)); t += int(falta * SR) / SR
        else: X.append(x[corte:]); t += (len(x) - corte) / SR; s = max(quiere, .3); X.append(np.zeros(int(s * SR), np.float32)); t += int(s * SR) / SR
X.append(np.zeros(int(.8 * SR), np.float32)); Y = np.concatenate(X)
with wave.open(os.path.join(V, f"cap{cap:02d}.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((Y * 32767).astype(np.int16).tobytes())
json.dump({"n": cap, "titulo": c["titulo"], "duracion": round(len(Y) / SR, 3), "parrafos": info}, open(os.path.join(V, f"cap{cap:02d}.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(f"LISTO cap {cap}: {len(Y) / SR:.1f} s · {len(tramos)} tramos · {malos} por revisar · {time.time() - t0:.0f} s de cómputo")
