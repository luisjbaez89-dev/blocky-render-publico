"""Acomoda las tomas de los shorts para que no empiecen ni acaben a medio fundido.
Lee los cambios de escenario de los proyectos verticales ya armados (vproyecto-XX) y la voz de los shorts con sus pausas repartidas.
Uso: python tools/shorts_tomas.py largos/<id>-shorts/narracion.json <carpeta con vproyecto-XX> <carpeta voz de shorts> [números]"""
import json, re, sys
p, pr, vo = sys.argv[1:4]; solo = {int(x) for x in sys.argv[4:]}; g = json.load(open(p, encoding="utf-8")); ESC = {}
def escenas(c):
    if c not in ESC:
        h = open(f"{pr}/vproyecto-{c:02d}/index.html", encoding="utf-8").read(); fin = float(re.search(r'data-duration="([\d.]+)"', h)[1])
        F = sorted((float(t) + .01, k) for k, t in re.findall(r'tl\.set\("#(\w+)",\{opacity:0,zIndex:\d+\},([\d.]+)\)', h))
        ESC[c] = [(a, b, k) for a, b, k in zip([.9] + [t + 1.2 for t, _ in F], [t for t, _ in F] + [fin - 1.0], ["inicio"] + [k for _, k in F])]
    return ESC[c]
for c in g["capitulos"]:
    if solo and c["n"] not in solo: continue
    P = json.load(open(f"{vo}/cap{c['n']:02d}.json", encoding="utf-8"))["parrafos"]
    for i, x in enumerate(c["parrafos"]):
        k, s = x["v"].split("@"); s = float(s); L = (P[i + 1]["t0"] if i + 1 < len(P) else P[-1]["fin"] + 1.1) - P[i]["t0"]; est = x.get("estira", 1); z = s + L / est; E = escenas(int(k)); n, e2 = s, est
        i0 = next((j for j, (a, b, _) in enumerate(E) if s < b - .4), len(E) - 1); a, b, q = E[i0]            # escena en la que de verdad empieza
        n = max(s, a); Lr = L / est
        if n + Lr > b + .05:                                                                               # se pasa de la escena
            sig = E[i0 + 1] if i0 + 1 < len(E) else None; dentro = n + Lr - (sig[0] if sig else 1e9)
            if dentro < 1.6:                                                                               # el resto no alcanza a verse: quedarse en esta escena
                n = max(a, b - Lr)
                if n + Lr > b + .05: e2 = round(L / (b - n), 2)
        if e2 > 1.8: print(f"  REVISAR {c['n']}.{i} estira {e2}"); 
        if abs(n - s) > .04 or e2 != est: print(f"{c['n']}.{i} {k}@{s:g} x{est} → {n:.2f} x{e2} | {L:.1f} s | escena {q} {a:.1f}-{b:.1f} | {x['t'][:48]}")
        else: print(f"{c['n']}.{i} igual {k}@{s:g} {L:.1f} s | {q} {a:.1f}-{b:.1f}" + (f" + {E[i0+1][2]}" if n + Lr > b + .05 else ""))
        x["v"] = f"{k}@{round(n + .004, 2):g}"
        if e2 != 1: x["estira"] = e2
json.dump(g, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
