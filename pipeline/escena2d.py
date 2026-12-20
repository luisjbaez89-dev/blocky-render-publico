"""Mundo «cochera2d» (Fórmula C, ep012-c): cochera en corte lateral, 2D vectorial plano, a pantalla llena.
Lluvia, losa, columna forrada de porcelanato con la bajante oculta (rayos X), registro, tubería dentro de la banqueta,
salida por la guarnición, agua que sube en el piso y frente a Blocky, hojas que tapan la bajante y porcelanato que se rompe.

Cada escena dice qué se ve desde el inicio (props.estado), qué cambia y cuándo (props.anim: {que, en, como}),
cómo se mueve la cámara (props.vista + props.camara) y hasta 3 etiquetas grandes (props.etiquetas).
Todo depende solo del tiempo de la línea de tiempo (contrato HyperFrames)."""
from html import escape
import re

AMAR, CYAN, ROJO, VERDE, BLANCO, TINTA = "#facc15", "#38bdf8", "#ef4444", "#22c55e", "#ffffff", "#111827"
FUENTE = "Montserrat, sans-serif"

# elementos opcionales: ocultos salvo que la escena los pida en props.estado o los haga aparecer
OPCIONALES = ["lluvia", "chorro", "salpica", "agua_piso", "entra", "coladera", "pend_losa", "bajante", "flujo", "flujo2", "registro",
              "tubo", "salida", "chorro_calle", "piso_pend", "cota", "hojas", "tapon", "agua_losa", "grietas", "piezas", "dinero",
              "tache", "palomita"]
FLUYEN = {"lluvia_f": (0.32, 0, 140), "lluvia": (0.32, 0, 140), "chorro": (0.5, 0, -64), "flujo": (0.6, 0, -64), "flujo2": (0.6, 0, -64), "chorro_calle": (0.5, 0, -64)}


def _rand(n, semilla):
    x = semilla
    out = []
    for _ in range(n):
        x = (x * 1103515245 + 12345) % 2147483648
        out.append(x / 2147483648)
    return out


def _etiqueta(P, i, e):
    t = escape(e["texto"]); tam = e.get("tam", 44)
    w = 0.66 * tam * len(e["texto"]) + 40
    x, y = e["x"], e["y"]
    col = e.get("color", AMAR); txt = TINTA if col in (AMAR, VERDE, CYAN, BLANCO) else BLANCO
    return (f'<g id="{P}et{i}" opacity="0"><rect x="{x - w / 2:.0f}" y="{y - tam * 0.95:.0f}" width="{w:.0f}" height="{tam * 1.35:.0f}" rx="14" '
            f'fill="{col}" stroke="{TINTA}" stroke-width="5"/><text x="{x}" y="{y + tam * 0.12:.0f}" fill="{txt}" font-family="{FUENTE}" '
            f'font-weight="900" font-size="{tam}" text-anchor="middle">{t}</text></g>')


def cochera2d_svg(P, props):
    q = lambda i: f'{P}{i}'
    s = []
    # cielo de tormenta (más grande que el cuadro: la cámara nunca descubre el borde)
    s.append(f'<defs><linearGradient id="{P}cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e3350"/>'
             f'<stop offset="1" stop-color="#4f6f93"/></linearGradient>'
             f'<pattern id="{P}marmol" patternUnits="userSpaceOnUse" width="60" height="120">'
             f'<rect width="60" height="120" fill="#3b2a22"/><path d="M4,10 C20,30 14,55 34,70 S50,100 58,118" stroke="#c9813d" stroke-width="3" fill="none" opacity=".85"/>'
             f'<path d="M40,0 C36,22 48,40 30,58" stroke="#e8b07a" stroke-width="1.6" fill="none" opacity=".6"/>'
             f'<path d="M0,60 H60" stroke="#1f1612" stroke-width="2"/></pattern></defs>')
    s.append(f'<rect x="-1200" y="-1200" width="3480" height="4320" fill="url(#{P}cielo)"/>')
    for cx, cy, rx in ((180, 170, 230), (560, 120, 260), (930, 190, 240), (380, 250, 200), (760, 260, 220)):
        s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * 0.36:.0f}" fill="#16263d" opacity=".9"/>')
    # lluvia: dos copias apiladas para que el desplazamiento sea continuo
    r = _rand(140, 7)
    gotas = "".join(f'<path d="M{r[2 * k] * 1300 - 110:.0f},{r[2 * k + 1] * 1150 - 160:.0f} l-10,44" stroke="#bfdbfe" stroke-width="4" '
                    f'stroke-linecap="round" opacity=".7"/>' for k in range(70))
    s.append(f'<g id="{q("lluvia")}" opacity="0">{gotas}<g transform="translate(0 -140)">{gotas}</g></g>')
    # tierra bajo todo
    s.append(f'<rect x="-1200" y="1030" width="3480" height="3000" fill="#6b4a2e"/>')
    for k, (a, b) in enumerate(zip(r[::2][:40], r[1::2][:40])):
        s.append(f'<circle cx="{a * 1080:.0f}" cy="{1060 + b * 190:.0f}" r="{4 + (k % 3) * 2}" fill="#56391f"/>')
    # casa: muro con ventana y puerta
    s.append(f'<rect x="-400" y="330" width="580" height="680" fill="#e8dcc8" stroke="{TINTA}" stroke-width="6"/>'
             f'<rect x="30" y="440" width="110" height="120" fill="#7dd3fc" stroke="{TINTA}" stroke-width="6"/>'
             f'<path d="M85,440 V560 M30,500 H140" stroke="{TINTA}" stroke-width="5"/>'
             f'<rect x="40" y="690" width="120" height="310" fill="#8b5a2b" stroke="{TINTA}" stroke-width="6"/>'
             f'<circle cx="140" cy="850" r="8" fill="{AMAR}"/>'
             f'<text x="90" y="660" fill="{TINTA}" font-family="{FUENTE}" font-weight="900" font-size="30" text-anchor="middle">TU CASA</text>')
    # piso de la cochera, banqueta, guarnición y calle
    s.append(f'<rect x="180" y="1000" width="680" height="30" fill="#cfcac1" stroke="{TINTA}" stroke-width="5"/>'
             f'<rect x="860" y="1000" width="160" height="40" fill="#a3a8b0" stroke="{TINTA}" stroke-width="5"/>'
             f'<rect x="1020" y="1070" width="400" height="180" fill="#3d4450"/>'
             f'<path d="M1020,1040 V1070 H1420" stroke="{TINTA}" stroke-width="6" fill="none"/>'
             f'<path d="M1060,1150 H1140 M1200,1150 H1280" stroke="#fde68a" stroke-width="8"/>'
             f'<text x="940" y="1080" fill="{BLANCO}" font-family="{FUENTE}" font-weight="900" font-size="22" text-anchor="middle">BANQUETA</text>'
             f'<text x="1050" y="1215" fill="{BLANCO}" font-family="{FUENTE}" font-weight="900" font-size="24" text-anchor="start">CALLE</text>')
    s.append(f'<path d="M860,330 V1250" stroke="{ROJO}" stroke-width="5" stroke-dasharray="16 12"/>'
             f'<text x="872" y="352" fill="#fecaca" font-family="{FUENTE}" font-weight="900" font-size="22">LÍMITE</text>')
    # agua en el piso (sube desde el piso)
    s.append(f'<g id="{q("agua_piso")}" opacity="0"><path d="M180,1000 V952 q40,-14 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t40,0 V1000 Z" '
             f'fill="#3fa9f5" opacity=".78"/></g>')
    s.append(f'<g id="{q("entra")}" opacity="0"><path d="M520,930 H200" stroke="{BLANCO}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M230,900 L190,930 L230,960" stroke="{BLANCO}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    # tubería (bajo el forro): bajante dentro de la columna, codo, tramo dentro de la banqueta y salida en la guarnición
    baj_d, tub_d = "M792,404 Q830,404 830,440 V1020", "M830,1020 H1026"
    for idg, d_ in (("bajante", baj_d), ("tubo", tub_d)):
        s.append(f'<g id="{q(idg)}" opacity="0"><path d="{d_}" stroke="#0c4a6e" stroke-width="30" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
                 f'<path d="{d_}" stroke="{CYAN}" stroke-width="20" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>')
    for idg, d_ in (("flujo", baj_d), ("flujo2", tub_d)):
        s.append(f'<path id="{q(idg)}" opacity="0" d="{d_}" stroke="{BLANCO}" stroke-width="8" fill="none" stroke-dasharray="20 44" stroke-linecap="round"/>')
    s.append(f'<g id="{q("tapon")}" opacity="0"><ellipse cx="830" cy="470" rx="16" ry="36" fill="#5b3a16"/>'
             f'<path d="M818,452 l14,10 M826,480 l-10,8" stroke="#a16207" stroke-width="4"/></g>')
    # columna forrada (encima de la tubería; los rayos X la vuelven translúcida)
    s.append(f'<g id="{q("forro")}"><rect x="800" y="360" width="60" height="640" fill="url(#{P}marmol)" stroke="{TINTA}" stroke-width="6"/></g>')
    s.append(f'<g id="{q("grietas")}" opacity="0"><path d="M812,610 L836,650 L824,690 L848,740 M840,650 L856,668 M820,820 L846,860 L830,900" '
             f'stroke="{BLANCO}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    s.append(f'<g id="{q("piezas")}" opacity="0">' + "".join(
        f'<rect id="{q(f"pz{k}")}" x="{802 + (k % 2) * 28}" y="{640 + k * 70}" width="28" height="60" fill="url(#{P}marmol)" stroke="{TINTA}" stroke-width="4"/>'
        for k in range(3)) + '</g>')
    s.append(f'<g id="{q("registro")}" opacity="0"><rect x="806" y="962" width="48" height="38" fill="{AMAR}" stroke="{TINTA}" stroke-width="5"/>'
             f'<path d="M814,972 H846 M814,982 H846 M814,992 H846" stroke="{TINTA}" stroke-width="3"/></g>')
    s.append(f'<g id="{q("salida")}" opacity="0"><rect x="1016" y="1008" width="20" height="26" fill="{CYAN}" stroke="{TINTA}" stroke-width="4"/></g>')
    s.append(f'<path id="{q("chorro_calle")}" opacity="0" d="M1036,1020 q26,4 32,52" stroke="#7dd3fc" stroke-width="12" fill="none" '
             f'stroke-dasharray="18 14" stroke-linecap="round"/>')
    # losa (y agua encharcada encima cuando la bajante se tapa)
    s.append(f'<path d="M180,398 H880 V440 H180 Z" fill="#b8bcc4" stroke="{TINTA}" stroke-width="6"/>'
             f'<text x="330" y="430" fill="{TINTA}" font-family="{FUENTE}" font-weight="900" font-size="24" text-anchor="middle">LOSA</text>')
    s.append(f'<g id="{q("agua_losa")}" opacity="0"><path d="M180,398 V380 q35,-10 70,0 t70,0 t70,0 t70,0 t70,0 t70,0 t70,0 t70,0 t70,0 t70,0 V398 Z" fill="#3fa9f5" opacity=".8"/></g>')
    s.append(f'<g id="{q("coladera")}" opacity="0"><rect x="770" y="388" width="44" height="14" rx="3" fill="{CYAN}" stroke="{TINTA}" stroke-width="4"/></g>')
    s.append(f'<g id="{q("pend_losa")}" opacity="0"><path d="M260,368 L700,382" stroke="{AMAR}" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M676,360 L712,383 L674,402" stroke="{AMAR}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    # problema: gárgola y chorro que cae en la cochera
    s.append(f'<path d="M740,440 v18 h22 v-18" fill="#9ca3af" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<path id="{q("chorro")}" opacity="0" d="M751,458 C751,620 742,800 735,996" stroke="#7dd3fc" stroke-width="16" fill="none" '
             f'stroke-dasharray="26 18" stroke-linecap="round"/>')
    s.append(f'<g id="{q("salpica")}" opacity="0"><path d="M705,990 q-20,-30 -36,-20 M765,990 q20,-30 36,-20 M735,985 v-34" stroke="#bfdbfe" '
             f'stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    # hojas que caen en la coladera
    s.append(f'<g id="{q("hojas")}" opacity="0">' + "".join(
        f'<path id="{q(f"hj{k}")}" d="M{740 + k * 22},{250 + (k % 2) * 30} q16,-14 32,0 q-16,14 -32,0 Z" fill="{["#65a30d", "#a16207", "#4d7c0f", "#ca8a04"][k % 4]}" '
        f'stroke="{TINTA}" stroke-width="3"/>' for k in range(4)) + '</g>')
    # piso con pendiente y cota del número principal
    s.append(f'<g id="{q("piso_pend")}" opacity="0"><path d="M240,975 L760,985" stroke="{AMAR}" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M736,962 L772,985 L734,1006" stroke="{AMAR}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.append(f'<g id="{q("cota")}" opacity="0"><path d="M200,900 V1000 M184,900 H216 M184,1000 H216" stroke="{VERDE}" stroke-width="7"/>'
             f'<path d="M200,900 L840,1000" stroke="{VERDE}" stroke-width="5" stroke-dasharray="14 10"/></g>')
    s.append(f'<g id="{q("dinero")}" opacity="0"><text x="660" y="760" fill="{VERDE}" stroke="{TINTA}" stroke-width="8" paint-order="stroke" '
             f'font-family="{FUENTE}" font-weight="900" font-size="120" text-anchor="middle">$$$</text></g>')
    s.append(f'<g id="{q("tache")}" opacity="0"><path d="M560,560 L700,700 M700,560 L560,700" stroke="{ROJO}" stroke-width="26" stroke-linecap="round"/></g>')
    s.append(f'<g id="{q("palomita")}" opacity="0"><path d="M560,640 L620,700 L730,560" stroke="{VERDE}" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return f'<g id="{P}w2" transform="{_tr(props.get("vista", [540, 640, 1]))}">' + "".join(s) + "</g>"


def cochera2d_over(P, props):
    """Agua frente a Blocky (primer plano) y etiquetas grandes en coordenadas de pantalla (no las corta el zoom)."""
    et = ""
    for i, e in enumerate(props.get("etiquetas", [])):
        col = e.get("color", AMAR); txt = TINTA if col in (AMAR, VERDE, CYAN, BLANCO) else BLANCO; tam = e.get("tam", 48)
        et += (f'<div id="{P}et{i}" style="position:absolute;left:{e.get("x", 540) - 540}px;width:1080px;top:{e["y"] - tam}px;text-align:center;'
               f'z-index:6;opacity:0"><span style="display:inline-block;background:{col};color:{txt};font-family:{FUENTE};font-weight:900;'
               f'font-size:{tam}px;padding:6px 26px;border-radius:16px;border:6px solid {TINTA};box-shadow:0 10px 26px rgba(0,0,0,.45)">{escape(e["texto"])}</span></div>')
    lp = props.get("lapso")
    if lp:
        et += (f'<div id="{P}lapso_noche" style="position:absolute;inset:0;background:#0b1530;z-index:5;opacity:0"></div>'
               f'<div id="{P}lapso" style="position:absolute;left:300px;width:480px;top:430px;z-index:7;opacity:0;text-align:center">'
               f'<svg viewBox="0 0 120 120" width="120" height="120" style="display:block;margin:0 auto"><circle cx="60" cy="60" r="54" fill="#fff" stroke="{TINTA}" stroke-width="8"/>'
               f'<path d="M60 60 V22" stroke="{TINTA}" stroke-width="7" stroke-linecap="round"/><path id="{P}lapso_aguja" d="M60 60 L88 60" stroke="{ROJO}" '
               f'stroke-width="7" stroke-linecap="round"/><circle cx="60" cy="60" r="7" fill="{TINTA}"/></svg>'
               + "".join(f'<div id="{P}lapso_t{k}" style="position:absolute;left:0;width:480px;top:128px;opacity:0"><span style="display:inline-block;'
                         f'background:{TINTA};color:{AMAR};font-family:{FUENTE};font-weight:900;font-size:52px;padding:6px 24px;border-radius:14px">{escape(p_)}</span></div>'
                         for k, p_ in enumerate(lp["pasos"])) + '</div>')
    return et + (f'<div id="{P}agua_frente" style="position:absolute;left:-40px;bottom:-40px;width:1160px;height:0;z-index:8;opacity:0;'
            f'background:linear-gradient(#60b8f7ee,#1d6fb8f2);border-top:10px solid #bfdbfe;border-radius:40px 40px 0 0"></div>')


def _tr(v, cy0=640):
    cx, cy, z = v
    return f"translate({540 - z * cx:.1f} {cy0 - z * cy:.1f}) scale({z})"


def cochera2d_js(P, props, t_de, dur):
    """Línea de tiempo del mundo: cámara, estado inicial, cambios en las palabras clave, flujos continuos y etiquetas."""
    js, sfx = [], []
    q = lambda i: f'"#{P}{i}"'
    estado = set(props.get("estado", []))
    v0 = props.get("vista", [540, 640, 1.0])
    cy0 = props.get("centro_y", 640)                       # dónde cae en pantalla el centro de la vista
    empuje = props.get("empuje", 1.06)
    # cámara: parte de la vista de la escena y empuja despacio; movimientos extra en sus palabras
    js.append(f'tl.set({q("w2")}, {{ attr: {{ transform: "{_tr(v0, cy0)}" }} }}, 0);')
    marcas = [(0.0, v0)] + [(t_de(c["en"]), c["vista"]) for c in props.get("camara", [])]
    for k, (t, v) in enumerate(marcas):
        fin = marcas[k + 1][0] if k + 1 < len(marcas) else dur
        if k > 0:
            js.append(f'tl.to({q("w2")}, {{ attr: {{ transform: "{_tr(v, cy0)}" }}, duration: 0.5, ease: "power3.inOut" }}, {t:.3f});')
            sfx.append(("whoosh-1", 0.15, t))
        vz = [v[0], v[1], v[2] * empuje]
        t1 = t + (0.5 if k > 0 else 0)
        if fin - t1 > 0.4:
            js.append(f'tl.to({q("w2")}, {{ attr: {{ transform: "{_tr(vz, cy0)}" }}, duration: {fin - t1:.2f}, ease: "none" }}, {t1:.3f});')
    # estado inicial
    for e in OPCIONALES:
        if e in estado:
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, 0);')
    if "xray" in estado:
        js.append(f'tl.set({q("forro")}, {{ opacity: 0.22 }}, 0);')
    if "agua_frente" in estado:
        js.append(f'tl.set("#{P}agua_frente", {{ opacity: 1, height: {props.get("agua_frente_px", 300)} }}, 0);')
    for e in estado:
        if e.startswith("grieta"):
            js.append(f'tl.set({q(e)}, {{ strokeDashoffset: 0 }}, 0);')
    if "hojas" in estado:
        for k in range(4):
            js.append(f'tl.set({q(f"hj{k}")}, {{ y: 150 }}, 0);')
    if "chorro" in estado:
        sfx.append(("swell-short", 0.12, 0.0))

    def fluir(e, t0):
        per, a, b = FLUYEN[e]
        n = max(1, int((dur - t0) / per))
        prop = "y" if e in ("lluvia", "lluvia_f") else "strokeDashoffset"
        js.append(f'tl.fromTo({q(e)}, {{ {prop}: {a} }}, {{ {prop}: {b}, duration: {per}, ease: "none", repeat: {n}, immediateRender: false }}, {t0:.3f});')

    for e in FLUYEN:
        if e in estado:
            fluir(e, 0.0)
    for a in props.get("anim", []):
        t = t_de(a["en"]); e = a["que"]; como = a["como"]
        if como == "aparece" and e in APOYADOS:             # va en el piso: cae corto y asienta (sin escalar, termina exacto en su sitio)
            js.append(f'tl.fromTo({q(e)}, {{ opacity: 0, y: -70 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "bounce.out", '
                      f'immediateRender: false }}, {t:.3f});')
            sfx.append(("pop-1", 0.22, t))
        elif como == "aparece":
            js.append(f'tl.fromTo({q(e)}, {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)", '
                      f'transformOrigin: "50% 50%", immediateRender: false }}, {t:.3f});')
            sfx.append(("pop-1", 0.22, t))
            if e in FLUYEN:
                fluir(e, t)
        elif como == "brota":                                 # aparece sin moverse ni escalar (manchas, óxido, lluvia)
            js.append(f'tl.fromTo({q(e)}, {{ opacity: 0 }}, {{ opacity: 1, duration: {a.get("dur", 0.5)}, ease: "power1.out", immediateRender: false }}, {t:.3f});')
            if e in FLUYEN:
                fluir(e, t)
            if a.get("sonido") is None:
                sfx.append(("swell-short", 0.16, t))
        elif como == "oculta":
            js.append(f'tl.to({q(e)}, {{ opacity: 0, duration: 0.25 }}, {t:.3f});')
        elif como == "sube":                                  # agua que sube desde abajo
            if e == "agua_frente":
                js.append(f'tl.fromTo("#{P}agua_frente", {{ opacity: 1, height: 0 }}, {{ height: {a.get("px", 300)}, duration: {a.get("dur", 1.4)}, '
                          f'ease: "power1.out", immediateRender: false }}, {t:.3f});')
            else:
                js.append(f'tl.fromTo({q(e)}, {{ opacity: 1, scaleY: 0 }}, {{ scaleY: 1, duration: {a.get("dur", 1.2)}, ease: "power1.out", '
                          f'transformOrigin: "50% 100%", immediateRender: false }}, {t:.3f});')
            sfx.append(("swell-short", 0.18, t))
        elif como == "baja":
            if e == "agua_frente":
                js.append(f'tl.to("#{P}agua_frente", {{ height: 0, duration: {a.get("dur", 1.0)}, ease: "power2.in" }}, {t:.3f});')
            else:
                js.append(f'tl.to({q(e)}, {{ scaleY: 0, duration: {a.get("dur", 1.0)}, ease: "power2.in", transformOrigin: "50% 100%" }}, {t:.3f});')
            sfx.append(("whoosh-reverse", 0.15, t))
        elif como == "xray":
            js.append(f'tl.to({q("forro")}, {{ opacity: 0.22, duration: 0.4 }}, {t:.3f});')
            sfx.append(("tech-digital-whoosh", 0.25, t))
        elif como == "forrar":
            js.append(f'tl.to({q("forro")}, {{ opacity: 1, duration: 0.45 }}, {t:.3f});')
            sfx.append(("wood-hit", 0.3, t))
        elif como == "caen_hojas":
            js.append(f'tl.set({q("hojas")}, {{ opacity: 1 }}, {t:.3f});')
            for k in range(4):
                js.append(f'tl.fromTo({q(f"hj{k}")}, {{ y: -260, x: {(-30 if k % 2 else 30)}, rotation: 0 }}, {{ y: 150, x: 0, rotation: {180 + k * 40}, '
                          f'duration: {1.0 + 0.15 * k:.2f}, ease: "power1.in", immediateRender: false }}, {t + 0.15 * k:.3f});')
            sfx.append(("paper-flip", 0.3, t))
        elif como == "rompe":                                 # golpes, grietas y piezas que caen
            js.append(f'tl.fromTo({q("grietas")}, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08, immediateRender: false }}, {t:.3f});')
            js.append(f'tl.to({q("forro")}, {{ x: 8, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {t:.3f});')
            js.append(f'tl.set({q("piezas")}, {{ opacity: 1 }}, {t + 0.35:.3f});')
            for k in range(3):
                js.append(f'tl.fromTo({q(f"pz{k}")}, {{ y: 0, rotation: 0, opacity: 1 }}, {{ y: {380 - k * 60}, x: {(-70 if k % 2 else 60)}, '
                          f'rotation: {(-60 if k % 2 else 75)}, duration: 0.8, ease: "power2.in", immediateRender: false }}, {t + 0.35 + 0.12 * k:.3f});')
            sfx += [("glass-break", 0.45, t), ("impact-2", 0.35, t + 0.35)]
        elif como == "barrido":                               # el estilo/sellador se pinta de izquierda a derecha
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, {t:.3f});')
            js.append(f'tl.fromTo({q("cr_" + e)}, {{ attr: {{ width: 0, x: 40 }} }}, {{ attr: {{ width: 1000 }}, duration: {a.get("dur", 0.7)}, ease: "power2.inOut", immediateRender: false }}, {t:.3f});')
            js.append(f'tl.set({q("cr_" + e)}, {{ attr: {{ x: -600, width: 2400 }} }}, {t + a.get("dur", 0.7) + 0.02:.3f});')
            sfx.append(("whoosh-2", 0.25, t))
        elif como == "dibuja":                                # trazo que avanza (grieta)
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, {t:.3f});')
            js.append(f'tl.fromTo({q(e)}, {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: {a.get("dur", 0.6)}, ease: "power1.in", immediateRender: false }}, {t:.3f});')
            sfx.append(("wood-hit", 0.35, t))
        elif como == "cae":                                   # escombro que se desprende
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, {t:.3f});')
            for k in range(3):
                js.append(f'tl.fromTo({q(f"ec{k}")}, {{ y: 0, rotation: 0 }}, {{ y: {520 - 60 * k}, x: {(-40 if k % 2 else 50)}, rotation: {(-70 if k % 2 else 80)}, '
                          f'duration: 0.75, ease: "power2.in", immediateRender: false }}, {t + 0.12 * k:.3f});')
            sfx.append(("impact-2", 0.35, t + 0.5))
        elif como == "construye":                            # capas que se apilan una por una (escalones)
            k_n = len(_capas(props, e == "esc_malos"))
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, {t:.3f});')
            for k in range(k_n):
                js.append(f'tl.fromTo({q(f"{e}_{k}")}, {{ opacity: 0, y: -60 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "bounce.out", immediateRender: false }}, {t + 0.28 * k:.3f});')
                sfx.append(("wood-hit", 0.25, t + 0.28 * k))
        elif como == "entra":                                # el auto llega desde la calle
            js.append(f'tl.fromTo({q(e)}, {{ opacity: 1, x: {a.get("dx", 900)} }}, {{ x: 0, duration: {a.get("dur", 1.1)}, ease: "power2.out", immediateRender: false }}, {t:.3f});')
            sfx.append(("whoosh-1", 0.3, t))
        elif como == "chispea":                              # chispas que parpadean (la defensa raspa)
            js.append(f'tl.fromTo({q(e)}, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.07, yoyo: true, repeat: 9, ease: "none", immediateRender: false }}, {t:.3f});')
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, {t + 0.72:.3f});')
            sfx += [("impact-2", 0.35, t), ("glass-break", 0.2, t + 0.1)]
        elif como == "hunde":                                # se hunde en la tierra
            js.append(f'tl.to({q(e)}, {{ y: {a.get("dy", 26)}, duration: {a.get("dur", 0.7)}, ease: "power2.in" }}, {t:.3f});')
            sfx.append(("impact-2", 0.3, t + 0.5))
        elif como == "desprende":                            # trozos <id>_0.._2 que se sueltan y caen al piso
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, {t:.3f});')
            for k in range(3):
                js.append(f'tl.fromTo({q(f"{e}_{k}")}, {{ y: 0, x: 0, rotation: 0 }}, {{ y: {a.get("caida", 260) - 30 * k}, x: {(-30 if k % 2 else 40)}, '
                          f'rotation: {(-80 if k % 2 else 95)}, duration: 0.55, ease: "power2.in", immediateRender: false }}, {t + 0.1 * k:.3f});')
            sfx += [("glass-break", 0.3, t), ("impact-2", 0.3, t + 0.5)]
        elif como == "late":                                 # pulso de alerta (crece y regresa)
            js.append(f'tl.set({q(e)}, {{ opacity: 1 }}, {t:.3f});')
            js.append(f'tl.fromTo({q(e)}, {{ scale: 1 }}, {{ scale: 1.12, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut", '
                      f'transformOrigin: "50% 50%", immediateRender: false }}, {t:.3f});')
        elif como == "sacude":
            js.append(f'tl.to({q(e)}, {{ x: 10, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {t:.3f});')
        if a.get("sonido"):
            sfx.append((a["sonido"], a.get("vol", 0.35), t))
    lp = props.get("lapso")
    if lp:                                                    # time-lapse: el reloj avanza, el sol cruza y el cielo parpadea
        t0, t1 = t_de(lp["en"]), t_de(lp.get("hasta", "fin")) if lp.get("hasta") else dur - 0.2
        paso = (t1 - t0) / max(1, len(lp["pasos"]))
        js.append(f'tl.fromTo("#{P}lapso", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)", immediateRender: false }}, {t0:.3f});')
        js.append(f'tl.fromTo("#{P}lapso_aguja", {{ rotation: 0 }}, {{ rotation: {360 * len(lp["pasos"])}, svgOrigin: "60 60", duration: {t1 - t0:.2f}, ease: "none", immediateRender: false }}, {t0:.3f});')
        for k in range(len(lp["pasos"])):
            js.append(f'tl.set("#{P}lapso_t{k}", {{ opacity: 1 }}, {t0 + k * paso:.3f});')
            if k:
                js.append(f'tl.set("#{P}lapso_t{k - 1}", {{ opacity: 0 }}, {t0 + k * paso:.3f});')
            js.append(f'tl.fromTo("#{P}lapso_noche", {{ opacity: 0 }}, {{ opacity: 0.35, duration: {paso / 2:.2f}, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }}, {t0 + k * paso:.3f});')
            sfx.append(("tick-1" if k == 0 else "whoosh-1", 0.3, t0 + k * paso))
    for i, e in enumerate(props.get("etiquetas", [])):
        t = t_de(e.get("en", "t:0.2"))
        js.append(f'tl.fromTo({q(f"et{i}")}, {{ opacity: 0, scale: 0.4, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.3, '
                  f'ease: "back.out(2.6)", transformOrigin: "50% 50%", immediateRender: false }}, {t:.3f});')
        sfx.append(("pop-1", 0.2, t))
    return js, sfx


# ======================================================================
# Mundo «fachada2d» (Fórmula C, fachadas): alzado frontal de una casa de 6 m, plano y a pantalla llena.
# Estilos que se pintan con un barrido (est_*), defectos (pintura caída, manchas, cables, protección vieja, colores
# mezclados), estructura (cargas, vano agrandado, grieta que se dibuja, escombro que cae), elementos ligeros
# (andamio, poliducto, pérgola con columnas propias, jardinera, luces, plantas), límite de propiedad y vecinos.
FK = 1000 / 6.0
def FX(m): return 40 + FK * m
def FY(h): return 1000 - FK * h
LOSA_H, TOPE_H = 2.7, 3.0
APOYADOS = {"pergola", "jardinera", "andamio", "plantas", "macetas", "descanso", "rampa", "rampa_auto", "rampa_corta", "rampa_banq", "esc_banqueta", "jardinera_j", "plantas_j", "plantilla", "calzas", "zapata", "columna", "viga", "losa_cochera", "techo_caido", "poste", "dado_t", "v_cerramiento", "v_marco", "cel_base", "cel_panel", "cel_castillos", "cel_dala", "cel_caida", "zoclo_n"}   # elementos que nacen del piso
PUERTA, VENTANA, ACENTO, PORTON = (0.3, 1.2, 2.1), (1.5, 3.0, 0.9, 2.0), (3.1, 3.5), (3.6, 5.9, 2.3)
def _muro_d(h1=None):
    """Trazo del muro de fachada SIN vanos (puerta, ventana, franja de acento, portón), regla evenodd: las capas de pintura,
    sellador o deslavado se aplican solo al muro y dejan ver lo que hay en los vanos (2026-12-19)."""
    h1 = LOSA_H if h1 is None else h1
    r = lambda m0, h0, m1, hh: f"M{FX(m0):.0f},{FY(hh):.0f}H{FX(m1):.0f}V{FY(h0):.0f}H{FX(m0):.0f}Z"
    return (r(0, 0, 6, h1) + r(PUERTA[0], 0, PUERTA[1], PUERTA[2]) + r(VENTANA[0], VENTANA[2], VENTANA[1], VENTANA[3])
            + r(ACENTO[0], 0, ACENTO[1], h1) + r(PORTON[0], 0, PORTON[1], PORTON[2]))


