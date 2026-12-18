"""Mundo «cochera2d» (Fórmula C, ep012-c): cochera en corte lateral, 2D vectorial plano, a pantalla llena.
Lluvia, losa, columna forrada de porcelanato con la bajante oculta (rayos X), registro, tubería dentro de la banqueta,
salida por la guarnición, agua que sube en el piso y frente a Blocky, hojas que tapan la bajante y porcelanato que se rompe.

Cada escena dice qué se ve desde el inicio (props.estado), qué cambia y cuándo (props.anim: {que, en, como}),
cómo se mueve la cámara (props.vista + props.camara) y hasta 3 etiquetas grandes (props.etiquetas).
Todo depende solo del tiempo de la línea de tiempo (contrato HyperFrames)."""
from html import escape

AMAR, CYAN, ROJO, VERDE, BLANCO, TINTA = "#facc15", "#38bdf8", "#ef4444", "#22c55e", "#ffffff", "#111827"
FUENTE = "Montserrat, sans-serif"

# elementos opcionales: ocultos salvo que la escena los pida en props.estado o los haga aparecer
OPCIONALES = ["lluvia", "chorro", "salpica", "agua_piso", "entra", "coladera", "pend_losa", "bajante", "flujo", "flujo2", "registro",
              "tubo", "salida", "chorro_calle", "piso_pend", "cota", "hojas", "tapon", "agua_losa", "grietas", "piezas", "dinero",
              "tache", "palomita"]
FLUYEN = {"lluvia": (0.32, 0, 140), "chorro": (0.5, 0, -64), "flujo": (0.6, 0, -64), "flujo2": (0.6, 0, -64), "chorro_calle": (0.5, 0, -64)}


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
    if "grieta" in estado:
        js.append(f'tl.set({q("grieta")}, {{ strokeDashoffset: 0 }}, 0);')
    if "hojas" in estado:
        for k in range(4):
            js.append(f'tl.set({q(f"hj{k}")}, {{ y: 150 }}, 0);')
    if "chorro" in estado:
        sfx.append(("swell-short", 0.12, 0.0))

    def fluir(e, t0):
        per, a, b = FLUYEN[e]
        n = max(1, int((dur - t0) / per))
        prop = "y" if e == "lluvia" else "strokeDashoffset"
        js.append(f'tl.fromTo({q(e)}, {{ {prop}: {a} }}, {{ {prop}: {b}, duration: {per}, ease: "none", repeat: {n}, immediateRender: false }}, {t0:.3f});')

    for e in FLUYEN:
        if e in estado:
            fluir(e, 0.0)
    for a in props.get("anim", []):
        t = t_de(a["en"]); e = a["que"]; como = a["como"]
        if como == "aparece":
            js.append(f'tl.fromTo({q(e)}, {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)", '
                      f'transformOrigin: "50% 50%", immediateRender: false }}, {t:.3f});')
            sfx.append(("pop-1", 0.22, t))
            if e in FLUYEN:
                fluir(e, t)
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
        elif como == "sacude":
            js.append(f'tl.to({q(e)}, {{ x: 10, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {t:.3f});')
        if a.get("sonido"):
            sfx.append((a["sonido"], a.get("vol", 0.35), t))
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
PUERTA, VENTANA, ACENTO, PORTON = (0.3, 1.2, 2.1), (1.5, 3.0, 0.9, 2.0), (3.1, 3.5), (3.6, 5.9, 2.3)
ESTILOS2D = {
    "original":     {"muro": "#d8c7a3", "pretil": "#b7a582", "puerta": "#6b4f2a", "marco": "#4d7c5a", "porton": "#7c8a6e", "acento": None},
    "minimalista":  {"muro": "#f8fafc", "pretil": "#1f2937", "puerta": "#1f2937", "marco": "#111827", "porton": "#1f2937", "acento": "madera"},
    "industrial":   {"muro": "url(#{P}concreto)", "pretil": "#111827", "puerta": "#111827", "marco": "#0b0f17", "porton": "#374151", "acento": "ladrillo"},
    "mexicano":     {"muro": "#d9824b", "pretil": "#7c2d12", "puerta": "#78350f", "marco": "#422006", "porton": "#92400e", "acento": "celosia"},
    "mediterraneo": {"muro": "#fdfcf8", "pretil": "#e7e5e4", "puerta": "#1d4ed8", "marco": "#1e3a8a", "porton": "#1d4ed8", "acento": None, "zoclo": True},
    "piedra":       {"muro": "#d1d5db", "pretil": "#374151", "puerta": "#92400e", "marco": "#111827", "porton": "#4b5563", "acento": "piedra"},
}
OPCIONALES += [f"est_{k}" for k in ESTILOS2D if k != "original"] + [
    "pintura_caida", "manchas", "cables", "proteccion", "colores", "mz_piedra", "mz_ladrillo", "mz_madera", "resane", "sellador",
    "carga", "vano_grande", "ventana_grande", "grieta", "escombro", "andamio", "poliducto", "pergola", "jardinera", "luces", "plantas",
    "macetas", "rayos", "calor", "limite", "no_tocar"]
BARRIDO = [f"est_{k}" for k in ESTILOS2D if k != "original"] + ["sellador"]


def _rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{fill}" stroke="{TINTA}" stroke-width="5" {extra}/>'


def _estilo(P, k):
    e = ESTILOS2D[k]; muro = e["muro"].replace("{P}", P)
    x0, x1, hp = PUERTA; v0, v1, z0, z1 = VENTANA; p0, p1, hq = PORTON; a0, a1 = ACENTO
    s = _rect(FX(0), FY(LOSA_H), 6 * FK, LOSA_H * FK, muro)
    s += _rect(FX(0), FY(TOPE_H), 6 * FK, (TOPE_H - LOSA_H) * FK, e["pretil"])
    if e.get("acento"):
        s += _rect(FX(a0), FY(LOSA_H), (a1 - a0) * FK, LOSA_H * FK, f"url(#{P}{e['acento']})")
    if e.get("zoclo"):
        s += _rect(FX(0), FY(0.5), 6 * FK, 0.5 * FK, f"url(#{P}piedra_clara)")
    s += _rect(FX(x0), FY(hp), (x1 - x0) * FK, hp * FK, e["puerta"], f'style="stroke:{e["marco"]};stroke-width:8"')
    s += f'<circle cx="{FX(x1) - 22:.0f}" cy="{FY(1.05):.0f}" r="8" fill="{AMAR}"/>'
    s += _rect(FX(v0), FY(z1), (v1 - v0) * FK, (z1 - z0) * FK, "#7dd3fc", f'style="stroke:{e["marco"]};stroke-width:10"')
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
         f'<circle cx="20" cy="22" r="4" fill="#8b8b93"/><circle cx="66" cy="60" r="3" fill="#8b8b93"/><path d="M0,45H90" stroke="#94949c" stroke-width="2"/></pattern></defs>']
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
             f'<g id="{q("sellador")}" opacity="0" clip-path="url(#{P}c_sellador)"><rect x="{FX(0):.0f}" y="{FY(LOSA_H):.0f}" width="{6 * FK:.0f}" '
             f'height="{LOSA_H * FK:.0f}" fill="#ffffff" opacity=".55"/></g>')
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


MUNDOS = {"cochera2d": cochera2d_svg, "fachada2d": fachada2d_svg}
