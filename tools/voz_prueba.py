"""Tiempos de mentira (13 letras por segundo) para armar las escenas mientras se graba la voz. No escribe audio.
Uso: python tools/voz_prueba.py largos/<id>"""
import json, os, sys
d = sys.argv[1]; N = json.load(open(d + "/narracion.json", encoding="utf-8")); os.makedirs(d + "/voz", exist_ok=True)
for c in N["capitulos"]:
    t, P = 1.2, []
    for i, p in enumerate(c["parrafos"]):
        W = []
        for w in p["t"].split(): u = t + (len(w) + 1) / 13; W.append([w, round(t, 3), round(u - .03, 3)]); t = u + (.35 if w[-1] in ".?!" else 0)
        P.append({"i": i, "t0": W[0][1], "fin": W[-1][2], "texto": p["t"], "palabras": W}); t += p["pausa"]
    json.dump({"n": c["n"], "titulo": c["titulo"], "duracion": round(t + .8, 3), "parrafos": P}, open(f"{d}/voz/cap{c['n']:02d}.json", "w", encoding="utf-8"), ensure_ascii=False)
