"""Quita párrafos ya grabados sin volver a generar la voz. Lee largos/<id>/cortes.json: {"cap": [primer párrafo, último párrafo]}.
Los demás párrafos conservan su número, así la dirección no cambia. Se puede correr dos veces sin daño.
Uso: python tools/voz_ajustes.py largos/<id>"""
import json, os, sys, wave
d = sys.argv[1]; f = os.path.join(d, "cortes.json")
for c, (a, b) in (json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}).items():
    j = os.path.join(d, "voz", f"cap{int(c):02d}.json"); v = json.load(open(j, encoding="utf-8")); P = v["parrafos"]
    if not any(a <= p["i"] <= b for p in P): print("cap", c, "ya estaba recortado"); continue
    sig = next(p for p in P if p["i"] == b + 1); ini = next(p for p in P if p["i"] == a)["t0"]; q = round(sig["t0"] - ini, 3)
    for p in P:
        if p["i"] > b: p["t0"] = round(p["t0"] - q, 3); p["fin"] = round(p["fin"] - q, 3); p["palabras"] = [[w, round(x - q, 3), round(y - q, 3)] for w, x, y in p["palabras"]]
    v["parrafos"] = [p for p in P if not a <= p["i"] <= b]; v["duracion"] = round(v["duracion"] - q, 3)
    w = j[:-4] + "wav"
    with wave.open(w) as r: par = r.getparams(); x = r.readframes(par.nframes); k = par.sampwidth * par.nchannels; s = lambda t: int(t * par.framerate) * k
    x = x[:s(ini - .02)] + x[s(ini - .02 + q):]
    with wave.open(w, "wb") as r: r.setparams(par); r.writeframes(x)
    json.dump(v, open(j, "w", encoding="utf-8"), ensure_ascii=False); print("cap", c, f"recortado {q:.2f} s, queda en {v['duracion']:.1f} s")