ESTILOS2D = {
    "original":     {"muro": "#d8c7a3", "pretil": "#b7a582", "puerta": "#6b4f2a", "marco": "#4d7c5a", "porton": "#7c8a6e", "acento": None},
    "minimalista":  {"muro": "#f8fafc", "pretil": "#1f2937", "puerta": "#1f2937", "marco": "#111827", "porton": "#1f2937", "acento": "madera"},
    "industrial":   {"muro": "url(#{P}concreto)", "pretil": "#111827", "puerta": "#111827", "marco": "#0b0f17", "porton": "#374151", "acento": "ladrillo"},
    "mexicano":     {"muro": "#d9824b", "pretil": "#7c2d12", "puerta": "#78350f", "marco": "#422006", "porton": "#92400e", "acento": "celosia"},
    "mediterraneo": {"muro": "#fdfcf8", "pretil": "#e7e5e4", "puerta": "#1d4ed8", "marco": "#1e3a8a", "porton": "#1d4ed8", "acento": None, "zoclo": True},
    "piedra":       {"muro": "#d1d5db", "pretil": "#374151", "puerta": "#92400e", "marco": "#111827", "porton": "#4b5563", "acento": "piedra"},
    "medit_sin":    {"muro": "#fdfcf8", "pretil": "#e7e5e4", "puerta": "#1d4ed8", "marco": "#1e3a8a", "porton": "#1d4ed8", "acento": None},
    "piedra_sin":   {"muro": "#d1d5db", "pretil": "#374151", "puerta": "#92400e", "marco": "#111827", "porton": "#4b5563", "acento": None},
    "obra_negra":   {"muro": "url(#{P}block)", "pretil": "url(#{P}block)", "puerta": "#a8a29e", "marco": "#57534e", "porton": "#78716c", "acento": None,
                     "estructura": True},
}
CASTILLOS = [(0.0, 0.15), (1.3, 1.45), (3.45, 3.6), (5.85, 6.0)]     # castillos de concreto del muro de fachada (m) · dala bajo la losa
OPCIONALES += [f"est_{k}" for k in ESTILOS2D if k != "original"] + [
    "pintura_caida", "manchas", "cables", "proteccion", "colores", "mz_piedra", "mz_ladrillo", "mz_madera", "resane", "sellador",
    "carga", "vano_grande", "ventana_grande", "grieta", "escombro", "andamio", "poliducto", "pergola", "jardinera", "luces", "plantas",
    "macetas", "rayos", "calor", "limite", "no_tocar", "v_vano", "v_hueco", "v_cerramiento", "v_cota_apoyo", "v_castillos", "v_marco", "v_sello",
    "v_plomo", "v_detalle", "v_agua", "grieta_v", "v_cargas", "v_cerr_puerta", "v_manchas",
    "cel_base", "cel_panel", "cel_castillos", "cel_dala", "cel_escalerilla", "cel_cota", "cel_mal", "cel_caida", "cel_viento",
    "escurre", "gotero_p", "aristas", "zoclo_n", "det_gotero", "cables_ok"]
FACH_C11 = ["lluvia_f", "salpica_f", "lodo_base", "madera_gris", "astillas", "madera_sello", "rastreles", "madera_nueva",
            "acero_n", "reja_n", "oxido", "primario", "esmalte_n", "salitre_l", "sello_l", "deslavado", "muestra_a", "muestra_b",
            "muestra_a_sol", "repinte_t", "zoclo_m", "zoclo_pint", "picado_z", "base_lisa", "picado_p", "malla_p", "adhesivo_p",
            "piedra_p", "piedra_cae", "huecos_p"]
OPCIONALES += FACH_C11
BARRIDO = [f"est_{k}" for k in ESTILOS2D if k != "original"] + ["sellador", "madera_sello", "madera_nueva", "sello_l", "deslavado", "repinte_t",
                                                                  "zoclo_m", "zoclo_pint", "picado_z", "picado_p", "adhesivo_p", "piedra_p", "lodo_base", "madera_gris"]


def _rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{fill}" stroke="{TINTA}" stroke-width="5" {extra}/>'


def _estilo(P, k):
    e = ESTILOS2D[k]; muro = e["muro"].replace("{P}", P)
    x0, x1, hp = PUERTA; v0, v1, z0, z1 = VENTANA; p0, p1, hq = PORTON; a0, a1 = ACENTO
    s = _rect(FX(0), FY(LOSA_H), 6 * FK, LOSA_H * FK, muro)
    s += _rect(FX(0), FY(TOPE_H), 6 * FK, (TOPE_H - LOSA_H) * FK, e["pretil"])
    if e.get("acento"):
        s += _rect(FX(a0), FY(LOSA_H), (a1 - a0) * FK, LOSA_H * FK, f"url(#{P}{e['acento']})")
    if e.get("estructura"):
        s += "".join(_rect(FX(c0), FY(LOSA_H), (c1 - c0) * FK, LOSA_H * FK, f"url(#{P}concreto)") for c0, c1 in CASTILLOS)
        s += _rect(FX(0), FY(LOSA_H), 6 * FK, 0.2 * FK, f"url(#{P}concreto)")
    if e.get("zoclo"):
        s += _rect(FX(0), FY(0.5), 6 * FK, 0.5 * FK, f"url(#{P}piedra_clara)")
    s += _rect(FX(x0), FY(hp), (x1 - x0) * FK, hp * FK, e["puerta"], f'style="stroke:{e["marco"]};stroke-width:8"')
    s += f'<circle cx="{FX(x1) - 22:.0f}" cy="{FY(1.05):.0f}" r="8" fill="{AMAR}"/>'
    # vidrio entintado (2026-12-19): el celeste #7dd3fc se leía como cielo en la QA de encuadre; g < 140 ya no cuenta como cielo
    s += _rect(FX(v0), FY(z1), (v1 - v0) * FK, (z1 - z0) * FK, "#4f86a8", f'style="stroke:{e["marco"]};stroke-width:10"')
    s += f'<path d="M{FX((v0 + v1) / 2):.0f},{FY(z1):.0f}V{FY(z0):.0f}" stroke="{e["marco"]}" stroke-width="8"/>'
    s += f'<path d="M{FX(v0) + 20:.0f},{FY(z1) + 20:.0f}l50,50M{FX(v0) + 20:.0f},{FY(z1) + 60:.0f}l26,26" stroke="#e0f2fe" stroke-width="5"/>'
    s += _rect(FX(p0), FY(hq), (p1 - p0) * FK, hq * FK, e["porton"])
    s += "".join(f'<path d="M{FX(p0) + 6:.0f},{FY(hq) + 26 * j:.0f}H{FX(p1) - 6:.0f}" stroke="{TINTA}" stroke-opacity=".35" stroke-width="3"/>'
                 for j in range(1, int(hq * FK / 26)))
    if k == "original":
        return f'<g id="{P}est_original">{s}</g>'
    return (f'<clipPath id="{P}c_{k}"><rect id="{P}cr_est_{k}" x="-600" y="-600" width="2400" height="2400"/></clipPath>'
            f'<g id="{P}est_{k}" opacity="0" clip-path="url(#{P}c_{k})">{s}</g>')


