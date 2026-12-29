"""Pasa los tiempos de clips, portadas y tomas de shorts de una voz a otra, palabra por palabra.
Uso: python tools/voz_remapa.py largos/<id> <voz anterior/> <voz nueva/>"""
import json, sys
import numpy as np
d, va, vb = sys.argv[1:4]; K = {}
def m(c, t):
    if c not in K:
        A, B = ({p["i"]: p for p in json.load(open(f"{v}/cap{c:02d}.json", encoding="utf-8"))["parrafos"]} for v in (va, vb)); x, y = [0.0], [0.0]
        for i, p in A.items():
            q = B[i]; assert [w[0] for w in p["palabras"]] == [w[0] for w in q["palabras"]] or len(p["palabras"]) == len(q["palabras"]) or print("  ojo: solo por párrafo", c, i) is None
            par = zip(p["palabras"], q["palabras"]) if len(p["palabras"]) == len(q["palabras"]) else [((0, p["t0"], p["fin"]), (0, q["t0"], q["fin"]))]
            for u, w in par:
                for a, b in ((u[1], w[1]), (u[2], w[2])):
                    if a > x[-1] + .02 and b > y[-1]: x.append(a); y.append(b)
        K[c] = (x + [x[-1] + 100], y + [y[-1] + 100])
    return round(float(np.interp(t, *K[c])), 1)
def pos(s): c, t = s.split("@"); return f"{c}@{m(int(c), float(t)):g}"
p = f"{d}/piezas.json"; Z = json.load(open(p, encoding="utf-8"))
for z in Z:
    z["portada"] = pos(z["portada"])
    if z["tipo"] == "clip": v = z["tramos"]; z["tramos"] = [[c, m(c, a), m(c, b)] for c, a, b in v]; print(z["id"], v, "->", z["tramos"], f"{sum(b - a for _, a, b in z['tramos']):.1f} s")
json.dump(Z, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
p = f"{d}-shorts/narracion.json"; g = json.load(open(p, encoding="utf-8")); n = 0
for c in g["capitulos"]:
    for x in c["parrafos"]: a = x["v"]; x["v"] = pos(a); n = max(n, abs(float(a.split("@")[1]) - float(x["v"].split("@")[1])))
json.dump(g, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("mayor corrimiento en shorts", round(n, 1), "s")
