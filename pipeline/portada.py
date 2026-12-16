"""Portada (1080x1920) de un episodio: mismo mundo del video + texto grande + Blocky + ficha de parte + logo KUXMAL.
Sirve como portada de TikTok y miniatura de YouTube Shorts. El texto va en la franja central 3:4 (y 240–1680),
que es lo que TikTok muestra recortado en el perfil.

Uso: python portada.py <carpeta_episodio>
Lee episode.json["portada"]:
  {"escena": 1,                       # escena base (1-based): toma su mundo, props y ocultos
   "mostrar": ["k-humo-casa", ...],   # ids que se fuerzan visibles en la portada
   "ocultar": [...],                  # ids que se fuerzan ocultos
   "lineas": ["¿EL HUMO", "SE METE A TU CASA?"],
   "resalta": [1],                    # índices de línea en amarillo
   "ficha": "PARTE 1"}                # opcional; por defecto sale de episode.json["serie"]
Salida: <ep>/renders/<id>-<slug>-portada.png
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

PIPE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PIPE)
import build  # noqa: E402
import mundos  # noqa: E402

W, H = build.W, build.H
NAVEGADORES = [os.environ.get("CHROME", ""), "/usr/bin/google-chrome", "/usr/bin/chromium-browser",
               r"C:\Program Files\Google\Chrome\Application\chrome.exe",
               r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]


def mundo_svg(P, mundo, props):
    f = getattr(mundos, f"{mundo}_svg", None) or getattr(build, f"{mundo}_svg", None)
    return f(P, props) if f else ""


def html_portada(ep, carpeta):
    cfg = {**ep["portada"], **ep["portada"].get("vertical", {})}
    esc_cfg = ep["escenas"][cfg.get("escena", 1) - 1]
    mundo = esc_cfg.get("mundo", "obra")
    props = dict(esc_cfg.get("props", {}))
    props.pop("parte", None)                                # la ficha de la portada va grande, abajo
    ocultos = (set(props.get("ocultos", [])) - set(cfg.get("mostrar", []))) | set(cfg.get("ocultar", []))
    P = "pt-"
    interior = mundo == "cuarto" or (mundo == "acabados" and not props.get("exterior"))
    fondo = mundos.fondo_cuarto(P, props) if interior else build.cielo_suelo(P)
    world = mundo_svg(P, mundo, props)
    css_ocultos = "".join(f"#{P}{o}{{display:none}}" for o in ocultos)
    ser = ep.get("serie") or {}
    ficha = cfg.get("ficha") or (f"PARTE {ser['parte']}" if ser.get("parte") else "")
    lineas = "".join(f'<div class="ln{" am" if i in cfg.get("resalta", []) else ""}">{build.esc(t)}</div>'
                     for i, t in enumerate(cfg["lineas"]))
    dy = cfg.get("bajar", 330)                              # escena abajo: el texto va en el cielo, arriba
    z = cfg.get("zoom")                                      # {"s": 1.5, "cx": .., "cy": ..}: encuadra el elemento clave
    if z:
        ty = cfg.get("centro_y", 1060)
        tf = f'translate({540 - z["s"] * z["cx"]:.1f} {ty - z["s"] * z["cy"]:.1f}) scale({z["s"]})'
        suelo = ty + z["s"] * (build.SUELO - z["cy"])
    else:
        tf, suelo = f"translate(0 {dy})", build.SUELO + dy
    bk = dict(cfg.get("blocky", {"x": 930, "escala": 0.5}))
    bk.setdefault("y", suelo + 10)
    rig = build.rig_svg(P, bk)
    marca = os.path.join(PIPE, "marca", "kuxmal-marca.png").replace("\\", "/")
    mp = build.MARCA_POS
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@900&display=block" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#93c5fd}}
#bg{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}} {css_ocultos}
.rig{{z-index:3}}
#txt{{position:absolute;left:40px;width:1000px;top:{cfg.get("y", 300)}px;text-align:center;z-index:6;font-family:Montserrat,sans-serif;font-weight:900}}
.ln{{font-size:{cfg.get("tam", 104)}px;line-height:1.08;color:#fff;-webkit-text-stroke:16px #111827;paint-order:stroke fill;letter-spacing:-1px}}
.ln.am{{color:#facc15}}
#ficha{{position:absolute;left:50%;transform:translateX(-50%);top:{cfg.get("y_ficha", 1710)}px;z-index:6;background:#111827;color:#facc15;
  font-family:Montserrat,sans-serif;font-weight:900;font-size:48px;padding:10px 38px;white-space:nowrap;border-radius:40px;border:5px solid #facc15}}
#marca{{position:absolute;left:{mp["x"]}px;top:{mp["y"]}px;width:{mp["ancho"]}px;opacity:{mp["opacidad"]};z-index:9}}
</style></head><body>
<svg id="bg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="none"><g transform="{tf}">{fondo}<g>{world}</g></g></svg>
{rig}
<div id="txt">{lineas}</div>
{f'<div id="ficha">{build.esc(ficha)}</div>' if ficha else ''}
<img id="marca" src="file:///{marca}">
</body></html>"""