def fachada2d_svg(P, props):
    q = lambda i: f'{P}{i}'
    x0, x1, hp = PUERTA; v0, v1, z0, z1 = VENTANA; p0, p1, hq = PORTON; a0, a1 = ACENTO
    s = [f'<defs><linearGradient id="{P}cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa3e8"/><stop offset="1" stop-color="#cdeafc"/></linearGradient>'
         f'<pattern id="{P}madera" patternUnits="userSpaceOnUse" width="24" height="200"><rect width="24" height="200" fill="#b7793f"/>'
         f'<path d="M0,0V200" stroke="#7c4a1e" stroke-width="5"/><path d="M12,20 q4,40 0,80 q-4,40 0,80" stroke="#8f5a2a" stroke-width="2" fill="none"/></pattern>'
         f'<pattern id="{P}ladrillo" patternUnits="userSpaceOnUse" width="60" height="36"><rect width="60" height="36" fill="#b4532a"/>'
         f'<path d="M0,0H60M0,18H60M30,0V18M0,18V36M60,18V36" stroke="#f5e1d0" stroke-width="3"/></pattern>'
         f'<pattern id="{P}piedra" patternUnits="userSpaceOnUse" width="80" height="60"><rect width="80" height="60" fill="#3f3f46"/>'
         f'<path d="M0,22 L30,18 L52,26 L80,20 M18,18 L14,0 M46,25 L50,60 M0,46 L24,44 L46,50 L80,44" stroke="#71717a" stroke-width="3" fill="none"/></pattern>'
         f'<pattern id="{P}piedra_clara" patternUnits="userSpaceOnUse" width="80" height="60"><rect width="80" height="60" fill="#d6d3d1"/>'
         f'<path d="M0,22 L30,18 L52,26 L80,20 M18,18 L14,0 M46,25 L50,60 M0,46 L24,44 L46,50 L80,44" stroke="#a8a29e" stroke-width="3" fill="none"/></pattern>'
         f'<pattern id="{P}celosia" patternUnits="userSpaceOnUse" width="34" height="34"><rect width="34" height="34" fill="#c2410c"/>'
         f'<circle cx="17" cy="17" r="10" fill="#7c2d12"/><circle cx="17" cy="17" r="5" fill="#fde68a"/></pattern>'
         f'<pattern id="{P}concreto" patternUnits="userSpaceOnUse" width="90" height="90"><rect width="90" height="90" fill="#a1a1aa"/>'
         f'<circle cx="20" cy="22" r="4" fill="#8b8b93"/><circle cx="66" cy="60" r="3" fill="#8b8b93"/><path d="M0,45H90" stroke="#94949c" stroke-width="2"/></pattern>'
         f'<pattern id="{P}block" patternUnits="userSpaceOnUse" width="67" height="67"><rect width="67" height="67" fill="#9ca3af"/>'
         f'<path d="M0,0H67M0,33.5H67M0,0V33.5M33.5,33.5V67" stroke="#6b7280" stroke-width="4"/></pattern>'
         f'<pattern id="{P}mallaj" patternUnits="userSpaceOnUse" width="20" height="20"><rect width="20" height="20" fill="#e5e7eb" opacity=".35"/>'
         f'<path d="M0,0L20,20M20,0L0,20" stroke="#475569" stroke-width="2.5"/></pattern></defs>']
    s.append(f'<rect x="-1200" y="-1200" width="3480" height="4320" fill="url(#{P}cielo)"/>')
    s.append(f'<circle cx="930" cy="150" r="80" fill="#fde047"/><circle cx="930" cy="150" r="110" fill="#fde047" opacity=".25"/>')
    for cx, cy, rx in ((180, 190, 150), (520, 120, 120), (760, 300, 110)):
        s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * 0.38:.0f}" fill="#fff" opacity=".85"/>')
    s.append(f'<g id="{q("rayos")}" opacity="0">' + "".join(
        f'<path d="M{880 - 40 * k},{200 + 30 * k} L{700 - 120 * k},{560 + 40 * k}" stroke="#facc15" stroke-width="10" stroke-linecap="round" stroke-dasharray="30 22"/>'
        for k in range(4)) + '</g>')
    # vecinos (no se tocan)
    s.append(_rect(-500, FY(3.2), 540, 3.2 * FK, "#a8a29e") + _rect(FX(6), FY(3.3), 600, 3.3 * FK, "#b5b0a8"))
    s.append(f'<text x="-30" y="{FY(1.6):.0f}" fill="{TINTA}" font-family="{FUENTE}" font-weight="900" font-size="28" text-anchor="end">VECINO</text>'
             f'<text x="{FX(6) + 30:.0f}" y="{FY(1.6):.0f}" fill="{TINTA}" font-family="{FUENTE}" font-weight="900" font-size="28">VECINO</text>')
    for k in ESTILOS2D:
        s.append(_estilo(P, k))
    # estructura: cargas, vano agrandado, ventana grande, grieta y escombro
    s.append(f'<g id="{q("carga")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},{FY(TOPE_H) - 60:.0f}V{FY(0.3):.0f}" stroke="{ROJO}" stroke-width="12"/><path d="M{FX(m) - 22:.0f},{FY(0.3) - 30:.0f}l22,30l22,-30" '
        f'stroke="{ROJO}" stroke-width="12" fill="none" stroke-linejoin="round"/>' for m in (0.15, 1.35, 3.3, 5.85)) + '</g>')
    s.append(f'<g id="{q("vano_grande")}" opacity="0"><rect x="{FX(v0 - 0.5):.0f}" y="{FY(z1 + 0.35):.0f}" width="{(v1 - v0 + 1.0) * FK:.0f}" '
             f'height="{(z1 - z0 + 0.75) * FK:.0f}" fill="none" stroke="{ROJO}" stroke-width="9" stroke-dasharray="26 16"/></g>')
    s.append(f'<g id="{q("ventana_grande")}" opacity="0">{_rect(FX(v0 - 0.5), FY(z1 + 0.35), (v1 - v0 + 1.0) * FK, (z1 - z0 + 0.75) * FK, "#7dd3fc", "style=\'stroke:#111827;stroke-width:10\'")}</g>')
    s.append(f'<path id="{q("grieta")}" opacity="0" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M{FX(v1 + 0.5):.0f},{FY(z1 + 0.35):.0f} '
             f'l34,-40 l-14,-30 l40,-36 l-10,-30 M{FX(v0 - 0.5):.0f},{FY(z0 - 0.4):.0f} l-40,40 l14,30 l-46,40 l10,40" stroke="{TINTA}" stroke-width="9" '
             f'fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append(f'<g id="{q("escombro")}" opacity="0">' + "".join(
        f'<rect id="{q(f"ec{k}")}" x="{FX(v1 + 0.45) + 18 * k:.0f}" y="{FY(z1 + 0.25) + 26 * k:.0f}" width="34" height="26" fill="#d8c7a3" stroke="{TINTA}" stroke-width="4"/>'
        for k in range(3)) + '</g>')
    # defectos
    manchas = "".join(f'<path d="M{FX(a):.0f},{FY(b):.0f} q30,-46 70,-18 t70,-6 l16,44 h-156 Z" fill="#9c7466" opacity=".75"/>'
                      for a, b in ((0.1, 0.05), (3.0, 0.05), (1.6, z0 - 0.05), (4.6, 2.6)))
    s.append(f'<g id="{q("manchas")}" opacity="0">{manchas}</g>')
    caida = "".join(f'<path d="M{FX(a):.0f},{FY(b):.0f} l40,-12 l26,30 l-10,34 l-44,6 l-20,-28 Z" fill="#f4ecd8" stroke="#8b7355" stroke-width="3"/>'
                    for a, b in ((0.2, 2.3), (1.3, 0.6), (3.2, 1.6), (2.5, 2.45), (0.8, 1.6), (5.1, 2.55)))
    s.append(f'<g id="{q("pintura_caida")}" opacity="0">{caida}</g>')
    s.append(f'<g id="{q("cables")}" opacity="0"><path d="M-40,{FY(2.9):.0f} Q{FX(1.5):.0f},{FY(2.2):.0f} {FX(3):.0f},{FY(2.6):.0f} T{FX(6.2):.0f},{FY(2.4):.0f}" '
             f'stroke="{TINTA}" stroke-width="6" fill="none"/><path d="M-40,{FY(2.8):.0f} Q{FX(2):.0f},{FY(1.9):.0f} {FX(3.4):.0f},{FY(2.45):.0f}" stroke="{TINTA}" '
             f'stroke-width="5" fill="none"/></g>')
    barras = "".join(f"M{FX(v0) + 16 + j * 22:.0f},{FY(z1) - 10:.0f}V{FY(z0) + 10:.0f}" for j in range(int((v1 - v0) * FK / 22)))
    s.append(f'<g id="{q("proteccion")}" opacity="0"><path d="{barras}" stroke="#4d7c5a" stroke-width="7"/>'
             f'<rect x="{FX(v0) - 10:.0f}" y="{FY(z1) - 10:.0f}" width="{(v1 - v0) * FK + 20:.0f}" height="{(z1 - z0) * FK + 20:.0f}" fill="none" stroke="#4d7c5a" stroke-width="8"/></g>')
    s.append(f'<g id="{q("colores")}" opacity="0">{_rect(FX(0), FY(LOSA_H), 1.4 * FK, 1.1 * FK, "#f472b6")}{_rect(FX(3.0), FY(1.0), 0.6 * FK, 1.0 * FK, "#a3e635")}'
             f'{_rect(FX(0), FY(TOPE_H), 2.5 * FK, 0.3 * FK, "#a855f7")}</g>')
    s.append(f'<g id="{q("mz_piedra")}" opacity="0">{_rect(FX(0), FY(1.4), 1.4 * FK, 1.4 * FK, f"url(#{P}piedra)")}</g>')
    s.append(f'<g id="{q("mz_ladrillo")}" opacity="0">{_rect(FX(3.0), FY(LOSA_H), 0.6 * FK, LOSA_H * FK, f"url(#{P}ladrillo)")}</g>')
    s.append(f'<g id="{q("mz_madera")}" opacity="0">{_rect(FX(1.4), FY(LOSA_H), 3.0 * FK, 0.55 * FK, f"url(#{P}madera)")}</g>')
    s.append(f'<g id="{q("resane")}" opacity="0">' + "".join(
        f'<rect x="{FX(a) - 6:.0f}" y="{FY(b) - 40:.0f}" width="84" height="64" rx="10" fill="#c7c2b8" stroke="#8a857c" stroke-width="3"/>'
        for a, b in ((0.2, 2.3), (1.3, 0.6), (3.2, 1.6), (2.5, 2.45), (0.8, 1.6), (5.1, 2.55))) + '</g>')
    s.append(f'<clipPath id="{P}c_sellador"><rect id="{P}cr_sellador" x="-600" y="-600" width="2400" height="2400"/></clipPath>'
             f'<g id="{q("sellador")}" opacity="0" clip-path="url(#{P}c_sellador)"><path d="{_muro_d()}" fill-rule="evenodd" fill="#ffffff" opacity=".55"/></g>')
    s.append(f'<g id="{q("calor")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},{FY(0.8):.0f} q14,-30 0,-60 t0,-60 t0,-60" stroke="{ROJO}" stroke-width="8" fill="none" stroke-linecap="round"/>'
        for m in (0.8, 2.2, 4.2, 5.2)) + '</g>')
    # elementos ligeros e instalaciones
    s.append(f'<g id="{q("poliducto")}" opacity="0"><path d="M{FX(3.3):.0f},{FY(0.4):.0f} V{FY(2.45):.0f} H{FX(0.6):.0f} M{FX(3.3):.0f},{FY(2.45):.0f} H{FX(5.6):.0f}" '
             f'stroke="#f97316" stroke-width="10" fill="none" stroke-dasharray="22 12"/><rect x="{FX(3.3) - 24:.0f}" y="{FY(0.4) - 20:.0f}" width="48" height="48" '
             f'fill="#f97316" stroke="{TINTA}" stroke-width="4"/></g>')
    s.append(f'<g id="{q("luces")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},{FY(2.45):.0f} l-44,{1.5 * FK:.0f} h88 Z" fill="#fde68a" opacity=".55"/><rect x="{FX(m) - 14:.0f}" y="{FY(2.45) - 12:.0f}" '
        f'width="28" height="16" fill="{TINTA}"/>' for m in (0.6, 2.25, 5.0)) + '</g>')
    s.append(f'<g id="{q("andamio")}" opacity="0"><path d="M{FX(0.1):.0f},1000 V{FY(2.6):.0f} M{FX(2.9):.0f},1000 V{FY(2.6):.0f} M{FX(0.1):.0f},{FY(1.3):.0f} '
             f'H{FX(2.9):.0f} M{FX(0.1):.0f},{FY(2.6):.0f} H{FX(2.9):.0f} M{FX(0.1):.0f},1000 L{FX(2.9):.0f},{FY(1.3):.0f} M{FX(0.1):.0f},{FY(1.3):.0f} '
             f'L{FX(2.9):.0f},{FY(2.6):.0f}" stroke="#2563eb" stroke-width="12" fill="none"/><rect x="{FX(0.05):.0f}" y="{FY(1.3) - 16:.0f}" '
             f'width="{2.9 * FK:.0f}" height="18" fill="#a16207" stroke="{TINTA}" stroke-width="4"/></g>')
    s.append(f'<g id="{q("pergola")}" opacity="0">{_rect(FX(3.65), FY(2.45), 0.14 * FK, 2.45 * FK, "#7c4a1e")}{_rect(FX(5.75), FY(2.45), 0.14 * FK, 2.45 * FK, "#7c4a1e")}'
             f'{_rect(FX(3.5), FY(2.6), 2.55 * FK, 0.16 * FK, "#8f5a2a")}' + "".join(
                 f'<rect x="{FX(3.6 + 0.3 * j):.0f}" y="{FY(2.75):.0f}" width="16" height="{0.15 * FK:.0f}" fill="#8f5a2a" stroke="{TINTA}" stroke-width="3"/>' for j in range(8)) + '</g>')
    s.append(f'<g id="{q("jardinera")}" opacity="0">{_rect(FX(1.4), FY(0.45), 1.7 * FK, 0.45 * FK, "#9ca3af")}' + "".join(
        f'<circle cx="{FX(1.6 + 0.32 * j):.0f}" cy="{FY(0.5):.0f}" r="26" fill="#4d7c0f" stroke="#14532d" stroke-width="3"/>' for j in range(5)) + '</g>')
    s.append(f'<g id="{q("plantas")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},1000 l-40,-66 l36,44 l-2,-86 l14,86 l32,-64 l-24,86 Z" fill="#4d7c5a" stroke="#14532d" stroke-width="3"/>' for m in (0.15, 1.35, 3.35)) + '</g>')
    s.append(f'<g id="{q("macetas")}" opacity="0">' + "".join(
        f'<path d="M{FX(m) - 34:.0f},940 h68 l-12,60 h-44 Z" fill="#c0612b" stroke="#6b2a12" stroke-width="3"/><circle cx="{FX(m):.0f}" cy="912" r="38" fill="#4d7c5a"/>'
        for m in (0.15, 1.38, 3.3)) + '</g>')
    s.extend(_fach_ventana(P, props))
    s.extend(_fach_celosia(P, props))
    s.extend(_fach_remates(P, props))
    s.extend(_fach_c11(P, props))
    s.extend(_fach_c12(P, props))
    # banqueta, calle y límite de propiedad
    s.append(f'<rect x="-1200" y="1000" width="3480" height="60" fill="#a3a8b0" stroke="{TINTA}" stroke-width="5"/>'
             f'<rect x="-1200" y="1060" width="3480" height="3000" fill="#3d4450"/>'
             + "".join(f'<path d="M{-1100 + 260 * k},1300 H{-960 + 260 * k}" stroke="#fde68a" stroke-width="12"/>' for k in range(14))
             + f'<text x="540" y="1042" fill="{TINTA}" font-family="{FUENTE}" font-weight="900" font-size="24" text-anchor="middle">BANQUETA</text>')
    s.append(f'<g id="{q("limite")}" opacity="0"><path d="M-300,1000 H1380" stroke="{ROJO}" stroke-width="8" stroke-dasharray="22 14"/>'
             f'<path d="M40,1000 V{FY(3.4):.0f} M1040,1000 V{FY(3.4):.0f}" stroke="{ROJO}" stroke-width="8" stroke-dasharray="22 14"/></g>')
    s.append(f'<g id="{q("no_tocar")}" opacity="0"><rect x="-500" y="{FY(3.3):.0f}" width="540" height="{3.3 * FK + 60:.0f}" fill="{ROJO}" opacity=".28"/>'
             f'<rect x="{FX(6):.0f}" y="{FY(3.3):.0f}" width="600" height="{3.3 * FK + 60:.0f}" fill="{ROJO}" opacity=".28"/>'
             f'<rect x="-1200" y="1000" width="3480" height="60" fill="{ROJO}" opacity=".35"/></g>')
    s.append(f'<g id="{q("dinero")}" opacity="0"><text x="540" y="760" fill="{VERDE}" stroke="{TINTA}" stroke-width="8" paint-order="stroke" '
             f'font-family="{FUENTE}" font-weight="900" font-size="150" text-anchor="middle">$$$</text></g>')
    s.append(f'<g id="{q("tache")}" opacity="0"><path d="M440,560 L640,760 M640,560 L440,760" stroke="{ROJO}" stroke-width="30" stroke-linecap="round"/></g>')
    s.append(f'<g id="{q("palomita")}" opacity="0"><path d="M430,660 L510,740 L660,560" stroke="{VERDE}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return f'<g id="{P}w2" transform="{_tr(props.get("vista", [540, 640, 1]), props.get("centro_y", 640))}">' + "".join(s) + "</g>"


# ======================================================================
# Mundo «acceso2d» (Fórmula C, accesos): corte lateral casa → patio/cochera → límite de propiedad → banqueta → calle.
# El desnivel entre el piso de la casa y la banqueta (props.desnivel, m) se resuelve SIEMPRE dentro del terreno (RW-09).
# Escalones que se construyen capa por capa (iguales o mal hechos), hilo de nivel y cotas, rampa peatonal que no cabe,
# rampa de cochera (toda la cochera en pendiente), rampa corta que hace raspar la defensa, y lo que invade la banqueta.
AK = 1000 / 7.5
def AX(m): return 170 + AK * m
def AY(h): return 950 - AK * h
MURO, LP, BQ, BH = 0.0, 5.0, 6.4, 0.15        # paramento de la casa, límite de propiedad, guarnición, altura de banqueta
OPCIONALES += ["descanso", "escalones", "esc_malos", "golpe", "nivel", "cota_d", "cota_esc", "rampa", "rampa_fuera", "esc_banqueta",
               "rampa_auto", "rampa_corta", "rampa_banq", "auto", "chispas", "piso_flojo", "cota_l", "jardinera_j", "grava_j", "tierra_j", "plantas_j", "impermeable", "dren", "gotea", "agua_j", "humedad", "salitre", "cota_j",
               "excav", "plantilla", "calzas", "parrilla", "parrilla_suelo", "oxido", "zapata", "columna_arm", "columna", "zap_chica",
               "grieta", "grieta_z", "grieta_suelo", "curado", "cota_rec", "viga", "losa_cochera", "espera", "cota_espera", "cuarto", "cuarto_hecho", "cargas",
               "dala_casa", "castillo_casa", "block_hueco", "techo", "techo_fuera", "agua_techo", "agua_banq", "poste", "dado_t", "poste_firme",
               "anclas_ok", "anclas_mal", "techo_caido", "golpe_auto", "cargas_t", "cota_peso", "cimiento_casa", "cala", "cota_cim", "losa_perfora",
               "flecha_losa", "grietas_casa", "piso_arriba", "piso_arriba_hecho", "cargas_casa", "dictamen", "refuerzo"]
CONCRETO, CONC_OSC = "#d4d4d8", "#a1a1aa"


def _acc_geo(props):
    D = props.get("desnivel", 0.56); H = BH + D
    n = props.get("n_esc") or max(1, round(D / 0.17))
    return D, H, n, props.get("huella", 0.30), MURO + props.get("descanso", 1.0)


def _capas(props, malos=False):
    """Escalones como capas apiladas, de la más baja a la más alta (la última es el descanso). (x_fin, h_base, h_tope, peralte)"""
    D, H, n, hu, xd = _acc_geo(props)
    r = props.get("malos", [D / 3] * 3) if malos else [D / n] * n
    niv = [H]
    for x in r:
        niv.append(niv[-1] - x)
    return [(xd + i * hu, niv[i + 1], niv[i], r[i]) for i in reversed(range(len(r)))]


def _capa_rect(x1, h0, h1, fill, extra=""):
    return _rect(AX(MURO), AY(h1), (x1 - MURO) * AK, (h1 - h0) * AK, fill, extra)


def _cota(x0, y0, x1, y1, txt, tx, ty, col=ROJO, tam=40, anchor="middle"):
    return (f'<path d="M{x0:.0f},{y0:.0f} L{x1:.0f},{y1:.0f}" stroke="{col}" stroke-width="6"/>'
            f'<circle cx="{x0:.0f}" cy="{y0:.0f}" r="9" fill="{col}"/><circle cx="{x1:.0f}" cy="{y1:.0f}" r="9" fill="{col}"/>'
            f'<text x="{tx:.0f}" y="{ty:.0f}" fill="{col}" stroke="#fff" stroke-width="8" paint-order="stroke" font-family="{FUENTE}" '
            f'font-weight="900" font-size="{tam}" text-anchor="{anchor}">{escape(txt)}</text>')


def _auto(fx):
    """Auto de lado, de frente hacia la casa (izquierda); fx = defensa delantera (m). Llantas sobre la banqueta."""
    b = BH
    cuerpo = (f'M{AX(fx):.0f},{AY(b + 0.24):.0f} L{AX(fx):.0f},{AY(b + 0.72):.0f} L{AX(fx + 1.15):.0f},{AY(b + 0.86):.0f} '
              f'L{AX(fx + 1.75):.0f},{AY(b + 1.38):.0f} L{AX(fx + 3.4):.0f},{AY(b + 1.38):.0f} L{AX(fx + 4.0):.0f},{AY(b + 0.9):.0f} '
              f'L{AX(fx + 4.35):.0f},{AY(b + 0.8):.0f} L{AX(fx + 4.35):.0f},{AY(b + 0.24):.0f} Z')
    vid = (f'M{AX(fx + 1.35):.0f},{AY(b + 0.9):.0f} L{AX(fx + 1.85):.0f},{AY(b + 1.3):.0f} L{AX(fx + 2.55):.0f},{AY(b + 1.3):.0f} '
           f'L{AX(fx + 2.55):.0f},{AY(b + 0.9):.0f} Z M{AX(fx + 2.68):.0f},{AY(b + 0.9):.0f} L{AX(fx + 2.68):.0f},{AY(b + 1.3):.0f} '
           f'L{AX(fx + 3.3):.0f},{AY(b + 1.3):.0f} L{AX(fx + 3.75):.0f},{AY(b + 0.9):.0f} Z')
    ll = "".join(f'<circle cx="{AX(fx + m):.0f}" cy="{AY(b + 0.31):.0f}" r="{0.31 * AK:.0f}" fill="#1f2937" stroke="{TINTA}" stroke-width="5"/>'
                 f'<circle cx="{AX(fx + m):.0f}" cy="{AY(b + 0.31):.0f}" r="{0.15 * AK:.0f}" fill="#9ca3af"/>' for m in (0.85, 3.45))
    return (f'<g><path d="{cuerpo}" fill="#dc2626" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="{vid}" fill="#bae6fd" stroke="{TINTA}" stroke-width="4"/>'
            f'<rect x="{AX(fx) - 6:.0f}" y="{AY(b + 0.42):.0f}" width="26" height="22" fill="#fde047" stroke="{TINTA}" stroke-width="3"/>{ll}</g>')


def acceso2d_svg(P, props):
    q = lambda i: f'{P}{i}'
    D, H, n, hu, xd = _acc_geo(props)
    s = [f'<defs><linearGradient id="{P}cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa3e8"/><stop offset="1" stop-color="#cdeafc"/></linearGradient>'
         f'<clipPath id="{P}fuera"><rect x="{AX(LP):.0f}" y="-1200" width="3000" height="4000"/></clipPath>'
         f'<pattern id="{P}tierra" patternUnits="userSpaceOnUse" width="70" height="70"><rect width="70" height="70" fill="#8b6a45"/>'
         f'<circle cx="16" cy="20" r="5" fill="#6f5233"/><circle cx="50" cy="48" r="4" fill="#6f5233"/></pattern>'
         f'<pattern id="{P}rojo" patternUnits="userSpaceOnUse" width="28" height="28"><rect width="28" height="28" fill="#fecaca"/>'
         f'<path d="M0,28 L28,0" stroke="{ROJO}" stroke-width="6"/></pattern></defs>']
    s.append(f'<rect x="-1200" y="-1200" width="3480" height="4320" fill="url(#{P}cielo)"/>')
    s.append(f'<circle cx="900" cy="170" r="80" fill="#fde047"/><circle cx="900" cy="170" r="110" fill="#fde047" opacity=".25"/>')
    for cx, cy, rx in ((260, 200, 150), (640, 130, 120), (980, 330, 110)):
        s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * 0.38:.0f}" fill="#fff" opacity=".85"/>')
    # terreno, calle y banqueta
    s.append(f'<rect x="-1200" y="{AY(BH):.0f}" width="3480" height="3000" fill="url(#{P}tierra)"/>')
    s.append(f'<rect x="{AX(BQ):.0f}" y="{AY(0):.0f}" width="2400" height="{0.3 * AK:.0f}" fill="#3d4450" stroke="{TINTA}" stroke-width="5"/>'
             f'<rect x="{AX(BQ):.0f}" y="{AY(BH):.0f}" width="2400" height="{BH * AK - 2:.0f}" fill="#cdeafc"/>'
             f'<text x="{AX(BQ + 0.75):.0f}" y="{AY(-0.2):.0f}" fill="#fde68a" font-family="{FUENTE}" font-weight="900" font-size="30" text-anchor="middle">CALLE</text>')
    s.append(_rect(AX(LP), AY(BH), (BQ - LP) * AK, 0.14 * AK, "#b8bcc4") + _rect(AX(BQ) - 14, AY(BH), 18, BH * AK, "#9ca3af")
             + f'<text x="{AX((LP + BQ) / 2):.0f}" y="{AY(BH) + 0.1 * AK:.0f}" fill="{TINTA}" font-family="{FUENTE}" font-weight="900" font-size="24" text-anchor="middle">BANQUETA</text>')
    # patio / cochera (firme al nivel de banqueta) y casa
    s.append(_rect(AX(MURO), AY(BH), (LP - MURO) * AK, 0.12 * AK, CONC_OSC)
             + (f'<text x="{AX((MURO + LP) / 2):.0f}" y="{AY(BH) + 0.95 * AK:.0f}" fill="#fff" font-family="{FUENTE}" font-weight="900" font-size="30" '
                f'text-anchor="middle">TU TERRENO</text>' if props.get("rotulo", True) else ""))
    s.append(_rect(AX(-3), AY(H), (MURO + 3) * AK, (H - BH + 0.4) * AK, CONCRETO))                       # firme de la casa sobre relleno
    s.append(_rect(AX(-3), AY(H + 2.7), (MURO + 3) * AK, 2.7 * AK, "#f8fafc")                                # la casa (muro)
             + ((_rect(AX(MURO - 1.05), AY(H + 2.1), 0.9 * AK, 2.1 * AK, "#7c4a1e")                        # puerta
                 + f'<circle cx="{AX(MURO - 0.27):.0f}" cy="{AY(H + 1.05):.0f}" r="7" fill="{AMAR}"/>') if props.get("puerta", True) else "")
             + _rect(AX(-2.6), AY(H + 2.2), 1.2 * AK, 1.0 * AK, "#7dd3fc", 'style="stroke:#111827;stroke-width:8"')   # ventana
             + _rect(AX(-3), AY(H + 2.85), (MURO + 3.3) * AK, 0.15 * AK, "#9ca3af")                        # losa con alero
             + _rect(AX(-3), AY(H + 3.15), (MURO + 3.3) * AK, 0.3 * AK, "#cbd5e1")                         # pretil
             + f'<text x="{AX(-2.0):.0f}" y="{AY(H + 0.6):.0f}" fill="#64748b" font-family="{FUENTE}" font-weight="900" font-size="30" text-anchor="middle">CASA</text>')
    s.append(f'<path d="M{AX(LP):.0f},{AY(-0.35):.0f} V{AY(H + 3.3):.0f}" stroke="{ROJO}" stroke-width="7" stroke-dasharray="20 12"/>'
             f'<text x="{AX(LP) - 10:.0f}" y="{AY(props.get("lp_txt_h", H + 3.4)):.0f}" fill="{ROJO}" stroke="#fff" stroke-width="7" paint-order="stroke" font-family="{FUENTE}" '
             f'font-weight="900" font-size="28" text-anchor="end">LÍMITE DE PROPIEDAD</text>')
    s.extend(_acc_fondo(P, props, H))
    # escalones (capas: esc_0 la más baja … la última es el descanso) y escalones mal hechos
    capas = _capas(props)
    s.append(f'<g id="{q("descanso")}" opacity="0">{_capa_rect(xd, BH, H, CONCRETO)}</g>')
    s.append(f'<g id="{q("escalones")}" opacity="0">' + "".join(
        f'<g id="{q(f"escalones_{k}")}">{_capa_rect(x1, h0, h1, CONCRETO)}</g>' for k, (x1, h0, h1, r) in enumerate(capas)) + '</g>')
    malos = _capas(props, True); rmax = max(c[3] for c in malos)
    s.append(f'<g id="{q("esc_malos")}" opacity="0">' + "".join(
        f'<g id="{q(f"esc_malos_{k}")}">{_capa_rect(x1, h0, h1, "#fca5a5" if r == rmax else CONCRETO)}</g>' for k, (x1, h0, h1, r) in enumerate(malos)) + '</g>')
    gx, gh = next((c[0], c[2]) for c in malos if c[3] == rmax)
    s.append(f'<g id="{q("golpe")}" opacity="0"><path d="M{AX(gx):.0f},{AY(gh) - 70:.0f} l18,44 l46,-10 l-30,36 l30,36 l-46,-8 l-18,44 l-18,-44 l-46,8 l30,-36 l-30,-36 l46,10 Z" '
             f'fill="{AMAR}" stroke="{ROJO}" stroke-width="6" transform="translate(0 0)"/>'
             f'{_cota(AX(gx) + 30, AY(gh), AX(gx) + 30, AY(gh - rmax), f"{rmax * 100:.0f} cm", AX(gx) + 50, AY(gh - rmax / 2) + 14, ROJO, 38, "start")}</g>')
    # hilo de nivel y cota del desnivel
    xc = LP - 0.25
    s.append(f'<g id="{q("nivel")}" opacity="0"><path d="M{AX(MURO):.0f},{AY(H):.0f} H{AX(xc):.0f}" stroke="#2563eb" stroke-width="5" stroke-dasharray="16 10"/>'
             f'<rect x="{AX(xc) - 10:.0f}" y="{AY(H) - 16:.0f}" width="70" height="26" rx="6" fill="#facc15" stroke="{TINTA}" stroke-width="4"/></g>')
    s.append(f'<g id="{q("cota_d")}" opacity="0">{_cota(AX(xc), AY(H), AX(xc), AY(BH), props.get("cota_txt", f"{D * 100:.0f} cm"), AX(xc) - 22, AY((H + BH) / 2) + 15, ROJO, 46, "end")}</g>')
    x1, h0, h1, r = capas[0]; xn = capas[1][0] if len(capas) > 1 else xd
    s.append(f'<g id="{q("cota_esc")}" opacity="0">'
             f'{_cota(AX(x1) + 22, AY(h1), AX(x1) + 22, AY(h0), f"{r * 100:.1f}".rstrip("0").rstrip(".") + " cm", AX(x1) + 40, AY((h0 + h1) / 2) + 14, "#2563eb", 36, "start")}'
             f'{_cota(AX(xn), AY(h1) - 26, AX(x1), AY(h1) - 26, f"{hu * 100:.0f} cm", AX((xn + x1) / 2), AY(h1) - 44, "#2563eb", 36)}</g>')
    # rampa peatonal (no cabe: se sale del terreno) y escalones sobre la banqueta
    L = D / props.get("rampa_pend", 0.08)
    rp = f'M{AX(xd):.0f},{AY(H):.0f} L{AX(xd + L):.0f},{AY(BH):.0f} L{AX(xd):.0f},{AY(BH):.0f} Z'
    s.append(f'<g id="{q("rampa")}" opacity="0"><path d="{rp}" fill="{CONCRETO}" stroke="{TINTA}" stroke-width="5"/></g>')
    s.append(f'<g id="{q("rampa_fuera")}" opacity="0"><path d="{rp}" fill="url(#{P}rojo)" stroke="{ROJO}" stroke-width="6" clip-path="url(#{P}fuera)"/></g>')
    rb = D / n; capas_b = ""
    for j in range(1, n):                                  # escalones que bajan del límite hacia la calle, sobre la banqueta
        h1 = H - j * rb; h0 = BH if j == n - 1 else H - (j + 1) * rb
        capas_b += _rect(AX(LP), AY(h1), j * hu * AK, (h1 - h0) * AK, f"url(#{P}rojo)", f"style='stroke:{ROJO};stroke-width:6'")
    s.append(f'<g id="{q("esc_banqueta")}" opacity="0">{capas_b}</g>')
    xl = props.get("cota_l_desde", MURO)
    s.append(f'<g id="{q("cota_l")}" opacity="0">{_cota(AX(xl), AY(BH) + 0.4 * AK, AX(LP), AY(BH) + 0.4 * AK, props.get("cota_l_txt", f"{LP - xl:.2f} m"), AX((xl + LP) / 2), AY(BH) + 0.4 * AK - 18, "#fde047", 44)}</g>')
    # cochera: toda la cochera en pendiente, rampa corta (raspa) y rampa sobre la banqueta
    s.append(f'<g id="{q("rampa_auto")}" opacity="0"><path d="M{AX(MURO):.0f},{AY(H):.0f} L{AX(LP):.0f},{AY(BH):.0f} L{AX(MURO):.0f},{AY(BH):.0f} Z" '
             f'fill="{CONCRETO}" stroke="{TINTA}" stroke-width="5"/></g>')
    lc = props.get("corta_l", 0.9)
    s.append(f'<g id="{q("rampa_corta")}" opacity="0"><path d="M{AX(MURO):.0f},{AY(H):.0f} L{AX(LP - lc):.0f},{AY(H):.0f} L{AX(LP):.0f},{AY(BH):.0f} '
             f'L{AX(MURO):.0f},{AY(BH):.0f} Z" fill="{CONCRETO}" stroke="{TINTA}" stroke-width="5"/></g>')
    s.append(f'<g id="{q("rampa_banq")}" opacity="0"><path d="M{AX(MURO):.0f},{AY(H):.0f} L{AX(LP):.0f},{AY(H):.0f} L{AX(LP):.0f},{AY(BH):.0f} L{AX(MURO):.0f},{AY(BH):.0f} Z" '
             f'fill="{CONCRETO}" stroke="{TINTA}" stroke-width="5"/><path d="M{AX(LP):.0f},{AY(H):.0f} L{AX(BQ - 0.05):.0f},{AY(BH):.0f} L{AX(LP):.0f},{AY(BH):.0f} Z" '
             f'fill="url(#{P}rojo)" stroke="{ROJO}" stroke-width="6"/></g>')
    fx = props.get("auto_x", LP - 0.6)
    s.append(f'<g id="{q("auto")}" opacity="0">{_auto(fx)}</g>')
    cx, cy = AX(fx + 0.08), AY(BH + 0.24)
    s.append(f'<g id="{q("chispas")}" opacity="0">' + "".join(
        f'<path d="M{cx:.0f},{cy:.0f} l{dx},{dy}" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
        for dx, dy, c in ((-60, -50, AMAR), (-80, 0, "#fb923c"), (-50, 40, AMAR), (20, -70, "#fb923c"), (-30, -80, AMAR))) + '</g>')
    s.append(f'<g id="{q("piso_flojo")}" opacity="0"><path d="M{AX(xd) - 4:.0f},{AY(H) - 6:.0f} h-90 M{AX(xd) + 40:.0f},{AY(H) + 4:.0f} l-30,26 l24,20 l-20,30" '
             f'stroke="{ROJO}" stroke-width="7" fill="none"/></g>')
    s.extend(_acc_jardin(P, props, H))
    s.extend(_acc_estructura(P, props, H))
    s.extend(_acc_techo(P, props, H))
    s.extend(_acc_casa(P, props, H))
    s.extend(_acc_c11(P, props, H))
    s.extend(_acc_c12(P, props, H))
    s.append(f'<g id="{q("no_tocar")}" opacity="0"><rect x="{AX(LP):.0f}" y="{AY(H + 3.3):.0f}" width="2400" height="{(H + 3.6) * AK:.0f}" fill="{ROJO}" opacity=".22"/></g>')
    s.append(f'<g id="{q("dinero")}" opacity="0"><text x="540" y="560" fill="{VERDE}" stroke="{TINTA}" stroke-width="8" paint-order="stroke" '
             f'font-family="{FUENTE}" font-weight="900" font-size="150" text-anchor="middle">$$$</text></g>')
    s.append(f'<g id="{q("tache")}" opacity="0"><path d="M440,380 L640,580 M640,380 L440,580" stroke="{ROJO}" stroke-width="30" stroke-linecap="round"/></g>')
    s.append(f'<g id="{q("palomita")}" opacity="0"><path d="M430,480 L510,560 L660,380" stroke="{VERDE}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    svg = "".join(s)
    if props.get("rotulos") is False:                       # C1.1: fuera rótulos decorativos que compiten con los subtítulos
        svg = re.sub(r'<text[^>]*>(CALLE|BANQUETA|CASA|TU TERRENO|LÍMITE DE PROPIEDAD|VIGA)</text>', "", svg)
    return f'<g id="{P}w2" transform="{_tr(props.get("vista", [540, 640, 1]), props.get("centro_y", 640))}">' + svg + "</g>"



def _grieta(P, ident, pts, ancho=7):
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    return (f'<path id="{P}{ident}" opacity="0" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="{d}" stroke="{TINTA}" '
            f'stroke-width="{ancho}" fill="none" stroke-linejoin="round"/>')


def _acc_jardin(P, props, H):
    """Jardinera pegada al muro de la casa, en corte: caja, impermeable, dren, grava, tierra, plantas; humedad y salitre en el muro."""
    q = lambda i: f'{P}{i}'
    x1, ht = 1.2, BH + 0.6                                   # ancho interior y borde superior de la jardinera
    s = []
    s.append(f'<g id="{q("humedad")}" opacity="0">' + "".join(
        f'<ellipse cx="{AX(m):.0f}" cy="{AY(h):.0f}" rx="{rx}" ry="{ry}" fill="#78716c" opacity=".5"/>'
        for m, h, rx, ry in ((-0.22, 0.62, 22, 34), (-0.5, 0.55, 18, 24), (-0.15, 0.95, 14, 18), (-0.8, 0.5, 16, 14))) + '</g>')
    s.append(f'<g id="{q("salitre")}" opacity="0">' + "".join(
        f'<circle cx="{AX(m):.0f}" cy="{AY(h):.0f}" r="{r}" fill="#fff"/>'
        for m, h, r in ((-0.25, 0.8, 4), (-0.5, 0.7, 3), (-0.15, 0.55, 3), (-0.8, 0.62, 3), (-0.3, 1.0, 2), (-1.0, 0.5, 3), (-0.6, 0.85, 2))) + '</g>')
    s.append(f'<g id="{q("impermeable")}" opacity="0"><rect x="{AX(-0.05):.0f}" y="{AY(ht + 0.05):.0f}" width="{0.06 * AK:.0f}" '
             f'height="{(ht + 0.05 - BH) * AK:.0f}" fill="#111827"/></g>')
    s.append(f'<g id="{q("jardinera_j")}" opacity="0">{_rect(AX(x1), AY(ht), 0.14 * AK, (ht - BH) * AK, "#9ca3af")}'
             f'<path d="M{AX(0):.0f},{AY(BH):.0f} H{AX(x1):.0f}" stroke="{TINTA}" stroke-width="6"/></g>')
    s.append(f'<g id="{q("grava_j")}" opacity="0"><rect x="{AX(0):.0f}" y="{AY(BH + 0.1):.0f}" width="{x1 * AK:.0f}" height="{0.1 * AK:.0f}" fill="#a8a29e"/>'
             + "".join(f'<circle cx="{AX(0.06 + 0.11 * k):.0f}" cy="{AY(BH + 0.05) + (k % 2) * 4:.0f}" r="5" fill="#78716c"/>' for k in range(11)) + '</g>')
    s.append(f'<g id="{q("tierra_j")}" opacity="0"><rect x="{AX(0):.0f}" y="{AY(BH + 0.5):.0f}" width="{x1 * AK:.0f}" height="{0.4 * AK:.0f}" fill="#5b3a1e"/></g>')
    s.append(f'<g id="{q("plantas_j")}" opacity="0">' + "".join(
        f'<path d="M{AX(m):.0f},{AY(BH + 0.5):.0f} l-34,-60 l30,40 l0,-80 l14,80 l30,-58 l-22,78 Z" fill="#4d7c5a" stroke="#14532d" stroke-width="3"/>'
        for m in (0.3, 0.78)) + f'<circle cx="{AX(1.02):.0f}" cy="{AY(BH + 0.58):.0f}" r="20" fill="#65a30d" stroke="#14532d" stroke-width="3"/></g>')
    s.append(f'<g id="{q("dren")}" opacity="0"><rect x="{AX(x1 - 0.1):.0f}" y="{AY(BH + 0.08):.0f}" width="{0.36 * AK:.0f}" height="{0.07 * AK:.0f}" '
             f'rx="4" fill="#f97316" stroke="{TINTA}" stroke-width="3"/></g>')
    s.append(f'<g id="{q("gotea")}" opacity="0">' + "".join(
        f'<path d="M{AX(x1 + 0.28) + 6 * k:.0f},{AY(BH + 0.03) + 14 * k:.0f} q-6,10 0,14 q6,-4 0,-14" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>' for k in range(3)) + '</g>')
    s.append(f'<g id="{q("agua_j")}" opacity="0">' + "".join(
        f'<path d="M{AX(0.45):.0f},{AY(h):.0f} H{AX(0.05):.0f} m20,-14 l-20,14 l20,14" stroke="{CYAN}" stroke-width="7" fill="none"/>' for h in (BH + 0.2, BH + 0.38)) + '</g>')
    s.append(f'<g id="{q("cota_j")}" opacity="0">'
             f'{_cota(AX(x1 + 0.3), AY(BH + 0.5), AX(x1 + 0.3), AY(BH + 0.1), "40 cm", AX(x1 + 0.38), AY(BH + 0.3) + 12, "#2563eb", 34, "start")}'
             f'{_cota(AX(x1 + 0.3), AY(BH + 0.1), AX(x1 + 0.3), AY(BH), "10", AX(x1 + 0.38), AY(BH + 0.03) + 10, "#78716c", 28, "start")}</g>')
    return s


def _acc_estructura(P, props, H):
    """Columna con su zapata aislada (en corte, bajo tierra), armado, losa de cochera, varillas de espera y el cuarto futuro."""
    q = lambda i: f'{P}{i}'
    XC = props.get("col_x", 4.4); CW = 0.3; cx = XC + CW / 2
    B = props.get("zap_b", 1.2); ZH = 0.25; ZB = BH - props.get("zap_df", 1.0)
    top = props.get("col_top", H + 2.7)
    LOSA = H + 2.7
    ACERO = "#b45309"
    s = []
    s.append(f'<g id="{q("excav")}" opacity="0"><rect x="{AX(cx - B / 2 - 0.12):.0f}" y="{AY(BH):.0f}" width="{(B + 0.24) * AK:.0f}" '
             f'height="{(BH - ZB + 0.05) * AK:.0f}" fill="#c4a27a" stroke="{TINTA}" stroke-width="4" stroke-dasharray="14 8"/></g>')
    s.append(f'<g id="{q("plantilla")}" opacity="0">{_rect(AX(cx - B / 2 - 0.05), AY(ZB), (B + 0.1) * AK, 0.05 * AK, "#9ca3af")}</g>')
    s.append(f'<g id="{q("zapata")}" opacity="0"><rect x="{AX(cx - B / 2):.0f}" y="{AY(ZB + ZH):.0f}" width="{B * AK:.0f}" height="{ZH * AK:.0f}" '
             f'fill="{CONCRETO}" fill-opacity=".8" stroke="{TINTA}" stroke-width="5"/><rect x="{AX(XC):.0f}" y="{AY(BH):.0f}" width="{CW * AK:.0f}" '
             f'height="{(BH - ZB - ZH) * AK:.0f}" fill="{CONCRETO}" fill-opacity=".8" stroke="{TINTA}" stroke-width="5"/></g>')
    s.append(f'<g id="{q("calzas")}" opacity="0">' + "".join(
        f'<rect x="{AX(m) - 9:.0f}" y="{AY(ZB + 0.05):.0f}" width="18" height="{0.05 * AK:.0f}" fill="#57534e"/>' for m in (cx - B / 2 + 0.15, cx, cx + B / 2 - 0.15)) + '</g>')

    def parrilla(y):
        return (f'<path d="M{AX(cx - B / 2 + 0.05):.0f},{AY(y):.0f} H{AX(cx + B / 2 - 0.05):.0f}" stroke="{ACERO}" stroke-width="6"/>'
                + "".join(f'<circle cx="{AX(cx - B / 2 + 0.1 + 0.15 * k):.0f}" cy="{AY(y) - 7:.0f}" r="6" fill="{ACERO}" stroke="{TINTA}" stroke-width="2"/>'
                          for k in range(int((B - 0.15) / 0.15) + 1)))
    s.append(f'<g id="{q("parrilla")}" opacity="0">{parrilla(ZB + 0.05)}</g>')
    s.append(f'<g id="{q("parrilla_suelo")}" opacity="0">{parrilla(ZB - 0.04)}</g>')
    s.append(f'<g id="{q("oxido")}" opacity="0">' + "".join(
        f'<circle cx="{AX(cx - B / 2 + 0.1 + 0.15 * k):.0f}" cy="{AY(ZB - 0.04) - 7:.0f}" r="16" fill="#c2410c" opacity=".55"/>'
        for k in range(int((B - 0.15) / 0.15) + 1)) + '</g>')
    s.append(f'<g id="{q("columna")}" opacity="0">{_rect(AX(XC), AY(top), CW * AK, (top - BH) * AK, CONCRETO)}</g>')
    estribos = "".join(f'<path d="M{AX(XC + 0.04):.0f},{AY(h):.0f} H{AX(XC + CW - 0.04):.0f}" stroke="{ACERO}" stroke-width="4"/>'
                       for h in [ZB + ZH + 0.1 + 0.2 * k for k in range(int((top - ZB - ZH) / 0.2))])
    s.append(f'<g id="{q("columna_arm")}" opacity="0"><path d="M{AX(XC + 0.05):.0f},{AY(ZB + 0.05):.0f} V{AY(top):.0f} M{AX(XC + CW - 0.05):.0f},{AY(ZB + 0.05):.0f} '
             f'V{AY(top):.0f} M{AX(XC + 0.05):.0f},{AY(ZB + 0.05):.0f} h-30 M{AX(XC + CW - 0.05):.0f},{AY(ZB + 0.05):.0f} h30" stroke="{ACERO}" stroke-width="6" fill="none"/>{estribos}</g>')
    s.append(f'<g id="{q("cota_rec")}" opacity="0">{_cota(AX(cx + B / 2 + 0.12), AY(ZB + 0.05), AX(cx + B / 2 + 0.12), AY(ZB), "5 cm", AX(cx + B / 2 + 0.2), AY(ZB) + 6, "#2563eb", 30, "start")}</g>')
    s.append(f'<g id="{q("curado")}" opacity="0"><rect x="{AX(cx - B / 2):.0f}" y="{AY(ZB + ZH) - 6:.0f}" width="{B * AK:.0f}" height="10" fill="{CYAN}" opacity=".8"/>' + "".join(
        f'<path d="M{AX(cx - B / 2 + 0.15 + 0.3 * k):.0f},{AY(ZB + ZH + 0.35):.0f} q-8,14 0,20 q8,-6 0,-20" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>' for k in range(4)) + '</g>')
    # zapata chica (el error): poca base y poca profundidad, con su dado corto
    bc, zc = 0.5, BH - 0.45
    s.append(f'<g id="{q("zap_chica")}" opacity="0"><rect x="{AX(cx - bc / 2):.0f}" y="{AY(zc + 0.2):.0f}" width="{bc * AK:.0f}" height="{0.2 * AK:.0f}" '
             f'fill="#fca5a5" stroke="{ROJO}" stroke-width="5"/>{_rect(AX(XC), AY(BH), CW * AK, (BH - zc - 0.2) * AK, "#fca5a5")}</g>')
    s.append(_grieta(P, "grieta", [(AX(XC + 0.08), AY(top - 0.3)), (AX(XC + 0.2), AY(top - 0.8)), (AX(XC + 0.1), AY(top - 1.3)), (AX(XC + 0.22), AY(top - 1.9))]))
    s.append(_grieta(P, "grieta_z", [(AX(cx - 0.2), AY(ZB)), (AX(cx - 0.1), AY(ZB + 0.12)), (AX(cx - 0.25), AY(ZB + 0.25))], 6))
    s.append(_grieta(P, "grieta_suelo", [(AX(cx - 0.6), AY(BH)), (AX(cx - 0.45), AY(BH - 0.15)), (AX(cx - 0.55), AY(BH - 0.3)), (AX(cx + 0.5), AY(BH)),
                                         (AX(cx + 0.62), AY(BH - 0.18))], 5))
    # cochera: losa, varillas de espera, cuarto futuro y cargas
    VP = 0.4                                                  # peralte de la viga
    def _viga(base, ident):
        return (f'<g id="{q(ident)}" opacity="0">{_rect(AX(MURO), AY(base), (XC + CW + 0.2 - MURO) * AK, VP * AK, "#cbd5e1")}'
                f'<text x="{AX((MURO + XC) / 2):.0f}" y="{AY(base - VP / 2) + 12:.0f}" fill="#475569" font-family="{FUENTE}" font-weight="900" '
                f'font-size="34" text-anchor="middle">VIGA</text></g>')
    s.append(_viga(LOSA, "viga"))
    s.append(f'<g id="{q("losa_cochera")}" opacity="0">{_rect(AX(MURO), AY(LOSA + 0.15), (XC + CW + 0.2 - MURO) * AK, 0.15 * AK, "#9ca3af")}</g>')
    s.append(f'<g id="{q("espera")}" opacity="0"><path d="M{AX(XC + 0.05):.0f},{AY(LOSA + 0.15):.0f} V{AY(LOSA + 0.7):.0f} M{AX(XC + CW - 0.05):.0f},{AY(LOSA + 0.15):.0f} '
             f'V{AY(LOSA + 0.7):.0f}" stroke="{ACERO}" stroke-width="7"/></g>')
    s.append(f'<g id="{q("cota_espera")}" opacity="0">{_cota(AX(XC + CW + 0.15), AY(LOSA + 0.7), AX(XC + CW + 0.15), AY(LOSA + 0.15), "≈ 50 cm", AX(XC + CW + 0.25), AY(LOSA + 0.42) + 12, ROJO, 34, "start")}</g>')
    s.append(f'<g id="{q("cuarto")}" opacity="0"><rect x="{AX(MURO):.0f}" y="{AY(LOSA + 2.75):.0f}" width="{(XC + CW - MURO) * AK:.0f}" height="{2.6 * AK:.0f}" '
             f'fill="#eef2f7" fill-opacity=".9" stroke="#2563eb" stroke-width="6" stroke-dasharray="20 12"/><text x="{AX((MURO + XC) / 2):.0f}" y="{AY(LOSA + 1.5):.0f}" '
             f'fill="#2563eb" font-family="{FUENTE}" font-weight="900" font-size="40" text-anchor="middle">CUARTO FUTURO</text></g>')
    ven = _rect(AX(1.6), AY(LOSA + 2.0), 1.4 * AK, 1.0 * AK, "#7dd3fc", 'style="stroke:#111827;stroke-width:8"')
    s.append(f'<g id="{q("cuarto_hecho")}" opacity="0">{_rect(AX(MURO), AY(LOSA + 2.75), (XC + CW - MURO) * AK, 2.6 * AK, "#f1f5f9")}{ven}'
             f'{_rect(AX(XC), AY(LOSA + 2.75 - VP), CW * AK, (2.6 - VP) * AK, CONCRETO)}'
             f'{_rect(AX(MURO), AY(LOSA + 2.75), (XC + CW + 0.2 - MURO) * AK, VP * AK, "#cbd5e1")}'
             f'{_rect(AX(MURO), AY(LOSA + 2.9), (XC + CW + 0.2 - MURO) * AK, 0.15 * AK, "#9ca3af")}</g>')
    flecha = lambda x, y0, y1: (f'<path d="M{x:.0f},{y0:.0f} V{y1:.0f}" stroke="{ROJO}" stroke-width="10"/>'
                                f'<path d="M{x - 22:.0f},{y1 - 26:.0f} L{x:.0f},{y1:.0f} L{x + 22:.0f},{y1 - 26:.0f}" stroke="{ROJO}" stroke-width="10" fill="none"/>')
    s.append(f'<g id="{q("cargas")}" opacity="0">{flecha(AX(cx), AY(LOSA + 2.2), AY(LOSA + 0.3))}{flecha(AX(cx) + 60, AY(LOSA - 0.3), AY(BH + 0.3))}'
             f'{flecha(AX(cx - B / 2 + 0.1), AY(ZB - 0.05), AY(ZB - 0.4))}{flecha(AX(cx + B / 2 - 0.1), AY(ZB - 0.05), AY(ZB - 0.4))}</g>')
    return s



def _flecha(x, y0, y1, col=ROJO, w=10):
    d = 1 if y1 > y0 else -1
    return (f'<path d="M{x:.0f},{y0:.0f} V{y1:.0f}" stroke="{col}" stroke-width="{w}"/>'
            f'<path d="M{x - 22:.0f},{y1 - 26 * d:.0f} L{x:.0f},{y1:.0f} L{x + 22:.0f},{y1 - 26 * d:.0f}" stroke="{col}" stroke-width="{w}" fill="none"/>')


def _flecha_h(y, x0, x1, col=ROJO, w=10):
    d = 1 if x1 > x0 else -1
    return (f'<path d="M{x0:.0f},{y:.0f} H{x1:.0f}" stroke="{col}" stroke-width="{w}"/>'
            f'<path d="M{x1 - 26 * d:.0f},{y - 22:.0f} L{x1:.0f},{y:.0f} L{x1 - 26 * d:.0f},{y + 22:.0f}" stroke="{col}" stroke-width="{w}" fill="none"/>')


def _rotulo(x, y, txt, col="#475569", tam=30):
    borde = TINTA if col.lower() in ("#fff", "#ffffff") else "#fff"
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{col}" stroke="{borde}" stroke-width="7" paint-order="stroke" font-family="{FUENTE}" '
            f'font-weight="900" font-size="{tam}" text-anchor="middle">{escape(txt)}</text>')


def _grietas(P, ident, trazos, ancho=7):
    d = "".join(f'<path pathLength="1" d="M' + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '"/>' for pts in trazos)
    return (f'<g id="{P}{ident}" opacity="0" stroke-dasharray="1" stroke-dashoffset="1" stroke="{TINTA}" stroke-width="{ancho}" fill="none" '
            f'stroke-linejoin="round" stroke-linecap="round">{d}</g>')


