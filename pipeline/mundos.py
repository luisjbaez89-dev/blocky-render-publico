"""Mundos adicionales del canal Blocky (SVG y overlays HTML). build.py los importa.

Todos dejan libre la franja x > 820 para Blocky (x≈950, pies en y=1000).
Cada parte tiene un id con prefijo de escena (P) para mostrar/ocultar/construir.
  cuarto   interior en alzado: pared, piso en perspectiva, puerta, ventana, lambrín, cuna, mueble…
  patio    exterior con barda: asador de ladrillo y/o zona para mascotas
  azotea   corte de la losa con relleno, chaflán, sellador, malla y capas de impermeabilizante
  fachada  alzado de la casa con un muro de piedra natural y sus capas
  comparar tarjetas en columnas (HTML) con muestra de material y renglones que aparecen
"""
from html import escape as _esc

W, H, SUELO = 1080, 1920, 1000


def esc(s):
    return _esc(str(s), quote=True)


# ----------------------------------------------------------------------
# muestras de material (también se usan en comparar)
# ----------------------------------------------------------------------
PISOS = {
    "porcelanato": ("#e7e5e4", "#a8a29e"),
    "duela": ("#a16207", "#713f12"),
    "laminado": ("#d6b98c", "#a07c4a"),
    "cemento": ("#a8a29e", "#78716c"),
    "loseta": ("#f5deb3", "#b08850"),
    "antiderrapante": ("#9ca3af", "#4b5563"),
}


def muestra_svg(tipo, w=230, h=130):
    """Rectángulo con la textura del material: porcelanato, duela, laminado, cemento, loseta, color:#hex…"""
    if tipo.startswith("color:"):
        return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" rx="10" fill="{tipo[6:]}" stroke="#111827" stroke-width="4"/></svg>'
    base, linea = PISOS.get(tipo, ("#d6d3d1", "#78716c"))
    g = [f'<rect width="{w}" height="{h}" fill="{base}"/>']
    if tipo in ("porcelanato", "loseta", "antiderrapante"):
        paso = 115 if tipo == "porcelanato" else 58
        g += [f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="{linea}" stroke-width="3"/>' for x in range(paso, w, paso)]
        g += [f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{linea}" stroke-width="3"/>' for y in range(paso // 2 + 8, h, paso)]
        if tipo == "porcelanato":
            g.append(f'<path d="M20 20 L90 50" stroke="#fff" stroke-width="6" opacity="0.6"/>')
        if tipo == "antiderrapante":
            g += [f'<circle cx="{x}" cy="{y}" r="3" fill="{linea}"/>' for x in range(12, w, 22) for y in range(12, h, 22)]
    elif tipo in ("duela", "laminado"):
        alto = 26 if tipo == "duela" else 32
        for k, y in enumerate(range(0, h, alto)):
            g.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{linea}" stroke-width="3"/>')
            x = 60 + (k * 97) % 150
            g.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + alto}" stroke="{linea}" stroke-width="3"/>')
            if tipo == "duela":
                g.append(f'<path d="M{(x + 70) % w} {y + alto / 2:.0f} q30 -6 60 0" stroke="{linea}" stroke-width="2" fill="none" opacity="0.6"/>')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><clipPath id="cp{tipo}{w}"><rect width="{w}" height="{h}" rx="10"/></clipPath></defs>'
            f'<g clip-path="url(#cp{tipo}{w})">{"".join(g)}</g><rect width="{w}" height="{h}" rx="10" fill="none" stroke="#111827" stroke-width="4"/></svg>')


# ----------------------------------------------------------------------
# CUARTO (interior)
# ----------------------------------------------------------------------
TECHO_Y = 330          # línea del plafón
PX_M = 670 / 2.5       # px por metro de altura de muro (de 330 a 1000 ≈ 2.5 m)


def fondo_cuarto(P, cfg):
    pared = cfg.get("pared", "#f5efe6")
    return (f'<rect width="{W}" height="{H}" fill="{pared}"/>'
            f'<rect width="{W}" height="{TECHO_Y}" fill="#fafaf9"/><rect y="{TECHO_Y - 8}" width="{W}" height="10" fill="#d6d3d1"/>'
            + _piso(P, cfg.get("piso", "loseta")))


