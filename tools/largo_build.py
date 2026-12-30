"""Arma el proyecto HyperFrames (mudo) de un tramo de un video largo. La voz se une después con ffmpeg.
Uso: python tools/largo_build.py largos/<id> <capítulos: 0,1>  ->  largos/<id>/proyecto-<tramo>/index.html
Con VERTICAL=1: 1080×1920. La imagen ocupa 1080×1400 arriba y se funde a oscuro; abajo van los subtítulos (tools/vertical_sub.py).
Encuadres propios del vertical en <carpeta>/encuadres_v.json: {"cap": {"n de toma": [cx, cy, alto visible en unidades] o una lista de esos puntos para recorrerlos}, "ajustes": {"cap": [[selector, {x, y}]]}}.
Ritmo largo: la imagen cambia cuando cambia la idea; la cámara camina despacio; sin golpes ni efectos."""
import importlib.util, json, os, re, shutil, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import largo_set as S
import largo_set2 as S2
import largo_set3 as S3
import largo_set4 as S4
import largo_set5 as S5

d, caps = sys.argv[1], [int(x) for x in sys.argv[2].split(",")]
norm = lambda w: re.sub(r"[^a-z0-9ñ ]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn"))
spec = importlib.util.spec_from_file_location("direccion", os.path.join(d, "direccion.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
PAR, off = {}, 0.0
for c in caps:
    v = json.load(open(os.path.join(d, "voz", f"cap{c:02d}.json"), encoding="utf-8"))
    for p in v["parrafos"]:
        PAR[(c, p["i"])] = {"t0": p["t0"] + off, "fin": p["fin"] + off, "pal": [[norm(a), b + off, e + off] for a, b, e in p["palabras"]]}
    v["duracion"] += getattr(m, "COLA", {}).get(c, 0)
    PAR[(c, "fin")] = {"t0": off + v["duracion"], "fin": off + v["duracion"], "pal": []}
    off += v["duracion"]
TOTAL = round(off, 3)
VERT = os.environ.get("VERTICAL") == "1"; W, H, HV = (1080, 1920, 1400) if VERT else (1920, 1080, 1080)
_e = os.path.join(d, "encuadres_v.json"); ENC = json.load(open(_e, encoding="utf-8")) if VERT and os.path.exists(_e) else {}
TOMAS = []


def vertical(cap, conj, t, dur, cx, cy, z):
    """Encuadre horizontal (cx, cy, z) → transformación del vertical, sin enseñar nada fuera del cuadro original."""
    n = len(TOMAS); alto = 1080 / z; fijo = ENC.get(str(cap), {}).get(str(n))
    x0, x1 = cx - 960 / z, cx + 960 / z; lim = conj != "casa"
    if lim: alto = min(1080, 1080 / z * 1.12)
    if fijo: cx, cy, alto = fijo
    q = HV / alto; mx, my = W / 2 / q, alto / 2
    if not fijo: cx = min(max(cx, x0 + mx), x1 - mx)
    if lim: cy = min(max(cy, my), 1080 - my) if alto < 1080 else 540
    TOMAS.append([n, conj, round(t, 2), round(dur, 2), round(cx), round(cy), round(alto), bool(fijo)])
    return dict(x=round(W / 2 - cx * q, 2), y=round(HV / 2 - cy * q, 2), scale=round(q, 4))


def en(c, i, frase=None, mas=0.0):
    """Segundo en que se dice `frase` dentro del párrafo (c, i); sin frase, el inicio del párrafo."""
    p = PAR[(c, i)]
    if not frase:
        return max(0.0, p["t0"] + mas)
    toks = [(w, b) for a, b, _ in p["pal"] for w in a.split()]
    f = norm(frase).split()
    for k in range(len(toks) - len(f) + 1):
        if [w for w, _ in toks[k:k + len(f)]] == f:
            return max(0.0, toks[k][1] + mas)
    raise SystemExit(f"no encuentro «{frase}» en cap {c} párrafo {i}: {' '.join(w for w, _ in toks)}")


class Dir:
    """Dirección: acumula instrucciones GSAP."""
    def __init__(s): s.js, s.set, s.usa, s.notas, s.sfx = [], None, set(), [], []

    def a(s, sel, t, dur, ease="sine.inOut", **p):
        s.js.append(f'tl.to("{sel}",{json.dumps(dict(p, duration=round(dur, 3), ease=ease))},{t:.3f});')

    def pon(s, sel, t, **p): s.js.append(f'tl.set("{sel}",{json.dumps(p)},{t:.3f});')

    def ver(s, nombre, t, dur=1.4):
        """Fundido a otro escenario (el nuevo entra encima)."""
        s.usa.add(nombre)
        if s.set == nombre:                       # mismo escenario, otro encuadre: la cámara camina
            return
        if s.set is None:
            s.pon("#" + nombre, 0, opacity=1)
        else:
            s.js.append(f'tl.set("#{nombre}",{{opacity:0,zIndex:{len(s.js)+5}}},{max(0,t-0.01):.3f});')
            s.a("#" + nombre, t, dur, opacity=1)
            s.pon("#" + s.set, t + dur + 0.02, opacity=0)
        s.set = nombre

    def cam(s, t, dur, cx, cy, z, ease="sine.inOut"):
        """Cámara del escenario actual: centro (cx, cy) y acercamiento z."""
        ruta = ENC.get(str(caps[0]), {}).get(str(len(TOMAS)))
        if ruta and isinstance(ruta[0], list):                    # vertical: recorre los puntos, con pausa en cada uno
            n, c = len(TOMAS), str(caps[0]); q = dur / len(ruta)
            for k, pt in enumerate(ruta):
                ENC[c][str(n)] = pt; del TOMAS[n:]; v = vertical(c, s.set, t + k * q, q, cx, cy, z); TOMAS[n:] = TOMAS[n:n + 1]; s.a(f"#{s.set}-w", t + k * q, min(q, 1.1) if k else q * .9, ease, **v)
            return
        s.a(f"#{s.set}-w", t, dur, ease, **(vertical(caps[0], s.set, t, dur, cx, cy, z) if VERT else dict(x=round(960 - cx * z, 2), y=round(540 - cy * z, 2), scale=z)))

    def corte(s, t, cx, cy, z):
        s.pon(f"#{s.set}-w", t, **(vertical(caps[0], s.set, t, 0, cx, cy, z) if VERT else dict(x=round(960 - cx * z, 2), y=round(540 - cy * z, 2), scale=z)))

    def abre(s, nombre, cx, cy, z):
        """Inicio de capítulo: entra desde oscuro."""
        s.ver(nombre, 0); s.corte(0, cx, cy, z)
        s.js.append('tl.to("#negro",{opacity:0,duration:1.0,ease:"sine.out"},0.05);')

    def cierra(s, fin):
        s.js.append(f'tl.to("#negro",{{opacity:1,duration:.9,ease:"sine.in"}},{fin-1.0:.3f});')

    def nota(s, t, txt, dur=5.0, lado="izq"):
        """Una frase corta escrita en un papelito, abajo."""
        i = f"nota{len(s.notas)}"; s.notas.append((i, txt, lado))
        s.a("#" + i, t, .7, "sine.out", opacity=1, y=-14); s.a("#" + i, t + dur, .7, opacity=0)

    def son(s, nombre, t, vol=.5): s.sfx.append([nombre, round(t, 3), vol])

    def sale(s, sel, t, dur=0.8): s.a(sel, t, dur, opacity=1)

    def va(s, sel, t, dur=0.8): s.a(sel, t, dur, opacity=0)


D = Dir(); D.usa_prev = set()
for c in caps:
    getattr(m, f"cap{c:02d}")(D, en, S)
for sel, p in (ENC.get("ajustes", {}).get(str(caps[0]), [])): D.js.insert(0, f'tl.set("{sel}",{json.dumps(p)},0);')
prj = os.path.join(d, ("vproyecto-" if VERT else "proyecto-") + "-".join(f"{c:02d}" for c in caps)); os.makedirs(os.path.join(prj, "assets"), exist_ok=True)
raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
shutil.copy(os.path.join(raiz, "pipeline", "marca", "kuxmal-marca.png"), os.path.join(prj, "assets", "marca.png"))
BL = open(os.path.join(raiz, "pipeline", "lib", "block.js"), encoding="utf-8").read()
mk = {"casa": lambda: S.casa(S2.casa_mas() + S4.casa_mas4()), "pared": lambda: S.pared(S2.pared_mas() + S4.pared_mas4()), "libreta": S.libreta, **S2.SETS, **S3.SETS3, **S4.SETS4}
if getattr(m, "NUEVOS", False): mk.update(S5.SETS5); mk["casa"] = lambda: S5.casa5(S2.casa_mas() + S4.casa_mas4())
sets = {k: f() for k, f in mk.items() if k in D.usa}
json.dump(D.sfx, open(os.path.join(d, "sonidos-" + "-".join(f"{c:02d}" for c in caps) + ".json"), "w"))
notas = "".join(f'<div id="{i}" class="nota {l}">{t}</div>' for i, t, l in D.notas)
ids = set(re.findall(r'id="([^"]+)"', "".join(sets.values()) + notas)) | {f"{k}-w" for k in sets} | set(sets) | {"negro"}
falta = sorted({x for j in D.js for x in re.findall(r"#([A-Za-z][\w-]*)", j.split("{")[0])} - ids)
if falta: raise SystemExit("ids que no existen: " + ", ".join(falta))
capas = "".join(f'<div id="{k}" class="set"><svg viewBox="0 0 {W} {HV}" width="{W}" height="{HV}"><g id="{k}-w">{v}</g></svg></div>' for k, v in sets.items())
CSSV = "#marca{right:auto;left:48px;top:150px;width:170px}#franja{position:absolute;left:0;top:1290px;width:1080px;height:630px;background:linear-gradient(#0c122200,#0c1222 110px);z-index:7000}" if VERT else ""
html = f"""<!doctype html><html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0c1222}}
.set{{position:absolute;inset:0;opacity:0}}.set svg{{display:block}}#negro{{position:absolute;inset:0;background:#0c1222;z-index:9000}}
#marca{{position:absolute;right:56px;top:44px;width:190px;opacity:.55;z-index:9001}}.nota{{position:absolute;bottom:64px;opacity:0;z-index:8000;background:#fbf6ea;color:#33302c;border-radius:12px;padding:20px 34px;font:italic 600 44px 'EB Garamond',serif;box-shadow:0 10px 30px #0004}}.izq{{left:80px}}.der{{right:80px}}{CSSV}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
<div id="escena" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1" data-layout-allow-overflow style="position:absolute;inset:0;overflow:hidden">
{S.DEFS.replace('<defs>', '<svg width="0" height="0" style="position:absolute"><defs>') + '</svg>'}{capas}{notas}{"<div id=franja></div>" if VERT else ""}<div id="negro"></div></div>
<img id="marca" class="clip" src="assets/marca.png" data-start="0" data-duration="{TOTAL}" data-track-index="9">
</div><script>{BL}
const tl=gsap.timeline({{paused:true}});gsap.set("{",".join("#"+k+"-w" for k in sets)}",{{svgOrigin:"0 0"}});
{chr(10).join(D.js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;</script></body></html>"""
open(os.path.join(prj, "index.html"), "w", encoding="utf-8", newline="\n").write(html)
if VERT: json.dump(TOMAS, open(os.path.join(prj, "tomas.json"), "w"))
base = os.path.join(raiz, "episodios", "ep040-comparar-materiales-c11", "proyecto")
for f in ("hyperframes.json", "package.json"):
    shutil.copy(os.path.join(base, f), os.path.join(prj, f))
print(f"OK {prj}  {TOTAL:.1f} s  {len(D.js)} movimientos")