def _acc_techo(P, props, H):
    """Techumbre pesada sobre la cochera: viga de acero del muro de la casa al poste, losacero encima; dala y castillo de la
    casa, block hueco; anclas bien (en la dala) y mal (taquetes en el block); poste con dado y zapata o sobre el firme;
    agua que cae dentro del terreno o sobre la banqueta; techumbre caída sobre el auto."""
    q = lambda i: f'{P}{i}'
    XP = LP - 0.35; h0, h1 = H + 2.3, H + 2.15            # fondo de la viga en el muro y en el poste
    ACERO = "#334155"
    s = []
    s.append(f'<g id="{q("block_hueco")}" opacity="0">' + "".join(
        f'<rect x="{AX(-0.6 + 0.2 * i):.0f}" y="{AY(H + 1.35 + 0.2 * j):.0f}" width="{0.2 * AK:.0f}" height="{0.2 * AK:.0f}" fill="#e5e7eb" stroke="#6b7280" stroke-width="3"/>'
        f'<rect x="{AX(-0.6 + 0.2 * i) + 7:.0f}" y="{AY(H + 1.35 + 0.2 * j) + 7:.0f}" width="{0.2 * AK - 14:.0f}" height="{0.2 * AK - 14:.0f}" fill="#4b5563"/>'
        for i in range(3) for j in range(5)) + '</g>')
    s.append(f'<g id="{q("castillo_casa")}" opacity="0">{_rect(AX(-0.18), AY(H + 2.45), 0.18 * AK, 2.45 * AK, CONCRETO)}'
             f'{_rotulo(AX(-0.09) - 34, AY(H + 0.9), "CASTILLO", "#475569", 24)}</g>')
    s.append(f'<g id="{q("dala_casa")}" opacity="0">{_rect(AX(-3), AY(H + 2.7), 3 * AK, 0.25 * AK, CONCRETO)}'
             f'{_rotulo(AX(-1.6), AY(H + 2.52), "DALA", "#475569", 28)}</g>')
    viga = (f'<path d="M{AX(MURO):.0f},{AY(h0 + 0.18):.0f} L{AX(LP - 0.2):.0f},{AY(h1 + 0.18):.0f} L{AX(LP - 0.2):.0f},{AY(h1):.0f} '
            f'L{AX(MURO):.0f},{AY(h0):.0f} Z" fill="{ACERO}" stroke="{TINTA}" stroke-width="5"/>'
            f'<path d="M{AX(MURO):.0f},{AY(h0 + 0.3):.0f} L{AX(LP - 0.2):.0f},{AY(h1 + 0.3):.0f} L{AX(LP - 0.2):.0f},{AY(h1 + 0.18):.0f} '
            f'L{AX(MURO):.0f},{AY(h0 + 0.18):.0f} Z" fill="#9ca3af" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<g id="{q("techo")}" opacity="0">{viga}{_rotulo(AX(2.4), AY(h0 + 0.45), "TECHUMBRE DE LOSACERO", "#334155", 30)}</g>')
    s.append(f'<g id="{q("techo_fuera")}" opacity="0"><path d="M{AX(LP - 0.2):.0f},{AY(h1 + 0.3):.0f} L{AX(LP + 0.7):.0f},{AY(h1 + 0.27):.0f} '
             f'L{AX(LP + 0.7):.0f},{AY(h1 + 0.15):.0f} L{AX(LP - 0.2):.0f},{AY(h1 + 0.18):.0f} Z" fill="url(#{P}rojo)" stroke="{ROJO}" stroke-width="6"/></g>')
    gotas = lambda x0, col: "".join(
        f'<path d="M{AX(x0) + 22 * k:.0f},{AY(h1 + 0.05) + 70 * k:.0f} q-9,15 0,21 q9,-6 0,-21" fill="{col}" stroke="#0369a1" stroke-width="2"/>' for k in range(4))
    s.append(f'<g id="{q("agua_techo")}" opacity="0">{gotas(LP - 0.45, CYAN)}</g>')
    s.append(f'<g id="{q("agua_banq")}" opacity="0">{gotas(LP + 0.55, ROJO)}</g>')
    s.append(f'<g id="{q("poste")}" opacity="0">{_rect(AX(XP - 0.06), AY(h1), 0.12 * AK, (h1 - BH - 0.3) * AK, ACERO)}</g>')
    s.append(f'<g id="{q("dado_t")}" opacity="0">{_rect(AX(XP - 0.4), AY(BH - 0.5), 0.8 * AK, 0.25 * AK, CONCRETO)}'
             f'{_rect(AX(XP - 0.16), AY(BH + 0.3), 0.32 * AK, 0.55 * AK, CONCRETO)}{_rotulo(AX(XP), AY(BH - 0.75), "DADO + ZAPATA", "#fff", 26)}</g>')
    s.append(f'<g id="{q("poste_firme")}" opacity="0">{_rect(AX(XP - 0.06), AY(h1), 0.12 * AK, (h1 - BH) * AK, ACERO)}'
             f'{_rect(AX(XP - 0.15), AY(BH + 0.03), 0.3 * AK, 0.03 * AK, ROJO)}</g>')
    s.append(f'<g id="{q("anclas_ok")}" opacity="0">{_rect(AX(0), AY(H + 2.66), 0.05 * AK, 0.42 * AK, "#64748b")}'
             f'<path d="M{AX(-0.3):.0f},{AY(H + 2.56):.0f} H{AX(0.08):.0f} M{AX(-0.3):.0f},{AY(H + 2.36):.0f} H{AX(0.08):.0f}" stroke="{VERDE}" stroke-width="9"/></g>')
    s.append(f'<g id="{q("anclas_mal")}" opacity="0">{_rect(AX(0), AY(H + 2.3), 0.05 * AK, 0.5 * AK, "#64748b")}'
             f'<path d="M{AX(-0.12):.0f},{AY(H + 2.2):.0f} H{AX(0.08):.0f} M{AX(-0.12):.0f},{AY(H + 1.92):.0f} H{AX(0.08):.0f}" stroke="{ROJO}" stroke-width="9"/>'
             f'{_rotulo(AX(0.75), AY(H + 1.95), "TAQUETES", ROJO, 28)}</g>')
    ca = (f'<path d="M{AX(0.05):.0f},{AY(H + 1.75):.0f} L{AX(LP - 0.3):.0f},{AY(BH + 1.1):.0f} L{AX(LP - 0.3):.0f},{AY(BH + 0.8):.0f} '
          f'L{AX(0.05):.0f},{AY(H + 1.45):.0f} Z" fill="{ACERO}" stroke="{TINTA}" stroke-width="5"/>'
          f'<path d="M{AX(0.05):.0f},{AY(H + 1.95):.0f} L{AX(LP - 0.3):.0f},{AY(BH + 1.3):.0f} L{AX(LP - 0.3):.0f},{AY(BH + 1.1):.0f} '
          f'L{AX(0.05):.0f},{AY(H + 1.75):.0f} Z" fill="#9ca3af" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<g id="{q("techo_caido")}" opacity="0">{ca}</g>')
    gx, gy = AX(2.6), AY(BH + 1.3)
    s.append(f'<g id="{q("golpe_auto")}" opacity="0"><path d="M{gx:.0f},{gy - 80:.0f} l18,44 l46,-10 l-30,36 l30,36 l-46,-8 l-18,44 l-18,-44 l-46,8 l30,-36 '
             f'l-30,-36 l46,10 Z" fill="{AMAR}" stroke="{ROJO}" stroke-width="6"/></g>')
    s.append(f'<g id="{q("cargas_t")}" opacity="0">{_flecha(AX(2.2), AY(h0 + 1.2), AY(h0 + 0.4))}{_flecha(AX(XP) + 46, AY(h1 - 0.1), AY(BH - 0.2))}'
             f'{_flecha_h(AY(h0 + 0.1), AX(0.7), AX(0.1))}</g>')
    s.append(f'<g id="{q("cota_peso")}" opacity="0">{_rotulo(AX(2.4), AY(h0 + 1.0), props.get("peso_txt", "≈ 3 TONELADAS"), ROJO, 56)}</g>')
    return s


def _acc_casa(P, props, H):
    """La casa existente en corte: cimiento corrido de piedra bajo el muro, cala para verlo, castillos, losa (espesor y flecha),
    grietas, el piso nuevo que se quiere subir, cargas, dictamen y refuerzo."""
    q = lambda i: f'{P}{i}'
    s = []
    s.append(f'<g id="{q("cala")}" opacity="0"><rect x="{AX(0):.0f}" y="{AY(BH):.0f}" width="{0.9 * AK:.0f}" height="{0.95 * AK:.0f}" '
             f'fill="#c4a27a" stroke="{TINTA}" stroke-width="4" stroke-dasharray="14 8"/>{_rotulo(AX(0.45), AY(BH - 1.15), "CALA", "#fff", 30)}</g>')
    s.append(f'<g id="{q("cimiento_casa")}" opacity="0"><path d="M{AX(-0.32):.0f},{AY(BH + 0.05):.0f} L{AX(0.02):.0f},{AY(BH + 0.05):.0f} '
             f'L{AX(0.18):.0f},{AY(BH - 0.8):.0f} L{AX(-0.5):.0f},{AY(BH - 0.8):.0f} Z" fill="#78716c" stroke="{TINTA}" stroke-width="5"/>'
             + "".join(f'<path d="M{AX(a):.0f},{AY(b):.0f} l26,-10 l20,14 l-8,18 l-30,4 Z" fill="#a8a29e" stroke="{TINTA}" stroke-width="3"/>'
                       for a, b in ((-0.3, BH - 0.1), (-0.12, BH - 0.35), (-0.38, BH - 0.5), (-0.05, BH - 0.62)))
             + f'{_rotulo(AX(-0.9), AY(BH - 0.45), "CIMIENTO", "#fff", 26)}</g>')
    s.append(f'<g id="{q("cota_cim")}" opacity="0">{_cota(AX(0.4), AY(BH), AX(0.4), AY(BH - 0.8), props.get("cota_cim_txt", "¿80 cm?"), AX(0.5), AY(BH - 0.4) + 12, "#fde047", 38, "start")}</g>')
    s.append(f'<g id="{q("losa_perfora")}" opacity="0"><rect x="{AX(-1.65):.0f}" y="{AY(H + 2.85):.0f}" width="{0.1 * AK:.0f}" height="{0.15 * AK:.0f}" fill="#111827"/>'
             f'{_cota(AX(-1.4), AY(H + 2.85), AX(-1.4), AY(H + 2.7), props.get("losa_txt", "¿10 cm?"), AX(-1.3), AY(H + 2.55), "#2563eb", 34, "start")}</g>')
    s.append(f'<g id="{q("flecha_losa")}" opacity="0"><path d="M{AX(-3):.0f},{AY(H + 2.7):.0f} Q{AX(-1.5):.0f},{AY(H + 2.35):.0f} {AX(0):.0f},{AY(H + 2.7):.0f}" '
             f'stroke="{ROJO}" stroke-width="9" fill="none" stroke-dasharray="18 10"/></g>')
    s.append(_grietas(P, "grietas_casa", [[(AX(-1.4), AY(H + 2.2)), (AX(-1.3), AY(H + 2.35)), (AX(-1.22), AY(H + 2.5)), (AX(-1.12), AY(H + 2.68))],
             [(AX(-2.6), AY(H + 1.2)), (AX(-2.72), AY(H + 1.0)), (AX(-2.8), AY(H + 0.8)), (AX(-2.92), AY(H + 0.55))],
             [(AX(-1.05), AY(H + 2.1)), (AX(-1.18), AY(H + 2.3)), (AX(-1.26), AY(H + 2.48))]]))
    s.append(f'<g id="{q("piso_arriba")}" opacity="0"><rect x="{AX(-3):.0f}" y="{AY(H + 5.8):.0f}" width="{3 * AK:.0f}" height="{2.65 * AK:.0f}" '
             f'fill="#fff" fill-opacity=".35" stroke="#2563eb" stroke-width="6" stroke-dasharray="20 12"/>{_rotulo(AX(-1.5), AY(H + 4.4), "PISO NUEVO", "#2563eb", 38)}</g>')
    ven = _rect(AX(-2.4), AY(H + 5.0), 1.0 * AK, 0.9 * AK, "#7dd3fc", 'style="stroke:#111827;stroke-width:8"')
    s.append(f'<g id="{q("piso_arriba_hecho")}" opacity="0">{_rect(AX(-3), AY(H + 5.65), 3 * AK, 2.5 * AK, "#f1f5f9")}{ven}'
             f'{_rect(AX(-3), AY(H + 5.8), 3.3 * AK, 0.15 * AK, "#9ca3af")}</g>')
    s.append(f'<g id="{q("cargas_casa")}" opacity="0">{_flecha(AX(-1.5), AY(H + 5.4), AY(H + 3.4))}{_flecha(AX(-0.09) + 40, AY(H + 2.4), AY(BH + 0.2))}'
             f'{_flecha(AX(-0.6), AY(BH - 0.85), AY(BH - 1.3))}{_flecha(AX(0.4), AY(BH - 0.85), AY(BH - 1.3))}</g>')
    s.append(f'<g id="{q("refuerzo")}" opacity="0"><rect x="{AX(-0.3):.0f}" y="{AY(H + 2.7):.0f}" width="{0.42 * AK:.0f}" height="{2.7 * AK:.0f}" '
             f'fill="none" stroke="#2563eb" stroke-width="9"/><path d="M{AX(-0.65):.0f},{AY(BH - 0.85):.0f} H{AX(0.35):.0f} V{AY(BH - 0.1):.0f}" '
             f'stroke="#2563eb" stroke-width="9" fill="none"/>{_rotulo(AX(0.75), AY(H + 1.4), "REFUERZO", "#2563eb", 30)}</g>')
    s.append(f'<g id="{q("dictamen")}" opacity="0"><rect x="430" y="300" width="220" height="280" rx="12" fill="#fff" stroke="{TINTA}" stroke-width="7"/>'
             + "".join(f'<path d="M460,{345 + 34 * k} H{620 - (40 if k % 2 else 0)}" stroke="#94a3b8" stroke-width="8"/>' for k in range(5))
             + f'<circle cx="600" cy="540" r="44" fill="none" stroke="{VERDE}" stroke-width="8"/><path d="M580,540 l14,14 l26,-30" stroke="{VERDE}" '
             f'stroke-width="9" fill="none"/>{_rotulo(540, 640, "DICTAMEN", TINTA, 40)}</g>')
    return s


def _fach_ventana(P, props):
    """Alzado: vano nuevo (más grande) de ventana con cerramiento que apoya en el muro, castillos a los lados, marco a plomo,
    sello perimetral, detalle del repisón con gotero, agua y manchas, grietas diagonales, cargas, cerramiento de la puerta."""
    q = lambda i: f'{P}{i}'
    x0, x1, z0, z1 = props.get("vn", (1.4, 3.0, 0.6, 2.2))
    AP = 0.2
    s = []
    s.append(f'<g id="{q("v_vano")}" opacity="0"><rect x="{FX(x0):.0f}" y="{FY(z1):.0f}" width="{(x1 - x0) * FK:.0f}" height="{(z1 - z0) * FK:.0f}" '
             f'fill="none" stroke="{ROJO}" stroke-width="9" stroke-dasharray="26 16"/></g>')
    s.append(f'<g id="{q("v_hueco")}" opacity="0">{_rect(FX(x0), FY(z1), (x1 - x0) * FK, (z1 - z0) * FK, "#374151")}</g>')
    s.append(f'<g id="{q("v_castillos")}" opacity="0">{_rect(FX(x0 - 0.15), FY(z1), 0.15 * FK, z1 * FK, CONCRETO)}{_rect(FX(x1), FY(z1), 0.15 * FK, z1 * FK, CONCRETO)}</g>')
    s.append(f'<g id="{q("v_cerramiento")}" opacity="0">{_rect(FX(x0 - AP), FY(z1 + 0.2), (x1 - x0 + 2 * AP) * FK, 0.2 * FK, CONCRETO)}'
             f'{_rotulo(FX((x0 + x1) / 2), FY(z1 + 0.06), "CERRAMIENTO", "#475569", 26)}</g>')
    s.append(f'<g id="{q("v_cota_apoyo")}" opacity="0">'
             f'{_cota(FX(x0 - AP), FY(z1 + 0.32), FX(x0), FY(z1 + 0.32), "20", FX(x0 - AP / 2), FY(z1 + 0.32) - 16, "#2563eb", 34)}'
             f'{_cota(FX(x1), FY(z1 + 0.32), FX(x1 + AP), FY(z1 + 0.32), "20", FX(x1 + AP / 2), FY(z1 + 0.32) - 16, "#2563eb", 34)}</g>')
    m = 0.04
    vidrio = _rect(FX(x0 + m), FY(z1 - m), (x1 - x0 - 2 * m) * FK, (z1 - z0 - 2 * m) * FK, "#7dd3fc", 'style="stroke:#334155;stroke-width:14"')
    s.append(f'<g id="{q("v_marco")}" opacity="0">{vidrio}'
             f'<path d="M{FX((x0 + x1) / 2):.0f},{FY(z1 - m):.0f} V{FY(z0 + m):.0f}" stroke="#334155" stroke-width="12"/>'
             f'<path d="M{FX(x0) + 30:.0f},{FY(z1) + 30:.0f} l60,60 M{FX(x0) + 30:.0f},{FY(z1) + 80:.0f} l30,30" stroke="#e0f2fe" stroke-width="6"/></g>')
    s.append(f'<g id="{q("v_sello")}" opacity="0"><rect x="{FX(x0 + 0.015):.0f}" y="{FY(z1 - 0.015):.0f}" width="{(x1 - x0 - 0.03) * FK:.0f}" '
             f'height="{(z1 - z0 - 0.03) * FK:.0f}" fill="none" stroke="#f8fafc" stroke-width="7" stroke-dasharray="10 6"/></g>')
    s.append(f'<g id="{q("v_plomo")}" opacity="0"><path d="M{FX(x1 + 0.3):.0f},{FY(z1 + 0.1):.0f} V{FY(z0 - 0.1):.0f}" stroke="#2563eb" stroke-width="4"/>'
             f'<path d="M{FX(x1 + 0.3) - 12:.0f},{FY(z0 - 0.1):.0f} l12,26 l12,-26 Z" fill="#2563eb"/>'
             f'<rect x="{FX(x0 + 0.3):.0f}" y="{FY(z0) - 4:.0f}" width="{(x1 - x0 - 0.6) * FK:.0f}" height="26" rx="6" fill="{AMAR}" stroke="{TINTA}" stroke-width="4"/>'
             f'<circle cx="{FX((x0 + x1) / 2):.0f}" cy="{FY(z0) + 9:.0f}" r="8" fill="#22c55e"/></g>')
    s.append(f'<g id="{q("v_manchas")}" opacity="0">' + "".join(
        f'<path d="M{FX(a):.0f},{FY(z0):.0f} q-14,{0.25 * FK:.0f} -4,{0.5 * FK:.0f} h28 q12,-{0.25 * FK:.0f} -2,-{0.5 * FK:.0f} Z" fill="#78716c" opacity=".55"/>'
        for a in (x0 + 0.1, (x0 + x1) / 2, x1 - 0.12)) + '</g>')
    s.append(f'<g id="{q("v_agua")}" opacity="0">' + "".join(
        f'<path d="M{FX(a):.0f},{FY(z0) + 14 + 40 * k:.0f} q-8,14 0,20 q8,-6 0,-20" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>'
        for a in (x0 + 0.12, x1 - 0.12) for k in range(3)) + '</g>')
    # detalle del repisón: corte con pendiente hacia afuera y gotero
    cx, cy, r = FX((x0 + x1) / 2), FY(3.95), 210
    sil = (f'M{cx - 150:.0f},{cy - 20:.0f} L{cx + 110:.0f},{cy + 10:.0f} L{cx + 110:.0f},{cy + 48:.0f} L{cx + 70:.0f},{cy + 48:.0f} '
           f'L{cx + 70:.0f},{cy + 34:.0f} L{cx + 56:.0f},{cy + 34:.0f} L{cx + 56:.0f},{cy + 48:.0f} L{cx - 150:.0f},{cy + 48:.0f} Z')
    s.append(f'<g id="{q("v_detalle")}" opacity="0"><circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="#f8fafc" stroke="{TINTA}" stroke-width="7"/>'
             f'<rect x="{cx - 170:.0f}" y="{cy + 48:.0f}" width="120" height="150" fill="#d1d5db" stroke="{TINTA}" stroke-width="5"/>'
             f'<rect x="{cx - 170:.0f}" y="{cy - 190:.0f}" width="40" height="170" fill="#7dd3fc" stroke="#334155" stroke-width="8"/>'
             f'<path d="{sil}" fill="{CONCRETO}" stroke="{TINTA}" stroke-width="5"/>'
             f'<path d="M{cx + 92:.0f},{cy + 60:.0f} q-9,15 0,21 q9,-6 0,-21 M{cx + 92:.0f},{cy + 110:.0f} q-9,15 0,21 q9,-6 0,-21" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>'
             f'<path d="M{cx - 120:.0f},{cy - 50:.0f} L{cx + 60:.0f},{cy - 30:.0f}" stroke="#2563eb" stroke-width="6"/>'
             f'<path d="M{cx + 40:.0f},{cy - 46:.0f} L{cx + 64:.0f},{cy - 30:.0f} L{cx + 38:.0f},{cy - 18:.0f}" stroke="#2563eb" stroke-width="6" fill="none"/>'
             f'{_rotulo(cx + 20, cy + 150, "GOTERO", "#2563eb", 34)}{_rotulo(cx - 10, cy - 120, "PENDIENTE", "#2563eb", 30)}</g>')
    s.append(_grietas(P, "grieta_v", [[(FX(x1), FY(z1)), (FX(x1 + 0.12), FY(z1 + 0.15)), (FX(x1 + 0.2), FY(z1 + 0.3)), (FX(x1 + 0.32), FY(2.7))],
             [(FX(x0), FY(z1)), (FX(x0 - 0.1), FY(z1 + 0.16)), (FX(x0 - 0.22), FY(z1 + 0.3)), (FX(x0 - 0.3), FY(2.7))],
             [(FX(x1), FY(z0)), (FX(x1 + 0.15), FY(z0 - 0.18)), (FX(x1 + 0.25), FY(z0 - 0.4)), (FX(x1 + 0.4), FY(0.02))]], 9))
    s.append(f'<g id="{q("v_cargas")}" opacity="0">' + "".join(_flecha(FX(m), FY(2.95), FY(z1 + 0.28)) for m in (x0 + 0.3, (x0 + x1) / 2, x1 - 0.3))
             + _flecha(FX(x0 - 0.08), FY(z1 - 0.1), FY(0.15)) + _flecha(FX(x1 + 0.08), FY(z1 - 0.1), FY(0.15)) + '</g>')
    p0, p1, hp = PUERTA
    s.append(f'<g id="{q("v_cerr_puerta")}" opacity="0">{_rect(FX(p0 - 0.2), FY(hp + 0.2), (p1 - p0 + 0.4) * FK, 0.2 * FK, CONCRETO)}</g>')
    return s



def _fach_celosia(P, props):
    """Pantalla de celosía delante de la ventana, dentro del terreno: base, castillos a los lados, dala arriba y escalerilla
    cada 3 hiladas; la versión sin marco (apilada) y sus piezas caídas sobre la banqueta; viento."""
    q = lambda i: f'{P}{i}'
    x0, x1, zb, zt = 1.35, 3.05, 0.25, 2.35
    hil = 34 / FK                                         # alto de una hilada (celda del patrón)
    s = []
    s.append(f'<g id="{q("cel_base")}" opacity="0">{_rect(FX(x0 - 0.15), FY(zb), (x1 - x0 + 0.3) * FK, zb * FK, CONCRETO)}</g>')
    s.append(f'<g id="{q("cel_panel")}" opacity="0">{_rect(FX(x0), FY(zt), (x1 - x0) * FK, (zt - zb) * FK, f"url(#{P}celosia)")}</g>')
    s.append(f'<g id="{q("cel_castillos")}" opacity="0">{_rect(FX(x0 - 0.15), FY(zt + 0.2), 0.15 * FK, (zt + 0.2) * FK, CONCRETO)}'
             f'{_rect(FX(x1), FY(zt + 0.2), 0.15 * FK, (zt + 0.2) * FK, CONCRETO)}</g>')
    s.append(f'<g id="{q("cel_dala")}" opacity="0">{_rect(FX(x0 - 0.15), FY(zt + 0.2), (x1 - x0 + 0.3) * FK, 0.2 * FK, CONCRETO)}</g>')
    lineas = [zb + 3 * hil * k for k in range(1, int((zt - zb) / (3 * hil)) + 1)]
    s.append(f'<g id="{q("cel_escalerilla")}" opacity="0">' + "".join(
        f'<path d="M{FX(x0 - 0.12):.0f},{FY(z):.0f} H{FX(x1 + 0.12):.0f}" stroke="#b45309" stroke-width="8"/>'
        f'<path d="M{FX(x0):.0f},{FY(z) + 6:.0f} H{FX(x1):.0f}" stroke="#b45309" stroke-width="3" stroke-dasharray="12 10"/>' for z in lineas) + '</g>')
    z1, z2 = lineas[0], lineas[1] if len(lineas) > 1 else zt
    s.append(f'<g id="{q("cel_cota")}" opacity="0">{_cota(FX(x1 + 0.35), FY(z2), FX(x1 + 0.35), FY(z1), "3 hiladas", FX(x1 + 0.45), FY((z1 + z2) / 2) + 12, "#2563eb", 34, "start")}</g>')
    s.append(f'<g id="{q("cel_mal")}" opacity="0">{_rect(FX(x0), FY(zt + 0.2), (x1 - x0) * FK, (zt + 0.2) * FK, f"url(#{P}celosia)")}'
             f'<rect x="{FX(x0):.0f}" y="{FY(zt + 0.2):.0f}" width="{(x1 - x0) * FK:.0f}" height="{(zt + 0.2) * FK:.0f}" fill="none" stroke="{ROJO}" '
             f'stroke-width="9" stroke-dasharray="24 14"/></g>')
    pzs = "".join(f'<rect x="{FX(x0 - 0.3 + 0.27 * k):.0f}" y="{1000 + (k % 3) * 16 - 20:.0f}" width="40" height="36" fill="url(#{P}celosia)" stroke="{TINTA}" '
                  f'stroke-width="4" transform="rotate({(k * 37) % 50 - 25} {FX(x0 - 0.3 + 0.27 * k) + 20:.0f} {1000 + (k % 3) * 16:.0f})"/>' for k in range(9))
    s.append(f'<g id="{q("cel_caida")}" opacity="0">{_rect(FX(x0), FY(0.5), (x1 - x0) * FK, 0.5 * FK, f"url(#{P}celosia)")}{pzs}</g>')
    s.append(f'<g id="{q("cel_viento")}" opacity="0">' + "".join(
        f'<path d="M{FX(4.6):.0f},{FY(z):.0f} C{FX(4.2):.0f},{FY(z) - 30:.0f} {FX(3.8):.0f},{FY(z) + 30:.0f} {FX(3.3):.0f},{FY(z):.0f}" stroke="#e0f2fe" '
        f'stroke-width="10" fill="none" stroke-linecap="round"/><path d="M{FX(3.3) + 26:.0f},{FY(z) - 22:.0f} L{FX(3.3):.0f},{FY(z):.0f} L{FX(3.3) + 26:.0f},{FY(z) + 22:.0f}" '
        f'stroke="#e0f2fe" stroke-width="10" fill="none"/>' for z in (0.9, 1.5, 2.1)) + '</g>')
    return s


def _fach_remates(P, props):
    """Remates de una remodelación bien terminada: escurrimientos bajo el pretil (sin gotero), gotero bajo el borde y su detalle
    en corte, aristas (boquillas) a hilo en vanos, zoclo y cables dentro de poliducto."""
    q = lambda i: f'{P}{i}'
    s = []
    s.append(f'<g id="{q("escurre")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},{FY(LOSA_H):.0f} q-10,{0.3 * FK:.0f} 4,{0.55 * FK:.0f} q8,{0.2 * FK:.0f} -2,{0.4 * FK:.0f} h22 q8,-{0.5 * FK:.0f} -4,-{0.95 * FK:.0f} Z" '
        f'fill="#3f3f46" opacity=".55"/>' for m in (0.35, 1.1, 2.0, 3.25, 4.4, 5.4)) + '</g>')
    s.append(f'<g id="{q("gotero_p")}" opacity="0"><path d="M{FX(0):.0f},{FY(LOSA_H) + 6:.0f} H{FX(6):.0f}" stroke="#2563eb" stroke-width="8" stroke-dasharray="30 10"/></g>')
    ar = lambda x0, y0, x1, y1: f'<rect x="{FX(x0) - 8:.0f}" y="{FY(y1) - 8:.0f}" width="{(x1 - x0) * FK + 16:.0f}" height="{(y1 - y0) * FK + 16:.0f}" fill="none" stroke="{AMAR}" stroke-width="7"/>'
    p0, p1, hp = PUERTA; v0, v1, z0, z1 = VENTANA
    s.append(f'<g id="{q("aristas")}" opacity="0">{ar(p0, 0, p1, hp)}{ar(v0, z0, v1, z1)}'
             f'<path d="M{FX(0):.0f},{FY(TOPE_H):.0f} H{FX(6):.0f}" stroke="{AMAR}" stroke-width="7"/></g>')
    s.append(f'<g id="{q("zoclo_n")}" opacity="0">{_rect(FX(0), FY(0.35), 6 * FK, 0.35 * FK, f"url(#{P}piedra_clara)")}'
             f'{_rotulo(FX(5.0), FY(0.12), "ZOCLO", "#334155", 30)}</g>')
    s.append(f'<g id="{q("cables_ok")}" opacity="0"><path d="M{FX(0.15):.0f},{FY(2.45):.0f} H{FX(5.85):.0f}" stroke="#f97316" stroke-width="12" stroke-dasharray="26 10"/>'
             f'{_rotulo(FX(4.6), FY(2.45) - 18, "POLIDUCTO", "#c2410c", 28)}</g>')
    cx, cy = FX(3.0), FY(4.0)
    s.append(f'<g id="{q("det_gotero")}" opacity="0"><circle cx="{cx:.0f}" cy="{cy:.0f}" r="215" fill="#f8fafc" stroke="{TINTA}" stroke-width="7"/>'
             f'<rect x="{cx - 190:.0f}" y="{cy - 120:.0f}" width="250" height="70" fill="#9ca3af" stroke="{TINTA}" stroke-width="5"/>'
             f'<rect x="{cx - 190:.0f}" y="{cy - 50:.0f}" width="120" height="230" fill="#e5e7eb" stroke="{TINTA}" stroke-width="5"/>'
             f'<path d="M{cx + 30:.0f},{cy - 50:.0f} v-14 h-14 v14" fill="#f8fafc" stroke="{TINTA}" stroke-width="4"/>'
             f'<path d="M{cx + 44:.0f},{cy - 30:.0f} q-9,15 0,21 q9,-6 0,-21 M{cx + 44:.0f},{cy + 30:.0f} q-9,15 0,21 q9,-6 0,-21 M{cx + 44:.0f},{cy + 90:.0f} q-9,15 0,21 q9,-6 0,-21" '
             f'fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>'
             f'{_rotulo(cx + 70, cy - 140, "GOTERO", "#2563eb", 34)}{_rotulo(cx + 95, cy + 160, "CAE LEJOS DEL MURO", "#2563eb", 26)}</g>')
    return s


FACH_C12 = ["polvo_f", "aplanado_f", "aplanado_cae", "huecos_a", "sopla", "grieta_j", "malla_j", "agua_h", "picado_a", "plomo_h", "fino_f",
            "franja_dintel", "dintel_mal", "ejes", "letrero", "numero", "mezcla_x"]

OPCIONALES += FACH_C12
BARRIDO += ["aplanado_f", "fino_f"]
APOYADOS |= {"malla_j", "plomo_h", "franja_dintel", "numero"}