def _piso(P, tipo):
    base, linea = PISOS.get(tipo, PISOS["cemento"])
    vp_x, vp_y, y0 = 540, 600, SUELO
    fx = lambda x, y: vp_x + (x - vp_x) * (y - vp_y) / (y0 - vp_y)
    g = [f'<g id="{P}q-piso"><rect x="0" y="{y0}" width="{W}" height="{H - y0}" fill="{base}"/>']
    if tipo in ("porcelanato", "loseta", "antiderrapante", "duela", "laminado"):
        paso = {"porcelanato": 180, "loseta": 110, "antiderrapante": 110, "duela": 70, "laminado": 90}[tipo]
        for x in range(-1800, 2900, paso):
            g.append(f'<line x1="{x}" y1="{y0}" x2="{fx(x, H):.0f}" y2="{H}" stroke="{linea}" stroke-width="3"/>')
        if tipo in ("porcelanato", "loseta", "antiderrapante"):
            ys = [y0 + d for d in (0, 70, 170, 320, 540, 860)]
            g += [f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{linea}" stroke-width="3"/>' for y in ys]
        else:   # juntas cortas escalonadas de las tablas
            for k, y in enumerate((1040, 1110, 1220, 1380, 1600, 1860)):
                for x in range(-1800, 2900, paso):
                    if (x // paso + k) % 3 == 0:
                        xa, xb = fx(x, y), fx(x + paso, y)
                        g.append(f'<line x1="{xa:.0f}" y1="{y}" x2="{xb:.0f}" y2="{y}" stroke="{linea}" stroke-width="3"/>')
    g.append("</g>")
    return "".join(g)


def _puerta(P, tipo, x0=150, x1=330, ytop=610):
    w, h = x1 - x0, SUELO - ytop
    col = {"tambor": "#e7d3b0", "madera": "#92400e", "metal": "#64748b", "bano": "#f1f5f9", "vidrio": "#bae6fd"}.get(tipo, "#e7d3b0")
    g = [f'<g id="{P}q-puerta"><rect x="{x0 - 14}" y="{ytop - 14}" width="{w + 28}" height="{h + 14}" fill="#78350f"/>',
         f'<rect x="{x0}" y="{ytop}" width="{w}" height="{h}" fill="{col}" stroke="#451a03" stroke-width="4"/>']
    if tipo == "madera":
        for (a, b) in ((ytop + 25, ytop + 170), (ytop + 200, SUELO - 25)):
            g.append(f'<rect x="{x0 + 22}" y="{a}" width="{w - 44}" height="{b - a}" fill="none" stroke="#5b2a06" stroke-width="6"/>')
    elif tipo == "metal":
        g += [f'<line x1="{x0 + 12}" y1="{y}" x2="{x1 - 12}" y2="{y}" stroke="#334155" stroke-width="5"/>' for y in range(ytop + 40, SUELO - 20, 45)]
    elif tipo == "bano":
        g.append(f'<rect x="{x0 + 40}" y="{ytop + 40}" width="{w - 80}" height="90" fill="#e2e8f0" stroke="#94a3b8" stroke-width="4"/>')
    elif tipo == "vidrio":
        g.append(f'<rect x="{x0 + 24}" y="{ytop + 24}" width="{w - 48}" height="{h - 48}" fill="#e0f2fe" stroke="#0369a1" stroke-width="4"/>')
    g.append("</g>")
    g.append(f'<circle id="{P}q-chapa" cx="{x1 - 26}" cy="{SUELO - 180}" r="11" fill="#facc15" stroke="#854d0e" stroke-width="4"/>')
    # abatimiento: cuarto de círculo en el piso (perspectiva)
    g.append(f'<path id="{P}q-abatimiento" d="M{x1} {SUELO + 4} A {w} {w * 0.45:.0f} 0 0 1 {x0} {SUELO + w * 0.45:.0f}" fill="none" stroke="#dc2626" stroke-width="5" stroke-dasharray="14 10" opacity="0"/>')
    return "".join(g)


def cuarto_svg(P, cfg):
    """props: pared, piso, puerta (tambor|madera|metal|bano|vidrio|ninguna), ventana (bool), cortina (bool),
    lambrin_alto (m, 0 = sin lambrín), pintura (#hex de la pintura nueva), muestras [#hex…], cuna, mueble,
    cota_ancho, cota_alto (texto de cotas de la puerta)."""
    g = [f'<g id="{P}cuarto">']
    # muro de block desnudo + capas de yeso (antes de la humedad, para que la mancha quede encima)
    if cfg.get("muro_block"):
        filas = "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(TECHO_Y + 40, SUELO, 40))
        juntas = "".join(f'<line x1="{x + (40 if ((y - TECHO_Y) // 40) % 2 else 0)}" y1="{y}" x2="{x + (40 if ((y - TECHO_Y) // 40) % 2 else 0)}" y2="{y + 40}"/>'
                         for y in range(TECHO_Y, SUELO, 40) for x in range(0, W, 80))
        g.append(f'<g id="{P}q-block"><rect x="0" y="{TECHO_Y + 2}" width="{W}" height="{SUELO - TECHO_Y - 2}" fill="#b8b5ae"/>'
                 f'<g stroke="#8f8b83" stroke-width="3">{filas}{juntas}</g></g>')
        g.append(f'<g id="{P}q-rocio" fill="#3b82f6" opacity="0.8">' + "".join(
            f'<ellipse cx="{60 + (i * 97) % 740}" cy="{380 + (i * 151) % 560}" rx="7" ry="11"/>' for i in range(26)) + "</g>")
        g.append(f'<g id="{P}q-maestras" fill="#f5f5f4" stroke="#a8a29e" stroke-width="3">' + "".join(
            f'<rect x="{x}" y="{TECHO_Y + 6}" width="26" height="{SUELO - TECHO_Y - 22}"/>' for x in (90, 330, 570, 790)) + "</g>")
        g.append(f'<rect id="{P}q-yeso" data-kind="horizontal" x="0" y="{TECHO_Y + 2}" width="{W}" height="{SUELO - TECHO_Y - 2}" fill="#fafaf9"/>')
        g.append(f'<g id="{P}q-esquinero"><rect x="112" y="{TECHO_Y + 4}" width="18" height="{SUELO - TECHO_Y - 20}" fill="#cbd5e1" stroke="#475569" stroke-width="3"/>'
                 + "".join(f'<circle cx="121" cy="{y}" r="4" fill="#475569"/>' for y in range(TECHO_Y + 30, SUELO - 20, 34)) + "</g>")
        g.append(f'<g id="{P}q-cubeta"><path d="M620 900 h110 l-12 100 h-86z" fill="#f97316" stroke="#7c2d12" stroke-width="4"/>'
                 '<ellipse cx="675" cy="900" rx="55" ry="10" fill="#f5f5f4" stroke="#7c2d12" stroke-width="4"/></g>')
        g.append(f'<g id="{P}q-llana"><rect x="420" y="640" width="170" height="26" rx="4" fill="#94a3b8" stroke="#1e293b" stroke-width="4"/>'
                 '<path d="M505 666 v22 h-30 v46" stroke="#1e293b" stroke-width="8" fill="none"/><rect x="455" y="728" width="40" height="70" rx="12" fill="#b45309"/></g>')
        g.append(f'<g id="{P}q-plomo"><line x1="230" y1="{TECHO_Y + 10}" x2="230" y2="900" stroke="#111827" stroke-width="3"/>'
                 '<path d="M218 900 h24 l-12 34z" fill="#facc15" stroke="#854d0e" stroke-width="3"/></g>')
    # escalera en corte con el espacio de abajo (sube hacia la izquierda y sale de cuadro)
    if cfg.get("escalera"):
        g.append(_escalera(P, cfg))
    # fuga oculta: baño con tubería dentro del muro
    if cfg.get("fuga"):
        g.append(_fuga(P, cfg))
    if cfg.get("calor"):
        g.append(_calor(P, cfg))
    # mancha de humedad (oculta salvo que la escena la muestre o props.humedad)
    g.append(f'<g id="{P}q-humedad" opacity="{1 if cfg.get("humedad") else 0}" fill="#78716c">'
             '<ellipse cx="450" cy="400" rx="80" ry="40" opacity="0.5"/><ellipse cx="500" cy="440" rx="50" ry="36" opacity="0.45"/>'
             '<ellipse cx="420" cy="455" rx="36" ry="24" opacity="0.4"/></g>')
    # pintura nueva: crece de izquierda a derecha (construir) por encima de la pared vieja
    if cfg.get("pintura"):
        g.append(f'<rect id="{P}q-pintado" data-kind="horizontal" x="0" y="{TECHO_Y + 2}" width="{W}" height="{SUELO - TECHO_Y - 2}" fill="{cfg["pintura"]}"/>')
    # adhesivo + lambrín (azulejo) por hiladas de abajo hacia arriba
    la = float(cfg.get("lambrin_alto", 0) or 0)
    if la > 0:
        ytop = SUELO - la * PX_M
        g.append(f'<g id="{P}q-adhesivo"><rect x="0" y="{ytop:.0f}" width="{W}" height="{SUELO - ytop:.0f}" fill="#d4d4d8"/>' + "".join(
            f'<path d="M0 {y} ' + " ".join(f"L{x} {y + (6 if (x // 12) % 2 else 0)}" for x in range(12, W + 12, 12)) + '" stroke="#a1a1aa" stroke-width="3" fill="none"/>'
            for y in range(int(ytop) + 14, SUELO, 22)) + "</g>")
        col, junta = cfg.get("azulejo", "#e0f2fe"), cfg.get("junta", "#94a3b8")
        filas, ty = [], 48
        y = SUELO
        k = 0
        while y > ytop + 1:
            ya = max(ytop, y - ty)
            off = 0 if k % 2 == 0 else 0
            if y - ya - 4 > 2:
                tiles = "".join(f'<rect x="{x}" y="{ya:.0f}" width="88" height="{y - ya - 4:.0f}" fill="{col}"/>' for x in range(off, W, 92))
                filas.append(f'<g class="hilada">{tiles}</g>')
            y -= ty
            k += 1
        g.append(f'<g id="{P}q-lambrin" data-kind="hiladas"><rect x="0" y="{ytop:.0f}" width="{W}" height="{SUELO - ytop:.0f}" fill="{junta}" class="hilada" opacity="0"/>{"".join(filas)}</g>')
        g.append(f'<g id="{P}q-boquilla" stroke="#f8fafc" stroke-width="4">' + "".join(
            f'<line x1="{x - 2}" y1="{ytop:.0f}" x2="{x - 2}" y2="{SUELO}"/>' for x in range(92, W, 92)) + "".join(
            f'<line x1="0" y1="{SUELO - k * ty - 2}" x2="{W}" y2="{SUELO - k * ty - 2}"/>' for k in range(1, int((SUELO - ytop) // ty) + 1)) + "</g>")
        g.append(f'<g id="{P}q-crucetas" stroke="#ef4444" stroke-width="5">' + "".join(
            f'<path d="M{x - 2} {SUELO - k * ty - 10} v16 M{x - 10} {SUELO - k * ty - 2} h16"/>' for x in (368, 460, 552, 644) for k in (1, 2)) + "</g>")
        yr = SUELO - ty - 4
        g.append(f'<g id="{P}q-regla"><rect x="30" y="{yr - 14}" width="760" height="16" fill="#b45309" stroke="#78350f" stroke-width="3"/>'
                 f'<rect x="320" y="{yr - 44}" width="170" height="28" rx="6" fill="#facc15" stroke="#854d0e" stroke-width="3"/>'
                 f'<rect x="392" y="{yr - 38}" width="26" height="16" rx="8" fill="#86efac" stroke="#166534" stroke-width="2"/></g>')
        g.append(f'<g id="{P}q-cota-lambrin" opacity="0" stroke="#111827" stroke-width="4"><line x1="790" y1="{ytop:.0f}" x2="790" y2="{SUELO}"/>'
                 f'<line x1="776" y1="{ytop:.0f}" x2="804" y2="{ytop:.0f}"/><line x1="776" y1="{SUELO}" x2="804" y2="{SUELO}"/>'
                 f'<text transform="translate(770 {(ytop + SUELO) / 2:.0f}) rotate(-90)" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="32" text-anchor="middle">{esc(cfg.get("cota_lambrin", f"{la:.2f} m"))}</text></g>')
    # zoclo
    g.append(f'<rect id="{P}q-zoclo" x="0" y="{SUELO - 16}" width="{W}" height="16" fill="#a8a29e"/>')
    # ventana con cortina
    if cfg.get("ventana", True):
        g.append(f'<g id="{P}q-ventana"><rect x="560" y="470" width="240" height="230" fill="#7dd3fc" stroke="#78350f" stroke-width="10"/>'
                 '<line x1="680" y1="470" x2="680" y2="700" stroke="#78350f" stroke-width="7"/>'
                 '<rect x="550" y="700" width="260" height="14" fill="#d6d3d1"/></g>')
        g.append(f'<g id="{P}q-cortina"><rect x="540" y="450" width="280" height="10" rx="5" fill="#57534e"/>'
                 '<path d="M548 460 h70 v270 q-35 14 -70 0z" fill="#f9a8d4" opacity="0.92"/><path d="M742 460 h70 v270 q-35 14 -70 0z" fill="#f9a8d4" opacity="0.92"/></g>')
        g.append(f'<path id="{P}q-cordon" d="M820 470 L820 640 M812 640 h16" stroke="#dc2626" stroke-width="5" fill="none" opacity="{1 if cfg.get("cordon") else 0}"/>')
    # muestras de color
    if cfg.get("muestras"):
        g.append(f'<g id="{P}q-muestras">' + "".join(
            f'<rect x="{60 + i * 110}" y="390" width="90" height="120" rx="8" fill="{c}" stroke="#111827" stroke-width="4"/>'
            for i, c in enumerate(cfg["muestras"][:4])) + "</g>")
    # lámpara y luz
    g.append(f'<g id="{P}q-lampara"><line x1="440" y1="{TECHO_Y}" x2="440" y2="380" stroke="#44403c" stroke-width="5"/>'
             '<path d="M400 380 h80 l20 36 h-120z" fill="#fde68a" stroke="#a16207" stroke-width="4"/></g>')
    g.append(f'<path id="{P}q-luz" d="M385 416 h110 l120 420 h-350z" fill="#fef9c3" opacity="0"/>')
    # puerta
    if cfg.get("puerta", "tambor") != "ninguna":
        g.append(_puerta(P, cfg.get("puerta", "tambor")))
        g.append(f'<g id="{P}q-cota-ancho" opacity="0" stroke="#111827" stroke-width="4"><line x1="150" y1="570" x2="330" y2="570"/>'
                 '<line x1="150" y1="556" x2="150" y2="584"/><line x1="330" y1="556" x2="330" y2="584"/>'
                 f'<text x="240" y="552" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="34" text-anchor="middle">{esc(cfg.get("cota_ancho", "0.90 m"))}</text></g>')
        g.append(f'<g id="{P}q-cota-alto" opacity="0" stroke="#111827" stroke-width="4"><line x1="110" y1="610" x2="110" y2="1000"/>'
                 '<line x1="96" y1="610" x2="124" y2="610"/><line x1="96" y1="1000" x2="124" y2="1000"/>'
                 f'<text transform="translate(94 805) rotate(-90)" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="34" text-anchor="middle">{esc(cfg.get("cota_alto", "2.10 m"))}</text></g>')
    # contacto con protector
    g.append(f'<g id="{P}q-contacto"><rect x="350" y="925" width="34" height="50" rx="5" fill="#fff" stroke="#57534e" stroke-width="3"/>'
             '<circle cx="367" cy="942" r="4" fill="#57534e"/><circle cx="367" cy="960" r="4" fill="#57534e"/></g>')
    g.append(f'<rect id="{P}q-tapa" x="346" y="921" width="42" height="58" rx="6" fill="#60a5fa" stroke="#1d4ed8" stroke-width="3"/>')
    # cuna
    if cfg.get("cuna"):
        bars = "".join(f'<line x1="{x}" y1="868" x2="{x}" y2="960"/>' for x in range(418, 590, 18))
        g.append(f'<g id="{P}q-cuna"><g stroke="#f8fafc" stroke-width="7">{bars}</g>'
                 '<rect x="400" y="856" width="200" height="16" rx="6" fill="#fde68a" stroke="#a16207" stroke-width="3"/>'
                 '<rect x="400" y="952" width="200" height="22" rx="6" fill="#fde68a" stroke="#a16207" stroke-width="3"/>'
                 '<rect x="400" y="840" width="14" height="160" fill="#fde68a" stroke="#a16207" stroke-width="3"/>'
                 '<rect x="586" y="840" width="14" height="160" fill="#fde68a" stroke="#a16207" stroke-width="3"/></g>')
    # cómoda con correa antivuelco
    if cfg.get("mueble"):
        g.append(f'<g id="{P}q-mueble"><rect x="630" y="800" width="170" height="200" rx="6" fill="#c4b5fd" stroke="#5b21b6" stroke-width="4"/>'
                 + "".join(f'<rect x="645" y="{y}" width="140" height="50" rx="4" fill="#ddd6fe" stroke="#5b21b6" stroke-width="3"/><circle cx="715" cy="{y + 25}" r="5" fill="#5b21b6"/>' for y in (815, 875, 935))
                 + "</g>")
        g.append(f'<path id="{P}q-ancla" d="M700 800 L700 770 L770 770" stroke="#16a34a" stroke-width="8" fill="none" stroke-linecap="round"/>')
    # herramienta: rodillo
    g.append(f'<g id="{P}q-rodillo"><rect x="600" y="760" width="150" height="46" rx="20" fill="{cfg.get("pintura", "#60a5fa")}" stroke="#1f2937" stroke-width="4"/>'
             '<path d="M675 806 v30 h-40 v120" stroke="#1f2937" stroke-width="8" fill="none"/></g>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# PATIO (asador y/o mascotas)
# ----------------------------------------------------------------------
def patio_svg(P, cfg):
    g = [f'<g id="{P}patio">']
    # barda de block
    filas = "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(680, 1000, 40))
    juntas = "".join(f'<line x1="{x + (20 if (y // 40) % 2 else 0)}" y1="{y}" x2="{x + (20 if (y // 40) % 2 else 0)}" y2="{y + 40}"/>'
                     for y in range(640, 1000, 40) for x in range(0, W, 80))
    g.append(f'<g id="{P}p-barda"><rect x="0" y="640" width="{W}" height="360" fill="#d6d3d1"/><g stroke="#a8a29e" stroke-width="3">{filas}{juntas}</g>'
             f'<rect x="0" y="628" width="{W}" height="14" fill="#a8a29e"/></g>')
    g.append(f'<rect x="0" y="{SUELO}" width="{W}" height="{H - SUELO}" fill="#65a30d"/>'
             f'<rect x="0" y="{SUELO}" width="{W}" height="14" fill="#4d7c0f"/>')
    if cfg.get("arbol"):
        g.append(f'<g id="{P}p-arbol"><rect x="745" y="760" width="28" height="240" fill="#78350f"/>'
                 '<circle cx="760" cy="720" r="90" fill="#16a34a"/><circle cx="700" cy="760" r="60" fill="#15803d"/><circle cx="815" cy="770" r="55" fill="#15803d"/></g>')
    if cfg.get("asador"):
        g.append(f'<rect id="{P}a-base" data-kind="horizontal" x="130" y="986" width="520" height="16" fill="#9ca3af" stroke="#4b5563" stroke-width="3"/>')
        rows = []
        for k, y in enumerate(range(960, 819, -40)):
            ya = max(820, y)
            bl = "".join(f'<rect x="{x}" y="{ya}" width="{min(76, 620 - x)}" height="36" fill="#d6d3d1" stroke="#78716c" stroke-width="3"/>'
                         for x in range(160 + (38 if k % 2 else 0) - (38 if k % 2 else 0), 620, 80))
            rows.append(f'<g class="hilada">{bl}</g>')
        g.append(f'<g id="{P}a-cuerpo" data-kind="hiladas">{"".join(rows)}</g>')
        g.append(f'<rect id="{P}a-hueco" x="200" y="880" width="170" height="120" fill="#44403c"/>')
        g.append(f'<rect id="{P}a-losa" data-kind="horizontal" x="148" y="806" width="484" height="16" fill="#9ca3af" stroke="#4b5563" stroke-width="3"/>')
        ladr = []
        for k, y in enumerate(range(776, 639, -30)):
            br = "".join(f'<rect x="{x}" y="{y}" width="56" height="26" fill="#b91c1c" stroke="#7f1d1d" stroke-width="3"/>'
                         for x in range(170 + (28 if k % 2 else 0), 450, 60))
            ladr.append(f'<g class="hilada">{br}</g>')
        g.append(f'<g id="{P}a-refractario" data-kind="hiladas">{"".join(ladr)}</g>')
        g.append(f'<g id="{P}a-fuego"><path d="M220 806 q20 -60 40 -10 q15 -50 35 0 q20 -70 45 0 q15 -40 30 0 q20 -55 40 10z" fill="#f97316"/>'
                 '<path d="M250 806 q15 -35 30 -4 q15 -30 30 0 q18 -40 35 0z" fill="#facc15"/></g>')
        g.append(f'<g id="{P}a-parrilla" stroke="#1f2937" stroke-width="5"><line x1="180" y1="716" x2="450" y2="716"/>'
                 + "".join(f'<line x1="{x}" y1="708" x2="{x}" y2="724"/>' for x in range(190, 450, 20)) + "</g>")
        g.append(f'<g id="{P}a-barra"><rect x="470" y="760" width="150" height="46" fill="#d6d3d1" stroke="#78716c" stroke-width="3"/>'
                 '<rect x="460" y="748" width="172" height="14" fill="#57534e"/></g>')
        g.append(f'<g id="{P}a-chimenea"><path d="M160 640 L460 640 L380 560 L240 560Z" fill="#9ca3af" stroke="#4b5563" stroke-width="4"/>'
                 '<rect x="286" y="380" width="50" height="182" fill="#9ca3af" stroke="#4b5563" stroke-width="4"/></g>')
        g.append(f'<g id="{P}a-humo" fill="#e5e7eb" opacity="0.9"><circle cx="312" cy="350" r="24"/><circle cx="335" cy="315" r="30"/><circle cx="310" cy="275" r="22"/></g>')
        g.append(f'<g id="{P}a-cota" opacity="0" stroke="#111827" stroke-width="4"><line x1="660" y1="806" x2="660" y2="1000"/>'
                 '<line x1="646" y1="806" x2="674" y2="806"/><line x1="646" y1="1000" x2="674" y2="1000"/>'
                 f'<text transform="translate(700 903) rotate(-90)" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="30" text-anchor="middle">{esc(cfg.get("cota_asador", "≈ 90 cm"))}</text></g>')
        g.append(f'<path id="{P}a-grieta" d="M240 700 L255 730 L245 752 L268 780" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#111827" stroke-width="6"/>')
    if cfg.get("muro_verde"):
        xa, xb, ya, yb = 110, 690, 676, 948
        g.append(f'<g id="{P}v-humedad" fill="#57534e"><ellipse cx="300" cy="820" rx="150" ry="90" opacity="0.45"/>'
                 '<ellipse cx="470" cy="880" rx="110" ry="70" opacity="0.4"/><ellipse cx="380" cy="740" rx="80" ry="40" opacity="0.35"/>'
                 '<ellipse cx="740" cy="820" rx="70" ry="110" opacity="0.5"/><ellipse cx="80" cy="900" rx="70" ry="80" opacity="0.5"/>'
                 '<ellipse cx="400" cy="975" rx="300" ry="26" opacity="0.5"/>'
                 '<g fill="#f8fafc" opacity="0.9"><circle cx="720" cy="760" r="9"/><circle cx="752" cy="790" r="7"/><circle cx="70" cy="870" r="8"/><circle cx="96" cy="905" r="6"/></g></g>')
        g.append(f'<rect id="{P}v-membrana" data-kind="vertical" x="{xa - 14}" y="{ya - 14}" width="{xb - xa + 28}" height="{yb - ya + 42}" fill="#1f2937"/>')
        g.append(f'<g id="{P}v-bastidor" fill="#94a3b8" stroke="#334155" stroke-width="3">'
                 f'<rect x="{xa}" y="{ya}" width="{xb - xa}" height="12"/><rect x="{xa}" y="{yb - 12}" width="{xb - xa}" height="12"/>'
                 + "".join(f'<rect x="{x}" y="{ya}" width="12" height="{yb - ya}"/>' for x in range(xa, xb, 116)) + f'<rect x="{xb - 12}" y="{ya}" width="12" height="{yb - ya}"/></g>')
        g.append(f'<g id="{P}v-anclas" fill="#f97316" stroke="#7c2d12" stroke-width="3">' + "".join(
            f'<circle cx="{x + 6}" cy="{y}" r="9"/>' for x in range(xa, xb, 116) for y in (ya + 6, yb - 6)) + "</g>")
        filas_m, filas_p = [], []
        for k, y in enumerate(range(yb - 66, ya - 1, -66)):
            mod = "".join(f'<path d="M{x} {y + 6} h96 v40 q-48 18 -96 0z" fill="#7c5a3a" stroke="#4a3220" stroke-width="3"/>' for x in range(xa + 14, xb - 90, 112))
            filas_m.append(f'<g class="hilada">{mod}</g>')
            hoj = "".join(f'<g><ellipse cx="{x + 30}" cy="{y + 4}" rx="34" ry="22" fill="{("#16a34a", "#22c55e", "#15803d")[(k + x // 112) % 3]}"/>'
                          f'<ellipse cx="{x + 68}" cy="{y}" rx="30" ry="24" fill="{("#22c55e", "#15803d", "#4ade80")[(k + x // 112) % 3]}"/>'
                          + (f'<circle cx="{x + 50}" cy="{y - 8}" r="9" fill="#f472b6"/>' if (k + x // 112) % 4 == 0 else "") + "</g>"
                          for x in range(xa + 14, xb - 90, 112))
            filas_p.append(f'<g class="hilada">{hoj}</g>')
        g.append(f'<g id="{P}v-modulos" data-kind="hiladas">{"".join(filas_m)}</g>')
        g.append(f'<g id="{P}v-plantas" data-kind="hiladas">{"".join(filas_p)}</g>')
        g.append(f'<g id="{P}v-riego"><line x1="{xa}" y1="{ya - 4}" x2="{xb}" y2="{ya - 4}" stroke="#2563eb" stroke-width="9" stroke-linecap="round"/>'
                 f'<line x1="{xb}" y1="{ya - 4}" x2="{xb + 60}" y2="{ya - 4}" stroke="#2563eb" stroke-width="9"/><line x1="{xb + 60}" y1="{ya - 4}" x2="{xb + 60}" y2="860" stroke="#2563eb" stroke-width="9"/></g>')
        g.append(f'<g id="{P}v-gotas" fill="#3b82f6">' + "".join(
            f'<path d="M{x} {ya + 8} q-7 14 0 18 q7 -4 0 -18z"/>' for x in range(xa + 60, xb, 112)) + "</g>")
        g.append(f'<g id="{P}v-timer"><rect x="{xb + 30}" y="860" width="62" height="74" rx="10" fill="#f8fafc" stroke="#1e293b" stroke-width="4"/>'
                 f'<circle cx="{xb + 61}" cy="897" r="20" fill="none" stroke="#1e293b" stroke-width="4"/><path d="M{xb + 61} 897 v-13 M{xb + 61} 897 h10" stroke="#dc2626" stroke-width="4"/></g>')
        g.append(f'<g id="{P}v-charola"><path d="M{xa - 20} {yb + 12} v26 q0 10 10 10 h{xb - xa + 20} q10 0 10 -10 v-26" fill="#93c5fd" stroke="#1d4ed8" stroke-width="5"/>'
                 f'<rect x="{xa - 6}" y="{yb + 46}" width="14" height="{SUELO - yb - 46}" fill="#1d4ed8"/></g>')
        g.append(f'<g id="{P}v-sol"><circle cx="720" cy="500" r="46" fill="#facc15"/>' + "".join(
            f'<line x1="{720 + 62 * c}" y1="{500 + 62 * s}" x2="{720 + 86 * c}" y2="{500 + 86 * s}" stroke="#facc15" stroke-width="8" stroke-linecap="round"/>'
            for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7))) + "</g>")
    if cfg.get("mascotas"):
        g.append(f'<g id="{P}m-sombra"><rect x="60" y="690" width="470" height="18" fill="#0ea5e9"/>'
                 '<rect x="70" y="708" width="12" height="292" fill="#475569"/><rect x="508" y="708" width="12" height="292" fill="#475569"/>'
                 '<path d="M60 708 L530 708 L500 740 L90 740Z" fill="#7dd3fc" opacity="0.7"/></g>')
        g.append(f'<g id="{P}m-casita"><path d="M110 870 L200 800 L290 870Z" fill="#b91c1c" stroke="#7f1d1d" stroke-width="4"/>'
                 '<rect x="122" y="868" width="156" height="132" fill="#fbbf24" stroke="#92400e" stroke-width="4"/>'
                 '<path d="M170 1000 v-60 q30 -36 60 0 v60z" fill="#451a03"/></g>')
        g.append(f'<g id="{P}m-perro"><ellipse cx="390" cy="950" rx="62" ry="34" fill="#d97706"/><circle cx="455" cy="915" r="30" fill="#d97706"/>'
                 '<ellipse cx="470" cy="900" rx="12" ry="22" fill="#92400e"/><circle cx="465" cy="912" r="5" fill="#111827"/><circle cx="484" cy="922" r="6" fill="#111827"/>'
                 '<rect x="345" y="970" width="14" height="30" fill="#d97706"/><rect x="415" y="970" width="14" height="30" fill="#d97706"/>'
                 '<path d="M330 940 q-30 -30 -20 -50" stroke="#d97706" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
        g.append(f'<g id="{P}m-agua"><path d="M500 978 h70 l-8 22 h-54z" fill="#2563eb"/><ellipse cx="535" cy="978" rx="35" ry="6" fill="#93c5fd"/></g>')
        g.append(f'<rect id="{P}m-firme" data-kind="horizontal" x="40" y="1000" width="560" height="44" fill="#a8a29e"/>')
        g.append(f'<g id="{P}m-pasto"><rect x="600" y="1000" width="220" height="44" fill="#4ade80"/>'
                 + "".join(f'<path d="M{x} 1004 l6 -16 l6 16" stroke="#15803d" stroke-width="4" fill="none"/>' for x in range(606, 816, 18)) + "</g>")
        g.append(f'<g id="{P}m-coladera"><rect x="270" y="1012" width="70" height="22" rx="4" fill="#374151"/>'
                 + "".join(f'<line x1="{x}" y1="1014" x2="{x}" y2="1032" stroke="#9ca3af" stroke-width="3"/>' for x in range(280, 336, 10)) + "</g>")
        g.append(f'<g id="{P}m-pendiente"><path d="M110 1024 L240 1024" stroke="#2563eb" stroke-width="8" stroke-linecap="round"/><path d="M228 1012 l14 12 l-14 12" stroke="#2563eb" stroke-width="8" fill="none"/>'
                 '<path d="M520 1024 L370 1024" stroke="#2563eb" stroke-width="8" stroke-linecap="round"/><path d="M382 1012 l-14 12 l14 12" stroke="#2563eb" stroke-width="8" fill="none"/></g>')
        g.append(f'<g id="{P}m-planta"><path d="M640 1000 h80 l-10 -60 h-60z" fill="#c2410c"/>'
                 '<path d="M680 940 q-50 -60 -20 -120 M680 940 q40 -70 10 -130 M680 940 q-10 -60 30 -90" stroke="#16a34a" stroke-width="10" fill="none" stroke-linecap="round"/>'
                 '<circle cx="660" cy="822" r="14" fill="#f472b6"/><circle cx="690" cy="812" r="14" fill="#f472b6"/><circle cx="710" cy="852" r="12" fill="#f472b6"/></g>')
        g.append(f'<g id="{P}m-hueco"><path d="M740 1000 q40 -50 80 0z" fill="#292524"/></g>')
        g.append(f'<g id="{P}m-malla" stroke="#475569" stroke-width="3">' + "".join(
            f'<line x1="{x}" y1="470" x2="{x + 160}" y2="630"/><line x1="{x + 160}" y1="470" x2="{x}" y2="630"/>' for x in range(0, W, 60))
                 + f'<line x1="0" y1="470" x2="{W}" y2="470" stroke-width="6"/></g>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# AZOTEA (corte de losa para impermeabilizar)
# ----------------------------------------------------------------------
def azotea_svg(P, cfg):
    pend = cfg.get("pendiente", True)
    xa, xb = 80, 820
    ys = (lambda x: 790 + (x - xa) * 26 / (xb - xa)) if pend else (lambda x: 800)
    sup = lambda d=0: " ".join(f"{x},{ys(x) - d:.1f}" for x in (xa, xb))
    g = [f'<g id="{P}azotea">']
    g.append(f'<rect x="60" y="860" width="770" height="140" fill="#f2d6a2" stroke="#b08850" stroke-width="5"/>'
             '<rect x="380" y="890" width="130" height="80" fill="#7dd3fc" stroke="#78350f" stroke-width="6"/>')
    g.append(f'<rect id="{P}z-losa" x="40" y="820" width="800" height="42" fill="#9ca3af" stroke="#4b5563" stroke-width="4"/>')
    g.append(f'<rect id="{P}z-pretil" x="40" y="700" width="40" height="122" fill="#d6d3d1" stroke="#a8a29e" stroke-width="4"/>')
    g.append(f'<polygon id="{P}z-relleno" points="{xa},820 {sup()} {xb},820" fill="#d6d3d1" stroke="#a8a29e" stroke-width="3"/>')
    g.append(f'<polygon id="{P}z-chaflan" points="{xa},{ys(xa) - 46:.0f} {xa},{ys(xa):.0f} {xa + 50},{ys(xa + 50):.0f}" fill="#a8a29e" stroke="#57534e" stroke-width="3"/>')
    g.append(f'<path id="{P}z-grieta" d="M400 {ys(400):.0f} L410 {ys(400) + 12:.0f} L398 {ys(400) + 22:.0f} L412 836 L402 850" pathLength="1" '
             f'stroke-dasharray="1" stroke-dashoffset="{0 if cfg.get("grieta", True) else 1}" fill="none" stroke="#111827" stroke-width="6"/>')
    g.append(f'<ellipse id="{P}z-resane" cx="404" cy="{ys(404) - 2:.0f}" rx="34" ry="8" fill="#e7e5e4" stroke="#57534e" stroke-width="3"/>')
    g.append(f'<g id="{P}z-gotera" fill="#2563eb">' + "".join(f'<path d="M{405 + dx} {870 + dy} q-8 14 0 20 q8 -6 0 -20z"/>' for dx, dy in ((0, 0), (-10, 40), (8, 78))) + "</g>")
    g.append(f'<ellipse id="{P}z-charco" cx="560" cy="{ys(560) - 4:.0f}" rx="110" ry="10" fill="#3b82f6" opacity="0.85"/>')
    capa = lambda pid, d, col, extra="": (f'<polyline id="{P}{pid}" data-kind="horizontal" points="{xa},{ys(xa) - d:.1f} {xb},{ys(xb) - d:.1f}" '
                                          f'fill="none" stroke="{col}" stroke-width="11" stroke-linecap="round" {extra}/>')
    g.append(capa("z-sellador", 5, "#d97706"))
    g.append(f'<g id="{P}z-malla">' + capa("z-malla-l", 13, "#e2e8f0", 'stroke-dasharray="12 8"') +
             f'<path d="M{xa + 4} {ys(xa) - 46:.0f} L{xa + 4} {ys(xa) - 8:.0f}" stroke="#f8fafc" stroke-width="6" stroke-dasharray="8 6"/></g>')
    color_capa = cfg.get("color_capa", "#f8fafc")
    g.append(capa("z-capa1", 22, color_capa))
    g.append(capa("z-capa2", 32, "#e2e8f0" if color_capa == "#f8fafc" else color_capa))
    g.append(f'<g id="{P}z-bajada"><rect x="826" y="{ys(xb) - 6:.0f}" width="22" height="{1000 - ys(xb) + 6:.0f}" fill="#1d4ed8"/>'
             f'<rect x="814" y="{ys(xb) - 10:.0f}" width="40" height="8" fill="#1e3a8a"/></g>')
    g.append(f'<g id="{P}z-flecha"><path d="M200 {ys(200) - 50:.0f} L700 {ys(700) - 50:.0f}" stroke="#2563eb" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M686 {ys(700) - 66:.0f} l16 16 l-18 14" stroke="#2563eb" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    gotas = "".join(f'<line x1="{(i*137) % 1080}" y1="{320 + (i*211) % 460}" x2="{(i*137) % 1080 - 14}" y2="{360 + (i*211) % 460}"/>' for i in range(40))
    g.append(f'<g id="{P}z-lluvia" stroke="#2563eb" stroke-width="5" stroke-linecap="round" opacity="0">{gotas}</g>')
    g.append(f'<g id="{P}z-reflejo" stroke="#f97316" stroke-width="8" stroke-linecap="round" fill="none">'
             '<path d="M300 560 L360 760 L420 560"/><path d="M520 560 L580 760 L640 560"/></g>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# FACHADA (piedra natural)
# ----------------------------------------------------------------------
def fachada_svg(P, cfg):
    g = [f'<g id="{P}fachada">']
    g.append('<rect x="100" y="520" width="720" height="480" fill="#f2d6a2" stroke="#b08850" stroke-width="5"/>'
             '<rect x="80" y="500" width="760" height="24" fill="#d6d3d1" stroke="#a8a29e" stroke-width="3"/>'
             '<rect x="170" y="790" width="130" height="210" rx="6" fill="#92400e"/><circle cx="282" cy="900" r="7" fill="#fde68a"/>'
             '<rect x="360" y="620" width="170" height="130" fill="#7dd3fc" stroke="#78350f" stroke-width="7"/>'
             '<line x1="445" y1="620" x2="445" y2="750" stroke="#78350f" stroke-width="5"/>')
    x0, x1, y0, y1 = 580, 820, 524, 1000      # muro de acento
    g.append(f'<rect id="{P}f-muro" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#e7d3b0" stroke="#b08850" stroke-width="4"/>')
    g.append(f'<g id="{P}f-humedad" opacity="{1 if cfg.get("humedad") else 0}" fill="#78716c">'
             f'<ellipse cx="660" cy="960" rx="70" ry="40" opacity="0.5"/><ellipse cx="720" cy="930" rx="50" ry="40" opacity="0.4"/></g>')
    g.append(f'<g id="{P}f-picado" fill="#78716c">' + "".join(
        f'<circle cx="{x + (9 if (y // 26) % 2 else 0)}" cy="{y}" r="4"/>' for y in range(540, 1000, 26) for x in range(596, 812, 22)) + "</g>")
    g.append(f'<defs><clipPath id="{P}f-clip"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath></defs>')
    g.append(f'<g id="{P}f-malla" stroke="#475569" stroke-width="3" clip-path="url(#{P}f-clip)">' + "".join(
        f'<line x1="{x}" y1="{y0}" x2="{x + 240}" y2="{y0 + 240 * 2}"/>' for x in range(x0 - 240, x1, 40)) + "".join(
        f'<line x1="{x}" y1="{y0}" x2="{x - 240}" y2="{y0 + 240 * 2}"/>' for x in range(x0, x1 + 240, 40)) + "</g>")
    g.append(f'<rect id="{P}f-adhesivo" data-kind="vertical" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#a1a1aa"/>')
    piedra = cfg.get("piedra", "#a8a29e")
    filas = []
    tonos = [piedra, "#d6d3d1", "#c7b8a3", "#b6a58e"]
    k = 0
    for yb in range(y1, y0, -60):
        ya = max(y0, yb - 56)
        x = x0 + (0 if k % 2 == 0 else -30)
        ps = []
        j = 0
        while x < x1:
            w = 70 + ((k * 37 + j * 53) % 50)
            xa, xb = max(x0, x), min(x1, x + w)
            if xb - xa > 12:
                d = 6 + (j % 3) * 3
                cae = ' class="caer"' if k >= 3 and (k + j) % 3 == 0 else ""
                ps.append(f'<path{cae} d="M{xa + d} {ya + 3} L{xb - 4} {ya + d} L{xb - 3} {yb - 6} L{xa + 8} {yb - 3} L{xa + 3} {ya + d + 6}Z" '
                          f'fill="{tonos[(k + j) % 4]}" stroke="#57534e" stroke-width="3"/>')
            x += w + 6
            j += 1
        filas.append(f'<g class="hilada">{"".join(ps)}</g>')
        k += 1
    g.append(f'<g id="{P}f-piedras" data-kind="hiladas">{"".join(filas)}</g>')
    g.append(f'<rect id="{P}f-sellador" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#ffffff" opacity="0"/>')
    g.append(f'<g id="{P}f-brillos" fill="#fff">' + "".join(
        f'<path transform="translate({x} {y}) scale({s})" d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5Z"/>'
        for x, y, s in ((620, 600, 1.0), (770, 700, 0.8), (650, 880, 0.9), (790, 960, 0.7))) + "</g>")
    g.append(f'<g id="{P}f-cota" opacity="0" stroke="#111827" stroke-width="4"><line x1="560" y1="{y0}" x2="560" y2="{y1}"/>'
             f'<line x1="546" y1="{y0}" x2="574" y2="{y0}"/><line x1="546" y1="{y1}" x2="574" y2="{y1}"/>'
             f'<text transform="translate(544 {(y0 + y1) // 2}) rotate(-90)" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="32" text-anchor="middle">{esc(cfg.get("cota", "≈ 2.60 m"))}</text></g>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# COMPARAR (overlay HTML)
# ----------------------------------------------------------------------
CSS_COMPARAR = """
    .bk-col { position: absolute; top: 420px; width: 212px; z-index: 4; font-family: Montserrat, sans-serif; text-align: center; }
    .bk-col .hd { color: #fff; font-weight: 900; font-size: 28px; line-height: 1.05; padding: 10px 4px; overflow-wrap: anywhere; border-radius: 12px 12px 0 0; }
    .bk-col .mu { background: #fff; padding: 8px 3px 2px; }
    .bk-col .it { background: #fff; color: #111827; font-weight: 800; font-size: 30px; line-height: 1.08; padding: 8px 8px; border-top: 3px solid #e5e7eb; }
    .bk-col .it:last-child { border-radius: 0 0 12px 12px; }
"""


def comparar_html(P, cfg):
    cols = cfg.get("columnas", [])
    out = []
    for i, c in enumerate(cols[:3]):
        left = 126 + i * 222
        items = "".join(f'<div id="{P}k{i}-{j}" class="it">{esc(t)}</div>' for j, t in enumerate(c.get("items", [])))
        mu = f'<div class="mu">{muestra_svg(c["muestra"], 206, 110)}</div>' if c.get("muestra") else ""
        larga = max(len(w) for w in c["titulo"].split())
        fs = 28 if larga <= 9 else (24 if larga <= 11 else 21)
        out.append(f'<div id="{P}k{i}" class="bk-col" style="left:{left}px"><div class="hd" style="background:{c.get("color", "#2563eb")};font-size:{fs}px">{esc(c["titulo"])}</div>{mu}{items}</div>')
    return "".join(out)


# ----------------------------------------------------------------------
# ESCALERA (dentro de cuarto) — huella 75 px, peralte 48 px, arranca en x=800
# ----------------------------------------------------------------------
ESC_X0, ESC_HU, ESC_PE = 800, 75, 48


def esc_y(x):
    """altura de la línea de nariz de la escalera en x (sube hacia la izquierda)"""
    return SUELO - (ESC_X0 - x) * ESC_PE / ESC_HU


def _escalera(P, cfg):
    x0, hu, pe = ESC_X0, ESC_HU, ESC_PE
    pts = [f"{x0},{SUELO}"]
    for k in range(12):
        xa = x0 - k * hu
        pts += [f"{xa},{SUELO - (k + 1) * pe}", f"{xa - hu},{SUELO - (k + 1) * pe}"]
    xe = x0 - 12 * hu
    ye = SUELO - 12 * pe
    und = lambda x: esc_y(x) + 34          # cara inferior de la losa inclinada (paralela a la línea de gargantas)
    xf = x0 - 34 * hu / pe                 # donde la cara inferior toca el piso
    pts += [f"{xe},{und(xe):.0f}", f"{xf:.0f},{SUELO}"]
    g = []
    g.append(f'<polygon id="{P}e-hueco" points="{xf:.0f},{SUELO} 40,{SUELO} 40,{und(40):.0f}" fill="#fde68a" fill-opacity="0.55" stroke="#ca8a04" stroke-width="5" stroke-dasharray="16 10"/>')
    g.append(f'<polygon id="{P}e-zonabaja" points="{xf:.0f},{SUELO} 560,{SUELO} 560,{und(560):.0f}" fill="#ef4444" fill-opacity="0.35" stroke="#dc2626" stroke-width="4"/>')
    g.append(f'<g id="{P}e-repisas" fill="#b45309" stroke="#78350f" stroke-width="3">'
             f'<rect x="56" y="650" width="100" height="12"/><rect x="56" y="740" width="180" height="12"/>'
             f'<rect x="70" y="612" width="20" height="38" fill="#2563eb"/><rect x="94" y="620" width="20" height="30" fill="#16a34a"/>'
             f'<rect x="80" y="704" width="64" height="36" fill="#f97316"/><rect x="170" y="712" width="20" height="28" fill="#7c3aed"/></g>')
    g.append(f'<g id="{P}e-contacto"><rect x="246" y="760" width="34" height="50" rx="5" fill="#fff" stroke="#57534e" stroke-width="3"/>'
             '<circle cx="263" cy="777" r="4" fill="#57534e"/><circle cx="263" cy="795" r="4" fill="#57534e"/></g>')
    g.append(f'<g id="{P}e-cajones">' + "".join(
        f'<rect x="{x}" y="{int(und(x + 100)) + 10}" width="100" height="{SUELO - int(und(x + 100)) - 14}" rx="4" fill="#fcd34d" stroke="#92400e" stroke-width="4"/>'
        f'<rect x="{x + 38}" y="{int(und(x + 100)) + 24}" width="24" height="8" rx="4" fill="#92400e"/>' for x in (360, 465)) + "</g>")
    g.append(f'<g id="{P}e-escritorio"><rect x="70" y="840" width="230" height="16" rx="4" fill="#92400e"/><rect x="80" y="856" width="14" height="144" fill="#78350f"/>'
             '<rect x="276" y="856" width="14" height="144" fill="#78350f"/><rect x="140" y="780" width="96" height="60" rx="6" fill="#1f2937"/><rect x="180" y="840" width="16" height="6" fill="#1f2937"/>'
             '<path d="M250 1000 v-70 h50 v-50" stroke="#2563eb" stroke-width="10" fill="none"/></g>')
    g.append(f'<g id="{P}e-puertas" fill="#e7d3b0" stroke="#78350f" stroke-width="4">'
             f'<polygon points="40,{SUELO} 40,{und(40):.0f} 290,{und(290):.0f} 290,{SUELO}"/><polygon points="294,{SUELO} 294,{und(294):.0f} 540,{und(540):.0f} 540,{SUELO}"/>'
             f'<circle cx="270" cy="900" r="8" fill="#78350f"/><circle cx="314" cy="900" r="8" fill="#78350f"/></g>')
    g.append(f'<line id="{P}e-led" x1="50" y1="{und(50) + 6:.0f}" x2="{x0 - 110}" y2="{und(x0 - 110) + 6:.0f}" stroke="#facc15" stroke-width="10" stroke-linecap="round"/>')
    g.append(f'<g id="{P}e-ventila"><rect x="560" y="{und(560) + 24:.0f}" width="70" height="44" rx="4" fill="#e5e7eb" stroke="#4b5563" stroke-width="3"/>'
             + "".join(f'<line x1="566" y1="{und(560) + 32 + i * 9:.0f}" x2="624" y2="{und(560) + 32 + i * 9:.0f}" stroke="#4b5563" stroke-width="3"/>' for i in range(4)) + "</g>")
    g.append(f'<polygon id="{P}e-escalera" points="{" ".join(pts)}" fill="#d6d3d1" stroke="#57534e" stroke-width="5" stroke-linejoin="round"/>')
    g.append(f'<g id="{P}e-barandal" stroke="#1f2937" stroke-width="6" fill="none"><path d="M{x0 - 20} {SUELO - 150} L{xe} {ye - 150}"/>'
             + "".join(f'<line x1="{x0 - 20 - k * hu}" y1="{SUELO - (k + 1) * pe}" x2="{x0 - 20 - k * hu}" y2="{SUELO - 150 - k * pe}"/>' for k in range(0, 12, 2)) + "</g>")
    g.append(f'<path id="{P}e-estructura" d="M{x0 - 23 * hu / pe:.0f} {SUELO - 6} L{xe} {esc_y(xe) + 17:.0f}" stroke="#dc2626" stroke-width="14" stroke-linecap="round" opacity="0.85"/>')
    if cfg.get("cotas_escalera"):
        g.append(_cotas_escalera(P, und))
    g.append(f'<g id="{P}e-cota" opacity="0" stroke="#111827" stroke-width="4"><line x1="330" y1="{und(330):.0f}" x2="330" y2="{SUELO}"/>'
             f'<line x1="316" y1="{und(330):.0f}" x2="344" y2="{und(330):.0f}"/><line x1="316" y1="{SUELO}" x2="344" y2="{SUELO}"/>'
             f'<text transform="translate(312 {(und(330) + SUELO) / 2:.0f}) rotate(-90)" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="32" text-anchor="middle">{esc(cfg.get("cota_escalera", f"≈ {(SUELO - und(330)) / PX_M:.2f} m"))}</text></g>')
    return "".join(g)


# ----------------------------------------------------------------------
# FUGA oculta (baño): tubería en el muro, WC, medidor, recibo
# ----------------------------------------------------------------------
def _fuga(P, cfg):
    g = []
    g.append(f'<g id="{P}w-mancha" fill="#64748b"><ellipse cx="300" cy="820" rx="110" ry="140" opacity="0.4"/><ellipse cx="300" cy="900" rx="150" ry="80" opacity="0.4"/></g>')
    g.append(f'<g id="{P}w-salitre" fill="#f8fafc">' + "".join(f'<circle cx="{200 + (i * 53) % 210}" cy="{930 + (i * 37) % 60}" r="{5 + i % 4}"/>' for i in range(14)) + "</g>")
    tubo = "M640 1000 L640 760 L300 760 L300 620 M300 760 L120 760"
    g.append(f'<g id="{P}w-tubo" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{tubo}" stroke="#1e3a8a" stroke-width="22"/>'
             f'<path d="{tubo}" stroke="#60a5fa" stroke-width="12"/><rect x="284" y="744" width="32" height="32" rx="6" fill="#1e3a8a"/></g>')
    g.append(f'<g id="{P}w-fuga" fill="#2563eb"><path d="M300 776 q-14 26 0 34 q14 -8 0 -34z"/><path d="M276 790 q-12 22 0 28 q12 -6 0 -28z"/><path d="M326 796 q-12 22 0 28 q12 -6 0 -28z"/>'
             '<path d="M300 826 q-10 18 0 24 q10 -6 0 -24z"/></g>')
    g.append(f'<g id="{P}w-lavabo"><rect x="60" y="700" width="200" height="40" rx="18" fill="#f8fafc" stroke="#64748b" stroke-width="4"/>'
             '<rect x="140" y="740" width="40" height="150" fill="#e2e8f0" stroke="#64748b" stroke-width="4"/><path d="M160 700 v-36 h40" stroke="#64748b" stroke-width="8" fill="none"/></g>')
    g.append(f'<g id="{P}w-wc"><rect x="610" y="780" width="150" height="110" rx="10" fill="#f8fafc" stroke="#64748b" stroke-width="4"/>'
             '<path d="M560 900 h200 q0 60 -70 70 l-10 30 h-60 l-10 -30 q-50 -10 -50 -70z" fill="#f8fafc" stroke="#64748b" stroke-width="4"/>'
             '<rect x="556" y="886" width="208" height="18" rx="8" fill="#e2e8f0" stroke="#64748b" stroke-width="4"/></g>')
    g.append(f'<g id="{P}w-tinte"><rect x="626" y="796" width="118" height="60" rx="6" fill="#ec4899" opacity="0.8"/>'
             '<ellipse cx="660" cy="930" rx="70" ry="14" fill="#ec4899" opacity="0.85"/></g>')
    g.append(f'<g id="{P}w-medidor"><circle cx="560" cy="500" r="110" fill="#1f2937" stroke="#b45309" stroke-width="12"/><circle cx="560" cy="500" r="88" fill="#f8fafc"/>'
             '<rect x="488" y="438" width="144" height="38" rx="4" fill="#111827"/><text x="560" y="467" font-family="Montserrat" font-weight="900" font-size="30" fill="#f8fafc" text-anchor="middle">0 4 2 7</text>'
             '<circle cx="560" cy="530" r="30" fill="none" stroke="#94a3b8" stroke-width="3"/><circle cx="560" cy="530" r="5" fill="#dc2626"/>'
             '<line x1="560" y1="530" x2="560" y2="504" stroke="#dc2626" stroke-width="5" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}w-giro" stroke="#dc2626" stroke-width="8" fill="none" stroke-linecap="round"><path d="M690 470 a130 130 0 0 1 0 60"/><path d="M676 520 l14 14 l14 -16"/>'
             '<path d="M430 530 a130 130 0 0 1 0 -60"/><path d="M444 480 l-14 -14 l-14 16"/></g>')
    g.append(f'<g id="{P}w-recibo"><rect x="90" y="400" width="230" height="270" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="4"/>'
             '<text x="205" y="450" font-family="Montserrat" font-weight="900" font-size="30" fill="#334155" text-anchor="middle">RECIBO</text>'
             + "".join(f'<line x1="115" y1="{y}" x2="295" y2="{y}" stroke="#cbd5e1" stroke-width="6"/>' for y in (480, 510, 540)) +
             '<text x="190" y="620" font-family="Montserrat" font-weight="900" font-size="54" fill="#dc2626" text-anchor="middle">$$$</text>'
             '<path d="M290 630 v-70 m-18 22 l18 -22 l18 22" stroke="#dc2626" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}w-sonido" stroke="#2563eb" stroke-width="6" fill="none" stroke-linecap="round">'
             '<path d="M380 700 q20 30 0 60"/><path d="M405 685 q32 45 0 90"/><path d="M430 670 q44 60 0 120"/></g>')
    g.append(f'<g id="{P}w-llave"><rect x="430" y="905" width="60" height="22" rx="6" fill="#94a3b8" stroke="#334155" stroke-width="3"/>'
             '<rect x="452" y="870" width="16" height="40" fill="#334155"/><rect x="430" y="860" width="60" height="16" rx="6" fill="#dc2626"/></g>')
    return "".join(g)


# ----------------------------------------------------------------------
# LISTA (portapapeles con renglones y palomitas): overlay HTML sobre fondo de plano
#   props: titulo, items ["texto", "x:texto con tache"…]. Ids: l{j} (renglón), l{j}-ok (marca)
# ----------------------------------------------------------------------
CSS_LISTA = """
    .bk-lista { position: absolute; left: 110px; top: 420px; width: 680px; z-index: 4; font-family: Montserrat, sans-serif;
      background: #fffbeb; border: 8px solid #92400e; border-radius: 22px; padding: 30px 26px 18px; box-sizing: border-box; }
    .bk-lista .clip { position: absolute; left: 242px; top: -32px; width: 180px; height: 50px; background: #9ca3af; border: 5px solid #374151; border-radius: 12px; }
    .bk-lista .hd { font-weight: 900; font-size: 42px; color: #92400e; text-align: center; margin-bottom: 8px; }
    .bk-lista .ln { display: flex; align-items: center; gap: 16px; font-weight: 800; font-size: 38px; line-height: 1.1; color: #111827;
      padding: 12px 0; border-bottom: 3px dashed #e5d3a7; }
    .bk-lista .bx { flex: 0 0 auto; position: relative; width: 44px; height: 44px; border: 5px solid #374151; border-radius: 8px; background: #fff; }
    .bk-lista .ok { position: absolute; left: 2px; top: -16px; font-size: 52px; font-weight: 900; color: #16a34a; }
    .bk-lista .ok.no { color: #dc2626; left: 6px; top: -10px; font-size: 44px; }
"""


def lista_html(P, cfg):
    filas = []
    for j, t in enumerate(cfg.get("items", [])):
        no = t.startswith("x:")
        txt = t[2:] if no else t
        filas.append(f'<div id="{P}l{j}" class="ln"><div class="bx"><span id="{P}l{j}-ok" class="ok{" no" if no else ""}">{"✗" if no else "✓"}</span></div><span>{esc(txt)}</span></div>')
    return f'<div id="{P}lista" class="bk-lista"><div class="clip"></div><div class="hd">{esc(cfg.get("titulo", ""))}</div>{"".join(filas)}</div>'



def _cotas_escalera(P, und):
    """losa de arriba con hueco, peralte, huella, largo y altura libre (cabeza)"""
    x0, hu, pe = ESC_X0, ESC_HU, ESC_PE
    t = 'font-family="Montserrat" font-weight="900" font-size="32" fill="#111827" stroke="none"'
    g = []
    g.append(f'<g id="{P}e-losa-alta"><rect x="700" y="{TECHO_Y - 12}" width="{W - 700}" height="34" fill="#a8a29e" stroke="#57534e" stroke-width="4"/>'
             f'<line x1="0" y1="{TECHO_Y + 4}" x2="700" y2="{TECHO_Y + 4}" stroke="#57534e" stroke-width="4" stroke-dasharray="14 10"/></g>')
    g.append(f'<g id="{P}e-cota-p" opacity="0" stroke="#dc2626" stroke-width="5"><line x1="{x0 + 18}" y1="{SUELO - pe}" x2="{x0 + 18}" y2="{SUELO}"/>'
             f'<line x1="{x0 + 6}" y1="{SUELO - pe}" x2="{x0 + 30}" y2="{SUELO - pe}"/><line x1="{x0 + 6}" y1="{SUELO}" x2="{x0 + 30}" y2="{SUELO}"/></g>')
    yh = SUELO - 2 * pe - 16
    g.append(f'<g id="{P}e-cota-h" opacity="0" stroke="#2563eb" stroke-width="5"><line x1="{x0 - 2 * hu}" y1="{yh}" x2="{x0 - hu}" y2="{yh}"/>'
             f'<line x1="{x0 - 2 * hu}" y1="{yh - 12}" x2="{x0 - 2 * hu}" y2="{yh + 12}"/><line x1="{x0 - hu}" y1="{yh - 12}" x2="{x0 - hu}" y2="{yh + 12}"/></g>')
    g.append(f'<g id="{P}e-cota-largo" opacity="0" stroke="#111827" stroke-width="4"><line x1="40" y1="1036" x2="{x0}" y2="1036"/>'
             f'<line x1="{x0}" y1="1022" x2="{x0}" y2="1050"/><path d="M60 1024 l-20 12 l20 12" fill="none"/>'
             f'<text x="420" y="1026" {t}>LARGO</text></g>')
    # detalle ampliado de un escalón (recuadro arriba a la derecha)
    g.append(f'<g id="{P}e-detalle"><rect x="520" y="470" width="290" height="220" rx="14" fill="#ffffff" stroke="#57534e" stroke-width="4"/>'
             '<polygon points="800,670 760,670 760,574 610,574 610,490 540,490 540,670 800,670" fill="#d6d3d1" stroke="#57534e" stroke-width="4"/>'
             '<polygon points="800,670 760,670 760,574 610,574 610,490 540,490 540,670" fill="#d6d3d1" stroke="none"/>'
             '<g stroke="#dc2626" stroke-width="5"><line x1="784" y1="574" x2="784" y2="670"/><line x1="772" y1="574" x2="796" y2="574"/><line x1="772" y1="670" x2="796" y2="670"/></g>'
             '<text x="738" y="636" font-family="Montserrat" font-weight="900" font-size="40" fill="#dc2626" text-anchor="middle">P</text>'
             '<g stroke="#2563eb" stroke-width="5"><line x1="610" y1="552" x2="760" y2="552"/><line x1="610" y1="540" x2="610" y2="564"/><line x1="760" y1="540" x2="760" y2="564"/></g>'
             '<text x="685" y="538" font-family="Montserrat" font-weight="900" font-size="40" fill="#2563eb" text-anchor="middle">H</text></g>')
    xc = 690
    ytop = SUELO - 2 * pe   # huella del 2º escalón (x 650–725)
    g.append(f'<g id="{P}e-cabeza" opacity="0" stroke="#16a34a" stroke-width="5"><line x1="{xc}" y1="{TECHO_Y + 22}" x2="{xc}" y2="{ytop}" stroke-dasharray="12 8"/>'
             f'<line x1="{xc - 14}" y1="{TECHO_Y + 22}" x2="{xc + 14}" y2="{TECHO_Y + 22}"/><line x1="{xc - 14}" y1="{ytop}" x2="{xc + 14}" y2="{ytop}"/>'
             f'<text transform="translate({xc - 14} {(TECHO_Y + ytop) / 2:.0f}) rotate(-90)" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="#16a34a" stroke="none">≥ 2.00 m</text></g>')
    return "".join(g)


# ----------------------------------------------------------------------
# CALOR en un cuarto (puerta a la izquierda x150–330, ventana x560–800)
# ----------------------------------------------------------------------
def _calor(P, cfg):
    g = []
    g.append(f'<polygon id="{P}h-sol" points="560,470 800,470 640,1000 260,1000" fill="#fde047" opacity="0.45"/>')
    g.append(f'<g id="{P}h-calor" stroke="#ef4444" stroke-width="7" fill="none" stroke-linecap="round">' + "".join(
        f'<path d="M{x} 880 q14 -22 0 -44 q-14 -22 0 -44 q14 -22 0 -44"/>' for x in (390, 450, 510)) + "</g>")
    g.append(f'<g id="{P}h-termo"><rect x="434" y="520" width="32" height="150" rx="16" fill="#f8fafc" stroke="#334155" stroke-width="4"/>'
             '<rect x="442" y="560" width="16" height="100" fill="#ef4444"/><circle cx="450" cy="680" r="26" fill="#ef4444" stroke="#334155" stroke-width="4"/></g>')
    g.append(f'<g id="{P}h-caliente" stroke="#ef4444" stroke-width="8" fill="none" stroke-linecap="round">' + "".join(
        f'<path d="M{x} 590 v-150 m-16 20 l16 -20 l16 20"/>' for x in (230, 390, 520, 700)) + "</g>")
    g.append(f'<g id="{P}h-cruzada" stroke="#2563eb" stroke-width="9" fill="none" stroke-linecap="round">'
             '<path d="M640 600 C 520 640, 420 700, 300 760"/><path d="M318 742 l-20 20 l28 6"/>'
             '<path d="M640 660 C 540 720, 440 800, 300 860"/><path d="M318 842 l-20 20 l28 6"/>'
             '<path d="M300 600 C 260 570, 240 540, 240 500"/><path d="M226 518 l14 -20 l14 20"/></g>')
    g.append(f'<g id="{P}h-ventila-alta"><rect x="160" y="430" width="160" height="56" rx="4" fill="#e5e7eb" stroke="#4b5563" stroke-width="4"/>'
             + "".join(f'<line x1="168" y1="{440 + i * 11}" x2="312" y2="{440 + i * 11}" stroke="#4b5563" stroke-width="4"/>' for i in range(4)) + "</g>")
    g.append(f'<g id="{P}h-extractor"><circle cx="240" cy="510" r="42" fill="#e5e7eb" stroke="#334155" stroke-width="5"/>'
             '<path d="M240 510 l0 -30 q20 6 0 30 l26 15 q-14 16 -26 -15 l-26 15 q-6 -20 26 -15z" fill="#64748b"/></g>')
    g.append(f'<g id="{P}h-ventilador"><line x1="440" y1="{TECHO_Y}" x2="440" y2="440" stroke="#44403c" stroke-width="7"/>'
             '<ellipse cx="370" cy="450" rx="70" ry="10" fill="#92400e"/><ellipse cx="510" cy="450" rx="70" ry="10" fill="#92400e"/>'
             '<circle cx="440" cy="450" r="18" fill="#44403c"/></g>')
    g.append(f'<g id="{P}h-losa-calor" stroke="#ef4444" stroke-width="8" fill="none" stroke-linecap="round">' + "".join(
        f'<path d="M{x} 250 q10 16 0 32 q-10 16 0 32 m-14 -12 l14 14 l14 -14"/>' for x in (560, 650, 740)) + "</g>")
    g.append(f'<g id="{P}h-reflectivo"><rect x="0" y="{TECHO_Y - 20}" width="{W}" height="14" fill="#ffffff" stroke="#94a3b8" stroke-width="3"/>'
             + "".join(f'<path d="M{x} {TECHO_Y - 26} l18 -60 m-14 6 l14 -6 l6 14" stroke="#f59e0b" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (560, 650, 740)) + "</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# PLANTA de cocina (vista en planta sobre fondo de plano)
# ----------------------------------------------------------------------
def planta_svg(P, cfg):
    t = lambda x, y, s, sz=34, c="#ffffff": f'<text x="{x}" y="{y}" font-family="Montserrat" font-weight="900" font-size="{sz}" fill="{c}" text-anchor="middle">{esc(s)}</text>'
    g = [f'<g id="{P}planta">']
    g.append(f'<g id="{P}n-casa" fill="none" stroke="#f8fafc" stroke-width="14"><rect x="120" y="430" width="660" height="530"/>'
             '<line x1="120" y1="700" x2="330" y2="700"/><line x1="400" y1="700" x2="450" y2="700"/></g>')
    g.append(f'<line id="{P}n-muro" x1="450" y1="430" x2="450" y2="760" stroke="#f8fafc" stroke-width="14"/>')
    g.append(f'<g id="{P}n-vieja" stroke="#94a3b8" stroke-width="5" fill="none" stroke-dasharray="12 8"><rect x="140" y="890" width="290" height="56"/>'
             f'<rect x="170" y="900" width="70" height="36"/><circle cx="330" cy="918" r="14"/><circle cx="380" cy="918" r="14"/></g>')
    g.append(f'<g id="{P}n-vieja-txt">{t(285, 870, "ANTES", 32, "#94a3b8")}</g>')
    g.append(f'<g id="{P}n-nueva" stroke="#f8fafc" stroke-width="5" fill="#1e3a8a"><rect x="470" y="446" width="294" height="60"/>'
             '<rect x="540" y="456" width="70" height="40" fill="#0ea5e9"/><circle cx="575" cy="476" r="8" fill="#f8fafc"/>'
             '<rect x="660" y="452" width="90" height="48"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10"/>' for x in (682, 728) for y in (466, 488)) +
             '<rect x="468" y="530" width="56" height="80" fill="#e2e8f0" stroke="#f8fafc"/></g>')
    g.append(f'<g id="{P}n-nueva-txt">{t(620, 660, "COCINA NUEVA", 32, "#fde047")}</g>')
    g.append(f'<g id="{P}n-flecha" stroke="#fde047" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="18 12">'
             '<path d="M290 860 C 330 760, 420 700, 560 640"/><path d="M536 628 l26 12 l-20 22" stroke-dasharray="none"/></g>')
    g.append(f'<g id="{P}n-drenaje"><path d="M575 506 V 540 H 755 V 930 H 740" stroke="#d97706" stroke-width="12" fill="none"/>'
             '<rect x="692" y="905" width="50" height="50" fill="#78350f" stroke="#fbbf24" stroke-width="4"/></g>')
    g.append(f'<g id="{P}n-cota">{t(650, 760, "≈ 6 m", 36, "#fbbf24")}</g>')
    g.append(f'<g id="{P}n-agua" fill="none" stroke-width="8"><path d="M120 590 H 560 V 506" stroke="#38bdf8"/><path d="M120 612 H 590 V 506" stroke="#f87171" stroke-dasharray="12 8"/></g>')
    g.append(f'<g id="{P}n-gas"><path d="M780 580 H 705 V 500" stroke="#facc15" stroke-width="8" fill="none" stroke-dasharray="16 10"/>'
             '<rect x="768" y="556" width="30" height="48" rx="6" fill="#facc15" stroke="#854d0e" stroke-width="3"/></g>')
    g.append(f'<g id="{P}n-luz"><path d="M140 450 H 440 M460 520 H 500" stroke="#ef4444" stroke-width="6" fill="none" stroke-dasharray="6 8"/>'
             '<rect x="130" y="440" width="30" height="40" fill="#ef4444"/>'
             + "".join(f'<rect x="{x - 10}" y="{y - 10}" width="20" height="20" fill="#ef4444" stroke="#f8fafc" stroke-width="3"/>' for x, y in ((500, 520), (630, 520), (760, 520))) + "</g>")
    g.append(f'<g id="{P}n-campana"><rect x="652" y="444" width="106" height="62" fill="none" stroke="#a3e635" stroke-width="6"/>'
             '<path d="M705 444 V 370 m-18 22 l18 -22 l18 22" stroke="#a3e635" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    g.append(f'<polygon id="{P}n-triangulo" points="575,476 705,476 496,570" fill="#fde047" fill-opacity="0.18" stroke="#fde047" stroke-width="6" stroke-dasharray="14 8"/>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# INFONAVIT (lote 6): fachada de casa de interés social, 2 niveles, con partes que se muestran/ocultan
# colores por escena: cuerpo, acento, madera, puerta, puerta_nueva, vecinos, paleta
# ----------------------------------------------------------------------
def infonavit_svg(P, cfg):
    cuerpo = cfg.get("cuerpo", "#e9c9a0")
    acento = cfg.get("acento", "#3f3f46")
    madera = cfg.get("madera", "#b7793f")
    puerta_v = cfg.get("puerta", "#a8a29e")
    puerta_n = cfg.get("puerta_nueva", "#9a5b2e")
    vecinos = cfg.get("vecinos", [cuerpo, cuerpo])
    X0, X1, YP, YL, Y1 = 110, 810, 500, 752, 1000
    g = [f'<g id="{P}infonavit">']
    # vecinos
    g.append(f'<g id="{P}i-vecinos">'
             f'<rect x="-20" y="{YP}" width="122" height="{Y1 - YP}" fill="{vecinos[0]}" stroke="#78716c" stroke-width="4"/>'
             f'<rect x="-30" y="{YP - 22}" width="132" height="26" fill="#d6d3d1"/>'
             f'<rect x="20" y="570" width="70" height="120" fill="#7dd3fc" stroke="#9ca3af" stroke-width="7"/>'
             f'<rect x="20" y="815" width="70" height="115" fill="#7dd3fc" stroke="#9ca3af" stroke-width="7"/>'
             f'<rect x="818" y="{YP}" width="280" height="{Y1 - YP}" fill="{vecinos[1]}" stroke="#78716c" stroke-width="4"/>'
             f'<rect x="818" y="{YP - 22}" width="290" height="26" fill="#d6d3d1"/>'
             f'<rect x="860" y="570" width="170" height="120" fill="#7dd3fc" stroke="#9ca3af" stroke-width="7"/></g>')
    # cuerpo, pretil, losa
    g.append(f'<rect id="{P}i-cuerpo" x="{X0}" y="{YP}" width="{X1 - X0}" height="{Y1 - YP}" fill="{cuerpo}" stroke="#78716c" stroke-width="5"/>')
    g.append(f'<rect x="{X0}" y="{YL - 7}" width="{X1 - X0}" height="14" fill="#000" opacity="0.08"/>')
    g.append(f'<rect id="{P}i-pretil" x="{X0 - 16}" y="{YP - 22}" width="{X1 - X0 + 32}" height="28" fill="{cfg.get("pretil", "#d6d3d1")}" stroke="#a8a29e" stroke-width="3"/>')
    # tinaco
    g.append(f'<g id="{P}i-tinaco"><rect x="655" y="430" width="84" height="50" rx="10" fill="#1f2937"/>'
             f'<ellipse cx="697" cy="430" rx="42" ry="12" fill="#374151"/><rect x="664" y="478" width="66" height="10" fill="#6b7280"/></g>')
    g.append(f'<g id="{P}i-celosia" fill="{acento}">' + "".join(
        f'<rect x="{x}" y="412" width="12" height="70"/>' for x in range(628, 768, 18)) +
        f'<rect x="622" y="404" width="152" height="12"/></g>')
    # acento (volumen que enmarca la ventana alta)
    g.append(f'<g id="{P}i-acento"><rect x="192" y="538" width="376" height="186" fill="{acento}"/>'
             f'<rect x="192" y="724" width="376" height="10" fill="#000" opacity="0.18"/></g>')
    # ventanas, puerta vieja, cochera
    g.append('<rect x="230" y="570" width="300" height="120" fill="#7dd3fc" stroke="#d1d5db" stroke-width="8"/>'
             '<line x1="380" y1="570" x2="380" y2="690" stroke="#d1d5db" stroke-width="6"/>'
             '<rect x="640" y="585" width="100" height="55" fill="#7dd3fc" stroke="#d1d5db" stroke-width="6"/>'
             '<rect x="350" y="815" width="240" height="115" fill="#7dd3fc" stroke="#d1d5db" stroke-width="8"/>'
             '<line x1="470" y1="815" x2="470" y2="930" stroke="#d1d5db" stroke-width="6"/>'
             f'<rect x="170" y="815" width="120" height="185" fill="{puerta_v}" stroke="#57534e" stroke-width="4"/>'
             '<rect x="186" y="832" width="88" height="66" fill="none" stroke="#57534e" stroke-width="3"/>'
             '<rect x="186" y="912" width="88" height="70" fill="none" stroke="#57534e" stroke-width="3"/>'
             '<circle cx="276" cy="905" r="6" fill="#facc15"/>'
             '<rect x="625" y="790" width="175" height="210" fill="#57534e"/>')
    # manchas de escurrimiento (casa descuidada)
    g.append(f'<g id="{P}i-mancha" fill="#57534e" fill-opacity="0.28">'
             '<path d="M240 692 h280 l-20 60 l-30 -38 l-40 46 l-30 -50 l-50 40 l-30 -36 l-40 30z"/>'
             '<path d="M360 932 h220 l-30 50 l-40 -30 l-50 40 l-40 -44 l-40 34z"/></g>')
    # recargado (demasiados materiales)
    g.append(f'<g id="{P}i-recargado"><rect x="{X0}" y="935" width="60" height="65" fill="#a8a29e"/>'
             + "".join(f'<rect x="{x}" y="{y}" width="28" height="18" rx="3" fill="#d6d3d1" stroke="#57534e" stroke-width="2"/>'
                       for y in (940, 962, 984) for x in (112, 141)) +
             f'<rect x="{X0}" y="{YL - 9}" width="{X1 - X0}" height="18" fill="#dc2626"/>'
             '<rect x="156" y="800" width="148" height="15" fill="#2563eb"/><rect x="156" y="800" width="14" height="200" fill="#2563eb"/>'
             '<rect x="290" y="800" width="14" height="200" fill="#2563eb"/>'
             '<rect x="336" y="801" width="268" height="14" fill="#16a34a"/><rect x="336" y="930" width="268" height="14" fill="#16a34a"/></g>')
    # madera tipo WPC (cubre la ventanita del baño)
    g.append(f'<g id="{P}i-madera"><rect x="576" y="515" width="232" height="230" fill="#5b3a1e"/>' + "".join(
        f'<rect x="{x}" y="515" width="18" height="230" fill="{madera if (x // 24) % 2 else "#9a5b2e"}"/>' for x in range(578, 806, 24)) + "</g>")
    # herrería
    g.append(f'<g id="{P}i-protecciones" stroke="#f5f5f4" stroke-width="5" fill="none">'
             + "".join(f'<line x1="{x}" y1="572" x2="{x}" y2="688"/>' for x in range(250, 530, 28))
             + "".join(f'<circle cx="{x}" cy="630" r="11"/>' for x in range(264, 520, 56))
             + "".join(f'<line x1="{x}" y1="817" x2="{x}" y2="928"/>' for x in range(370, 590, 28))
             + "".join(f'<circle cx="{x}" cy="872" r="11"/>' for x in range(384, 580, 56)) + "</g>")
    g.append(f'<g id="{P}i-porton-viejo" stroke="#f5f5f4" stroke-width="6" fill="none"><rect x="630" y="800" width="165" height="198"/>'
             + "".join(f'<line x1="{x}" y1="800" x2="{x}" y2="998"/><path d="M{x - 8} 812 l8 -18 l8 18"/>' for x in range(652, 795, 26))
             + '<line x1="630" y1="900" x2="795" y2="900"/></g>')
    g.append(f'<g id="{P}i-porton" fill="#111827"><rect x="628" y="792" width="170" height="208" fill="#1f2937"/>'
             + "".join(f'<rect x="628" y="{y}" width="170" height="16" fill="#374151"/>' for y in range(800, 1000, 24)) + "</g>")
    g.append(f'<g id="{P}i-marcos" fill="none" stroke="#111827" stroke-width="12">'
             '<rect x="230" y="570" width="300" height="120"/><line x1="380" y1="570" x2="380" y2="690" stroke-width="8"/>'
             '<rect x="350" y="815" width="240" height="115"/><line x1="470" y1="815" x2="470" y2="930" stroke-width="8"/>'
             '<rect x="166" y="811" width="128" height="189"/></g>')
    # puerta nueva lisa, número, cables
    g.append(f'<g id="{P}i-puerta-nueva"><rect x="170" y="815" width="120" height="185" fill="{puerta_n}"/>'
             + "".join(f'<line x1="{x}" y1="815" x2="{x}" y2="1000" stroke="#000" stroke-opacity="0.15" stroke-width="3"/>' for x in range(190, 290, 20))
             + '<rect x="266" y="860" width="8" height="90" rx="3" fill="#111827"/></g>')
    g.append(f'<text id="{P}i-numero" x="230" y="800" fill="#111827" font-family="Montserrat" font-weight="900" font-size="42" text-anchor="middle">27</text>')
    g.append(f'<g id="{P}i-cables" stroke="#111827" stroke-width="4" fill="none">'
             '<path d="M0 455 Q 90 540 150 620"/><path d="M0 470 Q 160 560 300 540"/><path d="M0 490 Q 120 600 160 800"/>'
             '<circle cx="160" cy="640" r="16"/><circle cx="168" cy="650" r="12"/></g>')
    # muro sin vanos (ventanas, puerta, cochera): para capas que solo van sobre el aplanado
    huecos = ((230, 570, 300, 120), (640, 585, 100, 55), (350, 815, 240, 115), (166, 811, 128, 189), (625, 790, 175, 210))
    muro = f"M{X0} {YP} H{X1} V{Y1} H{X0}Z" + "".join(
        f"M{x - 4} {y - 4} h{w + 8} v{h + 8} h-{w + 8}Z" for x, y, w, h in huecos)
    dentro = lambda cx, cy: not any(x - 8 <= cx <= x + w + 8 and y - 8 <= cy <= y + h + 8 for x, y, w, h in huecos)
    g.append(f'<defs><clipPath id="{P}i-muro-clip"><path d="{muro}" clip-rule="evenodd"/></clipPath></defs>')
    # pintura: humedad, salitre, descarapelado, ampollas, grieta, polvo, raspado, sellador
    g.append(f'<path id="{P}i-humedad" d="M{X0} 1000 V 905 q 60 -25 120 0 t 120 -5 t 120 8 t 120 -10 t 120 6 t 100 -4 V 1000z" fill="#57534e" fill-opacity="0.38" clip-path="url(#{P}i-muro-clip)"/>')
    g.append(f'<g id="{P}i-salitre" fill="#fff" clip-path="url(#{P}i-muro-clip)">' + "".join(
        f'<circle cx="{x}" cy="{y}" r="{3 + (x + y) % 3}"/>' for x in range(125, 800, 37) for y in (925, 952, 978) if (x + y) % 4) + "</g>")
    escamas = ((116, 860, 36, 60), (300, 900, 38, 60), (420, 765, 80, 30), (130, 600, 60, 80), (545, 600, 60, 50), (380, 705, 90, 30))
    g.append(f'<g id="{P}i-descarapelado">' + "".join(
        f'<path d="M{x} {y + 8} l{w * .3:.0f} -10 l{w * .4:.0f} 6 l{w * .3:.0f} -4 l-4 {h * .6:.0f} l6 {h * .4:.0f} l-{w * .5:.0f} 8 l-{w * .5:.0f} -6z" fill="#f5f5f4" stroke="#78716c" stroke-width="3"/>'
        f'<path d="M{x + w - 4} {y + 4} q 18 -6 14 18" fill="{cuerpo}" stroke="#78716c" stroke-width="3"/>'
        for x, y, w, h in escamas) + "</g>")
    g.append(f'<g id="{P}i-repintado" fill="{cuerpo}">' + "".join(
        f'<rect x="{x - 6}" y="{y - 10}" width="{w + 16}" height="{h + 18}" rx="8"/>' for x, y, w, h in escamas) + "</g>")
    g.append(f'<g id="{P}i-raspado" fill="#a8a29e">' + "".join(
        f'<rect x="{x - 4}" y="{y - 4}" width="{w + 12}" height="{h + 16}" rx="10"/>' for x, y, w, h in escamas) + "</g>")
    g.append(f'<g id="{P}i-ampollas">' + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cuerpo}" stroke="#78716c" stroke-width="3"/><circle cx="{x - r / 3:.0f}" cy="{y - r / 3:.0f}" r="{r / 3:.0f}" fill="#fff"/>'
        for x, y, r in ((140, 545, 12), (178, 575, 9), (150, 700, 14), (560, 560, 10), (550, 600, 13), (300, 720, 9), (470, 730, 11))) + "</g>")
    g.append(f'<g id="{P}i-grieta" stroke="#292524" stroke-width="5" fill="none" stroke-linecap="round">'
             '<path d="M590 815 l12 -16 l-6 -14 l14 -12 l-4 -14 l10 -8"/><path d="M530 570 l10 -14 l-6 -12 l12 -12 l-4 -10 l8 -10"/></g>')
    g.append(f'<g id="{P}i-polvo"><path d="{muro}" fill="#fff" fill-opacity="0.42" fill-rule="evenodd"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>' for x in range(130, 800, 45) for y in range(520, 990, 60)
                       if dentro(x, y)) + "</g>")
    g.append(f'<path id="{P}i-sellador" d="{muro}" fill="#fff" fill-opacity="0.6" fill-rule="evenodd"/>')
    g.append(f'<g id="{P}i-gotas" fill="#2563eb">' + "".join(
        f'<path transform="translate({x} {y})" d="M0 -14 Q 8 0 0 6 Q -8 0 0 -14Z"/>' for x, y in ((548, 530), (556, 575), (604, 800), (612, 845))) + "</g>")
    g.append(f'<g id="{P}i-lluvia" stroke="#60a5fa" stroke-width="4" opacity="0">' + "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 10}" y2="{y + 34}"/>' for x in range(40, 1080, 70) for y in range(140, 470, 110)) + "</g>")
    # noche + luces
    g.append(f'<rect id="{P}i-noche" x="0" y="0" width="1080" height="1000" fill="#0b1530" fill-opacity="0.6"/>')
    g.append(f'<g id="{P}i-luces">'
             '<defs><linearGradient id="' + P + 'i-lu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fde68a" stop-opacity="0.9"/>'
             '<stop offset="1" stop-color="#fde68a" stop-opacity="0"/></linearGradient>'
             '<linearGradient id="' + P + 'i-ld" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fde68a" stop-opacity="0.9"/>'
             '<stop offset="1" stop-color="#fde68a" stop-opacity="0"/></linearGradient></defs>'
             + "".join(f'<path d="M{x - 8} 850 L{x - 34} 770 L{x + 34} 770 L{x + 8} 850Z" fill="url(#{P}i-ld)"/>'
                       f'<path d="M{x - 8} 880 L{x - 34} 990 L{x + 34} 990 L{x + 8} 880Z" fill="url(#{P}i-lu)"/>'
                       f'<rect x="{x - 10}" y="848" width="20" height="34" rx="4" fill="#111827"/>' for x in (148, 318))
             + "</g>")
    # jardinera, sol, brillos
    g.append(f'<g id="{P}i-jardinera"><ellipse cx="390" cy="938" rx="34" ry="30" fill="#16a34a"/><ellipse cx="450" cy="928" rx="38" ry="36" fill="#15803d"/>'
             '<ellipse cx="515" cy="936" rx="34" ry="30" fill="#16a34a"/><ellipse cx="565" cy="944" rx="24" ry="22" fill="#15803d"/>'
             '<rect x="355" y="950" width="235" height="50" fill="#57534e"/><rect x="355" y="950" width="235" height="8" fill="#3f3f46"/></g>')
    g.append(f'<g id="{P}i-sol"><circle cx="975" cy="470" r="46" fill="#fbbf24"/>' + "".join(
        f'<line x1="975" y1="470" x2="{975 + 78 * dx:.0f}" y2="{470 + 78 * dy:.0f}" stroke="#fbbf24" stroke-width="7" stroke-linecap="round" stroke-dasharray="0 56 30"/>'
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))) + "</g>")
    g.append(f'<g id="{P}i-brillos" fill="#fff">' + "".join(
        f'<path transform="translate({x} {y}) scale({s})" d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5Z"/>'
        for x, y, s in ((160, 560, 1.0), (560, 760, 0.8), (720, 540, 0.9), (330, 960, 0.7), (760, 880, 0.8))) + "</g>")
    # paleta 60-30-10 y muestras
    pal = cfg.get("paleta", [("#ece8df", "60% BASE"), ("#3f3f46", "30% SECUNDARIO"), ("#b7793f", "10% ACENTO")])
    ws = (330, 170, 70)
    filas = "".join(f'<rect x="190" y="{470 + i * 92}" width="{ws[i]}" height="66" rx="8" fill="{c}" stroke="#9ca3af" stroke-width="3"/>'
                    f'<text x="{210 + ws[i]}" y="{514 + i * 92}" fill="#111827" font-family="Montserrat" font-weight="900" font-size="32">{esc(t)}</text>'
                    for i, (c, t) in enumerate(pal))
    g.append(f'<g id="{P}i-paleta"><rect x="160" y="440" width="640" height="300" rx="18" fill="#fff" stroke="#111827" stroke-width="5"/>{filas}</g>')
    mu = cfg.get("muestras", [("#f3eee3", "HUESO"), ("#e3d3b4", "ARENA"), ("#cfc8bb", "GREIGE")])
    g.append(f'<g id="{P}i-muestras">' + "".join(
        f'<rect x="{205 + i * 190}" y="545" width="150" height="150" fill="{c}" stroke="#57534e" stroke-width="4"/>'
        f'<rect x="{195 + i * 190}" y="700" width="170" height="44" rx="8" fill="#111827"/>'
        f'<text x="{280 + i * 190}" y="732" fill="#fff" font-family="Montserrat" font-weight="900" font-size="28" text-anchor="middle">{esc(t)}</text>'
        for i, (c, t) in enumerate(mu)) + "</g>")
    # banqueta
    g.append(f'<rect x="0" y="{Y1}" width="1080" height="26" fill="#d6d3d1"/>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# CORTE (ep17 v3): casa de 2 niveles en corte para "leer la mancha"
# losa de azotea + pretiles, entrepiso, baño arriba, lavabo abajo; manchas c-* por tipo de origen
# ----------------------------------------------------------------------
def corte_svg(P, cfg):
    XL, XR = 70, 860                      # caras exteriores de muros
    YA0, YA1 = 440, 476                   # losa de azotea
    YE0, YE1 = 716, 748                   # losa de entrepiso
    cut = "#9ca3af"
    g = [f'<g id="{P}corte">']
    g.append(f'<defs><pattern id="{P}c-hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<rect width="14" height="14" fill="{cut}"/><line x1="0" y1="0" x2="0" y2="14" stroke="#6b7280" stroke-width="3"/></pattern></defs>')
    # interiores
    g.append(f'<rect x="{XL + 30}" y="{YA1}" width="{XR - XL - 60}" height="{YE0 - YA1}" fill="#f5efe6"/>'
             f'<rect x="{XL + 30}" y="{YE1}" width="{XR - XL - 60}" height="{SUELO - YE1}" fill="#efe7da"/>')
    # manchas (detrás de muebles, sobre el aplanado)
    g.append(f'<g id="{P}c-mancha-azotea" fill="#64748b" fill-opacity="0.45">'
             f'<path d="M250 {YA1} H450 q-10 40 -50 52 q-30 24 -70 6 q-40 10 -60 -22 q-24 -8 -20 -36z"/></g>')
    g.append(f'<g id="{P}c-aureolas" fill="none" stroke="#475569" stroke-width="4" stroke-opacity="0.7">'
             f'<path d="M262 {YA1} q6 30 40 40 q40 18 80 0 q34 -8 50 -40"/><path d="M282 {YA1} q6 18 30 26 q34 12 62 0 q24 -6 36 -26"/></g>')
    g.append(f'<g id="{P}c-mancha-junta" fill="#64748b" fill-opacity="0.45">'
             f'<path d="M{XR - 30} {YA1} V640 q-14 10 -20 -20 q-16 -40 -10 -80 q-30 -20 -34 -64z"/></g>')
    g.append(f'<path id="{P}c-grieta-junta" d="M{XR - 28} 384 l8 14 l-8 12 l10 14 l-8 12 l8 16 l-6 12" fill="none" stroke="#dc2626" stroke-width="6" stroke-linecap="round"/>')
    g.append(f'<g id="{P}c-mancha-bano" fill="#64748b" fill-opacity="0.45">'
             f'<path d="M600 {YE1} H800 q-10 34 -60 42 q-30 18 -70 2 q-50 4 -70 -44z"/></g>')
    g.append(f'<ellipse id="{P}c-mancha-muro2" cx="370" cy="860" rx="98" ry="92" fill="#64748b" fill-opacity="0.38"/>')
    g.append(f'<g id="{P}c-mancha-muro" fill="#64748b" fill-opacity="0.45"><ellipse cx="370" cy="860" rx="62" ry="58"/>'
             f'<ellipse cx="370" cy="860" rx="30" ry="28" fill-opacity="0.5"/></g>')
    g.append(f'<g id="{P}c-mancha-lejos" fill="#64748b" fill-opacity="0.45"><ellipse cx="560" cy="930" rx="70" ry="46"/></g>')
    g.append(f'<g id="{P}c-mancha-base"><path d="M{XL + 30} {SUELO} V958 q80 -14 160 0 t160 -4 t160 6 t160 -6 t90 2 V{SUELO}z" fill="#64748b" fill-opacity="0.35"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="{3 + (x + y) % 3}" fill="#fff"/>' for x in range(115, 820, 31) for y in (972, 988) if (x + y) % 3) + "</g>")
    # serie: elementos sobre muro (debajo de instalaciones)
    g.append(f'<g id="{P}c-azulejo" stroke="#bae6fd" stroke-width="3"><rect x="500" y="{YA1}" width="130" height="{YE0 - YA1}" fill="#e0f2fe"/>'
             + "".join(f'<line x1="500" y1="{y}" x2="630" y2="{y}"/>' for y in range(506, YE0, 30))
             + "".join(f'<line x1="{x}" y1="{YA1}" x2="{x}" y2="{YE0}"/>' for x in range(530, 630, 30)) + "</g>")
    g.append(f'<g id="{P}c-moho" fill="#1f2937">' + "".join(f'<circle cx="{700 + (i * 37) % 125}" cy="{482 + (i * 23) % 44}" r="{2 + i % 3}"/>' for i in range(26)) + "</g>")
    g.append(f'<g id="{P}c-hoyos" fill="#57534e" stroke="#a8a29e" stroke-width="5">'
             '<path d="M470 800 l40 -8 l18 30 l-12 34 l-42 4 l-14 -30z"/><path d="M640 880 l36 -6 l14 26 l-20 30 l-34 -6 l-6 -28z"/>'
             '<path d="M720 790 l30 2 l10 24 l-18 22 l-28 -8z"/></g>')
    g.append(f'<rect id="{P}c-cuadrito" x="318" y="815" width="74" height="74" fill="#44403c" stroke="#292524" stroke-width="5"/>')
    g.append(f'<g id="{P}c-raspado"><rect x="{XL + 30}" y="940" width="{XR - XL - 60}" height="60" fill="#a8a29e"/>'
             + "".join(f'<line x1="{XL + 30}" y1="{y}" x2="{XR - 30}" y2="{y}" stroke="#78716c" stroke-width="3"/>' for y in (960, 980))
             + "".join(f'<line x1="{x + (20 if (y // 20) % 2 else 0)}" y1="{y}" x2="{x + (20 if (y // 20) % 2 else 0)}" y2="{y + 20}" stroke="#78716c" stroke-width="3"/>'
                       for y in (940, 960, 980) for x in range(140, 820, 40)) + "</g>")
    g.append(f'<rect id="{P}c-repello" x="{XL + 30}" y="940" width="{XR - XL - 60}" height="60" fill="#bbf7d0" stroke="#16a34a" stroke-width="4"/>')
    g.append(f'<g id="{P}c-capilar" stroke="#2563eb" stroke-width="6" fill="none" stroke-linecap="round">'
             + "".join(f'<path d="M{x} 996 v-44 m-12 14 l12 -14 l12 14"/>' for x in (160, 300, 450, 600, 760)) + "</g>")
    g.append(f'<g id="{P}c-olor" stroke="#65a30d" stroke-width="7" fill="none" stroke-linecap="round">'
             + "".join(f'<path d="M{x} 870 q-14 -14 0 -28 q14 -14 0 -28 q-14 -14 0 -28"/>' for x in (640, 690, 740)) + "</g>")
    # instalaciones
    g.append(f'<g id="{P}c-tubo" fill="none" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="M330 {SUELO} V830 H230" stroke="#1e3a8a" stroke-width="18"/><path d="M330 {SUELO} V830 H230" stroke="#60a5fa" stroke-width="9"/>'
             f'<rect x="318" y="818" width="24" height="24" rx="5" fill="#1e3a8a"/></g>')
    g.append(f'<g id="{P}c-fuga" fill="#2563eb"><path d="M352 830 q-12 22 0 30 q12 -8 0 -30z"/><path d="M372 846 q-10 18 0 24 q10 -6 0 -24z"/></g>')
    g.append(f'<path id="{P}c-camino" d="M345 845 Q 430 860 500 905" fill="none" stroke="#2563eb" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round"/>')
    g.append(f'<g id="{P}c-lavabo"><rect x="130" y="840" width="130" height="30" rx="14" fill="#f8fafc" stroke="#64748b" stroke-width="4"/>'
             f'<rect x="178" y="870" width="34" height="{SUELO - 870}" fill="#e2e8f0" stroke="#64748b" stroke-width="4"/>'
             f'<path d="M196 840 v-28 h30" stroke="#64748b" stroke-width="7" fill="none"/></g>')
    g.append(f'<g id="{P}c-wc"><rect x="700" y="600" width="70" height="56" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="4"/>'
             f'<path d="M650 664 h120 q0 34 -40 42 l-6 10 h-34 l-6 -10 q-34 -8 -34 -42z" fill="#f8fafc" stroke="#64748b" stroke-width="4"/>'
             f'<rect x="646" y="656" width="128" height="12" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="3"/></g>')
    g.append(f'<rect id="{P}c-drenaje" x="688" y="{YE0}" width="24" height="{YE1 - YE0 + 8}" fill="#57534e"/>')
    g.append(f'<g id="{P}c-regadera"><path d="M590 {YA1} v40 h-30" stroke="#64748b" stroke-width="7" fill="none"/><rect x="530" y="512" width="44" height="14" rx="6" fill="#64748b"/>'
             + "".join(f'<line x1="{x}" y1="534" x2="{x - 8}" y2="{600 + (x % 3) * 20}" stroke="#60a5fa" stroke-width="4" stroke-linecap="round"/>' for x in range(536, 574, 9)) + "</g>")
    # estructura en corte (encima de manchas)
    g.append(f'<rect x="{XL}" y="{YA0}" width="{XR - XL}" height="{YA1 - YA0}" fill="url(#{P}c-hatch)" stroke="#4b5563" stroke-width="3"/>'
             f'<rect x="{XL + 30}" y="{YE0}" width="{XR - XL - 60}" height="{YE1 - YE0}" fill="url(#{P}c-hatch)" stroke="#4b5563" stroke-width="3"/>'
             f'<rect x="{XL}" y="380" width="30" height="{SUELO - 380}" fill="url(#{P}c-hatch)" stroke="#4b5563" stroke-width="3"/>'
             f'<rect x="{XR - 30}" y="380" width="30" height="{SUELO - 380}" fill="url(#{P}c-hatch)" stroke="#4b5563" stroke-width="3"/>'
             f'<rect x="{XL + 30}" y="{YA0 - 8}" width="{XR - XL - 60}" height="8" fill="#b91c1c" fill-opacity="0.75"/>')
    # serie: azotea, junta, baño, tubería, salitre (encima de la estructura)
    g.append(f'<g id="{P}c-charco" fill="#3b82f6" fill-opacity="0.75"><ellipse cx="320" cy="433" rx="120" ry="8"/><ellipse cx="560" cy="434" rx="70" ry="6"/></g>')
    g.append(f'<rect id="{P}c-imper" x="{XL + 30}" y="422" width="{XR - XL - 60}" height="12" rx="3" fill="#f97316" stroke="#c2410c" stroke-width="3"/>')
    g.append(f'<g id="{P}c-fisura" fill="none" stroke="#111827" stroke-width="5" stroke-linecap="round">'
             '<path d="M300 432 l10 10 l-8 10 l10 12 l-6 10"/><path d="M420 432 l-8 12 l8 10 l-6 14"/><path d="M250 436 h30 l10 -4 h24"/></g>')
    g.append(f'<g id="{P}c-malla"><rect x="270" y="420" width="190" height="14" rx="3" fill="#f8fafc" stroke="#94a3b8" stroke-width="3"/>'
             + "".join(f'<line x1="{x}" y1="420" x2="{x + 10}" y2="434" stroke="#94a3b8" stroke-width="2"/>' for x in range(276, 456, 14)) + "</g>")
    g.append(f'<path id="{P}c-pandeo" d="M{XL + 30} {YA1} Q465 540 {XR - 30} {YA1}" fill="none" stroke="#dc2626" stroke-width="6" stroke-dasharray="14 10"/>')
    g.append(f'<g id="{P}c-varilla"><rect x="300" y="{YA1}" width="160" height="14" fill="#a8a29e"/>'
             + "".join(f'<line x1="{x}" y1="{YA1 + 7}" x2="{x + 34}" y2="{YA1 + 7}" stroke="#9a3412" stroke-width="7" stroke-linecap="round"/>' for x in (306, 350, 394))
             + "".join(f'<circle cx="{x}" cy="{YA1 + 22}" r="7" fill="#b45309" fill-opacity="0.6"/>' for x in (330, 372, 420)) + "</g>")
    g.append(f'<g id="{P}c-plafon"><path d="M520 {YA1} q40 40 100 0" fill="#e7e5e4" stroke="#a8a29e" stroke-width="4"/>'
             f'<path d="M560 540 l30 -6 l8 20 l-26 12z" fill="#e7e5e4" stroke="#78716c" stroke-width="4"/><path d="M600 580 l16 -2 l4 12 l-14 6z" fill="#e7e5e4" stroke="#78716c" stroke-width="3"/>'
             f'<path d="M580 600 v24 M604 610 v18" stroke="#78716c" stroke-width="4" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}c-bajada"><rect x="{XL}" y="424" width="30" height="12" fill="#57534e"/>'
             f'<path d="M{XL} 430 H52 V{SUELO - 6}" fill="none" stroke="#64748b" stroke-width="16" stroke-linejoin="round"/></g>')
    g.append(f'<g id="{P}c-basura"><ellipse cx="118" cy="428" rx="20" ry="9" fill="#65a30d"/><ellipse cx="148" cy="430" rx="16" ry="7" fill="#a16207"/>'
             f'<ellipse cx="104" cy="424" rx="12" ry="8" fill="#854d0e"/><rect x="40" y="440" width="24" height="60" fill="#854d0e" fill-opacity="0.8"/></g>')
    g.append(f'<g id="{P}c-flujo" stroke="#3b82f6" stroke-width="6" fill="none" stroke-linecap="round"><path d="M52 994 q-14 4 -30 -6"/><path d="M52 994 q4 -16 20 -20"/>'
             f'<path d="M60 440 V980" stroke-dasharray="10 14"/></g>')
    g.append(f'<g id="{P}c-mov" stroke="#f97316" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="M700 404 h100 m-86 -12 l-14 12 l14 12 m72 -24 l14 12 l-14 12"/><path d="M895 380 v60 m-12 -46 l12 -14 l12 14 m-24 32 l12 14 l12 -14"/></g>')
    g.append(f'<path id="{P}c-v" d="M814 418 L830 444 L846 418" fill="none" stroke="#111827" stroke-width="6" stroke-linejoin="round"/>')
    g.append(f'<path id="{P}c-sellador" d="M817 420 L830 441 L843 420z" fill="#f97316" stroke="#c2410c" stroke-width="3"/>')
    g.append(f'<path id="{P}c-chaflan" d="M786 440 Q828 440 828 398 V440z" fill="#a8a29e" stroke="#57534e" stroke-width="4"/>')
    g.append(f'<path id="{P}c-imper-sube" d="M560 436 H824 V404" fill="none" stroke="#f97316" stroke-width="11" stroke-linejoin="round"/>')
    g.append(f'<g id="{P}c-remate" fill="#f97316" stroke="#c2410c" stroke-width="3"><rect x="{XL - 4}" y="372" width="38" height="10" rx="3"/><rect x="{XR - 34}" y="372" width="38" height="10" rx="3"/></g>')
    g.append(f'<g id="{P}c-cera"><ellipse cx="700" cy="713" rx="30" ry="7" fill="#facc15" stroke="#a16207" stroke-width="3"/><path d="M712 706 l6 14" stroke="#dc2626" stroke-width="4"/></g>')
    g.append(f'<g id="{P}c-gotas-wc" fill="#2563eb">' + "".join(f'<path transform="translate({x} {y})" d="M0 -12 Q 8 0 0 6 Q -8 0 0 -12Z"/>' for x, y in ((694, 768), (712, 790), (686, 812))) + "</g>")
    g.append(f'<g id="{P}c-coladera"><rect x="536" y="708" width="50" height="8" rx="3" fill="#475569"/>'
             + "".join(f'<line x1="{x}" y1="709" x2="{x}" y2="715" stroke="#cbd5e1" stroke-width="2"/>' for x in range(542, 584, 7)) + "</g>")
    g.append(f'<path id="{P}c-sellado" d="M500 711 H630 M630 {YA1} V711" fill="none" stroke="#f8fafc" stroke-width="7" stroke-linecap="round"/>')
    g.append(f'<g id="{P}c-dias"><rect x="380" y="520" width="104" height="96" rx="8" fill="#fff" stroke="#334155" stroke-width="4"/><rect x="380" y="520" width="104" height="26" rx="8" fill="#dc2626"/>'
             f'<text x="432" y="598" font-family="Montserrat" font-weight="900" font-size="44" fill="#111827" text-anchor="middle">2</text>'
             f'<text x="432" y="540" font-family="Montserrat" font-weight="900" font-size="16" fill="#fff" text-anchor="middle">DÍAS</text></g>')
    g.append(f'<g id="{P}c-tinte" fill="#ec4899" fill-opacity="0.85"><rect x="706" y="606" width="58" height="44" rx="4"/><ellipse cx="710" cy="670" rx="48" ry="6"/></g>')
    g.append(f'<g id="{P}c-recibo"><rect x="380" y="500" width="150" height="190" rx="8" fill="#f8fafc" stroke="#334155" stroke-width="4"/>'
             f'<text x="455" y="535" font-family="Montserrat" font-weight="900" font-size="22" fill="#334155" text-anchor="middle">RECIBO</text>'
             + "".join(f'<line x1="398" y1="{y}" x2="512" y2="{y}" stroke="#cbd5e1" stroke-width="5"/>' for y in (556, 576, 596)) +
             f'<text x="440" y="662" font-family="Montserrat" font-weight="900" font-size="38" fill="#dc2626" text-anchor="middle">$$$</text>'
             f'<path d="M505 670 v-46 m-12 14 l12 -14 l12 14" stroke="#dc2626" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}c-flexible"><path d="M232 830 q34 30 -10 52 q-30 14 -26 -40" fill="none" stroke="#94a3b8" stroke-width="8" stroke-dasharray="5 3"/>'
             f'<rect x="222" y="820" width="22" height="20" rx="4" fill="#dc2626"/></g>')
    g.append(f'<g id="{P}c-giro" stroke="#dc2626" stroke-width="6" fill="none" stroke-linecap="round"><path d="M270 560 a84 84 0 0 1 0 60"/><path d="M258 612 l12 10 l10 -14"/>'
             f'<path d="M110 620 a84 84 0 0 1 0 -60"/><path d="M122 568 l-12 -10 l-10 14"/></g>')
    g.append(f'<g id="{P}c-sonido" stroke="#2563eb" stroke-width="6" fill="none" stroke-linecap="round">'
             f'<path d="M420 830 q18 26 0 52"/><path d="M444 816 q30 40 0 80"/><path d="M468 802 q42 54 0 108"/></g>')
    g.append(f'<g id="{P}c-ruta" fill="none" stroke-linecap="round"><path d="M230 830 H330 V{SUELO}" stroke="#f59e0b" stroke-width="8" stroke-dasharray="16 10"/>'
             f'<path d="M240 840 L420 980" stroke="#dc2626" stroke-width="6" stroke-dasharray="10 10"/>'
             f'<path d="M400 950 l30 30 m0 -30 l-30 30" stroke="#dc2626" stroke-width="7"/></g>')
    g.append(f'<g id="{P}c-jardinera"><rect x="2" y="944" width="64" height="56" fill="#92400e" stroke="#78350f" stroke-width="4"/>'
             f'<ellipse cx="22" cy="934" rx="20" ry="16" fill="#16a34a"/><ellipse cx="46" cy="928" rx="20" ry="20" fill="#22c55e"/></g>')
    g.append(f'<g id="{P}c-banqueta"><path d="M0 1000 V990 L68 984 V1000z" fill="#a8a29e" stroke="#57534e" stroke-width="3"/>'
             f'<path d="M58 974 H10 m12 -10 l-12 10 l12 10" stroke="#2563eb" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}c-vapor" stroke="#94a3b8" stroke-width="6" fill="none" stroke-linecap="round" stroke-opacity="0.8">'
             + "".join(f'<path d="M{x} 640 q-14 -20 0 -40 q14 -20 0 -40"/>' for x in (560, 600, 640)) + "</g>")
    g.append(f'<g id="{P}c-extractor"><rect x="650" y="490" width="66" height="56" rx="6" fill="#e5e7eb" stroke="#4b5563" stroke-width="4"/>'
             f'<circle cx="683" cy="518" r="20" fill="none" stroke="#4b5563" stroke-width="4"/><path d="M683 518 l14 -10 M683 518 l-14 10 M683 518 l10 14 M683 518 l-10 -14" stroke="#4b5563" stroke-width="4"/></g>')
    g.append(f'<g id="{P}c-chispa"><rect x="540" y="880" width="40" height="58" rx="5" fill="#fff" stroke="#57534e" stroke-width="3"/>'
             f'<circle cx="560" cy="898" r="4" fill="#57534e"/><circle cx="560" cy="918" r="4" fill="#57534e"/>'
             f'<path d="M590 870 l14 22 l-10 0 l16 26 l-28 -30 h10z" fill="#facc15" stroke="#ca8a04" stroke-width="3"/></g>')
    g.append(f'<path id="{P}c-grieta-diag" d="M640 770 l22 26 l-8 12 l26 30 l-6 14 l22 28" fill="none" stroke="#111827" stroke-width="5" stroke-linecap="round"/>')
    # lupa: detalle ampliado de la esquina losa–pretil (parte 3)
    cl = f'clip-path="url(#{P}c-lupa-clip)"'
    g.append(f'<defs><clipPath id="{P}c-lupa-clip"><circle cx="300" cy="596" r="112"/></clipPath></defs>')
    g.append(f'<g id="{P}c-lupa"><line x1="410" y1="570" x2="820" y2="446" stroke="#111827" stroke-width="4" stroke-dasharray="10 8"/>'
             f'<g {cl}><rect x="180" y="480" width="240" height="240" fill="#dbeafe"/><rect x="180" y="660" width="170" height="60" fill="#f5efe6"/>'
             f'<rect x="180" y="610" width="170" height="50" fill="url(#{P}c-hatch)" stroke="#4b5563" stroke-width="3"/>'
             f'<rect x="340" y="500" width="70" height="220" fill="url(#{P}c-hatch)" stroke="#4b5563" stroke-width="3"/></g>'
             f'<circle cx="300" cy="596" r="112" fill="none" stroke="#111827" stroke-width="7"/></g>')
    g.append(f'<path id="{P}c-lupa-grieta" {cl} d="M340 608 l6 14 l-6 12 l7 14 l-5 14 l6 14" fill="none" stroke="#dc2626" stroke-width="6" stroke-linecap="round"/>')
    g.append(f'<rect id="{P}c-lupa-imper" {cl} x="180" y="600" width="160" height="10" fill="#f97316" stroke="#c2410c" stroke-width="2"/>')
    g.append(f'<path id="{P}c-lupa-v" {cl} d="M322 604 L341 636 L360 604" fill="#44403c" stroke="#111827" stroke-width="4" stroke-linejoin="round"/>')
    g.append(f'<path id="{P}c-lupa-sellador" {cl} d="M324 606 L341 633 L358 606z" fill="#f97316" stroke="#c2410c" stroke-width="3"/>')
    g.append(f'<path id="{P}c-lupa-chaflan" {cl} d="M290 610 Q340 610 340 560 V610z" fill="#a8a29e" stroke="#57534e" stroke-width="4"/>')
    g.append(f'<path id="{P}c-lupa-sube" {cl} d="M180 603 H286 Q333 603 333 556 V528" fill="none" stroke="#f97316" stroke-width="12" stroke-linejoin="round"/>')
    g.append(f'<rect id="{P}c-lupa-remate" {cl} x="336" y="492" width="80" height="12" rx="3" fill="#f97316" stroke="#c2410c" stroke-width="3"/>')
    # lluvia, noche, medidor, manguera, lápiz
    g.append(f'<g id="{P}c-lluvia"><ellipse cx="960" cy="420" rx="70" ry="34" fill="#94a3b8"/><ellipse cx="925" cy="430" rx="44" ry="28" fill="#94a3b8"/>'
             + "".join(f'<line x1="{x}" y1="462" x2="{x - 10}" y2="496" stroke="#3b82f6" stroke-width="5" stroke-linecap="round"/>' for x in (915, 945, 975, 1005))
             + "".join(f'<path transform="translate({x} 424)" d="M0 -12 Q 7 0 0 5 Q -7 0 0 -12Z" fill="#3b82f6"/>' for x in range(150, 820, 90)) + "</g>")
    g.append(f'<rect id="{P}c-noche" x="0" y="0" width="1080" height="{SUELO}" fill="#0b1530" fill-opacity="0.55"/>')
    g.append(f'<g id="{P}c-luna"><circle cx="965" cy="430" r="40" fill="#fde68a"/><circle cx="985" cy="418" r="36" fill="#0b1530" fill-opacity="0.9"/></g>')
    g.append(f'<g id="{P}c-medidor"><circle cx="190" cy="590" r="62" fill="#1f2937" stroke="#b45309" stroke-width="8"/><circle cx="190" cy="590" r="48" fill="#f8fafc"/>'
             f'<rect x="150" y="560" width="80" height="24" rx="3" fill="#111827"/><text x="190" y="579" font-family="Montserrat" font-weight="900" font-size="19" fill="#f8fafc" text-anchor="middle">0427</text>'
             f'<circle cx="190" cy="608" r="14" fill="none" stroke="#94a3b8" stroke-width="3"/><line x1="190" y1="608" x2="190" y2="596" stroke="#dc2626" stroke-width="4" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}c-manguera"><path d="M1090 300 C 1000 300, 880 330, 800 410" fill="none" stroke="#16a34a" stroke-width="12" stroke-linecap="round"/>'
             + "".join(f'<line x1="796" y1="410" x2="{x}" y2="430" stroke="#60a5fa" stroke-width="5" stroke-linecap="round"/>' for x in (700, 730, 760, 780)) + "</g>")
    g.append(f'<g id="{P}c-lapiz"><ellipse cx="370" cy="860" rx="72" ry="68" fill="none" stroke="#111827" stroke-width="5" stroke-dasharray="12 8"/>'
             f'<rect x="420" y="770" width="84" height="38" rx="6" fill="#111827"/><text x="462" y="797" font-family="Montserrat" font-weight="900" font-size="24" fill="#fff" text-anchor="middle">9/12</text></g>')
    g.append(f'<circle id="{P}c-centro" cx="370" cy="860" r="14" fill="#dc2626"/>')
    if cfg.get("parte"):
        g.append(f'<g id="{P}c-parte"><rect x="610" y="128" width="300" height="52" rx="26" fill="#111827"/>'
                 f'<text x="760" y="164" font-family="Montserrat" font-weight="900" font-size="28" fill="#facc15" text-anchor="middle">{esc(cfg["parte"])}</text></g>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# COCINA EXTERIOR (serie "Asador en tu patio"): patio Infonavit en alzado.
# Casa a la izquierda (ventana, centro de carga), barda al fondo, barra corrida a 90 cm:
# refri (frío) → tarja (agua) → preparación → asador (fuego) con campana y chimenea; pérgola/techo arriba.
# Escala ≈ 230 px/m. Ids k-*. Ficha de serie con cfg["parte"].
# ----------------------------------------------------------------------
K_PXM = 230
K_TOP = SUELO - round(0.9 * K_PXM)          # 793: cara superior de la barra (90 cm)


def _ficha_parte(P, cfg):
    if not cfg.get("parte"):
        return ""
    return (f'<g id="{P}k-parte"><rect x="610" y="128" width="300" height="52" rx="26" fill="#111827"/>'
            f'<text x="760" y="164" font-family="Montserrat" font-weight="900" font-size="28" fill="#facc15" text-anchor="middle">{esc(cfg["parte"])}</text></g>')


def cocina_svg(P, cfg):
    T = K_TOP
    g = [f'<g id="{P}cocina">']
    # --- barda de block al fondo ---
    filas = "".join(f'<line x1="200" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(534, 1000, 40))
    juntas = "".join(f'<line x1="{x + (40 if (y // 40) % 2 else 0)}" y1="{y}" x2="{x + (40 if (y // 40) % 2 else 0)}" y2="{y + 40}"/>'
                     for y in range(494, 1000, 40) for x in range(200, W, 80))
    g.append(f'<g id="{P}k-barda"><rect x="200" y="494" width="{W - 200}" height="{SUELO - 494}" fill="#d6d3d1"/>'
             f'<g stroke="#b8b2ac" stroke-width="3">{filas}{juntas}</g><rect x="200" y="484" width="{W - 200}" height="12" fill="#a8a29e"/></g>')
    # --- casa (muro trasero) ---
    g.append(f'<g id="{P}k-casa"><rect x="0" y="380" width="200" height="{SUELO - 380}" fill="#e9c9a0" stroke="#b08a5f" stroke-width="4"/>'
             f'<rect x="0" y="368" width="212" height="16" fill="#b08a5f"/></g>')
    g.append(f'<g id="{P}k-ventana"><rect x="44" y="540" width="124" height="150" fill="#bfdbfe" stroke="#475569" stroke-width="7"/>'
             f'<line x1="106" y1="540" x2="106" y2="690" stroke="#475569" stroke-width="5"/><rect x="36" y="688" width="140" height="10" fill="#94a3b8"/></g>')
    # --- piso del patio ---
    g.append(f'<rect id="{P}k-piso" x="0" y="{SUELO}" width="{W}" height="16" fill="#9ca3af"/>')
    # --- muebles bajo barra ---
    g.append(f'<g id="{P}k-gabinetes" stroke="#57534e" stroke-width="4">'
             f'<rect x="358" y="{T + 12}" width="138" height="{SUELO - T - 12}" fill="#e7e5e4"/><rect x="496" y="{T + 12}" width="138" height="{SUELO - T - 12}" fill="#e7e5e4"/>'
             f'<line x1="427" y1="{T + 24}" x2="427" y2="{SUELO - 12}"/><rect x="508" y="{T + 24}" width="114" height="48" fill="#d6d3d1"/>'
             f'<circle cx="414" cy="{T + 70}" r="5" fill="#57534e"/><circle cx="440" cy="{T + 70}" r="5" fill="#57534e"/>'
             f'<rect x="545" y="{T + 44}" width="36" height="8" rx="4" fill="#57534e"/></g>')
    g.append(f'<g id="{P}k-refri"><rect x="222" y="{T + 12}" width="134" height="{SUELO - T - 14}" rx="6" fill="#e2e8f0" stroke="#475569" stroke-width="4"/>'
             f'<rect x="340" y="{T + 30}" width="8" height="70" rx="4" fill="#475569"/><circle cx="246" cy="{T + 30}" r="6" fill="#38bdf8"/></g>')
    # --- asador de block + refractario ---
    g.append(f'<rect id="{P}k-losa-base" x="628" y="{SUELO - 4}" width="200" height="16" fill="#9ca3af" stroke="#4b5563" stroke-width="3"/>')
    hil = []
    for k, y in enumerate(range(SUELO - 46, T - 1, -46)):
        hil.append("".join(f'<rect x="{x}" y="{y}" width="{min(88, 818 - x)}" height="42" fill="#d6d3d1" stroke="#78716c" stroke-width="3"/>'
                           for x in range(640 + (-44 if k % 2 else 0), 818, 92) if x + 20 < 818 and x >= 600) )
    g.append(f'<g id="{P}k-asador-base"><rect x="640" y="{T}" width="178" height="{SUELO - T}" fill="#d6d3d1"/>{"".join(hil)}'
             f'<rect x="668" y="{SUELO - 92}" width="122" height="86" rx="4" fill="#44403c"/></g>')
    ladr = []
    for k, y in enumerate(range(T - 28, 689, -26)):
        ladr.append("".join(f'<rect x="{x}" y="{y}" width="{min(52, 814 - x)}" height="24" fill="#e8c48f" stroke="#a16207" stroke-width="3"/>'
                            for x in [644] * (k % 2) + list(range(646 + (26 if k % 2 else 0), 800, 56)) if x < 800))
    g.append(f'<g id="{P}k-refractario"><rect x="642" y="690" width="174" height="{T - 690}" fill="#f1d7aa"/>{"".join(ladr)}</g>')
    g.append(f'<g id="{P}k-fuego"><path d="M664 {T} q18 -46 34 -8 q14 -40 30 0 q18 -54 38 0 q14 -32 26 0 q14 -40 26 8z" fill="#f97316"/>'
             f'<path d="M690 {T} q14 -28 26 -2 q14 -26 26 0 q16 -32 30 2z" fill="#facc15"/></g>')
    g.append(f'<g id="{P}k-parrilla" stroke="#1f2937" stroke-width="5"><line x1="648" y1="742" x2="810" y2="742"/>'
             + "".join(f'<line x1="{x}" y1="734" x2="{x}" y2="750"/>' for x in range(656, 810, 16)) + "</g>")
    g.append(f'<g id="{P}k-campana"><path d="M636 692 H822 L760 612 H698Z" fill="#9ca3af" stroke="#4b5563" stroke-width="4" stroke-linejoin="round"/></g>')
    g.append(f'<rect id="{P}k-chimenea" x="706" y="430" width="46" height="184" fill="#9ca3af" stroke="#4b5563" stroke-width="4"/>')
    g.append(f'<g id="{P}k-chimenea-alta"><rect x="706" y="330" width="46" height="102" fill="#a8a29e" stroke="#4b5563" stroke-width="4"/>'
             f'<rect x="698" y="322" width="62" height="12" fill="#4b5563"/></g>')
    g.append(f'<path id="{P}k-grieta" d="M690 {T + 20} l16 22 l-10 16 l18 24 l-8 18 l14 22" fill="none" stroke="#111827" stroke-width="6" stroke-linecap="round"/>')
    # --- barra (cubierta) y tarja ---
    g.append(f'<rect id="{P}k-cubierta" x="212" y="{T}" width="428" height="14" fill="#374151" stroke="#111827" stroke-width="3"/>')
    g.append(f'<g id="{P}k-cubierta-pts" fill="#9ca3af">' + "".join(f'<circle cx="{x}" cy="{T + 4 + (x % 3) * 3}" r="2"/>' for x in range(222, 636, 17)) + "</g>")
    g.append(f'<g id="{P}k-tarja"><rect x="376" y="{T - 2}" width="102" height="16" rx="4" fill="#94a3b8" stroke="#475569" stroke-width="3"/>'
             f'<path d="M427 {T - 2} V728 q0 -18 22 -18 h10 v14" fill="none" stroke="#64748b" stroke-width="9" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}k-tabla"><rect x="514" y="{T - 12}" width="96" height="12" rx="3" fill="#d97706" stroke="#92400e" stroke-width="2"/>'
             f'<circle cx="540" cy="{T - 22}" r="11" fill="#dc2626"/><ellipse cx="578" cy="{T - 20}" rx="18" ry="9" fill="#16a34a"/></g>')
    # --- barra alta para comer (105–110 cm) ---
    yb = SUELO - round(1.08 * K_PXM)
    g.append(f'<g id="{P}k-barra-alta"><rect x="474" y="{yb}" width="168" height="12" fill="#57534e" stroke="#292524" stroke-width="3"/>'
             f'<rect x="486" y="{yb + 12}" width="10" height="{T - yb - 12}" fill="#57534e"/>'
             f'<g fill="#92400e"><rect x="520" y="858" width="70" height="12" rx="5"/><rect x="530" y="870" width="8" height="130"/><rect x="572" y="870" width="8" height="130"/>'
             f'<rect x="526" y="940" width="58" height="6"/></g></g>')
    # --- pérgola / techo ---
    g.append(f'<g id="{P}k-pergola"><rect x="200" y="456" width="660" height="18" fill="#92400e" stroke="#78350f" stroke-width="3"/>'
             + "".join(f'<rect x="{x}" y="440" width="16" height="16" fill="#a16207" stroke="#78350f" stroke-width="2"/>' for x in range(216, 860, 58)) + "</g>")
    g.append(f'<path id="{P}k-techo" d="M200 452 L862 470 L862 482 L200 464Z" fill="#7dd3fc" fill-opacity="0.75" stroke="#0369a1" stroke-width="3"/>')
    # --- instalaciones hidráulicas y sanitarias (en rayos X sobre los muebles) ---
    g.append(f'<path id="{P}k-tubo-agua" d="M200 960 H402 V{T + 2}" fill="none" stroke="#2563eb" stroke-width="9" stroke-linejoin="round"/>')
    g.append(f'<path id="{P}k-cespol" d="M427 {T + 12} V858 q0 30 -22 30 q-22 0 -22 -24 V850" fill="none" stroke="#e5e7eb" stroke-width="12" stroke-linecap="round"/>')
    g.append(f'<path id="{P}k-drenaje" d="M427 888 H470 V{SUELO + 26} L150 {SUELO + 42}" fill="none" stroke="#78350f" stroke-width="12" stroke-linejoin="round"/>')
    g.append(f'<g id="{P}k-registro"><rect x="96" y="{SUELO + 14}" width="58" height="46" fill="#57534e" stroke="#292524" stroke-width="4"/>'
             f'<rect x="88" y="{SUELO + 2}" width="74" height="12" fill="#a8a29e" stroke="#57534e" stroke-width="3"/></g>')
    g.append(f'<g id="{P}k-coladera"><rect x="270" y="{SUELO - 2}" width="60" height="10" fill="#475569"/>'
             + "".join(f'<line x1="{x}" y1="{SUELO - 1}" x2="{x}" y2="{SUELO + 7}" stroke="#cbd5e1" stroke-width="2"/>' for x in range(276, 328, 8)) + "</g>")
    # --- eléctrico ---
    g.append(f'<g id="{P}k-centro-carga"><rect x="54" y="752" width="92" height="118" rx="6" fill="#e5e7eb" stroke="#334155" stroke-width="4"/>'
             + "".join(f'<rect x="{68 + (i % 2) * 36}" y="{768 + (i // 2) * 30}" width="24" height="20" rx="3" fill="#334155"/>' for i in range(4)) +
             f'<rect x="66" y="830" width="66" height="28" rx="4" fill="#16a34a"/><text x="99" y="851" font-family="Montserrat" font-weight="900" font-size="18" fill="#fff" text-anchor="middle">GFCI</text></g>')
    g.append(f'<g id="{P}k-contacto"><rect x="556" y="700" width="40" height="58" rx="5" fill="#fff" stroke="#57534e" stroke-width="3"/>'
             f'<circle cx="576" cy="718" r="4" fill="#57534e"/><circle cx="576" cy="738" r="4" fill="#57534e"/></g>')
    g.append(f'<g id="{P}k-tapa"><rect x="546" y="688" width="60" height="80" rx="8" fill="#94a3b8" fill-opacity="0.55" stroke="#334155" stroke-width="5"/>'
             f'<rect x="546" y="682" width="60" height="12" rx="4" fill="#334155"/></g>')
    g.append(f'<path id="{P}k-circuito" d="M100 870 V920 H212 V900 H290 V{T + 40}" fill="none" stroke="#f59e0b" stroke-width="7" stroke-dasharray="14 9" stroke-linecap="round"/>')
    g.append(f'<g id="{P}k-extension"><path d="M146 860 q20 120 80 130 q100 10 160 -4 q60 -10 90 -40" fill="none" stroke="#f97316" stroke-width="9" stroke-linecap="round"/>'
             f'<rect x="488" y="928" width="40" height="28" rx="5" fill="#f97316" stroke="#9a3412" stroke-width="3"/></g>')
    g.append(f'<g id="{P}k-chispa"><path d="M610 690 l16 24 h-12 l18 28 l-32 -32 h12z" fill="#facc15" stroke="#ca8a04" stroke-width="3"/></g>')
    g.append(f'<g id="{P}k-gotas" fill="#3b82f6">' + "".join(f'<path transform="translate({x} {y})" d="M0 -12 Q 8 0 0 6 Q -8 0 0 -12Z"/>' for x, y in ((560, 670), (592, 656), (576, 684))) + "</g>")
    g.append(f'<g id="{P}k-ventila" stroke="#0ea5e9" stroke-width="6" fill="none" stroke-linecap="round">'
             f'<path d="M232 {T + 30} q-16 30 0 60 q16 30 0 60"/><path d="M362 {T + 40} q14 28 0 56 q-14 28 0 56"/></g>')
    g.append(f'<g id="{P}k-repisas"><rect x="236" y="640" width="250" height="12" fill="#92400e"/><rect x="236" y="560" width="250" height="12" fill="#92400e"/>'
             f'<rect x="250" y="604" width="26" height="36" fill="#16a34a"/><rect x="284" y="612" width="22" height="28" fill="#dc2626"/><rect x="330" y="616" width="60" height="24" fill="#f97316"/>'
             f'<circle cx="440" cy="540" r="18" fill="#facc15"/><rect x="262" y="526" width="40" height="34" fill="#2563eb"/>'
             + "".join(f'<path d="M{x} 652 v20 q0 10 10 10" stroke="#334155" stroke-width="4" fill="none"/>' for x in (420, 450, 476)) + "</g>")
    g.append(f'<g id="{P}k-olor" stroke="#65a30d" stroke-width="7" fill="none" stroke-linecap="round">'
             + "".join(f'<path d="M{x} 770 q-14 -14 0 -28 q14 -14 0 -28 q-14 -14 0 -28"/>' for x in (395, 430, 465)) + "</g>")
    # --- humo, viento, distancias ---
    g.append(f'<g id="{P}k-humo" fill="#e5e7eb" fill-opacity="0.95"><circle cx="732" cy="400" r="26"/><circle cx="756" cy="362" r="32"/><circle cx="732" cy="318" r="24"/></g>')
    g.append(f'<g id="{P}k-humo-casa" fill="#9ca3af" fill-opacity="0.7"><circle cx="660" cy="470" r="34"/><circle cx="560" cy="500" r="40"/>'
             f'<circle cx="440" cy="520" r="44"/><circle cx="320" cy="560" r="42"/><circle cx="200" cy="600" r="44"/><circle cx="120" cy="620" r="34"/></g>')
    g.append(f'<g id="{P}k-viento" stroke="#2563eb" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round">'
             + "".join(f'<path d="M{x} {y} q-60 -18 -120 0 m14 -16 l-14 16 l18 10"/>' for x, y in ((1020, 400), (960, 300), (1040, 560))) + "</g>")
    g.append(f'<g id="{P}k-dist" stroke="#111827" stroke-width="5"><line x1="200" y1="420" x2="636" y2="420"/>'
             f'<path d="M216 408 l-16 12 l16 12 M620 408 l16 12 l-16 12" fill="none"/>'
             f'<rect x="330" y="384" width="180" height="40" rx="8" fill="#111827"/>'
             f'<text x="420" y="414" stroke="none" fill="#facc15" font-family="Montserrat" font-weight="900" font-size="28" text-anchor="middle">{esc(cfg.get("cota_dist", "≥ 3 m"))}</text></g>')
    # --- cotas ---
    g.append(f'<g id="{P}k-cota-90" stroke="#111827" stroke-width="4"><line x1="190" y1="{T}" x2="190" y2="{SUELO}"/>'
             f'<line x1="176" y1="{T}" x2="204" y2="{T}"/><line x1="176" y1="{SUELO}" x2="204" y2="{SUELO}"/>'
             f'<rect x="146" y="{(T + SUELO) / 2 - 70:.0f}" width="34" height="140" rx="6" fill="#111827"/>'
             f'<text transform="translate(172 {(T + SUELO) / 2:.0f}) rotate(-90)" stroke="none" fill="#facc15" font-family="Montserrat" font-weight="900" font-size="26" text-anchor="middle">90 cm</text></g>')
    g.append(f'<g id="{P}k-cota-110" stroke="#111827" stroke-width="4"><line x1="652" y1="{yb}" x2="652" y2="{SUELO}"/>'
             f'<line x1="638" y1="{yb}" x2="666" y2="{yb}"/><line x1="638" y1="{SUELO}" x2="666" y2="{SUELO}"/>'
             f'<rect x="660" y="{(yb + SUELO) / 2 - 90:.0f}" width="34" height="180" rx="6" fill="#111827"/>'
             f'<text transform="translate(686 {(yb + SUELO) / 2:.0f}) rotate(-90)" stroke="none" fill="#facc15" font-family="Montserrat" font-weight="900" font-size="26" text-anchor="middle">105–110</text></g>')
    g.append(f'<g id="{P}k-cota-prep" stroke="#111827" stroke-width="4"><line x1="496" y1="772" x2="634" y2="772"/>'
             f'<line x1="496" y1="760" x2="496" y2="784"/><line x1="634" y1="760" x2="634" y2="784"/>'
             f'<rect x="490" y="716" width="150" height="40" rx="6" fill="#111827"/>'
             f'<text x="565" y="745" stroke="none" fill="#facc15" font-family="Montserrat" font-weight="900" font-size="24" text-anchor="middle">60–90 cm</text></g>')
    # --- zonas 1-2-3-4 ---
    zon = (("1", 289, "#2563eb", "FRÍO"), ("2", 427, "#0891b2", "AGUA"), ("3", 565, "#16a34a", "PREPARA"), ("4", 729, "#dc2626", "FUEGO"))
    g.append(f'<g id="{P}k-zonas">' + "".join(
        f'<circle cx="{x}" cy="560" r="34" fill="{c}" stroke="#fff" stroke-width="5"/><text x="{x}" y="574" font-family="Montserrat" font-weight="900" font-size="38" fill="#fff" text-anchor="middle">{n}</text>'
        f'<text x="{x}" y="628" font-family="Montserrat" font-weight="900" font-size="22" fill="{c}" text-anchor="middle">{t}</text>' for n, x, c, t in zon) + "</g>")
    # --- clima ---
    g.append(f'<g id="{P}k-lluvia" stroke="#3b82f6" stroke-width="5" stroke-linecap="round">'
             + "".join(f'<line x1="{x}" y1="{y}" x2="{x - 14}" y2="{y + 40}"/>' for x in range(230, 1060, 70) for y in (300, 380)) + "</g>")
    g.append(f'<g id="{P}k-rayos" stroke="#f59e0b" stroke-width="7" stroke-linecap="round">'
             + "".join(f'<line x1="{900 - 110 * i}" y1="{300 + 40 * i}" x2="{860 - 110 * i}" y2="{380 + 40 * i}"/>' for i in range(5)) + "</g>")
    g.append(f'<g id="{P}k-desgaste"><g fill="#78350f" fill-opacity="0.75"><circle cx="680" cy="744" r="7"/><circle cx="740" cy="740" r="6"/><circle cx="790" cy="746" r="8"/></g>'
             f'<path d="M260 {T + 2} l20 6 l16 -4 M520 {T + 3} l24 4" stroke="#fef3c7" stroke-width="4" fill="none"/>'
             f'<rect x="212" y="{T}" width="428" height="14" fill="#fef3c7" fill-opacity="0.35"/></g>')
    g.append(f'<g id="{P}k-funda"><path d="M630 {SUELO} V700 q0 -96 99 -96 q99 0 99 96 V{SUELO}z" fill="#166534" stroke="#14532d" stroke-width="5"/>'
             f'<path d="M660 700 q69 -40 138 0" stroke="#22c55e" stroke-width="5" fill="none"/></g>')
    g.append(f'<g id="{P}k-brillo" fill="#fff">' + "".join(f'<path transform="translate({x} {T - 10})" d="M0 -14 L4 -4 L14 0 L4 4 L0 14 L-4 4 L-14 0 L-4 -4Z"/>' for x in (260, 420, 590)) + "</g>")
    # --- tarjetas superpuestas: muestras de cubierta y plano del patio chico ---
    sw = (("GRANITO", "#374151", True), ("CONCRETO", "#a8a29e", True), ("CUARZO", "#f5f5f4", False), ("MADERA", "#b45309", False))
    g.append(f'<g id="{P}k-muestras"><rect x="150" y="500" width="560" height="236" rx="18" fill="#fff" stroke="#111827" stroke-width="5"/>'
             + "".join(f'<rect x="{176 + i * 134}" y="524" width="108" height="108" rx="10" fill="{c}" stroke="#57534e" stroke-width="3"/>'
                       f'<text x="{230 + i * 134}" y="664" font-family="Montserrat" font-weight="900" font-size="20" fill="#111827" text-anchor="middle">{t}</text>'
                       f'<circle cx="{230 + i * 134}" cy="700" r="22" fill="{"#16a34a" if ok else "#dc2626"}"/>'
                       f'<text x="{230 + i * 134}" y="710" font-family="Montserrat" font-weight="900" font-size="28" fill="#fff" text-anchor="middle">{"✓" if ok else "✗"}</text>'
                       for i, (t, c, ok) in enumerate(sw)) + "</g>")
    g.append(f'<g id="{P}k-plano"><rect x="120" y="400" width="560" height="420" rx="18" fill="#fff" stroke="#111827" stroke-width="5"/>'
             f'<path d="M170 440 H630 V770 M170 440 V770" fill="none" stroke="#57534e" stroke-width="14"/>'
             f'<rect x="160" y="764" width="480" height="20" fill="#e9c9a0" stroke="#b08a5f" stroke-width="3"/>'
             f'<text x="400" y="806" font-family="Montserrat" font-weight="900" font-size="20" fill="#78350f" text-anchor="middle">CASA</text>'
             f'<text x="400" y="430" font-family="Montserrat" font-weight="900" font-size="20" fill="#57534e" text-anchor="middle">BARDA</text></g>')
    g.append(f'<g id="{P}k-plano-l"><path d="M177 447 H623 V650 H563 V507 H177Z" fill="#78716c" stroke="#292524" stroke-width="4"/>'
             f'<rect x="185" y="453" width="54" height="48" fill="#bfdbfe" stroke="#2563eb" stroke-width="3"/>'
             f'<ellipse cx="300" cy="477" rx="30" ry="18" fill="#94a3b8" stroke="#475569" stroke-width="3"/>'
             f'<rect x="569" y="560" width="48" height="84" fill="#fca5a5" stroke="#dc2626" stroke-width="3"/>'
             f'<path d="M580 590 q8 -14 14 0 q6 -12 12 0" stroke="#f97316" stroke-width="4" fill="none"/></g>')
    g.append(f'<g id="{P}k-plano-paso" stroke="#16a34a" stroke-width="6" fill="none" stroke-linecap="round"><path d="M360 516 V756 M346 532 l14 -16 l14 16 M346 740 l14 16 l14 -16"/>'
             f'<rect x="384" y="612" width="150" height="40" rx="8" fill="#16a34a" stroke="none"/>'
             f'<text x="459" y="640" stroke="none" fill="#fff" font-family="Montserrat" font-weight="900" font-size="24" text-anchor="middle">90 cm</text></g>')
    g.append(f'<g id="{P}k-plano-mal"><rect x="300" y="570" width="170" height="90" fill="#fecaca" stroke="#dc2626" stroke-width="4"/>'
             f'<path d="M300 570 L470 660 M470 570 L300 660" stroke="#dc2626" stroke-width="6"/></g>')
    g.append(_ficha_parte(P, cfg))
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# ACABADOS (lote 9): cuarto interior + tarjeta-lupa grande (x 70–800, y 490–960) con 4 vistas:
#   corte del piso (a-corte…), planta del piso (a-planta…), corte de la entrada (a-entrada…), muro en alzado (a-muro…).
# Ids a-*. El generador oculta lo que no se usa (props.ocultos). Blocky libre en x>820.
# ----------------------------------------------------------------------
LOS = "#e7d8c4"


def _tarjeta(P, idt, titulo):
    return (f'<g id="{P}{idt}"><rect x="70" y="490" width="730" height="470" rx="22" fill="#fff" stroke="#111827" stroke-width="6"/>'
            f'<rect x="92" y="470" width="{24 + 17 * len(titulo)}" height="40" rx="10" fill="#111827"/>'
            f'<text x="104" y="499" font-family="Montserrat" font-weight="900" font-size="24" fill="#facc15">{esc(titulo)}</text></g>')


def acabados_svg(P, cfg):
    g = [f'<g id="{P}acabados">']
    # ===== 1. CORTE DEL PISO =====
    g.append(_tarjeta(P, "a-t-corte", "CORTE DEL PISO"))
    piedras = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#78716c"/>' for x, y, r in
                      ((130, 905, 7), (210, 925, 5), (300, 900, 8), (420, 930, 6), (520, 905, 7), (640, 925, 5), (730, 900, 7)))
    grava = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#57534e"/>' for x in range(104, 780, 37) for y in (790, 830, 862) if (x + y) % 3)
    g.append(f'<g id="{P}a-corte"><rect x="92" y="880" width="688" height="62" fill="#b08968"/>{piedras}'
             f'<rect x="92" y="758" width="688" height="122" fill="#a8a29e"/>{grava}'
             f'<rect x="92" y="738" width="514" height="20" fill="#d6d3d1"/>'
             + "".join(f'<rect x="{x}" y="700" width="162" height="38" rx="3" fill="{LOS}" stroke="#a8a29e" stroke-width="3"/>'
                       f'<rect x="{x + 6}" y="704" width="150" height="5" fill="#fff" opacity="0.6"/>' for x in (100, 270, 440))
             + '<text x="770" y="853" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="22" fill="#44403c">FIRME</text>'
             + '<text x="770" y="932" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="22" fill="#fff">RELLENO</text></g>')
    g.append(f'<g id="{P}a-loseta4"><rect x="606" y="738" width="174" height="20" fill="#d6d3d1"/>'
             f'<rect x="610" y="700" width="162" height="38" rx="3" fill="{LOS}" stroke="#a8a29e" stroke-width="3"/>'
             f'<rect x="616" y="704" width="150" height="5" fill="#fff" opacity="0.6"/></g>')
    g.append(f'<path id="{P}a-surcos" d="M606 758 ' + " ".join(f"L{x} 742 L{x + 10} 758" for x in range(612, 772, 20))
             + ' L780 758 Z" fill="#d6d3d1" stroke="#a8a29e" stroke-width="2"/>')
    g.append(f'<g id="{P}a-llana"><path d="M600 660 H780 V676 H600Z" fill="#94a3b8" stroke="#334155" stroke-width="4"/>'
             + "".join(f'<rect x="{x}" y="676" width="10" height="12" fill="#94a3b8" stroke="#334155" stroke-width="2"/>' for x in range(604, 776, 20))
             + '<path d="M660 660 V630 Q690 600 720 630 V660" fill="none" stroke="#92400e" stroke-width="12" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}a-boquilla" fill="#78716c">' + "".join(f'<rect x="{x}" y="700" width="8" height="38"/>' for x in (262, 432, 602)) + "</g>")
    g.append(f'<g id="{P}a-hueca"><rect x="272" y="739" width="156" height="18" fill="#fff"/>'
             + "".join(f'<ellipse cx="{x}" cy="748" rx="{rx}" ry="6" fill="#e0f2fe" stroke="#38bdf8" stroke-width="2"/>' for x, rx in ((300, 18), (350, 24), (400, 16)))
             + '<rect x="270" y="700" width="162" height="58" fill="none" stroke="#dc2626" stroke-width="5" stroke-dasharray="12 8"/></g>')
    g.append(f'<g id="{P}a-toc" fill="none" stroke="#dc2626" stroke-width="5" stroke-linecap="round">'
             + "".join(f'<path d="M{351 - r} {690 - r * 0.2:.0f} A {r} {r * 0.6:.0f} 0 0 1 {351 + r} {690 - r * 0.2:.0f}"/>' for r in (30, 52, 74)) + "</g>")
    g.append(f'<g id="{P}a-mango"><path d="M352 696 L432 586" stroke="#facc15" stroke-width="22" stroke-linecap="round"/>'
             f'<path d="M352 696 L372 668" stroke="#475569" stroke-width="12" stroke-linecap="round"/></g>')
    g.append(f'<g id="{P}a-mazo"><path d="M350 640 L470 540" stroke="#a16207" stroke-width="16" stroke-linecap="round"/>'
             f'<rect x="296" y="614" width="110" height="60" rx="18" fill="#1f2937" transform="rotate(-40 351 644)"/></g>')
    g.append(f'<g id="{P}a-golpe" stroke="#f59e0b" stroke-width="6" stroke-linecap="round">'
             f'<line x1="270" y1="690" x2="244" y2="672"/><line x1="432" y1="690" x2="458" y2="672"/><line x1="351" y1="694" x2="351" y2="694"/></g>')
    g.append(f'<g id="{P}a-aire" fill="#fff" stroke="#38bdf8" stroke-width="3">'
             + "".join(f'<circle cx="{266 + dx}" cy="{y}" r="{r}"/>' for dx, y, r in ((0, 690, 7), (8, 664, 9), (-4, 636, 11), (6, 604, 8))) + "</g>")
    g.append(f'<g id="{P}a-ceja"><rect x="440" y="690" width="162" height="38" rx="3" fill="{LOS}" stroke="#dc2626" stroke-width="5"/>'
             f'<path d="M436 690 H428 M436 700 H428" stroke="#dc2626" stroke-width="5"/></g>')
    g.append(f'<g id="{P}a-nivel"><rect x="110" y="664" width="490" height="32" rx="6" fill="#facc15" stroke="#111827" stroke-width="4"/>'
             f'<rect x="320" y="670" width="70" height="20" rx="10" fill="#d9f99d" stroke="#111827" stroke-width="3"/>'
             f'<line x1="345" y1="670" x2="345" y2="690" stroke="#111827" stroke-width="2"/><line x1="365" y1="670" x2="365" y2="690" stroke="#111827" stroke-width="2"/></g>')
    g.append(f'<circle id="{P}a-burbuja" cx="355" cy="680" r="8" fill="#16a34a"/>')
    g.append(f'<circle id="{P}a-burbuja-mal" cx="381" cy="680" r="8" fill="#dc2626"/>')
    g.append(f'<g id="{P}a-canica"><circle cx="160" cy="686" r="14" fill="#2563eb" stroke="#1e3a8a" stroke-width="3"/>'
             f'<path d="M126 680 H96 M126 692 H104" stroke="#1e3a8a" stroke-width="4" stroke-linecap="round"/>'
             f'<path d="M190 676 L250 676 M240 668 L252 676 L240 684" stroke="#2563eb" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    g.append(f'<ellipse id="{P}a-charco" cx="351" cy="699" rx="70" ry="7" fill="#60a5fa" opacity="0.85"/>')
    # ===== 2. PLANTA DEL PISO =====
    g.append(_tarjeta(P, "a-t-planta", "PLANTA DEL PISO"))
    cel = lambda c, r: (115 + c * 131, 545 + r * 131)
    g.append(f'<g id="{P}a-planta"><rect x="110" y="540" width="660" height="398" fill="#a8a29e"/>'
             + "".join(f'<rect x="{cel(c, r)[0]}" y="{cel(c, r)[1]}" width="125" height="125" fill="{LOS}"/>' for c in range(5) for r in range(3)) + "</g>")
    g.append(f'<g id="{P}a-parches">' + "".join(f'<rect x="{cel(c, r)[0]}" y="{cel(c, r)[1]}" width="125" height="125" fill="{col}"/>'
             for (c, r), col in (((1, 0), "#c4a57f"), ((3, 1), "#f5ebe0"), ((0, 2), "#b9a58a"), ((4, 0), "#d6bfa1"), ((2, 2), "#c9b296"))) + "</g>")
    borde = [(c, r) for c in range(5) for r in range(3) if c in (0, 4) or r in (0, 2)]
    g.append(f'<g id="{P}a-cenefa">' + "".join(f'<rect x="{cel(c, r)[0]}" y="{cel(c, r)[1]}" width="125" height="125" fill="#78716c"/>'
             f'<rect x="{cel(c, r)[0] + 20}" y="{cel(c, r)[1] + 20}" width="85" height="85" fill="none" stroke="#a8a29e" stroke-width="4"/>' for c, r in borde) + "</g>")
    g.append(f'<g id="{P}a-tapete">' + "".join(
        f'<rect x="{cel(c, 1)[0]}" y="{cel(c, 1)[1]}" width="125" height="125" fill="#b45309"/>'
        f'<path d="M{cel(c, 1)[0] + 62} {cel(c, 1)[1] + 8} L{cel(c, 1)[0] + 117} {cel(c, 1)[1] + 62} L{cel(c, 1)[0] + 62} {cel(c, 1)[1] + 117} L{cel(c, 1)[0] + 8} {cel(c, 1)[1] + 62}Z" fill="{LOS}"/>'
        for c in (1, 2, 3)) + "</g>")
    g.append(f'<g id="{P}a-closet"><rect x="{cel(4, 0)[0]}" y="545" width="125" height="387" fill="#fde68a" fill-opacity="0.75"/>'
             + "".join(f'<line x1="{cel(4, 0)[0]}" y1="{y}" x2="{cel(4, 0)[0] + 125}" y2="{y + 60}" stroke="#ca8a04" stroke-width="3"/>' for y in range(545, 880, 40))
             + f'<text transform="translate({cel(4, 0)[0] + 70} 740) rotate(-90)" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="#92400e">CLÓSET</text></g>')
    g.append(f'<g id="{P}a-chueco" fill="none" stroke="#dc2626" stroke-width="5">'
             + "".join(f'<rect x="{cel(c, 1)[0] + 16 * (c % 2) - 8}" y="{cel(c, 1)[1] + (10 if c % 2 else -6)}" width="125" height="125"/>' for c in range(5)) + "</g>")
    g.append(f'<g id="{P}a-hilo"><line x1="100" y1="673" x2="780" y2="673" stroke="#dc2626" stroke-width="4"/>'
             f'<circle cx="100" cy="673" r="9" fill="#111827"/><circle cx="780" cy="673" r="9" fill="#111827"/></g>')
    g.append(f'<g id="{P}a-caja"><path d="M560 560 L700 560 L700 660 L560 660Z" fill="#d97706" stroke="#78350f" stroke-width="5"/>'
             f'<path d="M560 560 L590 530 L730 530 L700 560 M700 660 L730 630 L730 530" fill="#f59e0b" stroke="#78350f" stroke-width="5"/>'
             f'<text x="630" y="625" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#fff">5 %</text></g>')
    g.append(f'<g id="{P}a-lotes">' + "".join(
        f'<rect x="{x}" y="600" width="150" height="120" rx="8" fill="{col}" stroke="#78350f" stroke-width="5"/>'
        f'<rect x="{x + 20}" y="620" width="110" height="36" rx="6" fill="#fff"/>'
        f'<text x="{x + 75}" y="647" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" fill="#111827">{t}</text>'
        for x, col, t in ((170, "#d6bfa1", "LOTE A"), (360, "#b9a58a", "LOTE B"))) + "</g>")
    # ===== 3. CORTE DE LA ENTRADA =====
    g.append(_tarjeta(P, "a-t-entrada", "CORTE DE LA ENTRADA"))
    g.append(f'<g id="{P}a-entrada"><rect x="92" y="700" width="300" height="240" fill="#a8a29e"/>'
             f'<rect x="92" y="688" width="300" height="12" fill="{LOS}"/>'
             f'<rect x="360" y="520" width="34" height="168" fill="#92400e"/><rect x="92" y="520" width="268" height="168" fill="#f5efe6"/>'
             f'<text x="226" y="610" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="#78716c">CASA</text>'
             f'<text x="600" y="560" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="#0369a1">AFUERA</text></g>')
    g.append(f'<g id="{P}a-entrada-bien"><path d="M392 712 L780 750 L780 940 L392 940Z" fill="#a8a29e"/>'
             f'<path d="M392 712 L780 750" stroke="#57534e" stroke-width="6"/><rect x="392" y="700" width="10" height="12" fill="#dc2626"/></g>')
    g.append(f'<g id="{P}a-entrada-mal"><path d="M392 720 L780 690 L780 940 L392 940Z" fill="#a8a29e"/>'
             f'<path d="M392 720 L780 690" stroke="#57534e" stroke-width="6"/></g>')
    g.append(f'<g id="{P}a-lluvia-e" stroke="#3b82f6" stroke-width="5" stroke-linecap="round">'
             + "".join(f'<line x1="{x}" y1="{y}" x2="{x - 12}" y2="{y + 36}"/>' for x in range(440, 790, 50) for y in (590, 640)) + "</g>")
    g.append(f'<g id="{P}a-flujo-fuera" fill="none" stroke="#2563eb" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="M430 706 L740 736 M722 722 L742 737 L720 750"/></g>')
    g.append(f'<g id="{P}a-flujo-dentro"><path d="M740 680 L420 706 M436 694 L416 707 L438 718" fill="none" stroke="#2563eb" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<ellipse cx="270" cy="686" rx="110" ry="9" fill="#60a5fa"/></g>')
    g.append(f'<g id="{P}a-escalon" stroke="#dc2626" stroke-width="5" fill="none"><path d="M410 688 H440 M410 712 H440 M425 688 V712"/></g>')
    # ===== 4. MURO EN ALZADO (aplanado) =====
    g.append(_tarjeta(P, "a-t-muro", "MURO: APLANADO"))
    blk = "".join(f'<rect x="{x + (0 if (y // 50) % 2 else -40)}" y="{y}" width="78" height="46" fill="#9ca3af" stroke="#6b7280" stroke-width="3"/>'
                  for y in range(516, 940, 50) for x in range(92, 800, 80))
    g.append(f'<g id="{P}a-muro"><clipPath id="{P}a-clip"><rect x="92" y="516" width="688" height="424"/></clipPath><g clip-path="url(#{P}a-clip)">{blk}</g></g>')
    g.append(f'<g id="{P}a-mortero" fill="#cfc8bd" stroke="#a8a29e" stroke-width="3">'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/>' for x, y, rx, ry in
                       ((260, 600, 90, 50), (420, 640, 110, 60), (580, 590, 90, 55), (300, 760, 120, 70), (520, 780, 120, 75), (400, 880, 140, 50), (620, 870, 70, 60))) + "</g>")
    g.append(f'<rect id="{P}a-plano" x="170" y="516" width="530" height="424" fill="#e7e5e4"/>')
    g.append(f'<g id="{P}a-ondas" fill="none" stroke="#78716c" stroke-width="4" opacity="0.8">'
             + "".join(f'<path d="M180 {y} q65 -18 130 0 t130 0 t130 0 t120 0"/>' for y in range(560, 930, 60)) + "</g>")
    g.append(f'<g id="{P}a-maestras" fill="#d6d3d1" stroke="#57534e" stroke-width="4"><rect x="140" y="516" width="30" height="424"/><rect x="700" y="516" width="30" height="424"/></g>')
    g.append(f'<g id="{P}a-reventon" stroke="#dc2626" stroke-width="3"><line x1="155" y1="560" x2="715" y2="560"/><line x1="155" y1="900" x2="715" y2="900"/>'
             f'<circle cx="155" cy="560" r="7" fill="#111827"/><circle cx="715" cy="560" r="7" fill="#111827"/><circle cx="155" cy="900" r="7" fill="#111827"/><circle cx="715" cy="900" r="7" fill="#111827"/></g>')
    g.append(f'<g id="{P}a-regla"><rect x="120" y="700" width="630" height="24" rx="4" fill="#cbd5e1" stroke="#475569" stroke-width="4"/>'
             f'<rect x="126" y="704" width="618" height="5" fill="#fff"/></g>')
    g.append(f'<g id="{P}a-sobrante" fill="#cfc8bd" stroke="#a8a29e" stroke-width="3"><ellipse cx="300" cy="742" rx="24" ry="12"/><ellipse cx="470" cy="760" rx="30" ry="14"/>'
             f'<ellipse cx="600" cy="748" rx="20" ry="10"/><path d="M300 760 v26 M470 780 v30 M600 764 v24" stroke="#a8a29e" stroke-dasharray="6 6"/></g>')
    g.append(f'<ellipse id="{P}a-hueco" cx="430" cy="820" rx="90" ry="45" fill="#78716c" opacity="0.55"/>')
    g.append(f'<g id="{P}a-luz"><path d="M100 520 l60 -10 l-10 40z" fill="#facc15" stroke="#111827" stroke-width="3"/>'
             f'<g stroke="#fde047" stroke-width="6" opacity="0.9">' + "".join(f'<line x1="150" y1="530" x2="780" y2="{y}"/>' for y in (600, 700, 800, 900)) + "</g></g>")
    g.append(f'<g id="{P}a-plomada"><line x1="660" y1="516" x2="660" y2="890" stroke="#111827" stroke-width="3"/>'
             f'<path d="M648 890 h24 l-12 34z" fill="#dc2626" stroke="#111827" stroke-width="3"/></g>')
    g.append("</g>")
    return "".join(g)


# ----------------------------------------------------------------------
# FRENTE (lote 10): fachada de casa en alzado, x 70–800, y 520–1000. Muro de acento x 560–800 (ACX0..ACX1).
# Ids x-*: acabados del acento (madera, piedra, panel, rayado, porcelanato, micro), noche + spots, pérgola, sombras, sol.
# ----------------------------------------------------------------------
ACX0, ACX1, FY0, FY1 = 560, 800, 540, 1000


def frente_svg(P, cfg):
    g = [f'<g id="{P}frente">']
    g.append(f'<defs><clipPath id="{P}x-clip"><rect x="{ACX0}" y="{FY0}" width="{ACX1 - ACX0}" height="{FY1 - FY0}"/></clipPath>'
             f'<clipPath id="{P}x-clipf"><rect x="70" y="{FY0}" width="730" height="{FY1 - FY0}"/></clipPath>'
             f'<linearGradient id="{P}x-cono" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fef08a" stop-opacity="0.95"/>'
             f'<stop offset="1" stop-color="#fef08a" stop-opacity="0"/></linearGradient>'
             f'<linearGradient id="{P}x-conod" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fef08a" stop-opacity="0.9"/>'
             f'<stop offset="1" stop-color="#fef08a" stop-opacity="0"/></linearGradient>'
             f'<radialGradient id="{P}x-glare"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="0.5" stop-color="#fef9c3" stop-opacity="0.7"/>'
             f'<stop offset="1" stop-color="#fef9c3" stop-opacity="0"/></radialGradient></defs>')
    g.append(f'<g id="{P}x-noche"><rect width="1080" height="1920" fill="#0f172a" opacity="0.82"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>' for x, y in ((120, 160), (300, 260), (480, 120), (700, 220), (860, 140), (980, 300), (220, 420)))
             + '<circle cx="900" cy="230" r="55" fill="#e2e8f0"/><circle cx="925" cy="215" r="50" fill="#0f172a" opacity="0.9"/></g>')
    # casa base
    g.append(f'<g id="{P}x-casa"><rect x="70" y="{FY0}" width="730" height="{FY1 - FY0}" fill="#f5efe6" stroke="#a8a29e" stroke-width="5"/>'
             f'<rect x="56" y="520" width="758" height="22" fill="#d6d3d1" stroke="#a8a29e" stroke-width="3"/>'
             f'<rect x="{ACX0}" y="{FY0}" width="{ACX1 - ACX0}" height="{FY1 - FY0}" fill="#e7e5e4" stroke="#a8a29e" stroke-width="4"/></g>')
    g.append(f'<g id="{P}x-micro" clip-path="url(#{P}x-clipf)"><rect x="70" y="{FY0}" width="730" height="{FY1 - FY0}" fill="#a8a29e"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="0.35"/>' for x, y, rx, ry, c in
                       ((160, 600, 120, 50, "#d6d3d1"), (420, 700, 160, 60, "#78716c"), (650, 620, 140, 70, "#e7e5e4"), (300, 880, 180, 60, "#d6d3d1"),
                        (620, 900, 150, 50, "#78716c"), (520, 560, 90, 30, "#57534e"), (120, 960, 80, 40, "#78716c"), (740, 760, 90, 80, "#d6d3d1")))
             + "</g>")
    # acabados del muro de acento
    tab = ["#a16207", "#92400e", "#b45309", "#854d0e"]
    g.append(f'<g id="{P}x-madera" clip-path="url(#{P}x-clip)">' + "".join(
        f'<rect x="{x}" y="{FY0}" width="22" height="{FY1 - FY0}" fill="{tab[i % 4]}"/><rect x="{x + 22}" y="{FY0}" width="6" height="{FY1 - FY0}" fill="#451a03"/>'
        + "".join(f'<path d="M{x + 5} {y} q6 20 0 40" stroke="#713f12" stroke-width="2" fill="none" opacity="0.6"/>' for y in range(FY0 + 30 + 37 * i % 90, FY1, 130))
        for i, x in enumerate(range(ACX0, ACX1, 28))) + "</g>")
    tonos = ["#a8a29e", "#d6d3d1", "#c7b8a3", "#b6a58e", "#8b8178"]
    piedras = []
    k = 0
    for yb in range(FY1, FY0, -46):
        x = ACX0 - (20 if k % 2 else 0)
        while x < ACX1:
            w = 50 + (k * 13 + x) % 34
            piedras.append(f'<rect x="{x + 3}" y="{yb - 43}" width="{w - 6}" height="40" rx="12" fill="{tonos[(k + x // 7) % 5]}" stroke="#57534e" stroke-width="3"/>')
            x += w
        k += 1
    g.append(f'<g id="{P}x-piedra" clip-path="url(#{P}x-clip)"><rect x="{ACX0}" y="{FY0}" width="{ACX1 - ACX0}" height="{FY1 - FY0}" fill="#57534e"/>{"".join(piedras)}</g>')
    g.append(f'<g id="{P}x-panel" clip-path="url(#{P}x-clip)"><rect x="{ACX0}" y="{FY0}" width="{ACX1 - ACX0}" height="{FY1 - FY0}" fill="#78716c"/>' + "".join(
        f'<rect x="{ACX0 + c * 80 + (40 if r % 2 else 0) - 40}" y="{FY0 + r * 34}" width="78" height="32" fill="{tonos[(r + c) % 5]}"/>'
        for r in range(14) for c in range(5)) + "</g>")
    g.append(f'<g id="{P}x-rayado" clip-path="url(#{P}x-clip)"><rect x="{ACX0}" y="{FY0}" width="{ACX1 - ACX0}" height="{FY1 - FY0}" fill="#d6c7a8"/>' + "".join(
        f'<path d="M{ACX0} {y} q60 -8 120 0 t120 0" stroke="#a8946f" stroke-width="5" fill="none"/>' for y in range(FY0 + 14, FY1, 18)) + "</g>")
    g.append(f'<g id="{P}x-porcel" clip-path="url(#{P}x-clip)"><rect x="{ACX0}" y="{FY0}" width="{ACX1 - ACX0}" height="{FY1 - FY0}" fill="#44403c"/>' + "".join(
        f'<rect x="{ACX0 + 4 + c * 118}" y="{FY0 + 4 + r * 152}" width="114" height="148" fill="#57534e"/>'
        f'<path d="M{ACX0 + 10 + c * 118} {FY0 + 40 + r * 152} q40 30 100 10 M{ACX0 + 10 + c * 118} {FY0 + 100 + r * 152} q50 -20 100 15" stroke="#a8a29e" stroke-width="2" fill="none"/>'
        for r in range(3) for c in range(2)) + "</g>")
    # puerta y ventana (encima de los acabados generales)
    g.append(f'<g id="{P}x-vanos"><rect x="140" y="790" width="120" height="210" rx="6" fill="#78350f"/><circle cx="244" cy="900" r="7" fill="#fde68a"/>'
             f'<rect x="330" y="640" width="170" height="130" fill="#7dd3fc" stroke="#44403c" stroke-width="7"/>'
             f'<line x1="415" y1="640" x2="415" y2="770" stroke="#44403c" stroke-width="5"/></g>')
    g.append(f'<g id="{P}x-marco"><rect x="306" y="616" width="218" height="178" fill="none" stroke="#292524" stroke-width="22"/>'
             f'<path d="M524 616 l18 18 v178 h-218 l-18 -18" fill="#0c0a09" opacity="0.35"/></g>')
    # capas del microcemento (corte escalonado en el acento)
    capas = [("PRIMER", "#fde68a"), ("MALLA + BASE", "#d6d3d1"), ("MICRO FINO", "#a8a29e"), ("SELLADOR", "#60a5fa")]
    g.append(f'<g id="{P}x-capas">' + "".join(
        f'<rect x="{ACX0 + i * 40}" y="{FY0 + 60 + i * 100}" width="{ACX1 - ACX0 - i * 40}" height="{FY1 - FY0 - 60 - i * 100}" fill="{c}" stroke="#44403c" stroke-width="3"'
        f'{" opacity=\"0.75\"" if i == 3 else ""}/>'
        f'<text x="{ACX0 + 8 + i * 40}" y="{FY0 + 92 + i * 100}" font-family="Montserrat" font-weight="900" font-size="20" fill="#1c1917">{t}</text>'
        for i, (t, c) in enumerate(capas))
        + "".join(f'<line x1="{ACX0 + 40}" y1="{y}" x2="{ACX1}" y2="{y + 30}" stroke="#475569" stroke-width="2"/>' for y in range(FY0 + 170, FY0 + 240, 22)) + "</g>")
    g.append(f'<g id="{P}x-grietas" fill="none" stroke="#1c1917" stroke-width="4" stroke-linecap="round">'
             f'<path d="M180 560 l18 40 l-12 30 l22 44 l-8 30"/><path d="M640 700 l-20 36 l14 28 l-24 50"/><path d="M520 940 l30 -26 l10 -34"/></g>')
    g.append(f'<g id="{P}x-gotas" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2">' + "".join(
        f'<path d="M{x} {y} q-9 14 0 20 q9 -6 0 -20z"/>' for x, y in ((120, 600), (220, 680), (300, 820), (450, 600), (560, 740), (700, 640), (760, 880), (620, 940))) + "</g>")
    g.append(f'<g id="{P}x-lluvia" stroke="#3b82f6" stroke-width="5" stroke-linecap="round">' + "".join(
        f'<line x1="{x}" y1="{y}" x2="{x - 14}" y2="{y + 40}"/>' for x in range(110, 820, 60) for y in (380, 450)) + "</g>")
    # sol y calor
    g.append(f'<g id="{P}x-sol" stroke="#facc15" stroke-width="10" stroke-linecap="round" opacity="0.9">'
             + "".join(f'<line x1="{860 - i * 30}" y1="{470 + i * 8}" x2="{530 - i * 60}" y2="{690 + i * 22}"/>' for i in range(4)) + "</g>")
    g.append(f'<g id="{P}x-calor" fill="none" stroke="#ef4444" stroke-width="5" stroke-linecap="round">' + "".join(
        f'<path d="M{x} 760 q12 -16 0 -32 q-12 -16 0 -32"/>' for x in (360, 415, 470)) + "</g>")
    # pérgola (alzado) y sus sombras
    g.append(f'<g id="{P}x-sombras" clip-path="url(#{P}x-clipf)"><g fill="#1c1917" opacity="0.28">' + "".join(
        f'<path d="M{x} 640 l40 0 l-90 360 l-40 0z"/>' for x in range(110, 620, 70)) + "</g></g>")
    g.append(f'<g id="{P}x-pergola"><rect x="96" y="600" width="18" height="400" fill="#78350f"/><rect x="510" y="600" width="18" height="400" fill="#78350f"/>'
             f'<rect x="80" y="596" width="470" height="26" fill="#92400e" stroke="#451a03" stroke-width="3"/>'
             + "".join(f'<rect x="{x}" y="578" width="16" height="22" fill="#a16207" stroke="#451a03" stroke-width="2"/>' for x in range(90, 545, 35)) + "</g>")
    g.append(f'<g id="{P}x-volumen"><path d="M550 596 l40 -40 h-470 l-40 40z" fill="#b45309" stroke="#451a03" stroke-width="3"/>'
             f'<path d="M550 622 l40 -40 v-26 l-40 40z" fill="#78350f"/></g>')
    # noche: oscurecer la fachada, luces bien y mal
    g.append(f'<g id="{P}x-noche-f"><rect x="56" y="520" width="758" height="480" fill="#0f172a" opacity="0.62"/></g>')
    g.append(f'<g id="{P}x-spots-bien">'
             + "".join(f'<path d="M{x} 996 l-44 -300 h88z" fill="url(#{P}x-cono)"/><rect x="{x - 12}" y="986" width="24" height="14" rx="3" fill="#111827"/>' for x in (600, 680, 760))
             + f'<path d="M200 760 l-70 230 h140z" fill="url(#{P}x-conod)"/><rect x="186" y="748" width="28" height="14" rx="3" fill="#111827"/>'
             + f'<path d="M415 610 l-90 25 v0 l90 0 l90 0z" fill="#fef08a" opacity="0.5"/><rect x="330" y="640" width="170" height="130" fill="#fde68a" opacity="0.55"/>'
             + "</g>")
    g.append(f'<g id="{P}x-spots-mal"><circle cx="430" cy="580" r="125" fill="url(#{P}x-glare)"/><rect x="410" y="545" width="40" height="22" rx="4" fill="#111827"/>'
             + "".join(f'<line x1="430" y1="556" x2="{430 + dx}" y2="{556 + dy}" stroke="#fff" stroke-width="5" opacity="0.9"/>' for dx, dy in ((-120, -40), (120, -40), (-90, -100), (90, -100), (0, -130)))
             + "</g>")
    g.append(f'<g id="{P}x-oscuro"><g fill="#020617" opacity="0.7"><rect x="560" y="700" width="240" height="300"/><rect x="70" y="760" width="180" height="240"/></g></g>')
    g.append(f'<g id="{P}x-cable"><path d="M800 700 q-60 40 -120 10 t-120 30 t-100 -40" stroke="#111827" stroke-width="6" fill="none"/>'
             f'<rect x="470" y="690" width="40" height="26" fill="#f97316" stroke="#111827" stroke-width="3"/></g>')
    g.append(f'<g id="{P}x-peso"><path d="M680 600 v120 m-30 -40 l30 40 l30 -40" stroke="#dc2626" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<rect x="620" y="540" width="120" height="50" rx="10" fill="#dc2626"/><text x="680" y="575" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="#fff">PESO</text></g>')
    g.append("</g>")
    return "".join(g)
