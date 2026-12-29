"""Subtítulos de un video largo a partir de los tiempos de la voz.
Uso: python tools/largo_srt.py largos/<id> salida.srt"""
import json, os, re, sys, importlib.util
d, sal = sys.argv[1:3]; s_ = importlib.util.spec_from_file_location("direccion", os.path.join(d, "direccion.py")); m = importlib.util.module_from_spec(s_); s_.loader.exec_module(m); cola = getattr(m, "COLA", {})
def T(s): ms = round(s * 1000); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
def dos(s):
    if len(s) <= 42: return s
    k = min((i for i, ch in enumerate(s) if ch == " "), key=lambda i: abs(i - len(s) / 2)); return s[:k] + "\n" + s[k + 1:]
out, o = [], 0.0
for c in [x["n"] for x in json.load(open(os.path.join(d, "narracion.json"), encoding="utf-8"))["capitulos"]]:
    v = json.load(open(os.path.join(d, "voz", f"cap{c:02d}.json"), encoding="utf-8"))
    for p in v["parrafos"]:
        w, g = p["palabras"], []
        for k, x in enumerate(w):
            g.append(x); n = len(" ".join(q[0] for q in g)); r = len(" ".join(q[0] for q in w[k + 1:]))
            if k == len(w) - 1 or (re.search(r"[.?!…:]$", x[0]) and n >= 30 and r > 12) or (x[0].endswith((",", ";")) and n >= 52 and r > 18) or (n >= 74 and r > 18):
                out.append([g[0][1] + o, g[-1][2] + o, " ".join(z[0] for z in g)]); g = []
    o += v["duracion"] + cola.get(c, 0)
for a, b in zip(out, out[1:]): a[1] = min(b[0] - .04, a[1] + .35)
assert all(b > a for a, b, _ in out), "hay un subtítulo sin duración"
open(sal, "w", encoding="utf-8").write("\n".join(f"{i}\n{T(a)} --> {T(b)}\n{dos(s)}\n" for i, (a, b, s) in enumerate(out, 1)))
print(len(out), "líneas; termina en", T(out[-1][1]))