def _fach_c12(P, props):
    """Piezas de la serie de diciembre 2026: aplanado de muro exterior (obra negra → aplanado) y fachada ordenada (ejes y remates)."""
    q = lambda i: f'{P}{i}'
    s = []
    def clip(i, inner):
        return (f'<clipPath id="{P}c_{i}"><rect id="{P}cr_{i}" x="-600" y="-600" width="2400" height="2400"/></clipPath>'
                f'<g id="{q(i)}" opacity="0" clip-path="url(#{P}c_{i})">{inner}</g>')
    md = _muro_d()
    # APLANADO · lo que hay que revisar antes
    s.append(f'<g id="{q("polvo_f")}" opacity="0"><path d="{md}" fill-rule="evenodd" fill="#a16207" opacity=".22"/>' + "".join(
        f'<ellipse cx="{FX(m):.0f}" cy="{FY(h):.0f}" rx="{r}" ry="{r * 0.5:.0f}" fill="#57534e" opacity=".35"/>'
        for m, h, r in ((0.7, 2.35, 60), (2.3, 0.5, 70), (4.7, 2.5, 50), (1.0, 1.5, 40), (3.3, 0.8, 45))) + '</g>')
    s.append(f'<g id="{q("picado_a")}" opacity="0">' + "".join(
        f'<ellipse cx="{FX(c0 + (c1 - c0) * ((k * 37) % 10) / 10):.0f}" cy="{FY(0.15 + 0.17 * k):.0f}" rx="7" ry="5" fill="#3f3f46"/>'
        for c0, c1 in CASTILLOS[1:3] for k in range(14)) + "".join(
        f'<ellipse cx="{FX(0.1 + 0.19 * k):.0f}" cy="{FY(LOSA_H - 0.06 - 0.07 * (k % 2)):.0f}" rx="7" ry="5" fill="#3f3f46"/>' for k in range(31)) + '</g>')
    jun = (f'M{FX(1.45):.0f},{FY(0.2):.0f} l-6,{0.5 * FK:.0f} l8,{0.5 * FK:.0f} l-6,{0.6 * FK:.0f} l6,{0.6 * FK:.0f}'
           f'M{FX(1.45):.0f},{FY(LOSA_H - 0.22):.0f} H{FX(2.2):.0f} l30,6 H{FX(3.45):.0f} V{FY(1.2):.0f} l-6,{0.5 * FK:.0f}')
    s.append(f'<path id="{q("grieta_j")}" opacity="0" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="{jun}" stroke="{TINTA}" stroke-width="8" '
             f'fill="none" stroke-linejoin="round"/>')
    s.append(f'<g id="{q("malla_j")}" opacity="0">' + "".join(
        _rect(FX((c0 + c1) / 2 - 0.17), FY(LOSA_H - 0.1), 0.34 * FK, (LOSA_H - 0.15) * FK, f"url(#{P}mallaj)", 'style="stroke:#475569;stroke-width:3"')
        for c0, c1 in CASTILLOS[1:3]) + _rect(FX(0.1), FY(LOSA_H + 0.02), 5.8 * FK, 0.34 * FK, f"url(#{P}mallaj)", 'style="stroke:#475569;stroke-width:3"') + '</g>')
    s.append(f'<g id="{q("agua_h")}" opacity="0">' + "".join(
        f'<path d="M{FX(0.25 + 0.42 * (k % 14)):.0f},{FY(0.3 + 0.36 * (k // 14) + 0.11 * (k % 3)):.0f} q-6,10 0,15 q6,-5 0,-15" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>'
        for k in range(84)) + f'<path d="{md}" fill-rule="evenodd" fill="#1e3a8a" opacity=".12"/></g>')
    s.append(f'<g id="{q("plomo_h")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},{FY(TOPE_H):.0f} V{FY(0.12):.0f}" stroke="#2563eb" stroke-width="4"/><path d="M{FX(m) - 12:.0f},{FY(0.18):.0f} h24 l-12,26 Z" '
        f'fill="{AMAR}" stroke="{TINTA}" stroke-width="3"/>' for m in (0.22, 3.3, 5.75)) + '</g>')
    s.append(clip("aplanado_f", f'<path d="{md}" fill-rule="evenodd" fill="#cfcac1"/>' + "".join(
        f'<path d="M{FX(0.2 + 0.55 * k):.0f},{FY(0.1):.0f} V{FY(LOSA_H - 0.05):.0f}" stroke="#bdb7ad" stroke-width="2"/>' for k in range(11))))
    s.append(clip("fino_f", f'<path d="{md}" fill-rule="evenodd" fill="#ece8e1"/>'))
    piezas = [(1.25, 1.75, 0.5), (0.45, 2.45, 0.38), (3.3, 1.05, 0.45)]
    sop = "".join(f'<path id="{q(f"aplanado_cae_{k}")}" d="M{FX(m - r / 2):.0f},{FY(h + r / 3):.0f} l{r * FK * 0.55:.0f},-14 l{r * FK * 0.45:.0f},30 '
                  f'l-10,{r * FK * 0.5:.0f} l-{r * FK * 0.6:.0f},10 Z" fill="#cfcac1" stroke="#57534e" stroke-width="4"/>' for k, (m, h, r) in enumerate(piezas))
    s.append(f'<g id="{q("aplanado_cae")}" opacity="0">{sop}</g>')
    s.append(f'<g id="{q("huecos_a")}" opacity="0">' + "".join(
        f'<path d="M{FX(m - r / 2):.0f},{FY(h + r / 3):.0f} l{r * FK * 0.55:.0f},-14 l{r * FK * 0.45:.0f},30 l-10,{r * FK * 0.5:.0f} l-{r * FK * 0.6:.0f},10 Z" '
        f'fill="url(#{P}block)" stroke="{ROJO}" stroke-width="5"/>' for m, h, r in piezas) + '</g>')
    s.append(f'<g id="{q("sopla")}" opacity="0">' + "".join(
        f'<circle cx="{FX(m):.0f}" cy="{FY(h):.0f}" r="{r}" fill="none" stroke="{ROJO}" stroke-width="6" stroke-dasharray="14 9"/>'
        f'{_rotulo(FX(m), FY(h) + 10, "HUECO", ROJO, 26)}' for m, h, r in ((2.25, 0.55, 62), (0.75, 1.55, 54), (4.75, 2.5, 40))) + '</g>')
    # FACHADA ORDENADA · ejes, dinteles y mezcla de materiales
    p0, p1, hp = PUERTA; v0, v1, z0, z1 = VENTANA
    s.append(f'<g id="{q("dintel_mal")}" opacity="0"><path d="M{FX(p0) - 20:.0f},{FY(hp):.0f} H{FX(v1) + 30:.0f}" stroke="{ROJO}" stroke-width="5" stroke-dasharray="14 10"/>'
             f'{_cota(FX(v0) + 40, FY(hp), FX(v0) + 40, FY(z1), "10 cm", FX(v0) + 60, FY(hp) + 2, ROJO, 30, "start")}</g>')
    s.append(f'<g id="{q("franja_dintel")}" opacity="0">{_rect(FX(0.15), FY(hp + 0.2), 5.7 * FK, 0.2 * FK, "#334155")}</g>')
    s.append(f'<g id="{q("ejes")}" opacity="0"><path d="M{FX(0):.0f},{FY(hp + 0.2):.0f} H{FX(6):.0f} M{FX(0):.0f},{FY(z0):.0f} H{FX(p0):.0f} M{FX(p1):.0f},{FY(z0):.0f} '
             f'H{FX(v0):.0f}" stroke="{AMAR}" stroke-width="6" stroke-dasharray="24 12"/></g>')
    s.append(f'<g id="{q("letrero")}" opacity="0"><rect x="{FX(1.55):.0f}" y="{FY(2.6):.0f}" width="{1.3 * FK:.0f}" height="{0.3 * FK:.0f}" rx="6" fill="#facc15" '
             f'stroke="{TINTA}" stroke-width="4" transform="rotate(-4 {FX(2.2):.0f} {FY(2.45):.0f})"/><rect x="{FX(4.3):.0f}" y="{FY(2.65):.0f}" width="70" height="44" fill="#22c55e" '
             f'stroke="{TINTA}" stroke-width="4"/><rect x="{FX(0.05):.0f}" y="{FY(1.1):.0f}" width="40" height="70" fill="#ef4444" stroke="{TINTA}" stroke-width="4"/></g>')
    s.append(f'<g id="{q("numero")}" opacity="0"><rect x="{FX(p1) + 24:.0f}" y="{FY(1.75):.0f}" width="96" height="56" rx="6" fill="#f8fafc" stroke="{TINTA}" stroke-width="4"/>'
             f'{_rotulo(FX(p1) + 72, FY(1.75) + 42, "128", TINTA, 36)}</g>')
    s.append(f'<g id="{q("mezcla_x")}" opacity="0">{_rect(FX(0), FY(1.4), 1.3 * FK, 1.4 * FK, f"url(#{P}piedra)")}'
             f'{_rect(FX(3.1), FY(LOSA_H), 0.4 * FK, LOSA_H * FK, f"url(#{P}ladrillo)")}{_rect(FX(1.5), FY(2.6), 1.5 * FK, 0.5 * FK, f"url(#{P}madera)")}'
             f'{_rect(FX(3.6), FY(TOPE_H), 2.4 * FK, 0.3 * FK, "#a855f7")}</g>')
    return s


def _fach_c11(P, props):
    """Fórmula C1.1, un estilo por video: lo que le pasa a cada estilo mal hecho (madera que se agrieta, acero que se oxida,
    color que se deslava, salpicado en la base, piedra que se cae) y las piezas para hacerlo bien. Todo dentro del terreno:
    sobre la fachada, nunca en la banqueta ni con los vecinos (RW-09)."""
    q = lambda i: f'{P}{i}'
    a0, a1 = ACENTO; v0, v1, z0, z1 = VENTANA; p0, p1, hp = PUERTA
    xa, wa, ha = FX(a0), (a1 - a0) * FK, LOSA_H * FK                      # franja de acento (madera / ladrillo / piedra)
    def clip(i, inner):                                                   # pieza que se «pinta» con barrido
        return (f'<clipPath id="{P}c_{i}"><rect id="{P}cr_{i}" x="-600" y="-600" width="2400" height="2400"/></clipPath>'
                f'<g id="{q(i)}" opacity="0" clip-path="url(#{P}c_{i})">{inner}</g>')
    s = []
    # comunes: lluvia sobre la fachada, salpicado desde el piso y lodo en la base
    gotas = "".join(f'<path d="M{-200 + 97 * k},{150 + (k * 53) % 140} l-14,46" stroke="#e0f2fe" stroke-width="6" stroke-linecap="round" opacity=".85"/>'
                    for k in range(16)) 
    filas = "".join(f'<g transform="translate({(j % 2) * 48} {140 * j})">{gotas}</g>' for j in range(7))
    s.append(f'<g id="{q("lluvia_f")}" opacity="0">{filas}<g transform="translate(0 -140)">{gotas}</g></g>')
    s.append(f'<g id="{q("salpica_f")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},1000 q-18,-{40 + (k % 3) * 18} -34,-{70 + (k % 3) * 22}" stroke="#7c5a3a" stroke-width="5" fill="none" stroke-dasharray="6 10"/>'
        f'<circle cx="{FX(m) - 30:.0f}" cy="{1000 - 72 - (k % 3) * 22:.0f}" r="7" fill="#7c5a3a"/>' for k, m in enumerate((0.15, 1.3, 1.9, 2.6, 3.3, 4.1, 4.9, 5.6))) + '</g>')
    lodo = (f'<path d="M{FX(0):.0f},1000 V{FY(0.22):.0f} ' + " ".join(f'q{FK * 0.25:.0f},-{18 + (k % 2) * 20} {FK * 0.5:.0f},0' for k in range(12))
            + f' V1000 Z" fill="#8a6a4a" opacity=".62"/>')
    s.append(clip("lodo_base", lodo))
    # MINIMALISTA · la franja de madera
    gris = (f'{_rect(xa, FY(LOSA_H), wa, ha, "#9ca3af", "opacity=\".92\"")}' + "".join(
        f'<path d="M{xa + 10 + 22 * (k % 3):.0f},{FY(2.5 - 0.42 * k):.0f} l8,40 l-6,34 l10,30" stroke="#4b5563" stroke-width="4" fill="none"/>' for k in range(6)))
    s.append(clip("madera_gris", gris))
    s.append(f'<g id="{q("astillas")}" opacity="0">' + "".join(
        f'<g id="{q(f"astillas_{k}")}"><rect x="{xa + 8 + 20 * k:.0f}" y="{FY(1.9 - 0.5 * k):.0f}" width="16" height="70" fill="#a8a29e" stroke="{TINTA}" stroke-width="3"/></g>'
        for k in range(3)) + '</g>')
    brillo = (f'<rect x="{xa:.0f}" y="{FY(LOSA_H):.0f}" width="{wa:.0f}" height="{ha:.0f}" fill="#d08a45" opacity=".35"/>' + "".join(
        f'<path d="M{xa + 6:.0f},{FY(2.4 - 0.55 * k):.0f} l{wa - 12:.0f},-38" stroke="#fff7ed" stroke-width="7" opacity=".8"/>' for k in range(5)))
    s.append(clip("madera_sello", brillo))
    s.append(f'<g id="{q("rastreles")}" opacity="0">' + "".join(
        f'<rect x="{xa - 14:.0f}" y="{FY(2.4 - 0.6 * k):.0f}" width="{wa + 28:.0f}" height="16" fill="#57534e" stroke="{TINTA}" stroke-width="3"/>' for k in range(4))
        + f'<path d="M{xa - 7:.0f},{FY(LOSA_H):.0f} V{FY(0.25):.0f}" stroke="#1f2937" stroke-width="6" stroke-dasharray="14 8"/></g>')
    s.append(clip("madera_nueva", _rect(xa, FY(LOSA_H), wa, ha, f"url(#{P}madera)")))
    # INDUSTRIAL · el acero negro y el ladrillo
    tejaban = (f'<rect x="{FX(0.1):.0f}" y="{FY(2.42):.0f}" width="{1.35 * FK:.0f}" height="16" fill="{{c}}" stroke="{TINTA}" stroke-width="4"/>'
               f'<path d="M{FX(1.42):.0f},{FY(2.42) + 4:.0f} L{FX(1.32):.0f},{FY(2.68):.0f} M{FX(0.12):.0f},{FY(2.42) + 4:.0f} L{FX(0.22):.0f},{FY(2.68):.0f}" stroke="{{c}}" stroke-width="7"/>')
    barras = "".join(f'<path d="M{FX(v0) + 26 + 34 * j:.0f},{FY(z1) - 4:.0f}V{FY(z0) + 4:.0f}" stroke="{{c}}" stroke-width="9"/>' for j in range(int((v1 - v0) * FK / 34)))
    s.append(f'<g id="{q("acero_n")}" opacity="0">{tejaban.format(c="#0b0f17")}</g>')
    s.append(f'<g id="{q("reja_n")}" opacity="0">{barras.format(c="#0b0f17")}</g>')
    s.append(f'<g id="{q("primario")}" opacity="0">{tejaban.format(c="#9a3412")}{barras.format(c="#9a3412")}</g>')
    s.append(f'<g id="{q("esmalte_n")}" opacity="0">{tejaban.format(c="#111827")}{barras.format(c="#111827")}'
             f'<path d="M{FX(0.2):.0f},{FY(2.42) + 5:.0f} h{1.1 * FK:.0f}" stroke="#94a3b8" stroke-width="3"/></g>')
    ox = "".join(f'<path d="M{x:.0f},{y:.0f} q-6,{40 + 12 * k} 2,{90 + 20 * k} h14 q6,-{50 + 10 * k} -4,-{90 + 20 * k} Z" fill="#b45309" opacity=".65"/>'
                 for k, (x, y) in enumerate([(FX(0.3), FY(2.38)), (FX(0.8), FY(2.38)), (FX(1.25), FY(2.38)), (FX(v0) + 30, FY(z0)), (FX(v0) + 130, FY(z0)), (FX(v1) - 40, FY(z0))]))
    ox += "".join(f'<circle cx="{FX(0.25 + 0.28 * k):.0f}" cy="{FY(2.42) + 8:.0f}" r="7" fill="#c2410c"/>' for k in range(5))
    s.append(f'<g id="{q("oxido")}" opacity="0">{ox}</g>')
    s.append(f'<g id="{q("salitre_l")}" opacity="0">' + "".join(
        f'<ellipse cx="{xa + 18 + 26 * (k % 2):.0f}" cy="{FY(0.25 + 0.28 * k):.0f}" rx="{24 + (k % 3) * 6}" ry="14" fill="#f8fafc" opacity=".85"/>' for k in range(5)) + '</g>')
    s.append(clip("sello_l", f'<rect x="{xa:.0f}" y="{FY(LOSA_H):.0f}" width="{wa:.0f}" height="{ha:.0f}" fill="#7c2d12" opacity=".22"/>' + "".join(
        f'<path d="M{xa + 6:.0f},{FY(2.3 - 0.6 * k):.0f} l{wa - 12:.0f},-30" stroke="#fff" stroke-width="5" opacity=".6"/>' for k in range(4))))
    # MEXICANO · el color tierra que se deslava
    manchas = "".join(f'<ellipse cx="{FX(m):.0f}" cy="{FY(h):.0f}" rx="{r * FK:.0f}" ry="{r * 0.7 * FK:.0f}" fill="#f2c4a2" opacity=".78"/>'
                      for m, h, r in ((4.3, 2.3, 0.9), (5.4, 1.8, 0.7), (2.6, 2.45, 0.6), (0.7, 2.4, 0.55), (4.9, 0.9, 0.6), (1.4, 1.6, 0.4)))
    s.append(f'<clipPath id="{P}c_muro_solo"><path d="{_muro_d()}" clip-rule="evenodd"/></clipPath>')
    s.append(clip("deslavado", f'<g clip-path="url(#{P}c_muro_solo)">{manchas}</g>'))
    s.append(clip("repinte_t", f'<path d="{_muro_d()}" fill-rule="evenodd" fill="#c96f3b" opacity=".96"/>'))
    mx = lambda x0, col, txt, i, extra="": (f'<g id="{q(i)}" opacity="0">{_rect(FX(x0), FY(0.8), 0.62 * FK, 0.62 * FK, col, extra)}'
                                             f'{_rotulo(FX(x0 + 0.31), FY(0.43), txt, "#fff", 44)}</g>')
    s.append(mx(1.58, "#b4532a", "A", "muestra_a"))
    s.append(mx(2.3, "#a0522d", "B", "muestra_b"))
    s.append(f'<g id="{q("muestra_a_sol")}" opacity="0"><rect x="{FX(1.58):.0f}" y="{FY(0.8):.0f}" width="{0.62 * FK:.0f}" height="{0.62 * FK:.0f}" '
             f'fill="#f7d2b5" opacity=".75"/>{_rotulo(FX(1.89), FY(0.43), "A", "#fff", 44)}</g>')
    # MEDITERRÁNEO · el zoclo que protege el blanco
    s.append(clip("zoclo_m", _rect(FX(0), FY(0.3), 6 * FK, 0.3 * FK, f"url(#{P}piedra_clara)")))
    s.append(clip("zoclo_pint", _rect(FX(0), FY(0.3), 6 * FK, 0.3 * FK, "#d6d3d1")))
    s.append(clip("picado_z", _rect(FX(0), FY(0.3), 6 * FK, 0.3 * FK, "#b8b2a7") + "".join(
        f'<circle cx="{FX(0.1 + 0.19 * k):.0f}" cy="{FY(0.08 + 0.07 * (k % 3)):.0f}" r="5" fill="#6b645a"/>' for k in range(31))))
    # PIEDRA · base firme, malla, adhesivo, piedra, y la que se cae
    s.append(f'<g id="{q("base_lisa")}" opacity="0">' + "".join(
        f'<path d="M{xa + 4:.0f},{FY(2.5 - 0.5 * k):.0f} l{wa - 8:.0f},-44" stroke="#ffffff" stroke-width="8" opacity=".75"/>' for k in range(5)) + '</g>')
    s.append(clip("picado_p", _rect(xa, FY(LOSA_H), wa, ha, "#a8a29e") + "".join(
        f'<circle cx="{xa + 12 + 24 * (k % 3):.0f}" cy="{FY(2.6 - 0.12 * k):.0f}" r="5" fill="#57534e"/>' for k in range(22))))
    rombos = "".join(f'<path d="M{xa:.0f},{FY(2.7 - 0.2 * k):.0f} l{wa:.0f},{0.2 * FK:.0f} M{xa + wa:.0f},{FY(2.7 - 0.2 * k):.0f} l-{wa:.0f},{0.2 * FK:.0f}" '
                     f'stroke="#64748b" stroke-width="3"/>' for k in range(13))
    anclas = "".join(f'<circle cx="{xa + wa / 2 + (k % 2 - 0.5) * wa * 0.5:.0f}" cy="{FY(2.5 - 0.4 * k):.0f}" r="9" fill="{AMAR}" stroke="{TINTA}" stroke-width="3"/>' for k in range(6))
    s.append(f'<g id="{q("malla_p")}" opacity="0">{rombos}{anclas}</g>')
    s.append(clip("adhesivo_p", _rect(xa, FY(LOSA_H), wa, ha, "#9ca3af") + "".join(
        f'<path d="M{xa + 4:.0f},{FY(2.65 - 0.08 * k):.0f} h{wa - 8:.0f}" stroke="#6b7280" stroke-width="4"/>' for k in range(33))))
    s.append(clip("piedra_p", _rect(xa, FY(LOSA_H), wa, ha, f"url(#{P}piedra)")))
    s.append(f'<g id="{q("huecos_p")}" opacity="0">' + "".join(
        f'<rect x="{xa + 6 + 18 * (k % 2):.0f}" y="{FY(1.9 - 0.55 * k):.0f}" width="44" height="40" fill="#e5e7eb" stroke="{TINTA}" stroke-width="3"/>' for k in range(3)) + '</g>')
    s.append(f'<g id="{q("piedra_cae")}" opacity="0">' + "".join(
        f'<g id="{q(f"piedra_cae_{k}")}"><rect x="{xa + 6 + 18 * (k % 2):.0f}" y="{FY(1.9 - 0.55 * k):.0f}" width="44" height="40" fill="url(#{P}piedra)" '
        f'stroke="{TINTA}" stroke-width="3"/></g>' for k in range(3)) + '</g>')
    return s


# ================================================================== mundo «interior2d» (lote D, 2026-12-20)
# Cuarto en corte: el muro del fondo en alzado (ventana, puerta, contacto), los muros laterales y la losa en corte, y el piso con sus
# capas dibujadas EXAGERADAS (esquema conceptual, no a escala). Usa las coordenadas de fachada2d (FX/FY, 6 m = 1000 px) para que los
# encuadres y la rotación de c11_estilos sirvan igual. Piso terminado en h = 0 (y = 1000).
I_VEN, I_PUE, I_TECHO = (2.0, 3.3, 1.05, 2.1), (4.35, 5.25, 2.1), 2.55
I_CON = (0.85, 0.35)                                   # contacto: x, altura (m)
TV, TA = 12, 5                                         # grosor dibujado: loseta 12 px, adhesivo 5 px (exagerado)
Y_V = 1000                                             # cara superior del firme
Y_N = Y_V - TA - TV                                    # cara superior de la loseta nueva sobre el firme
Y_S = Y_V - TV - TA - TV                               # cara superior de la loseta nueva sobre la vieja
INT_PIEZAS = ["piso_v", "v_flojas", "hueco_v", "grasa_v", "desnivel", "regla_i", "adh_s", "loseta_s", "s_rota", "s_hueca", "cota_alt",
              "puerta_roza", "puerta_ok", "adh_n", "adh_puntos", "llana_i", "loseta_n", "tienda", "junta_p", "junta_ok", "zoclo_i", "calor_i",
              "separadores", "boquilla_n", "boquilla_mal", "despega", "cubre_ok", "limpio_v", "golpes_i", "relleno_v", "junta_m", "agua_i"]
OPCIONALES += INT_PIEZAS
BARRIDO += ["adh_s", "loseta_s", "adh_n", "loseta_n", "boquilla_n", "limpio_v"]
APOYADOS |= {"zoclo_i", "regla_i", "separadores", "cubre_ok"}


def _losetas(y, x0=0.15, x1=5.85, col="#e7d3b0", junta="#8b7355", paso=0.5, alto=TV, extra=""):
    n = int(round((x1 - x0) / paso))
    return (f'<rect x="{FX(x0):.0f}" y="{y:.0f}" width="{(x1 - x0) * FK:.0f}" height="{alto}" fill="{col}" stroke="{TINTA}" stroke-width="3" {extra}/>'
            + "".join(f'<path d="M{FX(x0 + paso * k):.0f},{y:.0f} v{alto}" stroke="{junta}" stroke-width="3"/>' for k in range(1, n)))


def interior2d_svg(P, props):
    q = lambda i: f'{P}{i}'
    v0, v1, z0, z1 = I_VEN; p0, p1, hp = I_PUE
    s = [f'<defs><linearGradient id="{P}cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa3e8"/><stop offset="1" stop-color="#cdeafc"/></linearGradient>'
         f'<pattern id="{P}block" patternUnits="userSpaceOnUse" width="67" height="67"><rect width="67" height="67" fill="#9ca3af"/>'
         f'<path d="M0,0H67M0,33.5H67M0,0V33.5M33.5,33.5V67" stroke="#6b7280" stroke-width="4"/></pattern>'
         f'<pattern id="{P}concreto" patternUnits="userSpaceOnUse" width="90" height="90"><rect width="90" height="90" fill="#a1a1aa"/>'
         f'<circle cx="20" cy="22" r="4" fill="#8b8b93"/><circle cx="66" cy="60" r="3" fill="#8b8b93"/></pattern>'
         f'<pattern id="{P}tierra" patternUnits="userSpaceOnUse" width="70" height="70"><rect width="70" height="70" fill="#8b6a45"/>'
         f'<circle cx="16" cy="20" r="5" fill="#6f5233"/><circle cx="50" cy="48" r="4" fill="#6f5233"/></pattern>'
         f'<pattern id="{P}llana" patternUnits="userSpaceOnUse" width="14" height="{TA}"><rect width="7" height="{TA}" fill="#9ca3af"/></pattern></defs>']
    s.append(f'<rect x="-1200" y="-1200" width="3480" height="4320" fill="url(#{P}cielo)"/>')
    # exterior a los lados: bardas del patio (no se tocan) · terreno
    s.append(_rect(-600, FY(2.9), 640, 2.9 * FK, "#b5b0a8") + _rect(FX(6), FY(2.9), 640, 2.9 * FK, "#a8a29e"))
    s.append(f'<rect x="-1200" y="{Y_V:.0f}" width="3480" height="3000" fill="url(#{P}tierra)"/>')
    agua = _int_agua(P, props)
    s.append(agua[0])                                  # vecino_alto: detrás de la losa y de las bardas
    # losa y pretil en corte
    s.append(_rect(FX(-0.1), FY(I_TECHO + 0.15), 6.2 * FK, 0.15 * FK, f"url(#{P}concreto)") + _rect(FX(-0.1), FY(I_TECHO + 0.45), 0.15 * FK, 0.3 * FK, "#d6d3d1")
             + _rect(FX(5.95), FY(I_TECHO + 0.45), 0.15 * FK, 0.3 * FK, "#d6d3d1"))
    # muro del fondo (alzado) con vanos
    fondo = (f'M{FX(0.15):.0f},{FY(I_TECHO):.0f} H{FX(5.85):.0f} V{Y_V:.0f} H{FX(0.15):.0f} Z '
             f'M{FX(v0):.0f},{FY(z1):.0f} H{FX(v1):.0f} V{FY(z0):.0f} H{FX(v0):.0f} Z M{FX(p0):.0f},{FY(hp):.0f} H{FX(p1):.0f} V{Y_V:.0f} H{FX(p0):.0f} Z')
    s.append(f'<path d="{fondo}" fill-rule="evenodd" fill="#efe4d2"/>')
    s.append(_rect(FX(v0), FY(z1), (v1 - v0) * FK, (z1 - z0) * FK, "#4f86a8", "style='stroke:#334155;stroke-width:10'")
             + f'<path d="M{FX((v0 + v1) / 2):.0f},{FY(z1):.0f} V{FY(z0):.0f}" stroke="#334155" stroke-width="8"/>')
    s.append(f'<g id="{q("puerta_i")}">{_rect(FX(p0), FY(hp), (p1 - p0) * FK, hp * FK - 6, "#a16207")}'
             f'<circle cx="{FX(p0 + 0.12):.0f}" cy="{FY(1.0):.0f}" r="9" fill="{AMAR}" stroke="{TINTA}" stroke-width="3"/></g>')
    cx, cy = FX(I_CON[0]), FY(I_CON[1])
    s.append(f'<g id="{q("contacto_i")}"><rect x="{cx - 20:.0f}" y="{cy - 28:.0f}" width="40" height="56" rx="6" fill="#f8fafc" stroke="{TINTA}" stroke-width="4"/>'
             f'<rect x="{cx - 7:.0f}" y="{cy - 16:.0f}" width="4" height="12" fill="{TINTA}"/><rect x="{cx + 3:.0f}" y="{cy - 16:.0f}" width="4" height="12" fill="{TINTA}"/></g>')
    s.append(f'<path d="M{FX(3.0):.0f},{FY(I_TECHO):.0f} v40" stroke="{TINTA}" stroke-width="5"/><circle cx="{FX(3.0):.0f}" cy="{FY(I_TECHO) + 52:.0f}" r="16" fill="#fef9c3" stroke="{TINTA}" stroke-width="4"/>')
    # muros laterales en corte
    s.append(_rect(FX(0), FY(I_TECHO), 0.15 * FK, I_TECHO * FK + 2, f"url(#{P}block)") + _rect(FX(5.85), FY(I_TECHO), 0.15 * FK, I_TECHO * FK + 2, f"url(#{P}block)"))
    # firme (siempre) en corte
    s.append(_rect(FX(-0.1), Y_V, 6.2 * FK, 0.22 * FK, f"url(#{P}concreto)"))
    s.extend(_int_piso(P, props))
    s.extend(_int_vent(P, props))
    s.extend(_int_elec(P, props))
    s.extend(agua[1:])
    s.extend(_int_h(P, props))
    s.extend(_int_i(P, props))
    return f'<g id="{P}w2" transform="{_tr(props.get("vista", [540, 640, 1]), props.get("centro_y", 640))}">' + "".join(s) + "</g>"


