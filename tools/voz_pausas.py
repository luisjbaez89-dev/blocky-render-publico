"""Reparte silencio entre párrafos hasta la duración «dur_objetivo» de narracion.json. No estira ni toca la voz.
Uso: python tools/voz_pausas.py largos/<id>   (se corre una vez, sobre la voz recién descargada)"""
import glob, json, os, sys, wave
import numpy as np
d = sys.argv[1]; N = json.load(open(os.path.join(d, "narracion.json"), encoding="utf-8")); META = N.get("dur_objetivo")
for f in sorted(glob.glob(os.path.join(d, "voz", "cap*.json"))) if META else []:
    v = json.load(open(f, encoding="utf-8"))
    if v.get("pausas_repartidas") or v["n"] not in N.get("caps_voz_nueva", []): continue
    with wave.open(f[:-5] + ".wav") as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    P = v["parrafos"]; n = sr // 100; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n).astype(float) ** 2).mean(1)); q = e < e.max() * .012; C = []
    for a, b in zip(P, P[1:]):                                   # centro del silencio real más largo cerca de la frontera
        i, fin, m = max(0, int((a["fin"] - .3) * 100)), int((b["t0"] + .3) * 100), (0, 0)
        while i < fin:
            j = i
            while j < fin and q[j] == q[i]: j += 1
            if q[i] and j - i > m[0]: m = (j - i, (i + j) // 2)
            i = j
        C.append(m[1] / 100 if m[0] >= 12 else None)
    ok = [c for c in C if c]; falta = META - (P[-1]["fin"] + 1.1 - P[0]["t0"] + .12); s = round(min(.65, max(0, falta / max(1, len(ok)))), 3); o, u, ac = [], 0, 0.0
    for c, p in zip(C + [None], P):
        for w_ in p["palabras"]: w_[1] = round(w_[1] + ac, 3); w_[2] = round(w_[2] + ac, 3)
        p["t0"] = round(p["t0"] + ac, 3); p["fin"] = round(p["fin"] + ac, 3)
        if c: k = int(c * sr); o += [x[u:k], np.zeros(int(s * sr), np.int16)]; u = k; ac += int(s * sr) / sr
    y = np.concatenate(o + [x[u:]]); v["duracion"] = round(len(y) / sr, 3); v["pausas_repartidas"] = s
    with wave.open(f[:-5] + ".wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
    json.dump(v, open(f, "w", encoding="utf-8"), ensure_ascii=False); print("cap", v["n"], f"{len(ok)}/{len(C)} pausas de +{s} s → pieza de {P[-1]['fin'] + 1.1 - P[0]['t0'] + .12:.1f} s")