def html_portada_foto(ep, carpeta):
    """Portada 9:16 para episodios de mundo «foto» (escenarios Blender + IA): ANTES arriba y DESPUÉS abajo
    (o una sola foto), título grande en la franja central 3:4, sello y busto de reacción de Blocky Constructor.
    portada: {"antes": 1, "despues": 2 | "escena": n, "lineas", "resalta", "sello", "reaccion": "sorprendido"}"""
    cfg = ep["portada"]
    adir = os.path.join(carpeta, "proyecto", "assets").replace("\\", "/")
    def foto(n):
        e = ep["escenas"][n - 1]; p = e["props"]
        return f"file:///{adir}/fondos/{os.path.basename(p['imagen'])}", p.get("foco_x", 0.5)
    partes = []
    if cfg.get("antes") and cfg.get("despues"):
        for i, (n, rot, col) in enumerate(((cfg["antes"], "ANTES", "#dc2626"), (cfg["despues"], "DESPUÉS", "#16a34a"))):
            src, fx = foto(n)
            partes.append(f'<div class="ph" style="top:{i * 960}px;height:960px;background-image:url({src});background-position:{fx * 100:.0f}% 50%">'
                          f'<div class="chip" style="background:{col};{"top:330px" if i == 0 else "bottom:110px"}">{rot}</div></div>')
        partes.append('<div id="corte"></div>')
    else:
        src, fx = foto(cfg.get("escena", 1))
        partes.append(f'<div class="ph" style="top:0;height:1920px;background-image:url({src});background-position:{fx * 100:.0f}% 50%"></div>')
    lineas = "".join(f'<div class="ln{" am" if i in cfg.get("resalta", []) else ""}">{build.esc(t)}</div>'
                     for i, t in enumerate(cfg["lineas"]))
    sello = cfg.get("sello", "")
    rx = cfg.get("reaccion", "sorprendido")
    busto = f"file:///{adir}/blocky/expr_{rx}.png"
    marca = os.path.join(PIPE, "marca", "kuxmal-marca.png").replace("\\", "/")
    mp = build.MARCA_POS
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@900&display=block" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#111827}}
.ph{{position:absolute;left:0;width:{W}px;background-size:cover;background-repeat:no-repeat}}
.chip{{position:absolute;left:50px;color:#fff;font-family:Montserrat,sans-serif;font-weight:900;font-size:58px;padding:6px 30px;border-radius:16px;
  border:6px solid #fff;box-shadow:0 10px 30px rgba(0,0,0,.45);transform:rotate(-3deg)}}
#corte{{position:absolute;left:0;top:948px;width:{W}px;height:24px;background:#facc15;box-shadow:0 0 30px rgba(0,0,0,.5);z-index:3}}
#oscuro{{position:absolute;left:0;top:640px;width:{W}px;height:640px;background:linear-gradient(180deg,rgba(15,23,42,0),rgba(15,23,42,.72) 30%,rgba(15,23,42,.72) 70%,rgba(15,23,42,0));z-index:4}}
#txt{{position:absolute;left:40px;width:1000px;top:{cfg.get("y", 760)}px;text-align:center;z-index:6;font-family:Montserrat,sans-serif;font-weight:900}}
.ln{{font-size:{cfg.get("tam", 112)}px;line-height:1.05;color:#fff;-webkit-text-stroke:16px #111827;paint-order:stroke fill;letter-spacing:-1px}}
.ln.am{{color:#facc15}}
#sello{{position:absolute;left:50%;transform:translateX(-50%) rotate(-2deg);top:{cfg.get("y_sello", 1520)}px;z-index:6;background:#facc15;color:#111827;
  font-family:Montserrat,sans-serif;font-weight:900;font-size:54px;padding:10px 36px;border-radius:18px;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.45)}}
#busto{{position:absolute;right:-10px;top:{cfg.get("y_busto", 1080)}px;width:400px;z-index:5;filter:drop-shadow(0 14px 24px rgba(0,0,0,.55))}}
#marca{{position:absolute;left:{mp["x"]}px;top:{mp["y"]}px;width:{mp["ancho"]}px;opacity:{mp["opacidad"]};z-index:9}}
</style></head><body>
{"".join(partes)}
<div id="oscuro"></div>
<img id="busto" src="{busto}">
<div id="txt">{lineas}</div>
{f'<div id="sello">{build.esc(sello)}</div>' if sello else ''}
<img id="marca" src="file:///{marca}">
</body></html>"""


def html_miniatura(ep):
    """Miniatura de YouTube 1280×720 (formato horizontal): escena a sangre con zoom, degradado oscuro a la
    izquierda con el texto grande, Blocky grande a la derecha, sello amarillo y logo KUXMAL."""
    cfg = {**ep["portada"], **ep["portada"].get("horizontal", {})}
    esc_cfg = ep["escenas"][cfg.get("escena", 1) - 1]
    mundo = esc_cfg.get("mundo", "obra")
    props = dict(esc_cfg.get("props", {}))
    props.pop("parte", None)
    ocultos = (set(props.get("ocultos", [])) - set(cfg.get("mostrar", []))) | set(cfg.get("ocultar", []))
    P = "pt-"
    fondo = mundos.fondo_cuarto(P, props) if mundo == "cuarto" else build.cielo_suelo(P)
    world = mundo_svg(P, mundo, props)
    css_ocultos = "".join(f"#{P}{o}{{display:none}}" for o in ocultos)
    z = cfg.get("zoom", {"s": 1.25, "cx": 560, "cy": 760})
    tx, ty = cfg.get("centro_x", 820), cfg.get("centro_y", 400)
    tf = f'translate({tx - z["s"] * z["cx"]:.1f} {ty - z["s"] * z["cy"]:.1f}) scale({z["s"]})'
    suelo = ty + z["s"] * (build.SUELO - z["cy"])
    bk = dict(cfg.get("blocky", {"x": 1130, "escala": 0.62}))
    bk.setdefault("y", min(suelo + 10, 715))
    rig = build.rig_svg(P, bk)
    lineas = "".join(f'<div class="ln{" am" if i in cfg.get("resalta", []) else ""}">{build.esc(t)}</div>'
                     for i, t in enumerate(cfg["lineas"]))
    sello = cfg.get("sello", "")
    marca = os.path.join(PIPE, "marca", "kuxmal-marca.png").replace("\\", "/")
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@900&display=block" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1280px;height:720px;overflow:hidden;background:#93c5fd}}
#bg{{position:absolute;left:0;top:0;width:1280px;height:720px}} {css_ocultos}
#sombra{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(15,23,42,.92) 0%,rgba(15,23,42,.78) 38%,rgba(15,23,42,0) 62%);z-index:2}}
.rig{{z-index:3}}
#txt{{position:absolute;left:44px;top:{cfg.get("y", 150)}px;width:720px;z-index:6;font-family:Montserrat,sans-serif;font-weight:900}}
.ln{{font-size:{cfg.get("tam", 84)}px;line-height:1.02;color:#fff;-webkit-text-stroke:12px #111827;paint-order:stroke fill;letter-spacing:-1px}}
.ln.am{{color:#facc15}}
#sello{{position:absolute;left:44px;top:{cfg.get("y_sello", 590)}px;z-index:6;background:#facc15;color:#111827;font-family:Montserrat,sans-serif;
  font-weight:900;font-size:38px;padding:8px 26px;border-radius:14px;transform:rotate(-2deg)}}
#marca{{position:absolute;left:44px;top:40px;width:200px;opacity:.95;z-index:9}}
</style></head><body>
<svg id="bg" viewBox="0 0 1280 720" width="1280" height="720" preserveAspectRatio="none"><g transform="{tf}">{fondo}<g>{world}</g></g></svg>
<div id="sombra"></div>
{rig}
<div id="txt">{lineas}</div>
{f'<div id="sello">{build.esc(sello)}</div>' if sello else ''}
<img id="marca" src="file:///{marca}">
</body></html>"""


def main():
    carpeta = os.path.abspath(sys.argv[1])
    ep = json.load(open(os.path.join(carpeta, "episode.json"), encoding="utf-8"))
    if "portada" not in ep:
        raise SystemExit("episode.json no tiene 'portada'")
    nav = next((n for n in NAVEGADORES if os.path.exists(n)), None)
    if not nav:
        raise SystemExit("no encontré Chrome ni Edge para capturar la portada")
    os.makedirs(os.path.join(carpeta, "renders"), exist_ok=True)
    base = os.path.join(carpeta, "renders", f"{ep['id']}-{ep['slug']}-portada")
    hz = ep.get("formato") == "horizontal"
    foto = ep["escenas"][ep["portada"].get("despues", ep["portada"].get("escena", 1)) - 1].get("mundo") == "foto"
    mini = lambda: html_miniatura(ep)
    vert = (lambda: html_portada_foto(ep, carpeta)) if foto else (lambda: html_portada(ep, carpeta))
    capturar(nav, mini if hz else vert, (1280, 720) if hz else (1080, 1920), base + ".png")
    if ep["portada"].get("ambos"):                          # también la del otro formato (9:16 ↔ 16:9)
        capturar(nav, vert if hz else mini, (1080, 1920) if hz else (1280, 720), base + ("-9x16.png" if hz else "-16x9.png"))


def capturar(nav, hacer_html, tam, out):
    global W, H
    W, H = tam
    html = hacer_html()
    tmp = tempfile.mkdtemp(prefix="portada-")
    page = os.path.join(tmp, "portada.html")
    open(page, "w", encoding="utf-8").write(html)
    subprocess.run([nav, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={W + 16},{H + 95}", "--virtual-time-budget=6000", f"--user-data-dir={os.path.join(tmp, 'perfil')}",
                    f"--screenshot={out}", "file:///" + page.replace("\\", "/")],
                   check=True, capture_output=True, timeout=120)
    from PIL import Image
    Image.open(out).convert("RGB").crop((0, 0, W, H)).save(out)
    shutil.rmtree(tmp, ignore_errors=True)
    print("OK ", out)


if __name__ == "__main__":
    main()