def _int_piso(P, props):
    """Piso: loseta vieja, revisión (golpe, hueco, nivel, grasa), adhesivo, loseta nueva encima o sobre el firme, juntas, boquilla,
    piso que se levanta como tienda de campaña, puerta que roza."""
    q = lambda i: f'{P}{i}'
    s = []
    def clip(i, inner, op="0"):
        return (f'<clipPath id="{P}c_{i}"><rect id="{P}cr_{i}" x="-600" y="-600" width="2400" height="2400"/></clipPath>'
                f'<g id="{q(i)}" opacity="{op}" clip-path="url(#{P}c_{i})">{inner}</g>')
    FL = (1.4, 2.35, 4.15)                                                     # losetas viejas flojas (x de inicio, paso 0.5)
    s.append(f'<g id="{q("piso_v")}" opacity="0">{_losetas(Y_V - TV, col="#c9b48f", junta="#6b5a40")}</g>')
    s.append(f'<g id="{q("v_flojas")}" opacity="0">' + "".join(
        f'<rect id="{q(f"v_flojas_{k}")}" x="{FX(m):.0f}" y="{Y_V - TV:.0f}" width="{0.5 * FK:.0f}" height="{TV}" fill="#c9b48f" stroke="{ROJO}" stroke-width="5"/>'
        for k, m in enumerate(FL)) + '</g>')
    s.append(f'<g id="{q("relleno_v")}" opacity="0">' + "".join(
        f'<rect x="{FX(m):.0f}" y="{Y_V - TV:.0f}" width="{0.5 * FK:.0f}" height="{TV}" fill="#a8a29e" stroke="{VERDE}" stroke-width="5"/>' for m in FL) + '</g>')
    s.append(f'<g id="{q("hueco_v")}" opacity="0">' + "".join(
        f'<circle cx="{FX(m + 0.25):.0f}" cy="{Y_V - 40:.0f}" r="34" fill="none" stroke="{ROJO}" stroke-width="6" stroke-dasharray="12 8"/>'
        f'{_rotulo(FX(m + 0.25), Y_V - 86, "HUECO", ROJO, 26)}' for m in FL) + '</g>')
    s.append(f'<g id="{q("golpes_i")}" opacity="0">' + "".join(
        f'<path d="M{FX(m):.0f},{Y_V - 60:.0f} l-14,-22 M{FX(m):.0f},{Y_V - 60:.0f} l14,-22 M{FX(m):.0f},{Y_V - 64:.0f} v-26" stroke="{AMAR}" stroke-width="6" stroke-linecap="round"/>'
        for m in (0.6, 1.65, 2.6, 3.6, 4.4, 5.3)) + '</g>')
    s.append(f'<g id="{q("grasa_v")}" opacity="0">' + "".join(
        f'<ellipse cx="{FX(m):.0f}" cy="{Y_V - TV - 2:.0f}" rx="{r}" ry="7" fill="#3f2a14" opacity=".75"/>' for m, r in ((0.9, 46), (2.1, 60), (3.4, 38), (4.8, 52))) + '</g>')
    s.append(clip("limpio_v", f'<rect x="{FX(0.15):.0f}" y="{Y_V - TV - 4:.0f}" width="{5.7 * FK:.0f}" height="{TV + 4}" fill="#e7f5ff" opacity=".55"/>'))
    s.append(f'<g id="{q("desnivel")}" opacity="0"><path d="M{FX(2.0):.0f},{Y_V - TV:.0f} Q{FX(2.75):.0f},{Y_V - TV + 16:.0f} {FX(3.5):.0f},{Y_V - TV:.0f} Z" fill="#1c1917"/>'
             f'{_cota(FX(2.75) + 30, Y_V - TV - 6, FX(2.75) + 30, Y_V - TV + 12, "5 mm", FX(2.75) + 50, Y_V - TV - 30, ROJO, 30, "start")}</g>')
    s.append(f'<g id="{q("regla_i")}" opacity="0"><rect x="{FX(1.6):.0f}" y="{Y_V - TV - 16:.0f}" width="{2.3 * FK:.0f}" height="14" rx="4" fill="#cbd5e1" stroke="{TINTA}" stroke-width="4"/>'
             f'{_rotulo(FX(2.75), Y_V - TV - 28, "REGLA 2 M", "#334155", 24)}</g>')
    # sobre la loseta vieja
    s.append(clip("adh_s", f'<rect x="{FX(0.15):.0f}" y="{Y_V - TV - TA:.0f}" width="{5.7 * FK:.0f}" height="{TA}" fill="#9ca3af"/>'))
    s.append(clip("loseta_s", _losetas(Y_S, col="#f5f5f4", junta="#a8a29e", paso=0.6)))
    s.append(_grietas(P, "s_rota", [[(FX(m + 0.1), Y_S), (FX(m + 0.2), Y_S + 6), (FX(m + 0.3), Y_S + TV)] for m in FL], 5))
    s.append(f'<g id="{q("s_hueca")}" opacity="0">' + "".join(
        f'<circle cx="{FX(m + 0.25):.0f}" cy="{Y_S - 40:.0f}" r="34" fill="none" stroke="{ROJO}" stroke-width="6" stroke-dasharray="12 8"/>' for m in FL) + '</g>')
    p0, p1, hp = I_PUE
    s.append(f'<g id="{q("cota_alt")}" opacity="0">{_cota(FX(p0) - 30, Y_V, FX(p0) - 30, Y_S, "+1.5 CM", FX(p0) - 46, Y_S - 24, "#2563eb", 30, "end")}</g>')
    s.append(f'<g id="{q("puerta_roza")}" opacity="0"><rect x="{FX(p0) - 6:.0f}" y="{Y_S - 8:.0f}" width="{(p1 - p0) * FK + 12:.0f}" height="20" fill="{ROJO}" opacity=".85"/>'
             f'{_rotulo(FX((p0 + p1) / 2), Y_S - 22, "ROZA", ROJO, 30)}</g>')
    s.append(f'<g id="{q("puerta_ok")}" opacity="0"><rect x="{FX(p0):.0f}" y="{Y_S - 26:.0f}" width="{(p1 - p0) * FK:.0f}" height="20" fill="#efe4d2"/>'
             f'<path d="M{FX(p0):.0f},{Y_S - 26:.0f} H{FX(p1):.0f}" stroke="{VERDE}" stroke-width="6" stroke-dasharray="14 8"/></g>')
    # directo sobre el firme
    s.append(clip("adh_n", f'<rect x="{FX(0.15):.0f}" y="{Y_V - TA:.0f}" width="{5.7 * FK:.0f}" height="{TA}" fill="#9ca3af"/>'))
    s.append(f'<g id="{q("adh_puntos")}" opacity="0">' + "".join(
        f'<rect x="{FX(0.3 + 0.25 * k):.0f}" y="{Y_V - TA:.0f}" width="16" height="{TA}" fill="#9ca3af"/>' for k in range(23)) + '</g>')
    s.append(f'<g id="{q("llana_i")}" opacity="0"><rect x="{FX(0.15):.0f}" y="{Y_V - TA:.0f}" width="{5.7 * FK:.0f}" height="{TA}" fill="url(#{P}llana)"/></g>')
    s.append(clip("loseta_n", _losetas(Y_N, col="#f5f5f4", junta="#a8a29e", paso=0.6)))
    s.append(f'<g id="{q("separadores")}" opacity="0">' + "".join(
        f'<path d="M{FX(0.15 + 0.6 * k) - 7:.0f},{Y_N - 10:.0f} h14 M{FX(0.15 + 0.6 * k):.0f},{Y_N - 17:.0f} v14" stroke="#ec4899" stroke-width="5"/>' for k in range(1, 10)) + '</g>')
    s.append(clip("boquilla_n", "".join(f'<rect x="{FX(0.15 + 0.6 * k) - 3:.0f}" y="{Y_N - 2:.0f}" width="7" height="{TV + 2}" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>'
                                         for k in range(1, 10))))
    s.append(f'<g id="{q("boquilla_mal")}" opacity="0">' + "".join(
        f'<rect x="{FX(0.15 + 0.6 * k) - 5:.0f}" y="{Y_N - 1:.0f}" width="10" height="{TV}" fill="#1c1917"/><circle cx="{FX(0.15 + 0.6 * k) + 10:.0f}" cy="{Y_N - 5:.0f}" r="4" fill="#d6d3d1"/>'
        for k in range(1, 10)) + '</g>')
    # tienda de campaña: dos losetas se levantan en el centro (tapan su tramo plano)
    m0, m1, mc = 2.55, 3.75, 3.15
    s.append(f'<g id="{q("tienda")}" opacity="0"><rect x="{FX(m0):.0f}" y="{Y_N - 1:.0f}" width="{(m1 - m0) * FK:.0f}" height="{TV + 1}" fill="#efe4d2"/>'
             f'<path d="M{FX(m0):.0f},{Y_N + TV:.0f} L{FX(mc):.0f},{Y_N - 70:.0f} L{FX(m1):.0f},{Y_N + TV:.0f} L{FX(m1) - 14:.0f},{Y_N + TV:.0f} L{FX(mc):.0f},{Y_N - 56:.0f} '
             f'L{FX(m0) + 14:.0f},{Y_N + TV:.0f} Z" fill="#f5f5f4" stroke="{TINTA}" stroke-width="4"/>'
             f'<path d="M{FX(mc):.0f},{Y_N - 70:.0f} v-26 M{FX(mc) - 30:.0f},{Y_N - 80:.0f} l-18,-14 M{FX(mc) + 30:.0f},{Y_N - 80:.0f} l18,-14" stroke="{ROJO}" stroke-width="6" stroke-linecap="round"/></g>')
    s.append(f'<g id="{q("junta_p")}" opacity="0">' + "".join(
        f'<rect x="{FX(m) - 7:.0f}" y="{Y_N - 4:.0f}" width="14" height="{TV + TA + 4}" fill="{ROJO}"/><path d="M{FX(m):.0f},{Y_N - 14:.0f} l{d * 26:.0f},-14" stroke="{ROJO}" stroke-width="6"/>'
        for m, d in ((0.15, 1), (5.85, -1))) + f'{_rotulo(FX(0.6), Y_N - 40, "PEGADO", ROJO, 26)}</g>')
    s.append(f'<g id="{q("junta_ok")}" opacity="0">' + "".join(
        f'<rect x="{FX(m) + o:.0f}" y="{Y_N:.0f}" width="9" height="{TV + TA}" fill="#fde047" stroke="{TINTA}" stroke-width="2"/>' for m, o in ((0.15, 0), (5.85, -9)))
             + f'{_cota(FX(0.15), Y_N - 30, FX(0.15) + 26, Y_N - 30, "", 0, 0, VERDE, 10)}{_rotulo(FX(0.55), Y_N - 40, "5 MM", VERDE, 26)}</g>')
    s.append(f'<g id="{q("zoclo_i")}" opacity="0">' + "".join(_rect(FX(m), Y_N - 0.1 * FK, 0.5 * FK, 0.1 * FK, "#e7e5e4") for m in (0.15, 5.35)) + '</g>')
    v0, v1, z0, z1 = I_VEN
    s.append(f'<g id="{q("calor_i")}" opacity="0"><path d="M{FX(v0):.0f},{FY(z1):.0f} L{FX(v0 + 0.9):.0f},{Y_N:.0f} H{FX(v1 + 1.2):.0f} L{FX(v1):.0f},{FY(z0):.0f} Z" fill="#fde047" opacity=".35"/>'
             + "".join(f'<path d="M{FX(2.3 + 0.5 * k):.0f},{Y_N - 30:.0f} q12,-14 0,-28 q-12,-14 0,-28" stroke="#f97316" stroke-width="6" fill="none" stroke-linecap="round"/>' for k in range(5)) + '</g>')
    s.append(f'<g id="{q("junta_m")}" opacity="0"><rect x="{FX(3.15) - 5:.0f}" y="{Y_N:.0f}" width="10" height="{TV + TA}" fill="#fde047" stroke="{TINTA}" stroke-width="2"/>'
             f'<path d="M{FX(3.15):.0f},{Y_N - 12:.0f} v-60" stroke="{VERDE}" stroke-width="5" stroke-dasharray="10 8"/>{_rotulo(FX(3.15), Y_N - 84, "JUNTA", VERDE, 26)}</g>')
    s.append(f'<g id="{q("agua_i")}" opacity="0">' + "".join(
        f'<path d="M{FX(0.15 + 0.6 * k):.0f},{Y_N - 46 + 12 * (k % 3):.0f} q-8,13 0,19 q8,-6 0,-19" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>' for k in range(1, 10))
             + f'<rect x="{FX(0.3):.0f}" y="{Y_N - 4:.0f}" width="{5.4 * FK:.0f}" height="5" fill="{CYAN}" opacity=".7"/></g>')
    # loseta despegada: se levanta y se ve su reverso limpio
    s.append(f'<g id="{q("despega")}" opacity="0"><rect x="{FX(3.15):.0f}" y="{Y_N - 1:.0f}" width="{0.6 * FK:.0f}" height="{TV + TA + 1}" fill="#efe4d2"/>'
             f'<g transform="rotate(-24 {FX(3.15):.0f} {Y_N + TV:.0f})"><rect x="{FX(3.15):.0f}" y="{Y_N:.0f}" width="{0.6 * FK:.0f}" height="{TV}" fill="#f5f5f4" stroke="{TINTA}" stroke-width="4"/>'
             + "".join(f'<circle cx="{FX(3.2 + 0.12 * k):.0f}" cy="{Y_N + TV + 3:.0f}" r="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>' for k in range(4))
             + f'</g>{_rotulo(FX(3.45), Y_N - 70, "SIN PEGAR", ROJO, 26)}</g>')
    s.append(f'<g id="{q("cubre_ok")}" opacity="0"><rect x="{FX(3.15):.0f}" y="{Y_N - 60:.0f}" width="{0.6 * FK:.0f}" height="44" fill="#9ca3af" stroke="{TINTA}" stroke-width="4"/>'
             + "".join(f'<path d="M{FX(3.15) + 6:.0f},{Y_N - 54 + 8 * k:.0f} h{0.6 * FK - 12:.0f}" stroke="#6b7280" stroke-width="3"/>' for k in range(5))
             + f'{_rotulo(FX(3.45), Y_N - 72, "TODA CUBIERTA", VERDE, 24)}</g>')
    return s


INT_ELEC = ["poli_x", "ranura", "tubo_n", "caja_n", "resane_r", "extension", "multi", "empalme", "chispa", "calor_e", "quemado", "humo_e",
            "centro", "pastilla_off", "probador", "tierra", "calibre_d", "circuitos", "refri"]
INT_VENT = ["sol_techo", "aire_cal", "termo_alto", "termo_bajo", "ventila_a", "flujo_a", "atrapado", "techo_blanco", "toldo", "ventana_ab",
            "minisplit", "recibo"]
OPCIONALES += INT_ELEC + INT_VENT
APOYADOS |= {"refri", "multi"}
FLUYEN["flujo_a"] = (0.8, 0, -64)


def _contacto(cx, cy):
    return (f'<rect x="{cx - 20:.0f}" y="{cy - 28:.0f}" width="40" height="56" rx="6" fill="#f8fafc" stroke="{TINTA}" stroke-width="4"/>'
            f'<rect x="{cx - 7:.0f}" y="{cy - 16:.0f}" width="4" height="12" fill="{TINTA}"/><rect x="{cx + 3:.0f}" y="{cy - 16:.0f}" width="4" height="12" fill="{TINTA}"/>')


def _int_elec(P, props):
    """Instalación eléctrica en el muro del fondo (rayos X): tubo escondido, ranura y tubo nuevo, contacto nuevo, extensión improvisada con
    empalme de cinta, chispa y calor, centro de carga con pastillas, probador, tierra física, calibre y circuitos separados."""
    q = lambda i: f'{P}{i}'
    s = []
    c0, ch = I_CON
    c1 = 1.75
    s.append(f'<g id="{q("refri")}" opacity="0"><rect x="{FX(1.0):.0f}" y="{FY(1.75):.0f}" width="{0.75 * FK:.0f}" height="{1.75 * FK:.0f}" rx="12" fill="#e2e8f0" '
             f'stroke="{TINTA}" stroke-width="5"/><path d="M{FX(1.0):.0f},{FY(1.15):.0f} h{0.75 * FK:.0f} M{FX(1.65):.0f},{FY(1.55):.0f} v40 M{FX(1.65):.0f},{FY(0.95):.0f} v50" '
             f'stroke="{TINTA}" stroke-width="5"/></g>')
    s.append(f'<path id="{q("poli_x")}" opacity="0" d="M{FX(c0):.0f},{FY(I_TECHO):.0f} V{FY(ch) - 30:.0f} M{FX(c0):.0f},{FY(I_TECHO) + 10:.0f} H{FX(5.6):.0f} V{FY(1.9):.0f}" '
             f'stroke="#f97316" stroke-width="10" fill="none" stroke-dasharray="22 12"/>')
    s.append(f'<g id="{q("ranura")}" opacity="0"><rect x="{FX(c0):.0f}" y="{FY(ch + 0.07):.0f}" width="{(c1 - c0) * FK:.0f}" height="{0.14 * FK:.0f}" fill="#57534e" '
             f'stroke="{ROJO}" stroke-width="5" stroke-dasharray="14 8"/><rect x="{FX(c1) - 26:.0f}" y="{FY(ch) - 34:.0f}" width="52" height="68" fill="#57534e" stroke="{ROJO}" stroke-width="5"/></g>')
    s.append(f'<path id="{q("tubo_n")}" opacity="0" d="M{FX(c0):.0f},{FY(ch):.0f} H{FX(c1):.0f}" stroke="#f97316" stroke-width="14" stroke-linecap="round"/>')
    s.append(f'<g id="{q("caja_n")}" opacity="0">{_contacto(FX(c1), FY(ch))}</g>')
    s.append(f'<g id="{q("resane_r")}" opacity="0"><rect x="{FX(c0) + 22:.0f}" y="{FY(ch + 0.08):.0f}" width="{(c1 - c0) * FK - 50:.0f}" height="{0.16 * FK:.0f}" fill="#e8dcc6" '
             f'stroke="{VERDE}" stroke-width="4" stroke-dasharray="12 8"/></g>')
    ext = f'M{FX(c0) + 10:.0f},{FY(ch) + 10:.0f} Q{FX(1.1):.0f},{FY(0.05):.0f} {FX(1.35):.0f},{FY(0.55):.0f} T{FX(1.9):.0f},{FY(0.2):.0f}'
    s.append(f'<g id="{q("extension")}" opacity="0"><path d="{ext}" stroke="{TINTA}" stroke-width="7" fill="none"/>'
             + "".join(f'<path d="M{FX(m) - 8:.0f},{FY(h) - 8:.0f} h16" stroke="#64748b" stroke-width="5"/>' for m, h in ((1.22, 0.3), (1.6, 0.4))) + '</g>')
    s.append(f'<path id="{q("calor_e")}" opacity="0" d="{ext}" stroke="{ROJO}" stroke-width="22" fill="none" stroke-opacity=".45" stroke-linecap="round"/>')
    s.append(f'<g id="{q("multi")}" opacity="0"><rect x="{FX(1.85):.0f}" y="{FY(0.12):.0f}" width="{0.55 * FK:.0f}" height="{0.12 * FK:.0f}" rx="6" fill="#f8fafc" stroke="{TINTA}" stroke-width="4"/>'
             + "".join(f'<path d="M{FX(1.93 + 0.13 * k):.0f},{FY(0.12):.0f} q{10 + 8 * k},-{50 + 20 * k} {40 + 14 * k},-{70 + 26 * k}" stroke="{TINTA}" stroke-width="5" fill="none"/>'
                       for k in range(4)) + '</g>')
    ex, ey = FX(1.35), FY(0.55)
    s.append(f'<g id="{q("empalme")}" opacity="0"><ellipse cx="{ex:.0f}" cy="{ey:.0f}" rx="22" ry="13" fill="#1f2937" stroke="{TINTA}" stroke-width="3"/>'
             f'{_rotulo(ex, ey - 30, "CINTA", ROJO, 24)}</g>')
    s.append(f'<path id="{q("chispa")}" opacity="0" d="M{ex:.0f},{ey - 46:.0f} l10,30 l30,-6 l-22,22 l18,26 l-30,-10 l-10,30 l-6,-32 l-30,-4 l26,-16 Z" fill="{AMAR}" stroke="#f97316" stroke-width="3"/>')
    cx, cy = FX(c0), FY(ch)
    s.append(f'<g id="{q("quemado")}" opacity="0"><ellipse cx="{cx:.0f}" cy="{cy - 30:.0f}" rx="36" ry="58" fill="#1c1917" opacity=".7"/>{_contacto(cx, cy)}</g>')
    s.append(f'<g id="{q("humo_e")}" opacity="0">' + "".join(f'<circle cx="{cx + d:.0f}" cy="{cy - 90 - 30 * k:.0f}" r="{18 + 6 * k}" fill="#9ca3af" opacity=".6"/>'
                                                            for k, d in enumerate((0, 14, -10, 8))) + '</g>')
    bx, by = FX(5.42), FY(1.95)
    s.append(f'<g id="{q("centro")}" opacity="0"><rect x="{bx:.0f}" y="{by:.0f}" width="{0.38 * FK:.0f}" height="{0.5 * FK:.0f}" rx="4" fill="#94a3b8" stroke="{TINTA}" stroke-width="4"/>'
             + "".join(f'<rect x="{bx + 10 + 14 * k:.0f}" y="{by + 22:.0f}" width="10" height="26" fill="#f8fafc" stroke="{TINTA}" stroke-width="2"/>' for k in range(3))
             + f'{_rotulo(bx + 0.19 * FK, by - 10, "CENTRO DE CARGA", "#334155", 20)}</g>')
    s.append(f'<g id="{q("pastilla_off")}" opacity="0">' + "".join(f'<rect x="{bx + 10 + 14 * k:.0f}" y="{by + 36:.0f}" width="10" height="12" fill="{ROJO}"/>' for k in range(3))
             + f'{_rotulo(bx + 0.19 * FK, by + 0.5 * FK + 26, "APAGADO", ROJO, 22)}</g>')
    s.append(f'<g id="{q("probador")}" opacity="0"><rect x="{cx + 30:.0f}" y="{cy - 110:.0f}" width="16" height="96" rx="6" fill="#facc15" stroke="{TINTA}" stroke-width="3" '
             f'transform="rotate(30 {cx + 38:.0f} {cy - 14:.0f})"/><circle cx="{cx + 92:.0f}" cy="{cy - 110:.0f}" r="14" fill="{VERDE}" stroke="{TINTA}" stroke-width="3"/>'
             f'{_rotulo(cx + 92, cy - 136, "SIN CORRIENTE", VERDE, 22)}</g>')
    s.append(f'<g id="{q("tierra")}" opacity="0"><path d="M{cx:.0f},{cy + 26:.0f} V{Y_V + 0.6 * FK:.0f}" stroke="{VERDE}" stroke-width="8"/>'
             f'<path d="M{cx - 30:.0f},{Y_V + 0.6 * FK:.0f} h60 M{cx - 20:.0f},{Y_V + 0.6 * FK + 12:.0f} h40 M{cx - 10:.0f},{Y_V + 0.6 * FK + 24:.0f} h20" stroke="{VERDE}" stroke-width="6"/>'
             f'{_rotulo(cx + 70, Y_V + 0.6 * FK + 10, "TIERRA", VERDE, 24)}</g>')
    dx, dy = FX(3.2), FY(1.6)
    s.append(f'<g id="{q("calibre_d")}" opacity="0"><circle cx="{dx:.0f}" cy="{dy:.0f}" r="150" fill="#f8fafc" stroke="{TINTA}" stroke-width="6"/>'
             f'<circle cx="{dx - 60:.0f}" cy="{dy:.0f}" r="16" fill="#b45309" stroke="{TINTA}" stroke-width="4"/><circle cx="{dx + 55:.0f}" cy="{dy:.0f}" r="34" fill="#b45309" stroke="{TINTA}" stroke-width="4"/>'
             f'{_rotulo(dx - 60, dy + 60, "DELGADO", ROJO, 22)}{_rotulo(dx + 55, dy + 70, "CAL. 12", VERDE, 24)}</g>')
    s.append(f'<g id="{q("circuitos")}" opacity="0"><path d="M{bx:.0f},{by + 20:.0f} H{FX(c0):.0f} V{FY(ch) - 30:.0f}" stroke="#f97316" stroke-width="8" fill="none" stroke-dasharray="20 10"/>'
             f'<path d="M{bx + 20:.0f},{by:.0f} V{FY(I_TECHO) + 24:.0f} H{FX(3.0):.0f}" stroke="#2563eb" stroke-width="8" fill="none" stroke-dasharray="20 10"/>'
             f'<path d="M{bx:.0f},{by + 50:.0f} H{FX(c1):.0f} V{FY(ch) - 30:.0f}" stroke="#a855f7" stroke-width="8" fill="none" stroke-dasharray="20 10"/></g>')
    return s


def _int_vent(P, props):
    """Cuarto que se calienta: sol en la losa, aire caliente atrapado arriba, termómetro, ventila alta, ventilación cruzada, techo blanco,
    toldo sobre la ventana, ventana abierta, minisplit y recibo de luz."""
    q = lambda i: f'{P}{i}'
    s = []
    v0, v1, z0, z1 = I_VEN
    top = FY(I_TECHO + 0.15)
    s.append(f'<g id="{q("sol_techo")}" opacity="0">' + "".join(
        f'<path d="M{FX(m) + 60:.0f},{top - 220:.0f} L{FX(m):.0f},{top - 8:.0f}" stroke="#facc15" stroke-width="10" stroke-linecap="round" stroke-dasharray="26 16"/>' for m in (0.8, 2.0, 3.2, 4.4, 5.4))
             + "".join(f'<path d="M{FX(m):.0f},{FY(I_TECHO) + 16:.0f} q12,14 0,28 q-12,14 0,28" stroke="{ROJO}" stroke-width="6" fill="none" stroke-linecap="round"/>' for m in (1.0, 2.2, 3.6, 4.8)) + '</g>')
    s.append(f'<g id="{q("aire_cal")}" opacity="0"><rect x="{FX(0.15):.0f}" y="{FY(I_TECHO):.0f}" width="{5.7 * FK:.0f}" height="{0.75 * FK:.0f}" fill="{ROJO}" opacity=".22"/>'
             f'{_rotulo(FX(1.2), FY(2.05), "AIRE CALIENTE", ROJO, 28)}</g>')
    def termo(i, nivel, txt, col):
        x, y0, y1 = FX(0.55), FY(1.95), FY(1.1)
        return (f'<g id="{q(i)}" opacity="0"><rect x="{x - 14:.0f}" y="{y0:.0f}" width="28" height="{y1 - y0:.0f}" rx="14" fill="#f8fafc" stroke="{TINTA}" stroke-width="4"/>'
                f'<rect x="{x - 7:.0f}" y="{y1 - (y1 - y0) * nivel:.0f}" width="14" height="{(y1 - y0) * nivel:.0f}" fill="{col}"/><circle cx="{x:.0f}" cy="{y1 + 10:.0f}" r="20" fill="{col}" stroke="{TINTA}" stroke-width="4"/>'
                f'{_rotulo(x + 70, y0 + 30, txt, col, 34)}</g>')
    s.append(termo("termo_alto", 0.9, "38°", ROJO))
    s.append(termo("termo_bajo", 0.55, "31°", "#2563eb"))
    s.append(f'<g id="{q("ventila_a")}" opacity="0"><rect x="{FX(0):.0f}" y="{FY(2.45):.0f}" width="{0.15 * FK:.0f}" height="{0.35 * FK:.0f}" fill="#1e293b"/>'
             + "".join(f'<path d="M{FX(0):.0f},{FY(2.42 - 0.08 * k):.0f} h{0.15 * FK:.0f}" stroke="#94a3b8" stroke-width="4"/>' for k in range(4))
             + f'{_rotulo(FX(0.75), FY(2.3), "SALIDA ALTA", VERDE, 26)}</g>')
    fl = f'M{FX(3.3):.0f},{FY(1.4):.0f} C{FX(2.2):.0f},{FY(1.2):.0f} {FX(0.9):.0f},{FY(1.6):.0f} {FX(0.3):.0f},{FY(2.25):.0f} L{FX(-0.6):.0f},{FY(2.4):.0f}'
    s.append(f'<g id="{q("flujo_a")}" opacity="0"><path d="{fl}" stroke="{CYAN}" stroke-width="14" fill="none" stroke-dasharray="34 18" stroke-linecap="round"/>'
             f'<path d="M{FX(-0.45):.0f},{FY(2.25):.0f} L{FX(-0.6):.0f},{FY(2.4):.0f} L{FX(-0.38):.0f},{FY(2.5):.0f}" stroke="{CYAN}" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
    s.append(f'<g id="{q("atrapado")}" opacity="0">' + "".join(
        f'<path d="M{FX(m) - 50:.0f},{FY(2.25):.0f} a50,30 0 1,1 100,0 a50,30 0 1,1 -60,10" stroke="{ROJO}" stroke-width="7" fill="none"/>' for m in (1.5, 3.0, 4.5))
             + f'{_rotulo(FX(3.0), FY(2.42), "NO SALE", ROJO, 28)}</g>')
    s.append(f'<g id="{q("techo_blanco")}" opacity="0"><rect x="{FX(-0.1):.0f}" y="{top - 12:.0f}" width="{6.2 * FK:.0f}" height="12" fill="#ffffff" stroke="{TINTA}" stroke-width="3"/>'
             + "".join(f'<path d="M{FX(m):.0f},{top - 20:.0f} l40,-110 m-22,10 l22,-10 l6,24" stroke="#facc15" stroke-width="8" fill="none" stroke-linecap="round"/>' for m in (1.0, 2.6, 4.2))
             + '</g>')
    s.append(f'<g id="{q("toldo")}" opacity="0"><path d="M{FX(v0 - 0.15):.0f},{FY(z1 + 0.35):.0f} H{FX(v1 + 0.15):.0f} L{FX(v1 + 0.05):.0f},{FY(z1 + 0.05):.0f} H{FX(v0 - 0.05):.0f} Z" '
             f'fill="#4d7c5a" stroke="{TINTA}" stroke-width="5"/><rect x="{FX(v0):.0f}" y="{FY(z1):.0f}" width="{(v1 - v0) * FK:.0f}" height="{0.4 * FK:.0f}" fill="#0f172a" opacity=".35"/></g>')
    s.append(f'<g id="{q("ventana_ab")}" opacity="0"><rect x="{FX((v0 + v1) / 2):.0f}" y="{FY(z1):.0f}" width="{(v1 - v0) / 2 * FK:.0f}" height="{(z1 - z0) * FK:.0f}" fill="#9fc4dc" '
             f'stroke="#334155" stroke-width="8"/><path d="M{FX(v1) - 20:.0f},{FY((z0 + z1) / 2):.0f} h-50 m14,-14 l-14,14 l14,14" stroke="{TINTA}" stroke-width="6" fill="none"/></g>')
    s.append(f'<g id="{q("minisplit")}" opacity="0"><rect x="{FX(3.55):.0f}" y="{FY(2.45):.0f}" width="{0.7 * FK:.0f}" height="{0.22 * FK:.0f}" rx="14" fill="#f8fafc" stroke="{TINTA}" stroke-width="5"/>'
             f'<path d="M{FX(3.65):.0f},{FY(2.28):.0f} h{0.5 * FK:.0f}" stroke="#94a3b8" stroke-width="4"/></g>')
    rx, ry = FX(4.6), FY(1.75)
    s.append(f'<g id="{q("recibo")}" opacity="0"><rect x="{rx - 70:.0f}" y="{ry - 90:.0f}" width="140" height="180" rx="8" fill="#f8fafc" stroke="{TINTA}" stroke-width="5" transform="rotate(6 {rx:.0f} {ry:.0f})"/>'
             f'{_rotulo(rx, ry - 30, "LUZ", "#334155", 30)}{_rotulo(rx, ry + 30, "$$$", ROJO, 44)}<path d="M{rx + 90:.0f},{ry + 40:.0f} v-90 m-20,20 l20,-20 l20,20" stroke="{ROJO}" stroke-width="9" fill="none"/></g>')
    return s


INT_AGUA = ["vecino_alto", "castillo_i", "viga_i", "cimiento_i", "base_t", "base_mal", "tinaco_m", "tinaco_c", "agua_tc", "peso_c", "peso_m", "flecha_l",
            "grieta_l", "carga_t", "carga_c", "goteo_t", "mancha_techo", "tubo_t", "conexion_ok", "conexion_mal", "flotador", "sin_tapa", "nivel_b",
            "lavabo", "tubo_v", "sarro_d", "fuga_t", "mancha_m", "llave_paso", "cerrada_t", "ranura_t", "tubo_nv", "union_t", "manometro", "manometro_baja",
            "resane_t", "azulejo_t", "rompe_t", "detector"]
OPCIONALES += INT_AGUA
APOYADOS |= {"base_t", "tinaco_m", "tinaco_c", "lavabo"}
TOP = FY(I_TECHO + 0.15)                               # cara superior de la losa (y = 550)


def _tinaco(x0, y_base, extra=""):
    w, h = 1.1 * FK, 1.3 * FK
    return (f'<rect x="{x0:.0f}" y="{y_base - h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="26" fill="#1f2937" stroke="{TINTA}" stroke-width="5" {extra}/>'
            + "".join(f'<path d="M{x0 + 6:.0f},{y_base - h * k:.0f} h{w - 12:.0f}" stroke="#374151" stroke-width="6"/>' for k in (0.25, 0.5, 0.75))
            + f'<rect x="{x0 + w * 0.3:.0f}" y="{y_base - h - 14:.0f}" width="{w * 0.4:.0f}" height="18" rx="6" fill="#111827" stroke="{TINTA}" stroke-width="3"/>')


def _int_agua(P, props):
    """Tinaco en la azotea del cuarto (sobre el muro con castillo y viga, o a media losa), su camino de cargas hasta la cimentación,
    flecha y grietas de la losa; conexiones, flotador y tapa; tubería del muro (rayos X), fuga, llave de paso, prueba de presión."""
    q = lambda i: f'{P}{i}'
    s = []
    s.append(f'<g id="{q("vecino_alto")}" opacity="0">{_rect(-700, FY(6.5), 2500, FY(I_TECHO) - FY(6.5), "#d6cfc2")}'
             + "".join(f'<rect x="{x}" y="{FY(5.2):.0f}" width="150" height="110" fill="#64748b" stroke="{TINTA}" stroke-width="4"/>' for x in (-380, 210, 760, 1350))
             + f'{_rotulo(870, FY(4.6), "VECINO", TINTA, 26)}</g>')
    s.append(f'<g id="{q("castillo_i")}" opacity="0">{_rect(FX(0), FY(I_TECHO), 0.15 * FK, I_TECHO * FK, f"url(#{P}concreto)")}'
             f'{_rotulo(FX(0.08), FY(1.3), "CASTILLO", "#334155", 22)}</g>')
    s.append(f'<g id="{q("viga_i")}" opacity="0">{_rect(FX(0), FY(I_TECHO), 0.45 * FK, 0.25 * FK, f"url(#{P}concreto)")}'
             f'{_rotulo(FX(0.6), FY(I_TECHO - 0.15), "VIGA", "#334155", 22)}</g>')
    s.append(f'<g id="{q("cimiento_i")}" opacity="0">{_rect(FX(-0.25), Y_V + 0.35 * FK, 0.65 * FK, 0.3 * FK, f"url(#{P}concreto)")}'
             f'{_rect(FX(0), Y_V + 0.22 * FK, 0.15 * FK, 0.14 * FK, f"url(#{P}concreto)")}{_rotulo(FX(0.08), Y_V + 0.8 * FK, "CIMIENTO", "#fde68a", 22)}</g>')
    bm = 0.2 * FK
    s.append(f'<g id="{q("base_t")}" opacity="0">{_rect(FX(-0.05), TOP - bm, 1.25 * FK, bm, f"url(#{P}block)")}</g>')
    s.append(f'<g id="{q("base_mal")}" opacity="0"><path d="M{FX(-0.05):.0f},{TOP:.0f} L{FX(1.2):.0f},{TOP:.0f} L{FX(1.2):.0f},{TOP - bm * 0.5:.0f} L{FX(-0.05):.0f},{TOP - bm * 1.3:.0f} Z" '
             f'fill="url(#{P}block)" stroke="{ROJO}" stroke-width="6"/>{_rotulo(FX(0.6), TOP + 40, "CHUECA", ROJO, 26)}</g>')
    s.append(f'<g id="{q("tinaco_m")}" opacity="0">{_tinaco(FX(0.02), TOP - bm)}</g>')
    s.append(f'<g id="{q("tinaco_c")}" opacity="0">{_tinaco(FX(2.45), TOP)}</g>')
    s.append(f'<g id="{q("agua_tc")}" opacity="0"><rect x="{FX(2.45) + 10:.0f}" y="{TOP - 1.1 * FK:.0f}" width="{1.1 * FK - 20:.0f}" height="{1.1 * FK - 10:.0f}" rx="18" fill="{CYAN}" opacity=".8"/></g>')
    s.append(f'<g id="{q("peso_c")}" opacity="0">{_rotulo(FX(3.0), TOP - 1.3 * FK - 40, "≈ 1.1 T", ROJO, 44)}</g>')
    s.append(f'<g id="{q("peso_m")}" opacity="0">{_rotulo(FX(0.57), TOP - bm - 1.3 * FK - 40, "≈ 1.1 T", VERDE, 44)}</g>')
    s.append(f'<g id="{q("flecha_l")}" opacity="0"><path d="M{FX(0.15):.0f},{FY(I_TECHO) + 4:.0f} Q{FX(3.0):.0f},{FY(I_TECHO) + 70:.0f} {FX(5.85):.0f},{FY(I_TECHO) + 4:.0f}" '
             f'stroke="{ROJO}" stroke-width="8" fill="none" stroke-dasharray="20 10"/></g>')
    s.append(_grietas(P, "grieta_l", [[(FX(2.7), FY(I_TECHO) + 6), (FX(2.85), FY(I_TECHO) + 40), (FX(2.75), FY(I_TECHO) + 70)],
                                      [(FX(3.3), FY(I_TECHO) + 6), (FX(3.2), FY(I_TECHO) + 36), (FX(3.35), FY(I_TECHO) + 64)]], 6))
    def flechas(x, y0, y1, col):
        return (f'<path d="M{x:.0f},{y0:.0f} V{y1:.0f}" stroke="{col}" stroke-width="12"/><path d="M{x - 24:.0f},{y1 - 30:.0f} l24,30 l24,-30" stroke="{col}" stroke-width="12" fill="none"/>')
    s.append(f'<g id="{q("carga_t")}" opacity="0">{flechas(FX(0.3), TOP - bm - 60, FY(I_TECHO) + 30, VERDE)}{flechas(FX(0.08), FY(I_TECHO) + 60, Y_V + 0.3 * FK, VERDE)}</g>')
    s.append(f'<g id="{q("carga_c")}" opacity="0">{flechas(FX(3.0), TOP - 1.0 * FK, FY(I_TECHO) + 80, ROJO)}</g>')
    s.append(f'<g id="{q("goteo_t")}" opacity="0">' + "".join(
        f'<path d="M{FX(1.2) + 6 * k:.0f},{TOP - bm - 30 + 22 * k:.0f} q-7,12 0,17 q7,-5 0,-17" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>' for k in range(4))
             + f'<ellipse cx="{FX(1.35):.0f}" cy="{TOP - 4:.0f}" rx="40" ry="8" fill="{CYAN}" opacity=".7"/></g>')
    s.append(f'<g id="{q("mancha_techo")}" opacity="0"><ellipse cx="{FX(1.4):.0f}" cy="{FY(I_TECHO) + 18:.0f}" rx="90" ry="22" fill="#78716c" opacity=".6"/>'
             f'<ellipse cx="{FX(1.4):.0f}" cy="{FY(I_TECHO) + 14:.0f}" rx="50" ry="12" fill="#57534e" opacity=".6"/></g>')
    s.append(f'<path id="{q("tubo_t")}" opacity="0" d="M{FX(1.1):.0f},{TOP - bm - 24:.0f} H{FX(1.55):.0f} V{FY(I_TECHO - 0.3):.0f}" stroke="#e5e7eb" stroke-width="14" fill="none" '
             f'stroke-linejoin="round"/>')
    s.append(f'<g id="{q("conexion_ok")}" opacity="0"><circle cx="{FX(1.32):.0f}" cy="{TOP - bm - 24:.0f}" r="16" fill="#2563eb" stroke="{TINTA}" stroke-width="3"/>'
             f'<rect x="{FX(1.45) - 9:.0f}" y="{TOP - bm - 38:.0f}" width="18" height="28" fill="{AMAR}" stroke="{TINTA}" stroke-width="3"/>'
             f'{_rotulo(FX(1.45), TOP - bm - 60, "LLAVE + UNIÓN", VERDE, 22)}</g>')
    s.append(f'<g id="{q("conexion_mal")}" opacity="0"><circle cx="{FX(1.3):.0f}" cy="{TOP - bm - 24:.0f}" r="22" fill="none" stroke="{ROJO}" stroke-width="6"/>'
             f'{_rotulo(FX(1.3), TOP - bm - 56, "RÍGIDA", ROJO, 24)}</g>')
    s.append(f'<g id="{q("flotador")}" opacity="0"><path d="M{FX(0.95):.0f},{TOP - bm - 1.15 * FK:.0f} l-60,60" stroke="#e5e7eb" stroke-width="6"/>'
             f'<circle cx="{FX(0.95) - 66:.0f}" cy="{TOP - bm - 1.15 * FK + 66:.0f}" r="18" fill="#f8fafc" stroke="{TINTA}" stroke-width="3"/></g>')
    s.append(f'<g id="{q("sin_tapa")}" opacity="0"><rect x="{FX(0.02) + 0.3 * 1.1 * FK:.0f}" y="{TOP - bm - 1.3 * FK - 40:.0f}" width="{0.44 * FK:.0f}" height="18" rx="6" fill="#111827" '
             f'transform="rotate(-25 {FX(0.6):.0f} {TOP - bm - 1.3 * FK:.0f})"/>' + "".join(
        f'<circle cx="{FX(0.4) + 26 * k:.0f}" cy="{TOP - bm - 1.3 * FK - 60 - 14 * (k % 2):.0f}" r="5" fill="{TINTA}"/>' for k in range(5)) + '</g>')
    s.append(f'<g id="{q("nivel_b")}" opacity="0"><rect x="{FX(0.05):.0f}" y="{TOP - bm - 26:.0f}" width="{1.1 * FK:.0f}" height="20" rx="6" fill="#facc15" stroke="{TINTA}" stroke-width="4"/>'
             f'<rect x="{FX(0.6) - 18:.0f}" y="{TOP - bm - 22:.0f}" width="36" height="12" rx="6" fill="#bbf7d0" stroke="{TINTA}" stroke-width="2"/></g>')
    # tubería del cuarto (rayos X en el muro del fondo)
    lx, ly = FX(1.4), FY(0.85)
    s.append(f'<g id="{q("lavabo")}" opacity="0"><path d="M{lx - 90:.0f},{ly:.0f} h180 q-10,70 -90,70 q-80,0 -90,-70 Z" fill="#f8fafc" stroke="{TINTA}" stroke-width="5"/>'
             f'<path d="M{lx:.0f},{ly + 70:.0f} v{0.6 * FK:.0f}" stroke="#94a3b8" stroke-width="12"/><path d="M{lx - 10:.0f},{ly - 40:.0f} h40 v18" stroke="#94a3b8" stroke-width="10" fill="none"/></g>')
    s.append(f'<g id="{q("azulejo_t")}" opacity="0"><rect x="{FX(0.55):.0f}" y="{FY(1.4):.0f}" width="{1.7 * FK:.0f}" height="{1.4 * FK:.0f}" fill="#dbeafe" opacity=".85"/>'
             + "".join(f'<path d="M{FX(0.55):.0f},{FY(1.4) + 0.2 * FK * k:.0f} h{1.7 * FK:.0f}" stroke="#93c5fd" stroke-width="3"/>' for k in range(1, 7)) + '</g>')
    XB, HA = FX(1.85), FY(2.3)                             # bajada (izq. de la ventana) y línea alta (sobre la puerta)
    ruta = f'M{FX(5.85):.0f},{HA:.0f} H{XB:.0f} V{ly - 30:.0f} H{lx + 20:.0f}'
    s.append(f'<path id="{q("tubo_v")}" opacity="0" d="{ruta}" stroke="#78716c" stroke-width="12" fill="none" stroke-dasharray="20 10"/>')
    s.append(f'<path id="{q("tubo_nv")}" opacity="0" d="{ruta}" stroke="{VERDE}" stroke-width="14" fill="none" stroke-linejoin="round"/>')
    s.append(f'<g id="{q("ranura_t")}" opacity="0"><path d="{ruta}" stroke="#57534e" stroke-width="34" fill="none" stroke-linejoin="round"/>'
             f'<path d="{ruta}" stroke="{ROJO}" stroke-width="4" fill="none" stroke-dasharray="12 8"/></g>')
    s.append(f'<g id="{q("union_t")}" opacity="0">' + "".join(f'<rect x="{FX(m) - 14:.0f}" y="{HA - 14:.0f}" width="28" height="28" fill="{AMAR}" stroke="{TINTA}" stroke-width="3"/>'
                                                            for m in (3.0, 4.0)) + '</g>')
    fx_, fy_ = XB, FY(1.15)
    s.append(f'<g id="{q("fuga_t")}" opacity="0">' + "".join(f'<path d="M{fx_ + 8 * k - 12:.0f},{fy_ + 12 + 26 * k:.0f} q-7,12 0,17 q7,-5 0,-17" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>'
                                                           for k in range(4)) + f'<circle cx="{fx_:.0f}" cy="{fy_:.0f}" r="24" fill="none" stroke="{ROJO}" stroke-width="6"/></g>')
    s.append(f'<g id="{q("mancha_m")}" opacity="0"><path d="M{fx_ - 110:.0f},{Y_V:.0f} q20,-120 110,-150 q90,30 110,150 Z" fill="#78716c" opacity=".55"/></g>')
    vx, vy = FX(5.55), HA
    s.append(f'<g id="{q("llave_paso")}" opacity="0"><circle cx="{vx:.0f}" cy="{vy:.0f}" r="22" fill="#2563eb" stroke="{TINTA}" stroke-width="4"/>'
             f'<path d="M{vx:.0f},{vy - 22:.0f} v-34 h40" stroke="{TINTA}" stroke-width="8" fill="none"/>{_rotulo(vx - 20, vy - 74, "LLAVE DE PASO", "#2563eb", 22)}</g>')
    s.append(f'<g id="{q("cerrada_t")}" opacity="0"><path d="M{vx - 26:.0f},{vy - 26:.0f} l52,52 M{vx + 26:.0f},{vy - 26:.0f} l-52,52" stroke="{ROJO}" stroke-width="8"/>'
             f'{_rotulo(vx - 20, vy + 60, "CERRADA", ROJO, 22)}</g>')
    def mano(i, ang, col, txt):
        mx, my = FX(3.85), FY(1.75)
        return (f'<g id="{q(i)}" opacity="0"><path d="M{mx:.0f},{HA:.0f} V{my - 50:.0f}" stroke="#94a3b8" stroke-width="10"/>'
                f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="50" fill="#f8fafc" stroke="{TINTA}" stroke-width="6"/>'
                f'<path d="M{mx:.0f},{my:.0f} l{40 * __import__("math").cos(ang):.0f},{-40 * __import__("math").sin(ang):.0f}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
                f'{_rotulo(mx, my - 66, txt, col, 24)}</g>')
    s.append(mano("manometro", 1.2, VERDE, "NO BAJA"))
    s.append(mano("manometro_baja", 2.6, ROJO, "BAJA"))
    s.append(f'<g id="{q("resane_t")}" opacity="0"><path d="{ruta}" stroke="#e8dcc6" stroke-width="30" fill="none" stroke-linejoin="round"/></g>')
    s.append(f'<g id="{q("rompe_t")}" opacity="0"><path d="M{fx_ - 90:.0f},{FY(1.35):.0f} l60,-20 l70,14 l40,40 l-20,60 l-90,10 l-60,-40 Z" fill="#57534e" stroke="{ROJO}" stroke-width="6"/></g>')
    s.append(f'<g id="{q("detector")}" opacity="0"><rect x="{XB + 24:.0f}" y="{FY(1.7):.0f}" width="60" height="90" rx="10" fill="#facc15" stroke="{TINTA}" stroke-width="4"/>'
             f'<circle cx="{XB + 54:.0f}" cy="{FY(1.7) + 28:.0f}" r="12" fill="{VERDE}"/>{_rotulo(XB + 54, FY(1.7) - 14, "DETECTOR", "#334155", 22)}</g>')
    sx, sy = FX(3.2), FY(1.75)
    s.append(f'<g id="{q("sarro_d")}" opacity="0"><circle cx="{sx:.0f}" cy="{sy:.0f}" r="130" fill="#f8fafc" stroke="{TINTA}" stroke-width="6"/>'
             f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="70" fill="#a16207" stroke="{TINTA}" stroke-width="5"/><circle cx="{sx:.0f}" cy="{sy:.0f}" r="26" fill="{CYAN}"/>'
             f'{_rotulo(sx, sy + 110, "SARRO", ROJO, 26)}</g>')
    return s


INT_H = ["muro_liso",
         # cocina
         "mueble_v", "estufa_v", "mueble_n", "estufa_n", "bajada_d", "registro_c", "desague_v", "desague_n", "desague_mal", "agua_est", "olor_c",
         "ranura_p", "firme_r", "pend_ok", "gas_v", "gas_n", "manguera", "llave_g", "campana", "grasa_c",
         # calentador
         "cal_in", "sin_chim", "hollin", "co_nube", "detector_co", "cal_out", "chim_out", "humo_out", "cota_chim", "tubo_c", "tubo_f", "gas_out",
         "llave_c", "alivio", "cilindro",
         # escalera
         "esc_ok", "hueco_ok", "esc_mal", "hueco_mal", "golpe_e", "cota_h", "cota_hm", "cota_l", "paso_d", "cinta_e", "trazo_e", "barandal"]
OPCIONALES += INT_H
APOYADOS |= {"mueble_v", "mueble_n", "estufa_v", "estufa_n", "cilindro", "esc_ok", "esc_mal"}
ESC_P, ESC_H, ESC_X0 = 0.18, 0.28, 0.2                  # peralte y huella (escalera bien) · arranque
ESC_PM, ESC_HM, ESC_XM = 0.27, 0.22, 2.0                # escalera mal: peralte alto, huella corta


def _escalon(x0, p, h, n, fill, P):
    """Perfil en corte de una escalera de n peraltes que arranca en x0 (m) desde el piso."""
    d = f"M{FX(x0):.0f},{Y_V:.0f}"
    for k in range(n):
        d += f" V{FY(p * (k + 1)):.0f} H{FX(x0 + h * (k + 1)):.0f}"
    xe = x0 + h * n
    d += f" V{Y_V:.0f} Z"
    huellas = "".join(f'<path d="M{FX(x0 + h * k):.0f},{FY(p * (k + 1)) + 3:.0f} H{FX(x0 + h * (k + 1)):.0f}" stroke="#e7e5e4" stroke-width="8"/>' for k in range(n))
    return f'<path d="{d}" fill="{fill}" stroke="{TINTA}" stroke-width="5"/>' + huellas, xe


def _int_h(P, props):
    """Lote H: mover la cocina (desagüe con pendiente, gas, campana) · calentador de gas (adentro vs patio, chimenea, CO) ·
    escalera en corte (peralte, huella, altura libre bajo la losa). Esquema conceptual."""
    q = lambda i: f'{P}{i}'
    s = []
    g = lambda i, body: s.append(f'<g id="{q(i)}" opacity="0">{body}</g>')
    g("muro_liso", _rect(FX(0.15), FY(I_TECHO), 5.7 * FK, I_TECHO * FK, "#efe4d2"))
    # ---------------- cocina
    def mueble(x0, x1, tarja):
        b = _rect(FX(x0), FY(0.9), (x1 - x0) * FK, 0.9 * FK, "#f8fafc", f"style='stroke:{TINTA};stroke-width:5'")
        b += _rect(FX(x0) - 8, FY(0.95), (x1 - x0) * FK + 16, 0.06 * FK, "#a8a29e", f"style='stroke:{TINTA};stroke-width:4'")
        b += "".join(f'<path d="M{FX(m):.0f},{FY(0.82):.0f} V{FY(0.08):.0f}" stroke="#cbd5e1" stroke-width="4"/>' for m in [x0 + (x1 - x0) * k / 3 for k in (1, 2)])
        b += f'<path d="M{FX(tarja) - 60:.0f},{FY(0.95):.0f} q60,40 120,0" fill="#94a3b8" stroke="{TINTA}" stroke-width="4"/>'
        b += f'<path d="M{FX(tarja) + 20:.0f},{FY(0.95):.0f} v-40 h-34 v14" stroke="#94a3b8" stroke-width="8" fill="none"/>'
        return b
    def estufa(x0):
        return (_rect(FX(x0), FY(0.92), 0.6 * FK, 0.92 * FK, "#e5e7eb", f"style='stroke:{TINTA};stroke-width:5'")
                + _rect(FX(x0) + 14, FY(0.6), 0.6 * FK - 28, 0.4 * FK, "#1f2937")
                + "".join(f'<ellipse cx="{FX(x0 + 0.15 + 0.3 * k):.0f}" cy="{FY(0.94):.0f}" rx="22" ry="6" fill="{TINTA}"/>' for k in (0, 1)))
    g("mueble_v", mueble(2.0, 3.4, 2.7))
    g("estufa_v", estufa(3.5))
    g("mueble_n", mueble(0.9, 2.0, 1.4))
    g("estufa_n", estufa(0.25))
    yb = Y_V + 0.11 * FK
    g("bajada_d", f'<path d="M{FX(2.95):.0f},{yb:.0f} V{Y_V + 0.9 * FK:.0f}" stroke="#57534e" stroke-width="22"/>{_rotulo(FX(2.95) + 70, Y_V + 0.6 * FK, "BAJADA", "#fde68a", 22)}')
    g("registro_c", _rect(FX(2.8), Y_V - 6, 0.3 * FK, 10, "#57534e") + _rotulo(FX(2.95), Y_V - 22, "REGISTRO", "#334155", 20))
    g("desague_v", f'<path d="M{FX(2.7):.0f},{FY(0.85):.0f} V{yb - 6:.0f} H{FX(2.95):.0f}" stroke="#78716c" stroke-width="14" fill="none"/>')
    g("ranura_p", _rect(FX(1.3), Y_V, 1.75 * FK, 0.2 * FK, "#3f3f46"))
    g("desague_n", f'<path d="M{FX(1.4):.0f},{FY(0.85):.0f} V{Y_V + 6:.0f} L{FX(2.95):.0f},{yb + 6:.0f}" stroke="{VERDE}" stroke-width="14" fill="none" stroke-linejoin="round"/>')
    g("desague_mal", f'<path d="M{FX(1.4):.0f},{FY(0.85):.0f} V{yb + 14:.0f} L{FX(2.95):.0f},{Y_V + 4:.0f}" stroke="{ROJO}" stroke-width="14" fill="none" stroke-linejoin="round"/>'
                     f'{_rotulo(FX(2.15), Y_V + 0.42 * FK, "SUBE", ROJO, 24)}')
    g("agua_est", f'<path d="M{FX(1.42):.0f},{yb + 8:.0f} L{FX(2.0):.0f},{yb + 2:.0f}" stroke="{CYAN}" stroke-width="9"/><circle cx="{FX(1.9):.0f}" cy="{yb - 4:.0f}" r="5" fill="{CYAN}"/>')
    g("olor_c", "".join(f'<path d="M{FX(1.3) + 34 * k:.0f},{FY(1.1):.0f} q-16,-30 0,-60 q16,-30 0,-60" stroke="#84cc16" stroke-width="7" fill="none"/>' for k in range(3)))
    g("pend_ok", f'<path d="M{FX(1.6):.0f},{Y_V + 0.38 * FK:.0f} L{FX(2.7):.0f},{Y_V + 0.46 * FK:.0f}" stroke="{VERDE}" stroke-width="7" marker-end=""/>'
                 f'<path d="M{FX(2.7) - 20:.0f},{Y_V + 0.46 * FK - 16:.0f} l20,16 l-22,12" stroke="{VERDE}" stroke-width="7" fill="none"/>{_rotulo(FX(2.15), Y_V + 0.62 * FK, "CAE 2 %", VERDE, 26)}')
    g("firme_r", _rect(FX(1.3), Y_V, 1.75 * FK, 0.12 * FK, "#d4d4d8"))
    g("gas_v", f'<path d="M{FX(5.85):.0f},{FY(0.7):.0f} H{FX(3.8):.0f} V{FY(0.6):.0f}" stroke="{AMAR}" stroke-width="10" fill="none"/>')
    g("gas_n", f'<path d="M{FX(5.85):.0f},{FY(2.35):.0f} H{FX(0.55):.0f} V{FY(1.0):.0f}" stroke="#b45309" stroke-width="10" fill="none" stroke-linejoin="round"/>'
               f'{_rotulo(FX(3.6), FY(2.35) - 20, "TUBO RÍGIDO", "#b45309", 22)}')
    g("manguera", f'<path d="M{FX(3.8):.0f},{FY(0.6):.0f} C{FX(3.6):.0f},{Y_V:.0f} {FX(1.0):.0f},{Y_V + 4:.0f} {FX(0.55):.0f},{FY(0.6):.0f}" stroke="{AMAR}" stroke-width="9" fill="none"/>'
                  f'{_rotulo(FX(2.2), Y_V - 20, "MANGUERA", ROJO, 22)}')
    g("llave_g", f'<circle cx="{FX(0.55):.0f}" cy="{FY(1.1):.0f}" r="15" fill="{AMAR}" stroke="{TINTA}" stroke-width="4"/><path d="M{FX(0.55) - 24:.0f},{FY(1.1):.0f} h48" stroke="{TINTA}" stroke-width="6"/>')
    g("campana", f'<path d="M{FX(0.2):.0f},{FY(1.62):.0f} H{FX(0.9):.0f} L{FX(0.75):.0f},{FY(1.85):.0f} H{FX(0.35):.0f} Z" fill="#cbd5e1" stroke="{TINTA}" stroke-width="5"/>'
                 f'<path d="M{FX(0.55):.0f},{FY(1.85):.0f} V{FY(2.3):.0f} H{FX(-0.35):.0f}" stroke="#94a3b8" stroke-width="22" fill="none"/>'
                 + "".join(f'<path d="M{FX(-0.4) - 20 * k:.0f},{FY(2.3) - 10 - 14 * k:.0f} q-12,-14 0,-28" stroke="#cbd5e1" stroke-width="6" fill="none"/>' for k in range(3)))
    g("grasa_c", f'<ellipse cx="{FX(0.55):.0f}" cy="{FY(1.45):.0f}" rx="70" ry="45" fill="#78350f" opacity=".45"/>')
    # ---------------- calentador
    def caja(x0, h0):
        return (_rect(FX(x0), FY(h0 + 0.7), 0.42 * FK, 0.7 * FK, "#f8fafc", f"style='stroke:{TINTA};stroke-width:5'")
                + f'<circle cx="{FX(x0 + 0.21):.0f}" cy="{FY(h0 + 0.25):.0f}" r="12" fill="#f97316"/>')
    g("cal_in", caja(5.35, 1.2) + _rotulo(FX(5.56), FY(1.05), "CALENTADOR", "#334155", 20))
    g("sin_chim", f'<path d="M{FX(5.56):.0f},{FY(1.9):.0f} V{FY(2.25):.0f}" stroke="{ROJO}" stroke-width="10" stroke-dasharray="12 8"/>'
                  f'<path d="M{FX(5.56) - 22:.0f},{FY(2.3) - 22:.0f} l44,44 M{FX(5.56) + 22:.0f},{FY(2.3) - 22:.0f} l-44,44" stroke="{ROJO}" stroke-width="8"/>')
    g("hollin", f'<path d="M{FX(5.3):.0f},{FY(1.95):.0f} q40,-80 10,-70 q50,-20 60,30 q40,-10 30,60 Z" fill="#1c1917" opacity=".55"/>')
    g("co_nube", f'<rect x="{FX(0.15):.0f}" y="{FY(I_TECHO):.0f}" width="{5.7 * FK:.0f}" height="{0.9 * FK:.0f}" fill="#57534e" opacity=".45"/>'
                 f'{_rotulo(FX(2.7), FY(2.15), "MONÓXIDO", ROJO, 34)}')
    g("detector_co", f'<circle cx="{FX(4.0):.0f}" cy="{FY(2.2):.0f}" r="26" fill="#f8fafc" stroke="{TINTA}" stroke-width="4"/><circle cx="{FX(4.0):.0f}" cy="{FY(2.2):.0f}" r="10" fill="{ROJO}"/>'
                     f'{_rotulo(FX(4.0), FY(2.2) + 52, "DETECTOR CO", ROJO, 20)}')
    g("cal_out", caja(6.02, 1.2) + _rotulo(FX(6.23), FY(1.05), "PATIO", VERDE, 20))
    g("chim_out", f'<path d="M{FX(6.23):.0f},{FY(1.9):.0f} V{FY(3.35):.0f}" stroke="#a1a1aa" stroke-width="20"/>'
                  f'<path d="M{FX(6.23) - 34:.0f},{FY(3.35):.0f} h68 l-34,-26 Z" fill="#71717a" stroke="{TINTA}" stroke-width="4"/>')
    g("humo_out", "".join(f'<path d="M{FX(6.23) + 16 * k:.0f},{FY(3.5) - 30 * k:.0f} q-16,-24 0,-48" stroke="#d4d4d8" stroke-width="8" fill="none"/>' for k in range(3)))
    g("cota_chim", f'<path d="M{FX(6.55):.0f},{FY(2.9):.0f} V{FY(3.35):.0f}" stroke="{VERDE}" stroke-width="5"/>'
                   f'<path d="M{FX(6.55) - 14:.0f},{FY(2.9):.0f} h28 M{FX(6.55) - 14:.0f},{FY(3.35):.0f} h28" stroke="{VERDE}" stroke-width="5"/>{_rotulo(FX(6.9), FY(3.15), "SOBRE LA BARDA", VERDE, 20)}')
    g("tubo_c", f'<path d="M{FX(6.12):.0f},{FY(1.2):.0f} V{FY(1.0):.0f} H{FX(5.7):.0f}" stroke="{ROJO}" stroke-width="10" fill="none"/>')
    g("tubo_f", f'<path d="M{FX(6.34):.0f},{FY(1.2):.0f} V{FY(0.85):.0f} H{FX(5.7):.0f}" stroke="#2563eb" stroke-width="10" fill="none"/>')
    g("gas_out", f'<path d="M{FX(7.65):.0f},{FY(0.7):.0f} H{FX(6.23):.0f} V{FY(1.2):.0f}" stroke="#b45309" stroke-width="10" fill="none"/>')
    g("llave_c", f'<circle cx="{FX(6.8):.0f}" cy="{FY(0.7):.0f}" r="15" fill="{AMAR}" stroke="{TINTA}" stroke-width="4"/><path d="M{FX(6.8):.0f},{FY(0.7) - 15:.0f} v-26" stroke="{TINTA}" stroke-width="6"/>')
    g("alivio", f'<rect x="{FX(6.44):.0f}" y="{FY(1.75):.0f}" width="22" height="30" fill="{ROJO}" stroke="{TINTA}" stroke-width="3"/>{_rotulo(FX(6.44) + 60, FY(1.75) - 12, "ALIVIO", ROJO, 18)}')
    g("cilindro", f'<rect x="{FX(7.5):.0f}" y="{FY(1.3):.0f}" width="{0.38 * FK:.0f}" height="{1.3 * FK:.0f}" rx="24" fill="#d4d4d8" stroke="{TINTA}" stroke-width="5"/>'
                  f'<path d="M{FX(7.69):.0f},{FY(1.3):.0f} v-20 h-30" stroke="{TINTA}" stroke-width="6" fill="none"/>')
    # ---------------- escalera (corte)
    n_ok = round(I_TECHO / ESC_P + 0.83)                  # 15 peraltes hasta el piso de arriba (2.70 m)
    ok, xe = _escalon(ESC_X0, ESC_P, ESC_H, n_ok, f"url(#{P}concreto)", P)
    g("esc_ok", ok)
    x_h = ESC_X0 + ESC_H * ((I_TECHO - 2.0) / ESC_P)       # donde la altura libre ya es 2.00 m
    g("hueco_ok", _rect(FX(x_h), FY(I_TECHO + 0.15) - 2, (xe - x_h) * FK, 0.15 * FK + 4, "#d6cfc2"))
    mal, xm = _escalon(ESC_XM, ESC_PM, ESC_HM, 10, f"url(#{P}concreto)", P)
    g("esc_mal", mal)
    g("hueco_mal", _rect(FX(3.2), FY(I_TECHO + 0.15) - 2, (xm - 3.2) * FK, 0.15 * FK + 4, "#d6cfc2"))
    hm = (3.2 - ESC_XM) / ESC_HM * ESC_PM
    g("golpe_e", f'<path d="M{FX(3.2):.0f},{FY(I_TECHO) + 4:.0f} l12,30 l30,-6 l-20,24 l18,28 l-32,-10 l-14,30 l-6,-32 l-32,-8 l30,-14 Z" fill="{AMAR}" stroke="{ROJO}" stroke-width="5"/>'
                 f'<path d="M{FX(3.3):.0f},{FY(hm):.0f} V{FY(I_TECHO):.0f}" stroke="{ROJO}" stroke-width="5" stroke-dasharray="12 8"/>'
                 f'{_rotulo(FX(3.75), FY((hm + I_TECHO) / 2), f"{I_TECHO - hm:.1f} m", ROJO, 34)}')
    hk = (x_h + 0.05 - ESC_X0) // ESC_H * ESC_P + ESC_P
    g("cota_h", f'<path d="M{FX(x_h + 0.05):.0f},{FY(hk):.0f} V{FY(I_TECHO):.0f}" stroke="{VERDE}" stroke-width="6"/>'
                f'<path d="M{FX(x_h + 0.05) - 16:.0f},{FY(hk):.0f} h32 M{FX(x_h + 0.05) - 16:.0f},{FY(I_TECHO):.0f} h32" stroke="{VERDE}" stroke-width="6"/>'
                f'{_rotulo(FX(x_h + 0.6), FY((hk + I_TECHO) / 2), "2.00 m", VERDE, 34)}')
    g("cota_hm", _rotulo(FX(2.45), FY(2.2), "SIN ALTURA", ROJO, 30))
    g("cota_l", f'<path d="M{FX(ESC_X0):.0f},{Y_V + 0.55 * FK:.0f} H{FX(xe):.0f}" stroke="{VERDE}" stroke-width="6"/>'
                f'<path d="M{FX(ESC_X0):.0f},{Y_V + 0.45 * FK:.0f} v32 M{FX(xe):.0f},{Y_V + 0.45 * FK:.0f} v32" stroke="{VERDE}" stroke-width="6"/>'
                f'{_rotulo(FX((ESC_X0 + xe) / 2), Y_V + 0.82 * FK, f"≈ {xe - ESC_X0:.1f} m DE LARGO", "#fde68a", 28)}')
    k5 = 4
    px0, py0 = FX(ESC_X0 + ESC_H * k5), FY(ESC_P * (k5 + 1))
    g("paso_d", f'<path d="M{px0 - 10:.0f},{py0 + ESC_P * FK:.0f} V{py0:.0f}" stroke="{AMAR}" stroke-width="7"/>'
                f'<path d="M{px0:.0f},{py0 - 12:.0f} H{px0 + ESC_H * FK:.0f}" stroke="{CYAN}" stroke-width="7"/>'
                f'{_rotulo(px0 - 62, py0 + ESC_P * FK / 2 + 8, "18", AMAR, 30)}{_rotulo(px0 + ESC_H * FK / 2, py0 - 30, "28", CYAN, 30)}')
    g("cinta_e", f'<rect x="{FX(0.45):.0f}" y="{FY(I_TECHO + 0.15):.0f}" width="22" height="{(I_TECHO + 0.15) * FK:.0f}" fill="#facc15" stroke="{TINTA}" stroke-width="3"/>'
                 + "".join(f'<path d="M{FX(0.45):.0f},{FY(0.25 * k):.0f} h14" stroke="{TINTA}" stroke-width="3"/>' for k in range(1, 11))
                 + _rotulo(FX(0.95), FY(1.9), "2.70 m", TINTA, 34))
    g("trazo_e", "".join(f'<path d="M{FX(ESC_X0 + ESC_H * k):.0f},{FY(ESC_P * (k + 1)) - 2:.0f} h{ESC_H * FK:.0f}" stroke="#f8fafc" stroke-width="4" stroke-dasharray="10 8"/>'
                         for k in range(n_ok)))
    g("barandal", f'<path d="M{FX(ESC_X0 + 0.15):.0f},{FY(0.18 + 0.9):.0f} L{FX(xe - 0.15):.0f},{FY(ESC_P * n_ok + 0.9 - 0.1):.0f}" stroke="{TINTA}" stroke-width="9"/>'
                  + "".join(f'<path d="M{FX(ESC_X0 + 0.15 + k * 0.7):.0f},{FY(ESC_P * (k * 0.7 / ESC_H + 1)):.0f} v{-0.9 * FK:.0f}" stroke="{TINTA}" stroke-width="6"/>' for k in range(6)))
    return s


INT_I = ["presupuesto", "servilleta", "chk_p", "firma", "anticipo", "anticipo_mal", "foto_obra", "calendario", "sacos",
         "imp_b", "imp_grietas", "imp_c", "malla_c", "lluvia_i", "gotera_i", "etq_b", "etq_c"]
OPCIONALES += INT_I
APOYADOS |= {"sacos"}


def _int_i(P, props):
    """Lote I: trato por escrito con el albañil (presupuesto, anticipo, calendario, obra anterior) · impermeabilizante barato vs bueno."""
    q = lambda i: f'{P}{i}'
    s = []
    g = lambda i, body: s.append(f'<g id="{q(i)}" opacity="0">{body}</g>')
    hoja = lambda x0, x1, h0, h1, fill="#f8fafc": _rect(FX(x0), FY(h1), (x1 - x0) * FK, (h1 - h0) * FK, fill, f"style='stroke:{TINTA};stroke-width:5'")
    g("presupuesto", hoja(3.45, 4.2, 1.2, 2.15) + "".join(f'<path d="M{FX(3.55):.0f},{FY(2.0 - 0.16 * k):.0f} h{0.45 * FK:.0f}" stroke="#94a3b8" stroke-width="6"/>' for k in range(4))
      + _rotulo(FX(3.82), FY(2.15) - 16, "PRESUPUESTO", "#334155", 20))
    g("servilleta", f'<path d="M{FX(3.55):.0f},{FY(1.9):.0f} h{0.5 * FK:.0f} l-10,{0.42 * FK:.0f} h{-0.46 * FK:.0f} Z" fill="#fefce8" stroke="{TINTA}" stroke-width="4"/>'
                    + _rotulo(FX(3.8), FY(1.65), "$ $ $", ROJO, 34))
    g("chk_p", "".join(f'<path d="M{FX(4.05):.0f},{FY(2.0 - 0.16 * k) - 4:.0f} l8,10 l16,-22" stroke="{VERDE}" stroke-width="6" fill="none"/>' for k in range(4)))
    g("firma", f'<path d="M{FX(3.55):.0f},{FY(1.33):.0f} q20,-24 34,0 t34,0 t34,0" stroke="#1d4ed8" stroke-width="5" fill="none"/>'
               f'<path d="M{FX(3.9):.0f},{FY(1.33):.0f} q16,-20 28,0 t28,0" stroke="#1d4ed8" stroke-width="5" fill="none"/>')
    x0, x1, hb = 0.4, 3.3, 2.3
    seg = [(0.3, "ANTICIPO", AMAR), (0.4, "AVANCE", VERDE), (0.3, "FINAL", "#60a5fa")]
    body, xa = "", x0
    for fr_, txt, col in seg:
        xb = xa + fr_ * (x1 - x0)
        body += _rect(FX(xa), FY(hb + 0.12), (xb - xa) * FK, 0.24 * FK, col, f"style='stroke:{TINTA};stroke-width:4'") + _rotulo(FX((xa + xb) / 2), FY(hb) + 8, txt, TINTA, 18)
        xa = xb
    g("anticipo", body)
    g("anticipo_mal", _rect(FX(2.05), FY(hb + 0.16), 1.2 * FK, 0.32 * FK, ROJO, f"style='stroke:{TINTA};stroke-width:6'")
      + _rotulo(FX(2.65), FY(hb) + 12, "PAGADO 100 %", "#f8fafc", 27))
    g("foto_obra", hoja(0.35, 1.35, 1.35, 2.15, "#e0f2fe") + f'<path d="M{FX(0.55):.0f},{FY(1.5):.0f} V{FY(1.8):.0f} L{FX(0.85):.0f},{FY(2.0):.0f} L{FX(1.15):.0f},{FY(1.8):.0f} '
      f'V{FY(1.5):.0f} Z" fill="#fde68a" stroke="{TINTA}" stroke-width="4"/>' + _rotulo(FX(0.85), FY(1.35) + 22, "OBRA ANTERIOR", "#334155", 18))
    g("calendario", hoja(1.45, 1.95, 1.4, 2.05) + _rect(FX(1.45), FY(2.05), 0.5 * FK, 0.12 * FK, ROJO)
      + "".join(f'<rect x="{FX(1.5 + 0.13 * (k % 3)):.0f}" y="{FY(1.82 - 0.12 * (k // 3)):.0f}" width="14" height="12" fill="#94a3b8"/>' for k in range(9)))
    g("sacos", "".join(_rect(FX(2.2 + 0.3 * k), Y_V - 0.32 * FK, 0.28 * FK, 0.32 * FK, "#d6d3d1", f"style='stroke:{TINTA};stroke-width:4;rx:10'") for k in range(3))
      + f'<ellipse cx="{FX(2.65):.0f}" cy="{Y_V - 4:.0f}" rx="120" ry="10" fill="#a8a29e" opacity=".7"/>')
    # azotea: impermeabilizante (la capa va sobre la losa, entre pretiles)
    ya = FY(I_TECHO + 0.15)
    g("imp_b", _rect(FX(0.15), ya - 12, 5.8 * FK, 12, "#d4d4d8", f"style='stroke:{TINTA};stroke-width:3'"))
    g("imp_grietas", "".join(f'<path d="M{FX(m):.0f},{ya - 14:.0f} l12,10 l-8,8 l10,10" stroke="{TINTA}" stroke-width="6" fill="none"/>'
                             f'<rect x="{FX(m) + 24:.0f}" y="{ya - 12:.0f}" width="46" height="12" fill="#78716c"/>' for m in (0.35, 0.95, 1.6, 2.3, 3.0, 3.7, 4.4, 5.1)))
    g("imp_c", _rect(FX(0.15), ya - 30, 5.8 * FK, 30, "#ffffff", f"style='stroke:{TINTA};stroke-width:4'")
      + _rotulo(FX(3.4), ya - 6, "CAPA GRUESA", "#0f766e", 20))
    g("malla_c", f'<path d="M{FX(0.15):.0f},{ya - 16:.0f} H{FX(5.95):.0f}" stroke="#2563eb" stroke-width="7" stroke-dasharray="14 7"/>'
                 + _rotulo(FX(1.0), ya - 44, "MALLA", "#2563eb", 26))
    g("lluvia_i", "".join(f'<path d="M{FX(-0.6 + 0.45 * k):.0f},{FY(5.2 - 0.9 * (k % 3)):.0f} l-26,70" stroke="#60a5fa" stroke-width="6" stroke-linecap="round"/>'
                          for k in range(14)))
    g("gotera_i", "".join(f'<path d="M{FX(1.4):.0f},{FY(I_TECHO) + 40 + 70 * k:.0f} q-8,14 0,20 q8,-6 0,-20" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>' for k in range(5))
      + f'<ellipse cx="{FX(1.4):.0f}" cy="{Y_V - 5:.0f}" rx="70" ry="10" fill="{CYAN}" opacity=".75"/>')
    tag = lambda m, txt, col: (f'<path d="M{FX(m) - 70:.0f},{FY(3.45):.0f} h120 l30,30 l-30,30 h-120 Z" fill="{col}" stroke="{TINTA}" stroke-width="4"/>'
                               + _rotulo(FX(m) - 10, FY(3.45) + 40, txt, TINTA, 30))
    g("etq_b", tag(1.0, "$", "#fde68a") + _rotulo(FX(1.0), FY(3.45) - 16, "BARATO", TINTA, 20))
    g("etq_c", tag(2.7, "$ $", "#bbf7d0") + _rotulo(FX(2.7), FY(3.45) - 16, "BUENO", TINTA, 20))
    return s


MUNDOS = {"cochera2d": cochera2d_svg, "fachada2d": fachada2d_svg, "acceso2d": acceso2d_svg, "interior2d": interior2d_svg}


# ======================================================================
# Fórmula C1.1 (eventos): piezas que cambian de estado en el corte lateral y Blocky dentro de la escena.
OPCIONALES += ["barda_fondo", "muro_fondo", "repinte", "charco_j", "concreto_cae", "tapas_espera", "nube", "capilar", "ruta_agua", "ruta_dren", "rebota", "infla", "escamas", "picado", "aplanado", "seco",
               "ruta_carga", "pesos", "desconcha", "chorrea_tierra", "mancha_sala", "alerta_col", "zap_grande_cota"]
APOYADOS |= {"pesos", "cuarto", "cuarto_hecho", "rastreles", "acero_n", "reja_n", "malla_p", "muestra_a", "muestra_b", "macetas", "plantas"}   # C1.1: escalar elementos grandes desde el centro deja un corrimiento residual


def _ruta(P, ident, pts, col, ancho=16):
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    return (f'<g id="{P}{ident}" opacity="0" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<path pathLength="1" d="{d}" stroke="#ffffff" stroke-width="{ancho + 10}" opacity=".7"/>'
            f'<path pathLength="1" d="{d}" stroke="{col}" stroke-width="{ancho}"/></g>')


def _acc_c11(P, props, H):
    q = lambda i: f'{P}{i}'
    s = []
    # lluvia sobre todo el corte (dos copias apiladas: desplazamiento continuo) y nube que llega
    gotas = "".join(f'<path d="M{AX(-2.6 + 0.37 * k) + (k * 37) % 50:.0f},{AY(4.6) + (k * 53) % 140:.0f} l-10,44" stroke="#bfdbfe" stroke-width="6" '
                    f'stroke-linecap="round"/>' for k in range(19))
    filas = "".join(f'<g transform="translate(0 {140 * j})">{gotas}</g>' for j in range(5))
    s.append(f'<g id="{q("lluvia")}" opacity="0">{filas}<g transform="translate(0 -140)">{gotas}</g></g>')
    s.append(f'<g id="{q("nube")}" opacity="0">' + "".join(
        f'<ellipse cx="{AX(m):.0f}" cy="{AY(h):.0f}" rx="{rx}" ry="{rx * 0.55:.0f}" fill="#64748b"/>' for m, h, rx in
        ((-1.4, 4.3, 120), (-0.4, 4.5, 150), (0.8, 4.3, 130), (1.9, 4.45, 110))) + '</g>')
    # agua por capilaridad dentro del muro (rayos X) y recorridos
    s.append(f'<g id="{q("capilar")}" opacity="0"><rect x="{AX(-0.32):.0f}" y="{AY(1.45):.0f}" width="{0.3 * AK:.0f}" height="{(1.45 - BH) * AK:.0f}" '
             f'fill="#e0f2fe" opacity=".55" stroke="#0369a1" stroke-width="4" stroke-dasharray="10 8"/>' + "".join(
        f'<circle cx="{AX(-0.28 + 0.07 * (k % 4)):.0f}" cy="{AY(BH + 0.08 + 0.1 * (k // 4)):.0f}" r="7" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>'
        for k in range(48)) + '</g>')
    s.append(_ruta(P, "ruta_agua", [(AX(0.7), AY(BH + 0.62)), (AX(0.6), AY(BH + 0.25)), (AX(0.03), AY(BH + 0.2)), (AX(-0.15), AY(BH + 0.25)),
                                    (AX(-0.15), AY(1.35)), (AX(-0.95), AY(1.35))], CYAN))
    s.append(_ruta(P, "ruta_dren", [(AX(0.7), AY(BH + 0.62)), (AX(0.7), AY(BH + 0.07)), (AX(1.45), AY(BH + 0.07)), (AX(1.6), AY(BH - 0.02))], CYAN))
    s.append(f'<g id="{q("rebota")}" opacity="0">' + "".join(
        f'<path d="M{AX(0.12):.0f},{AY(h):.0f} l46,-16 m-46,16 l46,16" stroke="{CYAN}" stroke-width="7" stroke-linecap="round" fill="none"/>'
        for h in (BH + 0.25, BH + 0.45)) + '</g>')
    # la sala del otro lado: pintura que se infla, escamas que caen, aplanado picado, mancha grande y muro seco
    s.append(f'<g id="{q("mancha_sala")}" opacity="0"><path d="M{AX(-2.2):.0f},{AY(H):.0f} Q{AX(-1.9):.0f},{AY(1.2):.0f} {AX(-1.3):.0f},{AY(1.05):.0f} '
             f'Q{AX(-0.8):.0f},{AY(1.5):.0f} {AX(-0.35):.0f},{AY(1.2):.0f} L{AX(-0.35):.0f},{AY(H):.0f} Z" fill="#78716c" opacity=".55"/></g>')
    s.append(f'<g id="{q("infla")}" opacity="0">' + "".join(
        f'<ellipse cx="{AX(m):.0f}" cy="{AY(h):.0f}" rx="{r}" ry="{r * 0.7:.0f}" fill="#f8fafc" stroke="#94a3b8" stroke-width="4"/>'
        for m, h, r in ((-0.6, 0.75, 26), (-1.0, 0.95, 20), (-1.5, 0.7, 24), (-0.85, 1.15, 16))) + '</g>')
    s.append(f'<g id="{q("escamas")}" opacity="0">' + "".join(
        f'<path id="{q(f"escamas_{k}")}" d="M{AX(m):.0f},{AY(h):.0f} l34,6 l-6,24 l-30,-4 Z" fill="#f8fafc" stroke="#64748b" stroke-width="3"/>'
        for k, (m, h) in enumerate(((-0.6, 0.85), (-1.0, 1.0), (-1.5, 0.78)))) + '</g>')
    s.append(f'<g id="{q("picado")}" opacity="0"><path d="M{AX(-1.9):.0f},{AY(H + 0.05):.0f} L{AX(-1.85):.0f},{AY(1.35):.0f} L{AX(-0.4):.0f},{AY(1.45):.0f} '
             f'L{AX(-0.35):.0f},{AY(H + 0.05):.0f} Z" fill="#a8a29e" stroke="{TINTA}" stroke-width="4" stroke-dasharray="12 8"/></g>')
    s.append(f'<g id="{q("aplanado")}" opacity="0">' + "".join(
        f'<path id="{q(f"aplanado_{k}")}" d="M{AX(m):.0f},{AY(h):.0f} l50,10 l-10,40 l-48,-8 Z" fill="#e7e5e4" stroke="#57534e" stroke-width="4"/>'
        for k, (m, h) in enumerate(((-0.7, 1.2), (-1.2, 0.95), (-1.6, 1.25)))) + '</g>')
    s.append(f'<g id="{q("repinte")}" opacity="0"><path d="M{AX(-2.25):.0f},{AY(H + 0.02):.0f} V{AY(1.6):.0f} H{AX(-0.3):.0f} V{AY(H + 0.02):.0f} Z" fill="#ffffff" stroke="#e2e8f0" stroke-width="4"/></g>')
    s.append(f'<g id="{q("charco_j")}" opacity="0"><rect x="{AX(0.02):.0f}" y="{AY(BH + 0.16):.0f}" width="{1.18 * AK:.0f}" height="{0.16 * AK:.0f}" fill="{CYAN}" opacity=".8"/></g>')
    s.append(f'<g id="{q("concreto_cae")}" opacity="0">' + "".join(
        f'<path d="M{AX(0.6 + 0.9 * k):.0f},{AY(H + 3.6):.0f} l70,0 l-14,60 l-44,0 Z" fill="#9ca3af" stroke="{TINTA}" stroke-width="4"/>' for k in range(4)) + '</g>')
    s.append(f'<g id="{q("seco")}" opacity="0"><rect x="{AX(-2.3):.0f}" y="{AY(1.6):.0f}" width="{1.95 * AK:.0f}" height="{(1.6 - H) * AK:.0f}" rx="18" '
             f'fill="none" stroke="{VERDE}" stroke-width="10"/></g>')
    s.append(f'<g id="{q("chorrea_tierra")}" opacity="0">' + "".join(
        f'<path d="M{AX(m):.0f},{AY(BH + 0.62):.0f} q8,30 0,60" stroke="#5b3a1e" stroke-width="10" stroke-linecap="round" fill="none"/>' for m in (0.15, 0.45)) + '</g>')
    # estructura (cochera): recorrido de la carga, pesos que caen sobre la losa, concreto que se desconcha, alerta
    XC = props.get("col_x", 4.4); CW = 0.3; cx = XC + CW / 2
    B = props.get("zap_b", 1.2); ZB = BH - props.get("zap_df", 1.0)
    LOSA = H + 2.7
    s.append(_ruta(P, "ruta_carga", [(AX(2.0), AY(LOSA + 1.6)), (AX(2.0), AY(LOSA + 0.08)), (AX(cx - 0.05), AY(LOSA + 0.08)), (AX(cx), AY(LOSA - 0.25)),
                                     (AX(cx), AY(ZB + 0.25)), (AX(cx - B / 2 + 0.1), AY(ZB - 0.1))], "#f97316", 18))
    s.append(f'<g id="{q("pesos")}" opacity="0">' + "".join(
        f'<g><rect x="{AX(m):.0f}" y="{AY(LOSA + 0.15 + hh):.0f}" width="{ww * AK:.0f}" height="{hh * AK:.0f}" rx="8" fill="{c}" stroke="{TINTA}" stroke-width="5"/>'
        f'<text x="{AX(m + ww / 2):.0f}" y="{AY(LOSA + 0.15 + hh / 2) + 14:.0f}" fill="#fff" stroke="{TINTA}" stroke-width="6" paint-order="stroke" font-family="{FUENTE}" '
        f'font-weight="900" font-size="34" text-anchor="middle">{t}</text></g>'
        for m, ww, hh, c, t in ((0.4, 1.3, 0.9, "#a8a29e", "MUROS"), (1.9, 0.8, 1.1, "#38bdf8", "TINACO"), (2.9, 1.2, 0.7, "#a16207", "MUEBLES"))) + '</g>')
    s.append(f'<g id="{q("desconcha")}" opacity="0">' + "".join(
        f'<path id="{q(f"desconcha_{k}")}" d="M{AX(XC + 0.02 + 0.09 * k):.0f},{AY(LOSA - 0.6 - 0.35 * k):.0f} l26,4 l-4,22 l-24,-6 Z" fill="{CONC_OSC}" '
        f'stroke="{TINTA}" stroke-width="3"/>' for k in range(3)) + '</g>')
    s.append(f'<g id="{q("tapas_espera")}" opacity="0">' + "".join(
        f'<rect x="{AX(m) - 14:.0f}" y="{AY(LOSA + 0.74):.0f}" width="28" height="30" rx="8" fill="#2563eb" stroke="{TINTA}" stroke-width="3"/>'
        for m in (XC + 0.05, XC + CW - 0.05)) + '</g>')
    s.append(f'<g id="{q("alerta_col")}" opacity="0"><rect x="{AX(XC - 0.12):.0f}" y="{AY(LOSA - 0.1):.0f}" width="{(CW + 0.24) * AK:.0f}" '
             f'height="{(LOSA - 0.1 - BH) * AK:.0f}" rx="14" fill="none" stroke="{ROJO}" stroke-width="10" stroke-dasharray="22 12"/></g>')
    s.append(f'<g id="{q("zap_grande_cota")}" opacity="0">{_cota(AX(cx - B / 2), AY(ZB) + 34, AX(cx + B / 2), AY(ZB) + 34, "MÁS ANCHA", AX(cx), AY(ZB) + 84, "#2563eb", 34)}</g>')
    return s


ACC_C12 = ["grieta_b", "vacio_b", "agua_b", "resane_b", "reabre_b", "corte_b", "demuele_b", "foso_b", "compacta_b", "firme_b", "junta_b",
           "hunde_b", "escurre_b", "cota_bf", "pisada_b"]
OPCIONALES += ACC_C12
BARRIDO += ["firme_b"]
APOYADOS |= {"compacta_b", "pisada_b"}


def _acc_c12(P, props, H):
    """Andador / firme del patio (dentro del predio, x 0–5 m): grieta, hueco bajo el firme por relleno lavado, resane que se vuelve a
    abrir, corte del tramo, relleno compactado por capas, firme nuevo con juntas selladas. La banqueta pública no se toca (RW-09)."""
    q = lambda i: f'{P}{i}'
    s = []
    T0, T1 = AY(BH), AY(BH - 0.12)                          # cara superior e inferior del firme
    a0, a1 = 1.7, 3.3                                       # tramo dañado
    gx = 2.45
    s.append(f'<g id="{q("vacio_b")}" opacity="0"><path d="M{AX(a0 + 0.2):.0f},{T1 + 2:.0f} Q{AX(gx):.0f},{T1 + 0.55 * AK:.0f} {AX(a1 - 0.1):.0f},{T1 + 2:.0f} Z" '
             f'fill="#1c1917" opacity=".85"/>{_rotulo(AX(gx), T1 + 0.28 * AK, "HUECO", "#fde68a", 30)}</g>')
    s.append(_grieta(P, "grieta_b", [(AX(gx), T0), (AX(gx) + 8, T0 + 10), (AX(gx) - 6, T0 + 20), (AX(gx) + 6, T1 + 2)], 9))
    s.append(_grieta(P, "reabre_b", [(AX(gx) + 4, T0), (AX(gx) + 14, T0 + 12), (AX(gx) - 2, T0 + 22), (AX(gx) + 10, T1 + 2)], 10))
    s.append(f'<g id="{q("hunde_b")}" opacity="0">{_rect(AX(gx), T0 + 8, (a1 - gx) * AK, 0.12 * AK, CONC_OSC, "style='stroke:#ef4444;stroke-width:6'")}</g>')
    s.append(f'<g id="{q("agua_b")}" opacity="0">' + "".join(
        f'<path d="M{AX(gx) + 6 * k - 8:.0f},{T0 - 40 + 28 * k:.0f} q-7,12 0,17 q7,-5 0,-17" fill="{CYAN}" stroke="#0369a1" stroke-width="2"/>' for k in range(5))
             + f'<path d="M{AX(gx):.0f},{T1 + 8:.0f} q-40,30 -90,26 M{AX(gx):.0f},{T1 + 8:.0f} q40,30 90,26" stroke="{CYAN}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    s.append(f'<g id="{q("resane_b")}" opacity="0"><path d="M{AX(gx) - 30:.0f},{T0 + 2:.0f} q30,-16 60,0 Z" fill="#a8a29e" stroke="#57534e" stroke-width="4"/></g>')
    s.append(f'<g id="{q("corte_b")}" opacity="0"><path d="M{AX(a0):.0f},{T0 - 30:.0f} V{T1 + 6:.0f} M{AX(a1):.0f},{T0 - 30:.0f} V{T1 + 6:.0f}" stroke="{ROJO}" '
             f'stroke-width="6" stroke-dasharray="12 8"/></g>')
    s.append(f'<g id="{q("foso_b")}" opacity="0">{_rect(AX(a0), T0, (a1 - a0) * AK, 0.32 * AK, "#5b3a1e")}</g>')
    s.append(f'<g id="{q("demuele_b")}" opacity="0">' + "".join(
        f'<path id="{q(f"demuele_b_{k}")}" d="M{AX(a0 + 0.05 + 0.52 * k):.0f},{T0:.0f} h{0.5 * AK:.0f} l-8,{0.12 * AK:.0f} h-{0.46 * AK:.0f} Z" fill="{CONC_OSC}" '
        f'stroke="{TINTA}" stroke-width="4"/>' for k in range(3)) + '</g>')
    s.append(f'<g id="{q("compacta_b")}" opacity="0">' + "".join(
        f'<rect x="{AX(a0):.0f}" y="{T0 + 0.12 * AK + k * 0.065 * AK:.0f}" width="{(a1 - a0) * AK:.0f}" height="{0.065 * AK:.0f}" fill="{c}" stroke="#57534e" stroke-width="2"/>'
        for k, c in enumerate(("#a8a29e", "#b8a98f", "#a8a29e"))) + '</g>')
    s.append(f'<clipPath id="{P}c_firme_b"><rect id="{P}cr_firme_b" x="-600" y="-600" width="2400" height="2400"/></clipPath>'
             f'<g id="{q("firme_b")}" opacity="0" clip-path="url(#{P}c_firme_b)">{_rect(AX(a0), T0, (a1 - a0) * AK, 0.12 * AK, CONCRETO)}</g>')
    s.append(f'<g id="{q("junta_b")}" opacity="0">' + "".join(
        f'<rect x="{AX(m) - 5:.0f}" y="{T0 - 2:.0f}" width="10" height="{0.12 * AK + 4:.0f}" fill="#f97316" stroke="{TINTA}" stroke-width="2"/>' for m in (a0, a1)) + '</g>')
    s.append(f'<g id="{q("escurre_b")}" opacity="0">' + "".join(
        f'<path d="M{AX(m):.0f},{T0 - 14:.0f} h70 m-18,-12 l18,12 l-18,12" stroke="{CYAN}" stroke-width="7" fill="none" stroke-linecap="round"/>' for m in (0.9, 2.2, 3.5)) + '</g>')
    s.append(f'<g id="{q("cota_bf")}" opacity="0">{_cota(AX(a1) + 26, T0, AX(a1) + 26, T1, "10 cm", AX(a1) + 44, (T0 + T1) / 2 + 12, "#2563eb", 30, "start")}'
             f'{_cota(AX(a0), T0 - 56, AX(a1), T0 - 56, "≤ 1.5 m", AX((a0 + a1) / 2), T0 - 72, "#2563eb", 32)}</g>')
    s.append(f'<g id="{q("pisada_b")}" opacity="0"><rect x="{AX(gx) - 46:.0f}" y="{T0 - 0.4 * AK:.0f}" width="92" height="{0.4 * AK:.0f}" rx="10" fill="#a16207" '
             f'stroke="{TINTA}" stroke-width="5"/>{_rotulo(AX(gx), T0 - 0.18 * AK, "PISÓN", "#fff", 24)}</g>')
    return s


def ancla_blocky(P, cfg, props, t_de, dur):
    """Blocky de pie en un punto del mundo (cfg.ancla = [x, y] del mundo; sin mundo 2D, en pantalla). Su alto en pantalla es
    cfg.alto_pct (% del alto del cuadro) con la vista inicial, y sigue a la cámara (posición y escala) como si estuviera en la escena."""
    wx, wy = cfg["ancla"]
    e0 = cfg.get("alto_pct", 24) / 100 * 1920 / 440
    nuevo = dict(cfg, escala=round(e0, 3))
    if props is None:
        nuevo.update(x=wx, y=wy)
        return nuevo, []
    cy0 = props.get("centro_y", 640)
    pant = lambda v: (540 + v[2] * (wx - v[0]), cy0 + v[2] * (wy - v[1]), v[2])
    v0 = props.get("vista", [540, 640, 1.0])
    x0, y0, z0 = pant(v0)
    nuevo.update(x=round(x0, 1), y=round(y0, 1))
    emp = props.get("empuje", 1.06)
    js = [f'tl.set("#{P}rig", {{ x: 0, y: 0, scale: 1, transformOrigin: "{300 * e0:.1f}px {556 * e0:.1f}px" }}, 0);']
    marcas = [(0.0, v0)] + [(t_de(c["en"]), c["vista"]) for c in props.get("camara", [])]
    for k, (t, v) in enumerate(marcas):
        fin = marcas[k + 1][0] if k + 1 < len(marcas) else dur
        if k > 0:
            x, y, z = pant(v)
            js.append(f'tl.to("#{P}rig", {{ x: {x - x0:.1f}, y: {y - y0:.1f}, scale: {z / z0:.4f}, duration: 0.5, ease: "power3.inOut" }}, {t:.3f});')
        t1 = t + (0.5 if k > 0 else 0)
        if fin - t1 > 0.4:
            x, y, z = pant([v[0], v[1], v[2] * emp])
            js.append(f'tl.to("#{P}rig", {{ x: {x - x0:.1f}, y: {y - y0:.1f}, scale: {z / z0:.4f}, duration: {fin - t1:.2f}, ease: "none" }}, {t1:.3f});')
    return nuevo, js


def _acc_fondo(P, props, H):
    """Lo que se ve detrás en el corte (C1.1): la barda de la colindancia detrás del patio y el muro del fondo de la cochera."""
    q = lambda i: f'{P}{i}'
    XC = props.get("col_x", 4.4); LOSA = H + 2.7
    def muro(ident, x0, x1, h0, h1, fill, junta):
        filas = "".join(f'<path d="M{AX(x0):.0f},{AY(h):.0f} H{AX(x1):.0f}" stroke="{junta}" stroke-width="3"/>' for h in
                        [h0 + 0.2 * k for k in range(1, int((h1 - h0) / 0.2) + 1)])
        return f'<g id="{q(ident)}" opacity="0">{_rect(AX(x0), AY(h1), (x1 - x0) * AK, (h1 - h0) * AK, fill, "style=\'stroke:none\'")}{filas}</g>'
    return [muro("barda_fondo", MURO, LP, BH, 2.4, "#e9dcc3", "#d6c4a3"),
            muro("muro_fondo", MURO, XC, BH, LOSA, "#e2e8f0", "#cbd5e1")]
