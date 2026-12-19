"""Etapa de construcción: episode.json + voz/ -> proyecto HyperFrames en <ep>/proyecto.

Uso: python build.py <carpeta_episodio>
"""
import json
import math
import os
import re
import shutil
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mundos  # noqa: E402
import croquis
import escena2d  # noqa: E402

PIPE = os.path.dirname(os.path.abspath(__file__))
LIB_JS = open(os.path.join(PIPE, "lib", "block.js"), encoding="utf-8").read()
RB_JS = open(os.path.join(PIPE, "lib", "blocky_roblox.js"), encoding="utf-8").read()     # Blocky Constructor (D-0027)
TITERE_DIR = "ASSETS/characters/CHR-001_blocky-constructor/titere/v1"
EXPRESIONES = ("alegre", "confiado", "sorprendido", "pensativo", "determinado", "triste", "enfadado", "feliz")
SUBS_TOP = None       # el episodio puede subir los subtítulos (el presentador Roblox ocupa la parte baja)
GHOST = os.environ.get("BLOCKY_LIB") or os.path.join(os.path.expanduser("~"), ".claude", "skills", "ghost-editor", "library")
W, H, FPS = 1080, 1920, 30
SUELO = 1000          # línea de suelo de los mundos exteriores
LEAD, COLA, COLA_FINAL = 0.15, 0.3, 1.6
C11, C11_COLA_VOZ = False, 0.22   # Fórmula C1.1 (eventos): ep["c11"] activa voz recortada, pausas cortas y mezcla con ducking
MARCA_DEF = os.path.join(PIPE, "marca", "kuxmal-marca.png")   # marca de agua por defecto (todos los videos)
MARCA_POS = {"x": 48, "y": 178, "ancho": 250, "opacidad": 0.8}
# Formato horizontal (YouTube largo): la escena vertical se ve en una ventana de 1080×1080 (franja y=HZ_Y0…HZ_Y0+1080)
# a la izquierda, y a la derecha un panel de 840 px con serie, capítulo, lista de capítulos y subtítulos.
HZ_W, HZ_H, HZ_Y0 = 1920, 1080, 150
HZ = False
VIRAL = None          # formato Blocky Viral (D-0029): ritmo automático, barra de progreso, publicación por plataforma
CTA_ESTILO = {"guardar": ("#facc15", "#111827", "GUÁRDALO"), "compartir": ("#22c55e", "#ffffff", "MÁNDASELO"),
              "comentar": ("#3b82f6", "#ffffff", "COMENTA")}

SFX_AUTO = {
    "detalle": [("whoosh-cine", 0.35, 0.0), ("pop-1", 0.35, 0.35)],
    "pulgar_arriba": [("reaction-cartoon-pop", 0.35, 0.0)],
    "senalar": [("click-1", 0.3, 0.15)],
    "pensar": [("huh-voice", 0.25, 0.0)],
    "asustado": [("reaction-gasp", 0.3, 0.0)],
    "negar": [("error-beep", 0.3, 0.05)],
    "zoom_blocky": [("whoosh-2", 0.3, 0.0)],
    "sacudir": [("impact-1", 0.45, 0.0)],
    "entrar": [("whoosh-3", 0.3, 0.0)],
    "saltar": [("reaction-boing", 0.3, 0.0)],
    "celebrar": [("tada", 0.35, 0.0)],
    "grieta": [("whip-crack", 0.55, 0.0)],
    "sismo": [("cinematic-rumble-riser", 0.75, -0.2), ("deep-boom", 0.6, 0.15)],
    "derrumbe": [("glass-break", 0.35, 0.1)],
    "tache": [("error-beep", 0.4, 0.0)],
    "palomita": [("ding-1", 0.45, 0.0)],
    "etiqueta": [("pop-1", 0.35, 0.0)],
    "mostrar": [("pop-3", 0.3, 0.0)],
    "rayos_x": [("tech-digital-whoosh", 0.35, -0.05)],
    "cota": [("whoosh-cine", 0.25, 0.0)],
    # acciones físicas (C1.1)
    "empujar": [("impact-1", 0.3, 0.2), ("oof-voice", 0.25, 0.25)],
    "sostener": [("oof-voice", 0.3, 0.15)],
    "cargar": [("oof-voice", 0.3, 0.15)],
    "pintar": [("wood-sanding", 0.3, 0.0)],
    "martillar": [("metal-clang", 0.3, 0.28), ("metal-clang", 0.25, 0.64)],
    "raspar": [("wood-plane", 0.35, 0.1)],
    "palear": [("wood-hit", 0.3, 0.15), ("wood-hit", 0.25, 0.65)],
    "medir": [("cartoon-zip", 0.35, 0.25)],
    "mojarse": [("swell-short", 0.25, 0.0), ("reaction-gasp", 0.25, 0.1)],
    "caerse": [("reaction-slide-whistle", 0.3, 0.0), ("impact-2", 0.35, 0.32)],
    "colocar": [("wood-hit", 0.35, 0.25)],
}


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ]", "", w)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ======================================================================
# Blocky (rig)
# ======================================================================
def rig_svg(P, cfg):
    e = cfg.get("escala", 0.8)
    left, top = cfg["x"] - 300 * e, cfg["y"] - 556 * e
    return f"""
    <svg id="{P}rig" class="rig" viewBox="0 0 600 700" style="position:absolute;left:{left:.1f}px;top:{top:.1f}px;width:{600*e:.1f}px;height:{700*e:.1f}px;overflow:visible;z-index:3">
      <ellipse cx="300" cy="556" rx="170" ry="18" fill="#000" opacity="0.18"/>
      <g id="{P}pos"><g id="{P}bob"><g id="{P}squash"><g id="{P}tilt"><g id="{P}breath">
        <g id="{P}legL"><rect x="205" y="465" width="26" height="70" fill="#4b5563"/><ellipse cx="214" cy="542" rx="34" ry="14" fill="#78350f"/></g>
        <g id="{P}legR"><rect x="369" y="465" width="26" height="70" fill="#4b5563"/><ellipse cx="386" cy="542" rx="34" ry="14" fill="#78350f"/></g>
        <g id="{P}armL"><path d="M136 300 Q96 342 90 402" stroke="#4b5563" stroke-width="24" fill="none" stroke-linecap="round"/>
          <circle cx="89" cy="410" r="21" fill="#f8fafc" stroke="#d1d5db" stroke-width="3"/></g>
        <g id="{P}armR"><path d="M464 300 Q504 342 510 402" stroke="#4b5563" stroke-width="24" fill="none" stroke-linecap="round"/>
          <g id="{P}t_brocha" opacity="0"><rect x="505" y="398" width="12" height="74" rx="4" fill="#92400e"/><rect x="495" y="470" width="32" height="12" fill="#9ca3af"/>
            <path d="M495 482 h32 l-3 34 h-26 Z" fill="#f1f5f9" stroke="#111827" stroke-width="3"/></g>
          <g id="{P}t_martillo" opacity="0"><rect x="505" y="396" width="12" height="104" rx="4" fill="#92400e"/>
            <rect x="476" y="494" width="70" height="28" rx="5" fill="#374151" stroke="#111827" stroke-width="3"/></g>
          <g id="{P}t_pala" opacity="0"><rect x="506" y="392" width="10" height="128" rx="4" fill="#92400e"/>
            <path d="M488 518 h46 l-6 50 l-17 18 l-17 -18 Z" fill="#9ca3af" stroke="#111827" stroke-width="3"/></g>
          <g id="{P}t_espatula" opacity="0"><rect x="505" y="398" width="12" height="50" rx="4" fill="#1f2937"/>
            <path d="M494 446 h34 l4 40 h-42 Z" fill="#e5e7eb" stroke="#111827" stroke-width="3"/></g>
          <g id="{P}t_cinta" opacity="0"><rect id="{P}t_cinta_l" x="503" y="428" width="16" height="300" fill="#facc15" stroke="#111827" stroke-width="2" transform="scale(1 0)"/>
            <rect x="488" y="392" width="46" height="40" rx="8" fill="#facc15" stroke="#111827" stroke-width="4"/></g>
          <circle id="{P}handR" cx="511" cy="410" r="21" fill="#f8fafc" stroke="#d1d5db" stroke-width="3"/></g>
        <rect x="130" y="200" width="340" height="270" rx="18" fill="#a8a29e" stroke="#78716c" stroke-width="8"/>
        <rect x="162" y="378" width="110" height="70" rx="8" fill="#78716c"/>
        <rect x="328" y="378" width="110" height="70" rx="8" fill="#78716c"/>
        <g fill="#8f8a85" opacity="0.6"><circle cx="180" cy="230" r="5"/><circle cx="420" cy="350" r="4"/><circle cx="300" cy="420" r="4"/></g>
        <g id="{P}eyes"><ellipse cx="240" cy="270" rx="30" ry="34" fill="#fff"/><ellipse cx="360" cy="270" rx="30" ry="34" fill="#fff"/>
          <g id="{P}pupils"><circle cx="244" cy="276" r="14" fill="#1f2937"/><circle cx="364" cy="276" r="14" fill="#1f2937"/>
            <circle cx="249" cy="270" r="4" fill="#fff"/><circle cx="369" cy="270" r="4" fill="#fff"/></g></g>
        <rect id="{P}browL" x="210" y="222" width="56" height="10" rx="5" fill="#44403c"/>
        <rect id="{P}browR" x="334" y="222" width="56" height="10" rx="5" fill="#44403c"/>
        <path id="{P}mouth" d="M262 330 Q300 346 338 330 Q300 352 262 330Z" fill="#3f1d1d" stroke="#3f1d1d" stroke-width="4" stroke-linejoin="round"/>
        <g id="{P}helmet"><path d="M146 206 Q150 120 300 116 Q450 120 454 206 Z" fill="#f97316"/>
          <rect x="128" y="196" width="344" height="22" rx="11" fill="#ea580c"/><rect x="290" y="118" width="20" height="82" rx="6" fill="#ea580c"/></g>
      </g></g></g></g></g>
      <g id="{P}gotas_b" opacity="0" fill="#38bdf8" stroke="#0369a1" stroke-width="3">
        <path d="M200 40 q-10 18 0 26 q10 -8 0 -26Z"/><path d="M300 0 q-10 18 0 26 q10 -8 0 -26Z"/><path d="M400 50 q-10 18 0 26 q10 -8 0 -26Z"/>
        <path d="M250 100 q-10 18 0 26 q10 -8 0 -26Z"/><path d="M360 120 q-10 18 0 26 q10 -8 0 -26Z"/></g>
    </svg>"""


# ======================================================================
# Fondos
# ======================================================================
def cielo_suelo(P):
    return f"""
      <defs><linearGradient id="{P}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93c5fd"/><stop offset="1" stop-color="#e0f2fe"/></linearGradient></defs>
      <rect width="{W}" height="{SUELO}" fill="url(#{P}sky)"/>
      <circle cx="900" cy="230" r="70" fill="#fde68a"/>
      <g fill="#fff" opacity="0.9"><ellipse cx="200" cy="200" rx="90" ry="34"/><ellipse cx="260" cy="180" rx="60" ry="30"/><ellipse cx="640" cy="150" rx="70" ry="26"/></g>
      <rect y="{SUELO}" width="{W}" height="{H-SUELO}" fill="#a68a64"/>
      <rect y="{SUELO}" width="{W}" height="18" fill="#8b7355"/>"""


def plano_fondo(P):
    lines = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, 60))
    lines += "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, 60))
    return f'<rect width="{W}" height="{H}" fill="#0b2a5b"/><g stroke="#1e4b8f" stroke-width="1.5">{lines}</g>'


# ======================================================================
# Muro de block parametrizable (real + rayos X)
# ======================================================================
def restar(seg, cortes):
    piezas = [seg]
    for a, b in cortes:
        nuevas = []
        for x1, x2 in piezas:
            if b <= x1 or a >= x2:
                nuevas.append((x1, x2))
                continue
            if a > x1:
                nuevas.append((x1, a))
            if b < x2:
                nuevas.append((b, x2))
        piezas = nuevas
    return [p for p in piezas if p[1] - p[0] > 0.02]


def muro_svg(P, cfg, box, solo_xray=False):
    """Devuelve (svg, ids). Ids: <m>-real, <m>-xray, <m>-hiladas, <m>-cast-i, <m>-desplante,
    <m>-cerramiento, <m>-intermedia, <m>-vano-i, <m>-ref-vano-i, <m>-cimiento, <grieta id>, <cota id>."""
    m = cfg.get("id", "m")
    L, A = cfg.get("largo_m", 6.0), cfg.get("alto_m", 2.5)
    x0, yb, bw, bh = box
    s = min(bw / L, bh / A)
    ox = x0 + (bw - L * s) / 2
    X = lambda v: ox + v * s
    Y = lambda v: yb - v * s
    cw, dh = 0.15, 0.2
    cast = cfg.get("castillos", [cw / 2, L - cw / 2])
    dalas = cfg.get("dalas", ["desplante", "cerramiento"])
    vanos = cfg.get("vanos", [])
    ref_v = cfg.get("refuerzo_vanos", True)
    anclaje = cfg.get("anclaje", True)

    bandas = {}
    if "desplante" in dalas:
        bandas["desplante"] = (0, dh)
    if "cerramiento" in dalas:
        bandas["cerramiento"] = (A - dh, A)
    for d in dalas:
        if d.startswith("intermedia"):
            h = float(d.split("@")[1]) if "@" in d else A / 2
            bandas["intermedia"] = (h - dh / 2, h + dh / 2)
    y_lo = bandas.get("desplante", (0, 0))[1]
    y_hi = bandas.get("cerramiento", (A, A))[0]

    # exclusiones (x-intervalos con su rango y)
    excl = [((c - cw / 2, c + cw / 2), (0, A)) for c in cast]
    for v in vanos:
        excl.append(((v["x"], v["x"] + v["ancho"]), (v["piso"], v["piso"] + v["alto"])))
        if ref_v:
            excl.append(((v["x"] - 0.1, v["x"]), (v["piso"], v["piso"] + v["alto"] + 0.15)))
            excl.append(((v["x"] + v["ancho"], v["x"] + v["ancho"] + 0.1), (v["piso"], v["piso"] + v["alto"] + 0.15)))
            excl.append(((v["x"] - 0.1, v["x"] + v["ancho"] + 0.1), (v["piso"] + v["alto"], v["piso"] + v["alto"] + 0.15)))
    for a, b in bandas.values():
        excl.append(((0, L), (a, b)))

    caer = cfg.get("caer", False)
    filas, yy, r = [], y_lo, 0
    while yy < y_hi - 0.01:
        y2 = min(yy + 0.2, y_hi)
        cortes = [xr for xr, (ya, yb2) in excl if ya < y2 - 0.01 and yb2 > yy + 0.01]
        off = 0 if r % 2 == 0 else -0.2
        bl = []
        x = off
        while x < L:
            for a, b in restar((max(x, 0), min(x + 0.4, L)), cortes):
                cls = ' class="caer"' if caer and yy > A * 0.35 else ""
                bl.append(f'<rect{cls} x="{X(a):.1f}" y="{Y(y2):.1f}" width="{(b-a)*s:.1f}" height="{(y2-yy)*s:.1f}"/>')
            x += 0.4
        filas.append(f'<g class="hilada">{"".join(bl)}</g>')
        yy, r = y2, r + 1

    conc = 'fill="#cfcac2" stroke="#a8a29e" stroke-width="2"'
    real = [f'<g id="{P}{m}-hiladas" data-kind="hiladas" fill="#b8b5ae" stroke="#8f8b83" stroke-width="2.5">{"".join(filas)}</g>']
    for i, c in enumerate(cast):
        real.append(f'<rect id="{P}{m}-cast-{i}" data-kind="vertical" x="{X(c-cw/2):.1f}" y="{Y(A):.1f}" width="{cw*s:.1f}" height="{A*s:.1f}" {conc}/>')
    for k, (a, b) in bandas.items():
        real.append(f'<rect id="{P}{m}-{k}" data-kind="horizontal" x="{X(0):.1f}" y="{Y(b):.1f}" width="{L*s:.1f}" height="{(b-a)*s:.1f}" {conc}/>')
    for i, v in enumerate(vanos):
        vx, vy, vw, vh = X(v["x"]), Y(v["piso"] + v["alto"]), v["ancho"] * s, v["alto"] * s
        if ref_v:
            real.append(f'<g id="{P}{m}-ref-vano-{i}" {conc}><rect x="{X(v["x"]-0.1):.1f}" y="{Y(v["piso"]+v["alto"]+0.15):.1f}" width="{(v["ancho"]+0.2)*s:.1f}" height="{0.15*s:.1f}"/>'
                        f'<rect x="{X(v["x"]-0.1):.1f}" y="{vy:.1f}" width="{0.1*s:.1f}" height="{vh:.1f}"/><rect x="{X(v["x"]+v["ancho"]):.1f}" y="{vy:.1f}" width="{0.1*s:.1f}" height="{vh:.1f}"/></g>')
        real.append(f'<g id="{P}{m}-vano-{i}"><rect x="{vx:.1f}" y="{vy:.1f}" width="{vw:.1f}" height="{vh:.1f}" fill="#7dd3fc" stroke="#475569" stroke-width="5"/>'
                    f'<line x1="{vx+vw/2:.1f}" y1="{vy:.1f}" x2="{vx+vw/2:.1f}" y2="{vy+vh:.1f}" stroke="#475569" stroke-width="4"/></g>')

    # ---- rayos X ----
    red = 'stroke="#ef4444" stroke-width="4"'
    est = 'stroke="#fca5a5" stroke-width="2"'
    xr = [f'<rect x="{X(0)-14:.1f}" y="{Y(A)-14:.1f}" width="{L*s+28:.1f}" height="{(A+0.8)*s+28:.1f}" rx="10" fill="#0b2a5b" opacity="0.92"/>']
    xr.append(f'<rect x="{X(0):.1f}" y="{Y(A):.1f}" width="{L*s:.1f}" height="{A*s:.1f}" fill="none" stroke="#93c5fd" stroke-width="3"/>')
    xr.append(f'<g stroke="#93c5fd" stroke-width="1.2" opacity="0.45">' +
              "".join(f'<line x1="{X(0):.1f}" y1="{Y(v):.1f}" x2="{X(L):.1f}" y2="{Y(v):.1f}"/>' for v in [i * 0.2 for i in range(1, int(A / 0.2))]) + "</g>")
    # cimiento (zapata corrida)
    xr.append(f'<g id="{P}{m}-cimiento"><path d="M{X(-0.1):.1f} {Y(0):.1f} L{X(L+0.1):.1f} {Y(0):.1f} L{X(L+0.25):.1f} {Y(-0.6):.1f} L{X(-0.25):.1f} {Y(-0.6):.1f}Z" fill="#334155" stroke="#93c5fd" stroke-width="2.5"/>'
              f'<text x="{X(L/2):.1f}" y="{Y(-0.38):.1f}" fill="#bfdbfe" font-family="Montserrat" font-weight="700" font-size="{max(30, s*0.16):.0f}" text-anchor="middle">CIMENTACIÓN</text></g>')
    for i, c in enumerate(cast):
        a1, a2 = X(c - cw / 2 + 0.035), X(c + cw / 2 - 0.035)
        base = Y(-0.45) if anclaje else Y(0)
        g = [f'<rect x="{X(c-cw/2):.1f}" y="{Y(A):.1f}" width="{cw*s:.1f}" height="{A*s:.1f}" fill="#64748b" opacity="0.55"/>']
        g.append(f'<line x1="{a1:.1f}" y1="{Y(A-0.03):.1f}" x2="{a1:.1f}" y2="{base:.1f}" {red}/><line x1="{a2:.1f}" y1="{Y(A-0.03):.1f}" x2="{a2:.1f}" y2="{base:.1f}" {red}/>')
        if anclaje:
            g.append(f'<line x1="{a1:.1f}" y1="{base:.1f}" x2="{a1-0.15*s:.1f}" y2="{base:.1f}" {red}/><line x1="{a2:.1f}" y1="{base:.1f}" x2="{a2+0.15*s:.1f}" y2="{base:.1f}" {red}/>')
        g.append("".join(f'<line x1="{a1:.1f}" y1="{Y(v):.1f}" x2="{a2:.1f}" y2="{Y(v):.1f}" {est}/>' for v in [0.1 + k * 0.2 for k in range(int(A / 0.2))]))
        xr.append(f'<g id="{P}{m}-xcast-{i}">{"".join(g)}</g>')
    for k, (a, b) in bandas.items():
        r1, r2 = Y(a + 0.04), Y(b - 0.04)
        g = f'<rect x="{X(0):.1f}" y="{Y(b):.1f}" width="{L*s:.1f}" height="{(b-a)*s:.1f}" fill="#64748b" opacity="0.55"/>'
        g += f'<line x1="{X(0.02):.1f}" y1="{r1:.1f}" x2="{X(L-0.02):.1f}" y2="{r1:.1f}" {red}/><line x1="{X(0.02):.1f}" y1="{r2:.1f}" x2="{X(L-0.02):.1f}" y2="{r2:.1f}" {red}/>'
        g += "".join(f'<line x1="{X(v):.1f}" y1="{r1:.1f}" x2="{X(v):.1f}" y2="{r2:.1f}" {est}/>' for v in [0.1 + k2 * 0.2 for k2 in range(int(L / 0.2))])
        xr.append(f'<g id="{P}{m}-x{k}">{g}</g>')
    for i, v in enumerate(vanos):
        xr.append(f'<rect x="{X(v["x"]):.1f}" y="{Y(v["piso"]+v["alto"]):.1f}" width="{v["ancho"]*s:.1f}" height="{v["alto"]*s:.1f}" fill="#0b2a5b" stroke="#93c5fd" stroke-width="3"/>')

    # ---- grietas (escalonadas por las juntas) ----
    gr = []
    for g in cfg.get("grietas", []):
        (xa, ya), (xb, yb2) = g["desde"], g["hasta"]
        pts, x, y = [(xa, ya)], xa, ya
        n = max(1, int(abs(yb2 - ya) / 0.2))
        dx = (xb - xa) / n
        for k in range(n):
            y = ya + (yb2 - ya) * (k + 1) / n
            pts.append((x, y))
            x += dx
            pts.append((x, y))
        d = "M" + " L".join(f"{X(px):.1f} {Y(py):.1f}" for px, py in pts)
        gr.append(f'<path id="{P}{g["id"]}" d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#27272a" stroke-width="{max(5, s*0.03):.1f}" stroke-linejoin="round"/>')

    # ---- cotas ----
    ct = []
    for c in cfg.get("cotas", []):
        ya_ = Y(c.get("y", A)) - (40 if c.get("arriba", True) else -40)
        x1, x2 = X(c["de"]), X(c["a"])
        ct.append(f'<g id="{P}{c["id"]}" style="opacity:0"><line x1="{x1:.1f}" y1="{ya_:.1f}" x2="{x2:.1f}" y2="{ya_:.1f}" stroke="#dc2626" stroke-width="5"/>'
                  f'<line x1="{x1:.1f}" y1="{ya_-16:.1f}" x2="{x1:.1f}" y2="{ya_+16:.1f}" stroke="#dc2626" stroke-width="5"/><line x1="{x2:.1f}" y1="{ya_-16:.1f}" x2="{x2:.1f}" y2="{ya_+16:.1f}" stroke="#dc2626" stroke-width="5"/>'
                  f'<rect x="{(x1+x2)/2-80:.1f}" y="{ya_-58:.1f}" width="160" height="46" rx="8" fill="#dc2626"/>'
                  f'<text x="{(x1+x2)/2:.1f}" y="{ya_-24:.1f}" fill="#fff" font-family="Montserrat" font-weight="900" font-size="32" text-anchor="middle">{esc(c["texto"])}</text></g>')

    xray_vis = 1 if (cfg.get("xray") or solo_xray) else 0
    real_vis = 0 if solo_xray else (0.18 if cfg.get("xray") else 1)
    svg = (f'<g id="{P}{m}-real" style="opacity:{real_vis}">{"".join(real)}</g>'
           f'<g id="{P}{m}-xray" style="opacity:{xray_vis}">{"".join(xr)}</g>'
           f'{"".join(gr)}{"".join(ct)}')
    return svg


# ======================================================================
# Casa (sueño / sueño cumplido)
# ======================================================================
def casa_svg(P, cfg):
    est = cfg.get("estado", "lista")
    color_amp = "#fde68a" if est != "obra" else "#b8b5ae"
    g = [f'<g id="{P}casa">',
         '<rect x="170" y="760" width="740" height="240" fill="#f2d6a2" stroke="#b08850" stroke-width="5"/>',
         '<rect x="150" y="740" width="780" height="24" fill="#d6d3d1" stroke="#a8a29e" stroke-width="3"/>',
         '<rect x="250" y="840" width="90" height="160" rx="6" fill="#92400e"/><circle cx="325" cy="925" r="6" fill="#fde68a"/>',
         '<rect x="400" y="820" width="130" height="90" fill="#7dd3fc" stroke="#78350f" stroke-width="6"/><line x1="465" y1="820" x2="465" y2="910" stroke="#78350f" stroke-width="5"/>',
         '<rect x="690" y="820" width="130" height="90" fill="#7dd3fc" stroke="#78350f" stroke-width="6"/><line x1="755" y1="820" x2="755" y2="910" stroke="#78350f" stroke-width="5"/>',
         '<rect x="210" y="680" width="70" height="60" rx="10" fill="#1f2937"/><rect x="222" y="668" width="46" height="16" rx="4" fill="#111827"/>',
         f'<g id="{P}ampliacion"><rect x="460" y="560" width="440" height="180" fill="{color_amp}" stroke="#b08850" stroke-width="5"/>',
         '<rect x="440" y="542" width="480" height="22" fill="#d6d3d1" stroke="#a8a29e" stroke-width="3"/>',
         '<rect x="600" y="600" width="150" height="90" fill="#7dd3fc" stroke="#78350f" stroke-width="6"/><line x1="675" y1="600" x2="675" y2="690" stroke="#78350f" stroke-width="5"/></g>',
         '<g fill="#16a34a"><circle cx="880" cy="975" r="30"/><circle cx="910" cy="985" r="22"/><circle cx="195" cy="980" r="24"/></g>']
    if est == "nueva":
        g.append(f'<g id="{P}brillos" fill="#fff">' + "".join(
            f'<path transform="translate({x} {y}) scale({k})" d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5Z"/>'
            for x, y, k in [(470, 545, 1.2), (905, 600, 0.9), (720, 520, 1.0), (450, 690, 0.7)]) + "</g>")
    if cfg.get("grieta"):
        g.append(f'<path id="{P}casa-grieta" d="M600 600 L585 625 L600 650 L572 676 L590 705 L560 738" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#27272a" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path id="{P}casa-grieta2" d="M750 690 L765 708 L752 722 L770 740" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#27272a" stroke-width="5" stroke-linejoin="round"/>')
    if cfg.get("letrero"):
        g.append(f'<g><rect x="606" y="940" width="8" height="60" fill="#78350f"/><rect x="520" y="884" width="180" height="60" rx="8" fill="#fef3c7" stroke="#78350f" stroke-width="4"/>'
                 f'<text x="610" y="925" font-family="Montserrat" font-weight="900" font-size="30" fill="#78350f" text-anchor="middle">{esc(cfg["letrero"])}</text></g>')
    g.append("</g>")
    return "".join(g)

def cochera_svg(P, cfg):
    """Corte lateral: calle a la izquierda, cochera (x 80–520) y casa (x 520–820). Blocky cabe a la derecha.
    cfg: techo lamina|losa|ninguno, pendiente bool, zapatas bool, auto bool, cota_alto, cota_largo."""
    techo, pend = cfg.get("techo", "lamina"), cfg.get("pendiente", True)
    x0, x1 = 80, 520
    yt = (lambda x: 781 - (x - x0) * 25 / (x1 - x0)) if pend else (lambda x: 770)
    c = lambda i: f'{P}c-{i}'
    g = [f'<g id="{P}cochera">']
    # calle, banqueta y lindero
    g.append(f'<rect x="0" y="986" width="{x0}" height="14" fill="#9ca3af"/>'
             f'<line id="{c("lindero")}" x1="{x0}" y1="600" x2="{x0}" y2="1000" stroke="#dc2626" stroke-width="5" stroke-dasharray="16 12"/>')
    # casa existente
    g.append('<g id="' + c("casa") + '"><rect x="520" y="757" width="300" height="243" fill="#f2d6a2" stroke="#b08850" stroke-width="5"/>'
             '<rect x="508" y="737" width="324" height="22" fill="#d6d3d1" stroke="#a8a29e" stroke-width="3"/>'
             '<rect x="620" y="810" width="110" height="85" fill="#7dd3fc" stroke="#78350f" stroke-width="6"/>'
             '<line x1="675" y1="810" x2="675" y2="895" stroke="#78350f" stroke-width="5"/>'
             '<rect x="740" y="676" width="60" height="60" rx="10" fill="#1f2937"/></g>')
    # cuarto futuro (opción losa)
    g.append(f'<g id="{c("futuro")}"><rect x="{x0+6}" y="{yt(x0)-250}" width="{x1-x0-12}" height="215" fill="#fde68a" fill-opacity="0.35" '
             f'stroke="#92400e" stroke-width="5" stroke-dasharray="18 12"/>'
             f'<text x="{(x0+x1)/2}" y="{yt(x0)-130}" font-family="Montserrat" font-weight="900" font-size="34" fill="#92400e" text-anchor="middle">CUARTO FUTURO</text></g>')
    # zapatas y firme
    g.append(f'<rect id="{c("firme")}" x="{x0}" y="1000" width="{x1-x0}" height="12" fill="#d6d3d1"/>')
    for i, cx in enumerate((105, 330), 1):
        g.append(f'<g id="{c("zap" + str(i))}"><rect x="{cx-42}" y="1022" width="84" height="34" fill="#9ca3af" stroke="#4b5563" stroke-width="4"/>'
                 f'<rect x="{cx-16}" y="1000" width="32" height="24" fill="#9ca3af" stroke="#4b5563" stroke-width="4"/></g>')
    g.append(f'<path id="{c("falla")}" d="M105 1000 L120 1016 L110 1030 L135 1046 M105 1000 L88 1018 L96 1032 L70 1050" pathLength="1" '
             f'stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#27272a" stroke-width="6" stroke-linejoin="round"/>')
    # columnas, viga, techo
    for i, cx in enumerate((105, 330), 1):
        top = yt(cx) + 14
        g.append(f'<rect id="{c("col" + str(i))}" data-kind="vertical" x="{cx-10}" y="{top:.1f}" width="20" height="{1000-top:.1f}" fill="#475569" stroke="#1e293b" stroke-width="3"/>')
    g.append(f'<polygon id="{c("viga")}" data-kind="horizontal" points="{x0},{yt(x0):.1f} {x1},{yt(x1):.1f} {x1},{yt(x1)+14:.1f} {x0},{yt(x0)+14:.1f}" fill="#334155"/>')
    if techo == "lamina":
        ond = " ".join(f"{x},{yt(x)-(10 if k % 2 else 2):.1f}" for k, x in enumerate(range(x0 - 20, x1 + 1, 20)))
        g.append(f'<g id="{c("techo")}" data-kind="horizontal"><polygon points="{x0-20},{yt(x0-20):.1f} {ond} {x1},{yt(x1):.1f}" fill="#cbd5e1" stroke="#64748b" stroke-width="4" stroke-linejoin="round"/></g>')
    elif techo == "losa":
        g.append(f'<polygon id="{c("techo")}" data-kind="horizontal" points="{x0-20},{yt(x0-20)-30:.1f} {x1},{yt(x1)-30:.1f} {x1},{yt(x1):.1f} {x0-20},{yt(x0-20):.1f}" fill="#a8a29e" stroke="#57534e" stroke-width="4"/>')
    elif techo == "policarbonato":
        # largueros (cortes de PTR bajo la placa), placa celular translúcida, tornillos, cintas y cara UV
        g.append(f'<g id="{c("largueros")}" fill="#475569" stroke="#1e293b" stroke-width="3">' + "".join(
            f'<rect x="{x - 9}" y="{yt(x) - 18:.1f}" width="18" height="18"/>' for x in range(x0 + 10, x1, 72)) + "</g>")
        g.append(f'<g id="{c("techo")}" data-kind="horizontal"><polygon points="{x0-20},{yt(x0-20)-36:.1f} {x1},{yt(x1)-36:.1f} {x1},{yt(x1)-18:.1f} {x0-20},{yt(x0-20)-18:.1f}" '
                 f'fill="#7dd3fc" fill-opacity="0.75" stroke="#0369a1" stroke-width="4"/>'
                 f'<line x1="{x0-20}" y1="{yt(x0-20)-27:.1f}" x2="{x1}" y2="{yt(x1)-27:.1f}" stroke="#0284c7" stroke-width="2" stroke-dasharray="10 6"/></g>')
        g.append(f'<g id="{c("tornillos")}">' + "".join(
            f'<rect x="{x - 4}" y="{yt(x) - 50:.1f}" width="8" height="34" fill="#334155"/><rect x="{x - 12}" y="{yt(x) - 46:.1f}" width="24" height="8" rx="3" fill="#111827"/>'
            for x in range(x0 + 10, x1, 144)) + "</g>")
        g.append(f'<g id="{c("cinta")}"><rect x="{x1 - 14}" y="{yt(x1) - 40:.1f}" width="14" height="26" fill="#d4d4d8" stroke="#52525b" stroke-width="3"/>'
                 f'<rect x="{x0 - 26}" y="{yt(x0 - 20) - 40:.1f}" width="14" height="26" fill="#fef9c3" stroke="#a16207" stroke-width="3" stroke-dasharray="4 3"/></g>')
        xm = (x0 + x1) / 2
        g.append(f'<g id="{c("uv")}"><circle cx="{xm + 120}" cy="560" r="40" fill="#facc15"/>'
                 f'<path d="M{xm} {yt(xm) - 50:.1f} v-110 m-18 26 l18 -26 l18 26" stroke="#f97316" stroke-width="8" fill="none" stroke-linecap="round"/>'
                 f'<text x="{xm - 30}" y="{yt(xm) - 120:.1f}" font-family="Montserrat" font-weight="900" font-size="40" fill="#f97316" text-anchor="end">UV</text></g>')
        for i, cx in enumerate((105, 330), 1):
            g.append(f'<g id="{c("placa" + str(i))}"><rect x="{cx - 30}" y="992" width="60" height="10" fill="#f97316" stroke="#7c2d12" stroke-width="3"/>'
                     f'<rect x="{cx - 24}" y="1002" width="7" height="40" fill="#7c2d12"/><rect x="{cx + 17}" y="1002" width="7" height="40" fill="#7c2d12"/></g>')
    if cfg.get("mesa"):
        g.append(f'<g id="{c("mesa")}"><rect x="170" y="900" width="200" height="16" rx="6" fill="#b45309"/><rect x="262" y="916" width="16" height="84" fill="#78350f"/>'
                 '<rect x="210" y="994" width="120" height="8" fill="#78350f"/><path d="M140 1000 v-70 h40 v40" stroke="#16a34a" stroke-width="10" fill="none"/>'
                 '<path d="M400 1000 v-70 h-40 v40" stroke="#16a34a" stroke-width="10" fill="none"/>'
                 '<path d="M250 900 q10 -40 -4 -60" stroke="#e5e7eb" stroke-width="6" fill="none"/><rect x="236" y="878" width="24" height="22" rx="4" fill="#ef4444"/></g>')
    # unión con la casa: placa y anclas
    ya = yt(x1)
    g.append(f'<g id="{c("ancla")}"><rect x="508" y="{ya-6:.1f}" width="14" height="44" fill="#f97316" stroke="#7c2d12" stroke-width="3"/>'
             f'<circle cx="515" cy="{ya+4:.1f}" r="4" fill="#7c2d12"/><circle cx="515" cy="{ya+28:.1f}" r="4" fill="#7c2d12"/></g>')
    # canalón y bajada
    yc = yt(x0 - 20)
    g.append(f'<path id="{c("canal")}" d="M{x0-44} {yc-4:.1f} L{x0-44} {yc+16:.1f} Q{x0-32} {yc+26:.1f} {x0-20} {yc+16:.1f} L{x0-20} {yc-4:.1f}" fill="#93c5fd" stroke="#1d4ed8" stroke-width="5"/>')
    g.append(f'<rect id="{c("bajada")}" data-kind="vertical" x="{x0-38}" y="{yc+18:.1f}" width="12" height="{986-yc-18:.1f}" fill="#1d4ed8"/>')
    # agua: flecha sobre el techo, charco, lluvia
    g.append(f'<g id="{c("flecha")}"><path d="M{x1-40} {yt(x1-40)-40:.1f} L{x0+40} {yt(x0+40)-40:.1f}" stroke="#2563eb" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M{x0+40} {yt(x0+40)-40:.1f} l26 -18 m-26 18 l28 14" stroke="#2563eb" stroke-width="10" stroke-linecap="round" fill="none"/></g>')
    g.append(f'<ellipse id="{c("charco")}" cx="300" cy="{yt(300)-10:.1f}" rx="120" ry="12" fill="#3b82f6" opacity="0.85"/>')
    gotas = "".join(f'<line x1="{(i*137) % 1080}" y1="{320 + (i*211) % 640}" x2="{(i*137) % 1080 - 14}" y2="{360 + (i*211) % 640}"/>' for i in range(46))
    g.append(f'<g id="{c("lluvia")}" stroke="#2563eb" stroke-width="5" stroke-linecap="round" opacity="0">{gotas}</g>')
    # auto
    if cfg.get("auto", True):
        g.append(f'<g id="{c("auto")}"><path d="M130 975 L130 920 Q135 905 175 900 L215 900 L255 858 L395 858 L435 900 L480 905 Q500 912 500 940 L500 975 Z" fill="#2563eb" stroke="#1e3a8a" stroke-width="5"/>'
                 '<path d="M268 870 L385 870 L415 900 L240 900 Z" fill="#bfdbfe"/>'
                 '<circle cx="195" cy="975" r="27" fill="#111827"/><circle cx="195" cy="975" r="10" fill="#9ca3af"/>'
                 '<circle cx="430" cy="975" r="27" fill="#111827"/><circle cx="430" cy="975" r="10" fill="#9ca3af"/></g>')
        g.append(f'<g id="{c("calor")}" stroke="#f97316" stroke-width="6" fill="none" stroke-linecap="round">' + "".join(
            f'<path d="M{x} 840 q10 -14 0 -28 q-10 -14 0 -28"/>' for x in (230, 310, 390)) + "</g>")
    # cotas
    cx_ = cfg.get("cota_alto_x", 200)
    ya0 = yt(cx_) + 14
    g.append(f'<g id="{c("cota-alto")}" opacity="0" stroke="#111827" stroke-width="4">'
             f'<line x1="{cx_}" y1="{ya0:.1f}" x2="{cx_}" y2="1000"/><line x1="{cx_-12}" y1="{ya0:.1f}" x2="{cx_+12}" y2="{ya0:.1f}"/><line x1="{cx_-12}" y1="1000" x2="{cx_+12}" y2="1000"/>'
             f'<text x="0" y="0" transform="translate({cx_+40} {(ya0+1000)/2:.0f}) rotate(-90)" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="30" text-anchor="middle">{esc(cfg.get("cota_alto", "2.40 m"))}</text></g>')
    g.append(f'<g id="{c("cota-largo")}" opacity="0" stroke="#111827" stroke-width="4">'
             f'<line x1="{x0}" y1="690" x2="{x1}" y2="690"/><line x1="{x0}" y1="676" x2="{x0}" y2="704"/><line x1="{x1}" y1="676" x2="{x1}" y2="704"/>'
             f'<text x="{(x0+x1)/2}" y="676" stroke="none" fill="#111827" font-family="Montserrat" font-weight="900" font-size="34" text-anchor="middle">{esc(cfg.get("cota_largo", "5.00 m"))}</text></g>')
    g.append("</g>")
    return "".join(g)


# ======================================================================
# Escena
# ======================================================================
def resolver_t(marca, palabras, dur):
    """Convierte 'palabra:grieta#2+0.3', 'fin:x', 't:1.2', 'fin' en segundos (tiempo de voz)."""
    m = re.match(r"^(palabra|fin|t):?([^+\-#]*)(?:#(\d+))?([+\-][\d.]+)?$", marca.strip())
    if marca.strip() == "fin":
        return dur
    if not m:
        raise SystemExit(f"marca de tiempo inválida: {marca}")
    tipo, val, n, delta = m.group(1), m.group(2), int(m.group(3) or 1), float(m.group(4) or 0)
    if tipo == "t":
        return float(val) + delta
    clave, k = norm(val), 0
    for w in palabras:
        if norm(w["w"]).startswith(clave):
            k += 1
            if k == n:
                return (w["s"] if tipo == "palabra" else w["e"]) + delta
    raise SystemExit(f"palabra no encontrada en la escena: {marca}")


def clamp_x(cx, w, y):
    maxr = 780 if y > 840 else 888
    return max(120, min(cx - w / 2, maxr - w))


CLAVE = set()          # palabras clave del episodio (normalizadas); main() lo llena
ACC_BLOCK = {"saludar", "abrir_brazos", "brazos_reposo", "senalar", "asustado", "feliz", "pensar", "negar",
             "asentir", "saltar", "mirar", "caminar", "entrar", "pulgar_arriba", "celebrar"}
ACC_BRAZOS = {"saludar", "abrir_brazos", "senalar", "pensar", "pulgar_arriba", "celebrar", "caminar", "entrar"}


def gestos_habla(esc_cfg, pal, dur_voz, energia):
    """Gestos automáticos mientras Blocky habla: golpe en palabras clave y exclamaciones, inclinación en preguntas,
    rebote ligero de ritmo. Se apartan de las acciones explícitas para no pisarlas."""
    if energia <= 0 or not pal:
        return []
    ocup, brazos = [], []
    for a in esc_cfg.get("acciones", []):
        if a["hacer"] not in ACC_BLOCK:
            continue
        t = resolver_t(a.get("en", "t:0"), pal, dur_voz)
        largo = {"saludar": 0.8 + 0.32 * a.get("n", 3), "pensar": 2.0, "caminar": a.get("dur", 1.0) + 0.4,
                 "entrar": a.get("dur", 0.9) + 0.4, "saltar": 1.1, "celebrar": 1.4}.get(a["hacer"], 0.9)
        ocup.append((t - 0.35, t + largo))
        if a["hacer"] in ACC_BRAZOS:
            brazos.append((t - 1.0, t + largo + 0.6))
    libre = lambda t, rangos: all(not (a <= t <= b) for a, b in rangos)
    out, ultimo, en_excl = [], -9.0, False
    sep = 0.75 if energia >= 2 else 1.1
    for i, w in enumerate(pal):
        txt, t = w["w"], w["s"]
        if txt.startswith("¡"):
            en_excl = True
        tipo = None
        if txt.rstrip("»\"").endswith("?"):
            tipo = "pregunta"
        elif norm(txt) in CLAVE or (en_excl and (txt.startswith("¡") or txt.endswith("!"))):
            tipo = "fuerte"
        elif energia >= 2 and len(norm(txt)) >= 7 and t - ultimo > 1.6:
            tipo = "ritmo"
        if "!" in txt:
            en_excl = False
        if not tipo or t - ultimo < sep or not libre(t, ocup):
            continue
        brazo = tipo == "fuerte" and libre(t, brazos)
        out.append([round(t, 3), tipo, ("L" if len(out) % 2 else "R") if brazo else ""])
        ultimo = t
    return out


GEOM_FOTO = {}
TITERE = None


def titere_html(P, cfg):
    """Blocky Constructor en primer plano (recortes de la hoja aprobada) + tarjetas de reacción ocultas."""
    meta = TITERE["partes"]; S = cfg.get("escala", 0.55)
    W0, H0 = TITERE["tam"]
    x, y = cfg.get("x", 300), cfg.get("y", 1080)
    capas = []
    for n, z in (("presentador", 1), ("mano_martillo", 2), ("mano_pulgar", 2)):
        p = meta[n]; idn = {"presentador": "bk-cuerpo", "mano_martillo": "bk-mart", "mano_pulgar": "bk-pulg"}[n]
        org = ""
        if "pivote" in p:
            org = f'transform-origin:{(p["pivote"][0] - p["x"]) / p["w"] * 100:.1f}% {(p["pivote"][1] - p["y"]) / p["h"] * 100:.1f}%;'
        capas.append(f'<img id="{P}{idn}" src="assets/blocky/{n}.png" style="position:absolute;left:{p["x"] * S:.1f}px;top:{p["y"] * S:.1f}px;'
                     f'width:{p["w"] * S:.1f}px;height:{p["h"] * S:.1f}px;z-index:{z};{org}"/>')
    vis = "opacity:0;" if cfg.get("oculto") else ""      # sin presentador en cuadro: solo tarjetas de reacción (ep sin cuerpo)
    html = (f'<div id="{P}bk" style="position:absolute;left:{x}px;top:{y}px;width:{W0 * S:.0f}px;height:{H0 * S:.0f}px;z-index:7;{vis}">'
            f'<div id="{P}bkin" style="position:absolute;inset:0;transform-origin:50% 100%">{"".join(capas)}</div></div>')
    for e in EXPRESIONES:
        rx_x, rx_y = cfg.get("rx", [50, 470])
        html += (f'<div id="{P}rx-{e}" style="position:absolute;left:{rx_x}px;top:{rx_y}px;width:380px;height:380px;border-radius:40px;overflow:hidden;'
                 f'border:10px solid #fff;box-shadow:0 14px 40px rgba(0,0,0,.45);z-index:8;opacity:0">'
                 f'<img src="assets/blocky/expr_{e}_tarjeta.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"/></div>')
    return html


def escena(esc_cfg, voz, P, dur, mundo_prev, energia=2):
    mundo = esc_cfg.get("mundo", "obra")
    props = esc_cfg.get("props", {})
    foto_ficha = None
    pal = voz["palabras"]
    acciones = esc_cfg.get("acciones", [])
    sfx = []

    # ---- fondo ----
    if mundo == "plano":
        fondo = plano_fondo(P)
    elif mundo == "croquis":
        fondo = croquis.papel(P)
    elif mundo == "estudio":
        fondo = f'<rect width="{W}" height="{H}" fill="{props.get("color", "#f97316")}"/>'
    elif mundo == "cuarto" or (mundo == "acabados" and not props.get("exterior")):
        fondo = mundos.fondo_cuarto(P, props)
    elif mundo in ("comparar", "lista", "planta"):
        fondo = plano_fondo(P)
    elif mundo in escena2d.MUNDOS:
        fondo = ""                                   # el mundo 2D trae su propio cielo (Fórmula C)
    elif mundo == "foto":
        # Fondo fijo de escenario (Blender + pase de IA, D-0023): recorte 9:16 con paneo/zoom suave (Ken Burns)
        iw, ih = props.get("img_w", 1344), props.get("img_h", 768)
        alto = H if not HZ else H
        ancho = alto * iw / ih
        fx = props.get("foco_x", 0.5)
        x0 = min(0.0, max(W - ancho, W / 2 - ancho * fx))
        m = 60                                    # margen para que el zoom y el paneo nunca descubran el borde
        alto, ancho = alto + 2 * m, (alto + 2 * m) * iw / ih
        x0 = min(0.0, max(W - ancho, W / 2 - ancho * fx))
        fondo = (f'<g id="{P}foto"><g id="{P}foco" transform="translate(0 0) scale(1)"><image href="assets/fondos/{os.path.basename(props["imagen"])}" x="{x0:.1f}" y="{-m}" '
                 f'width="{ancho:.1f}" height="{alto:.1f}" preserveAspectRatio="none"/></g></g>')
        GEOM_FOTO[P] = (x0, -m, ancho, alto)
        if props.get("ajuste") == "ancho":          # foto casi cuadrada (caso real): completa a lo ancho, sobre papel de plano
            m = 40
            ancho = W + 2 * m; alto = ancho * ih / iw
            yc = props.get("y_centro", 555)
            fondo = (croquis.papel(P) + f'<g id="{P}foto"><g id="{P}foco" transform="translate(0 0) scale(1)">'
                     f'<rect x="{-m}" y="{yc - alto / 2 - 8:.1f}" width="{ancho}" height="{alto + 16:.1f}" fill="#071d40"/>'
                     f'<image href="assets/fondos/{os.path.basename(props["imagen"])}" x="{-m}" y="{yc - alto / 2:.1f}" '
                     f'width="{ancho:.1f}" height="{alto:.1f}" preserveAspectRatio="none"/></g></g>')
            GEOM_FOTO[P] = (-m, yc - alto / 2, ancho, alto)
            if props.get("ficha"):                  # ficha técnica bajo los subtítulos, como en los croquis
                d_ = croquis.Dibujo(P)
                foto_ficha = (croquis.ficha(d_, props["ficha"]["titulo"], props["ficha"]["lineas"], props["ficha"].get("hoja", "PROYECTO · PF-00")), d_.grupos)
    else:
        fondo = cielo_suelo(P)
    dest = props.get("destello") if mundo == "foto" else None
    if dest:                                         # destello del después (V-02): misma geometría que la foto
        gx, gy, gw, gh = GEOM_FOTO[P]
        fondo = fondo[:-len("</g></g>")] + (f'<image id="{P}dest" opacity="0" href="assets/fondos/{os.path.basename(dest["imagen"])}" '
                                             f'x="{gx:.1f}" y="{gy:.1f}" width="{gw:.1f}" height="{gh:.1f}" preserveAspectRatio="none"/></g></g>')
    world = []
    if mundo == "casa":
        world.append(casa_svg(P, props))
    if mundo == "cochera":
        world.append(cochera_svg(P, props))
    if mundo == "cuarto":
        world.append(mundos.cuarto_svg(P, props))
    if mundo == "patio":
        world.append(mundos.patio_svg(P, props))
    if mundo == "azotea":
        world.append(mundos.azotea_svg(P, props))
    if mundo == "fachada":
        world.append(mundos.fachada_svg(P, props))
    if mundo == "planta":
        world.append(mundos.planta_svg(P, props))
    if mundo == "infonavit":
        world.append(mundos.infonavit_svg(P, props))
    if mundo == "corte":
        world.append(mundos.corte_svg(P, props))
    if mundo == "cocina":
        world.append(mundos.cocina_svg(P, props))
    if mundo == "acabados":
        world.append(mundos.acabados_svg(P, props))
    if mundo == "frente":
        world.append(mundos.frente_svg(P, props))
    if mundo in escena2d.MUNDOS:
        world.append(escena2d.MUNDOS[mundo](P, props))
    cq_grupos = None
    if foto_ficha:
        world.append(foto_ficha[0]); cq_grupos = foto_ficha[1]
    if mundo == "croquis":
        svg_cq, cq_grupos = croquis.croquis_svg(P, dict(props, textura=os.path.basename(props.get("textura", "porcelanato.png"))))
        world.append(svg_cq)
    if mundo in ("muro", "obra", "plano"):
        cfg = dict(props.get("muro", {}))
        cfg.setdefault("id", "m")
        world.append(muro_svg(P, cfg, (props.get("x0", 120), props.get("base", SUELO if mundo != "plano" else 960),
                                       props.get("ancho_px", 840), props.get("alto_px", 470)), solo_xray=(mundo == "plano")))
    if mundo == "sismo":
        for mid, cfg, box, lab, col in [("m1", props.get("malo", {}), (110, SUELO, 400, 420), props.get("etq_malo", "SIN CONFINAR"), "#dc2626"),
                                        ("m2", props.get("bueno", {}), (570, SUELO, 400, 420), props.get("etq_bueno", "CONFINADO"), "#16a34a")]:
            cfg = dict(cfg); cfg.setdefault("id", mid)
            world.append(f'<g id="{P}{cfg["id"]}">' + muro_svg(P, cfg, box) + "</g>")
            world.append(f'<g><rect x="{box[0]+box[2]/2-130}" y="{SUELO-480}" width="260" height="52" rx="10" fill="{col}"/>'
                         f'<text x="{box[0]+box[2]/2}" y="{SUELO-443}" fill="#fff" font-family="Montserrat" font-weight="900" font-size="30" text-anchor="middle">{esc(lab)}</text></g>')

    # ---- superposiciones HTML: título, etiquetas, sellos, texto de estudio ----
    over = []
    if esc_cfg.get("titulo"):
        over.append(f'<div id="{P}titulo" class="bk-title"><span>{esc(esc_cfg["titulo"])}</span></div>')
    if mundo == "comparar":
        over.append(mundos.comparar_html(P, props))
    if mundo in escena2d.MUNDOS:
        over.append(escena2d.cochera2d_over(P, props))
    if mundo == "lista":
        over.append(mundos.lista_html(P, props))
    if mundo == "estudio":
        lineas = props.get("lineas", [])
        y = props.get("y", 470)
        for i, ln in enumerate(lineas):
            over.append(f'<div id="{P}ln{i}" class="bk-big" style="top:{y + i*96}px;opacity:0">{esc(ln)}</div>')
    for i, ln in enumerate(esc_cfg.get("gancho_texto", [])):     # V-04: el texto dice lo mismo que la voz desde el cuadro 1
        y_g = esc_cfg.get("gancho_y", 300) + i * 104
        over.append(f'<div id="{P}gt{i}" class="bk-big" style="top:{y_g}px;font-size:92px;opacity:0">{esc(ln)}</div>')
    if dest:
        over.append(f'<div id="{P}flash" style="position:absolute;inset:0;background:#fff;z-index:7;opacity:0"></div>')
    for i, a in enumerate(acciones):
        if a["hacer"] == "cta":
            a["_id"] = f"cta{i}"
            fondo_c, tinta, base = CTA_ESTILO[a.get("tipo", "guardar")]
            txt = a.get("texto", base)
            wc = 70 + 30 * len(txt)
            over.append(f'<div id="{P}cta{i}" style="position:absolute;left:{540 - wc / 2:.0f}px;top:{a.get("y", 1040)}px;width:{wc}px;z-index:8;'
                        f'text-align:center;opacity:0"><span style="display:inline-block;background:{fondo_c};color:{tinta};font-family:Montserrat,sans-serif;'
                        f'font-weight:900;font-size:54px;padding:14px 30px;border-radius:22px;border:6px solid #111827;box-shadow:0 10px 0 #111827">{esc(txt)}</span></div>')
    for i, a in enumerate(acciones):
        if a["hacer"] == "etiqueta":
            a["_id"] = f"ac{i}"
            w = 30 + 22 * len(a["texto"])
            lx = clamp_x(a.get("x", 540), w, a.get("y", 500))
            col = a.get("color", "#dc2626")
            over.append(f'<div id="{P}ac{i}" class="bk-label" style="left:{lx:.0f}px;top:{a.get("y", 500)}px;width:{w}px;opacity:0"><span style="background:{col}">{esc(a["texto"])}</span></div>')
        elif a["hacer"] in ("tache", "palomita"):
            a["_id"] = f"ac{i}"
            ok = a["hacer"] == "palomita"
            over.append(f'<div id="{P}ac{i}" class="bk-stamp" style="left:{a.get("x",540)-60}px;top:{a.get("y",600)-60}px;background:{"#16a34a" if ok else "#dc2626"};opacity:0">{"✓" if ok else "✗"}</div>')

    roblox = bool(esc_cfg.get("blocky"))
    ancla_js = []
    if esc_cfg.get("block") and esc_cfg["block"].get("ancla") and not roblox:
        esc_cfg["block"], ancla_js = escena2d.ancla_blocky(P, esc_cfg["block"], props if mundo in escena2d.MUNDOS else None,
                                                          lambda m: LEAD + resolver_t(m, pal, voz["duracion"]), dur)
    rig = titere_html(P, esc_cfg["blocky"]) if roblox else (rig_svg(P, esc_cfg["block"]) if esc_cfg.get("block") else "")
    CH = "RB" if roblox else "BL"
    for i, a in enumerate(acciones):          # detalles de la foto: anillo + texto en el centro de interés
        if a["hacer"] == "detalle":
            a["_id"] = f"d{i}"
            gx, gy, gw, gh = GEOM_FOTO.get(P, (0, 0, W, H))
            a["sx"], a["sy"] = gx + a.get("x", 0.5) * gw, gy + a.get("y", 0.5) * gh
            over.append(f'<div id="{P}anillo-d{i}" style="position:absolute;left:{540 - 130}px;top:{640 - 130}px;width:260px;height:260px;border-radius:50%;'
                        f'border:12px solid #facc15;box-shadow:0 0 0 6px rgba(17,24,39,.55),0 0 40px rgba(250,204,21,.8);z-index:5;opacity:0"></div>')
            if a.get("texto"):
                wt = 30 + 24 * len(a["texto"])
                over.append(f'<div id="{P}dtx-d{i}" class="bk-label" style="left:{540 - wt / 2:.0f}px;top:{640 + 150}px;width:{wt}px;opacity:0">'
                            f'<span style="background:#111827;color:#facc15">{esc(a["texto"])}</span></div>')

    # ---- línea de tiempo ----
    js = [f'const P = "{P}"; const tl = gsap.timeline({{ paused: true }});']
    if mundo == "foto":
        z0, z1 = props.get("zoom", [1.0, 1.08])
        dx = props.get("paneo_px", 0)
        js.append(f'tl.fromTo("#{P}foto", {{ scale: {max(1.0, z0)}, x: 0 }}, {{ scale: {max(1.0, z1)}, x: {dx}, duration: {dur:.2f}, ease: "none", '
                  f'svgOrigin: "{W / 2} {H * props.get("foco_y", 0.5):.0f}" }}, 0);')
    if mundo == "foto" and roblox and not props.get("sin_golpe"):
        js.append(f'tl.fromTo("#{P}cam", {{ scale: 1.14, rotation: {-1.5 if len(P) % 2 else 1.5} }}, {{ scale: 1, rotation: 0, duration: 0.42, ease: "power3.out", transformOrigin: "50% 45%" }}, 0);')
        sfx.append(("whoosh-1", 0.25, 0.0))
    for i, _ in enumerate(esc_cfg.get("gancho_texto", [])):
        js.append(f'tl.fromTo("#{P}gt{i}", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.in" }}, {0.02 + i * 0.16:.2f});')
        sfx.append(("impact-2" if i == 0 else "pop-1", 0.35, 0.02 + i * 0.16))
    if dest:
        td = LEAD + resolver_t(dest.get("en", "t:0.7"), pal, voz["duracion"]); dd = dest.get("dur", 0.7)
        js.append(f'tl.set("#{P}dest", {{ opacity: 1 }}, {td:.3f}); tl.set("#{P}dest", {{ opacity: 0 }}, {td + dd:.3f});')
        for tf in (td, td + dd):
            js.append(f'tl.fromTo("#{P}flash", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.22, ease: "power2.out", immediateRender: false }}, {tf:.3f});')
        sfx += [("tech-camera-flash", 0.4, td), ("whoosh-reverse", 0.3, td + dd)]
    if VIRAL and esc_cfg.get("ritmo", True):        # V-06: pulso de cámara cada ~2.1 s donde no hay otra acción
        ocupados = [LEAD + resolver_t(a.get("en", "t:0"), pal, voz["duracion"]) for a in acciones]
        if dest:
            ocupados += [td, td + dd]
        tp, k = LEAD + 1.7, 0
        while tp < dur - 0.7:
            if all(abs(tp - o) > 0.7 for o in ocupados):
                z = 1.04 if mundo == "croquis" else 1.07
                js.append(f'tl.fromTo("#{P}cam", {{ scale: {z} }}, {{ scale: 1, duration: 0.35, ease: "power3.out", transformOrigin: "50% {40 if k % 2 else 60}%", immediateRender: false }}, {tp:.3f});')
                sfx.append(("whoosh-1", 0.1, tp)); k += 1
            tp += 2.1
    if cq_grupos:
        citas = {g: LEAD + resolver_t(m, pal, voz["duracion"]) for g, m in props.get("en", {}).items()}
        cj, cs = croquis.croquis_js(P, cq_grupos, LEAD + 0.1, LEAD + max(1.0, voz["duracion"] * 0.72), citas)
        js += cj; sfx += cs
    if mundo in escena2d.MUNDOS:
        cj, cs = escena2d.cochera2d_js(P, props, lambda m: LEAD + resolver_t(m, pal, voz["duracion"]), dur)
        js += cj; sfx += cs
    if esc_cfg.get("titulo"):
        js.append(f'tl.fromTo("#{P}titulo", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, 0.05);')
    if mundo == "estudio":
        for i, _ in enumerate(props.get("lineas", [])):
            js.append(f'tl.fromTo("#{P}ln{i}", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power4.in" }}, {0.15 + i*0.35:.2f});')
    if rig:
        js.append(f"{CH}.idle(tl, P, 0, {dur:.2f}); {CH}.blinks(tl, P, {dur:.2f}, {len(P)+int(dur*10)});")
        js.append(f'{CH}.mouth(tl, P, {json.dumps(voz["boca"])}, {LEAD});')
        gest = gestos_habla(esc_cfg, pal, voz["duracion"], esc_cfg.get("energia", energia))
        if gest:
            js.append(f"{CH}.hablar(tl, P, {json.dumps(gest)}, {LEAD});")
    # partes ocultas al inicio
    ocultas = set(props.get("ocultos", []))
    for a in acciones:
        if a["hacer"] == "construir":
            ocultas.update(a["que"])
        if a["hacer"] == "mostrar":
            ocultas.add(a["que"])
    for o in sorted(ocultas):
        js.append(f'tl.set("#{P}{o}", {{ opacity: 0 }}, 0);')
    # grietas y cotas: visibles desde el inicio salvo que la escena las anime
    animadas = {a.get("que") for a in acciones if a["hacer"] in ("grieta", "cota")}
    muros = [props.get("muro", {})] if mundo in ("muro", "obra", "plano") else (
        [props.get("malo", {}), props.get("bueno", {})] if mundo == "sismo" else [])
    for mc in muros:
        for g in mc.get("grietas", []):
            if g["id"] not in animadas:
                js.append(f'tl.set("#{P}{g["id"]}", {{ strokeDashoffset: 0 }}, 0);')
        for c in mc.get("cotas", []):
            if c["id"] not in animadas:
                js.append(f'tl.set("#{P}{c["id"]}", {{ opacity: 1 }}, 0);')
    if mundo == "azotea" and "z-grieta" in animadas:
        js.append(f'tl.set("#{P}z-grieta", {{ strokeDashoffset: 1 }}, 0);')
    if mundo == "cochera" and props.get("falla") and "c-falla" not in animadas:
        js.append(f'tl.set("#{P}c-falla", {{ strokeDashoffset: 0 }}, 0);')
    if mundo == "casa" and props.get("grieta"):
        for gid in ("casa-grieta", "casa-grieta2"):
            if gid not in animadas:
                js.append(f'tl.set("#{P}{gid}", {{ strokeDashoffset: 0 }}, 0);')
    for a in acciones:
        t = LEAD + resolver_t(a.get("en", "t:0"), pal, voz["duracion"])
        h = a["hacer"]
        o = {k: v for k, v in a.items() if k not in ("en", "hacer")}
        if h == "caminar" and roblox:
            o["dx_u"] = a.get("dx", 200)
        elif h == "caminar":
            o["dx_u"] = a.get("dx", 200) / esc_cfg["block"].get("escala", 0.8)
        if h == "entrar" and not roblox:
            e = esc_cfg["block"].get("escala", 0.8)
            desde = a.get("desde", "derecha")
            dx = (W - esc_cfg["block"]["x"] + 300 * e) if desde == "derecha" else -(esc_cfg["block"]["x"] + 300 * e)
            js.append(f'tl.set("#{P}pos", {{ x: {dx / e:.1f} }}, 0);')
            h, o = "caminar", {"dx_u": -dx / e, "dur": a.get("dur", 0.9)}
        if h == "cta":
            hasta = (LEAD + resolver_t(a["hasta"], pal, voz["duracion"])) if a.get("hasta") else dur - 0.1
            js.append(f'tl.fromTo("#{P}{a["_id"]}", {{ opacity: 0, scale: 0.4, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.35, ease: "back.out(2.5)", transformOrigin: "50% 50%", immediateRender: false }}, {t:.3f});')
            js.append(f'tl.to("#{P}{a["_id"]}", {{ rotation: 3, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {t + 0.45:.3f});')
            js.append(f'tl.to("#{P}{a["_id"]}", {{ opacity: 0, duration: 0.15 }}, {max(t + 0.8, hasta - 0.15):.3f});')
            sfx += [("reaction-cartoon-pop", 0.4, t), ("ding-1", 0.25, t + 0.3)]
            continue
        if not hasattr_action(h):
            raise SystemExit(f"acción desconocida: {h}")
        lib = "RB" if roblox and h in _RB else "BL"
        js.append(f"{lib}.{h}(tl, P, {t:.3f}, {json.dumps(o, ensure_ascii=False)});")
        for sid, vol, dt in SFX_AUTO.get(a["hacer"], []):
            n = len(a["que"]) if a["hacer"] == "construir" else 1
            sfx.append((sid, vol, t + dt))
        if a["hacer"] == "construir":
            paso = a.get("dur", 2.0) / len(a["que"])
            for k in range(len(a["que"])):
                sfx.append(("wood-hit", 0.3, t + k * paso))
    for s_ in esc_cfg.get("sfx", []):
        sfx.append((s_["id"], s_.get("vol", 0.4), LEAD + resolver_t(s_["en"], pal, voz["duracion"])))
    js += ancla_js
    if esc_cfg.get("js"):
        js.append(esc_cfg["js"])
    if mundo_prev is not None and mundo != mundo_prev:
        sfx.append(("whoosh-2", 0.22, 0.0))

    html = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #{P}bg {{ position: absolute; inset: 0; }}
    .bk-title {{ position: absolute; left: 120px; width: 768px; top: 300px; text-align: center; z-index: 4;
      font-family: Montserrat, sans-serif; font-weight: 900; color: #1f2937; font-size: 60px; line-height: 1.12; }}
    .bk-title span {{ background: #facc15; padding: 2px 16px; border-radius: 10px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }}
    .bk-label {{ position: absolute; z-index: 5; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 34px; color: #fff; }}
    .bk-label span {{ padding: 4px 14px; border-radius: 8px; white-space: nowrap; }}
    .bk-stamp {{ position: absolute; z-index: 6; width: 120px; height: 120px; border-radius: 60px; color: #fff; font-size: 84px; line-height: 120px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; border: 6px solid #fff; }}
    {mundos.CSS_COMPARAR}
    {mundos.CSS_LISTA}
    .bk-big {{ position: absolute; left: 120px; width: 768px; text-align: center; z-index: 4; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 84px; color: #fff; -webkit-text-stroke: 12px #111827; paint-order: stroke fill; }}
  </style>
  <div id="root" data-composition-id="{esc_cfg['id']}" data-width="{W}" data-height="{W if HZ else H}" data-layout-allow-overlap data-layout-allow-overflow>
   <div id="{P}cam" style="position:absolute;left:0;top:{-HZ_Y0 if HZ else 0}px;width:{W}px;height:{H}px">
    <svg id="{P}bg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
      {fondo}
      <g id="{P}world">{"".join(world)}</g>
    </svg>
    {"".join(over)}
    {rig}
   </div>
  </div>
  <script>
{LIB_JS}
{RB_JS if roblox else ""}
    {chr(10).join('    ' + j for j in js)}
    window.__timelines["{esc_cfg['id']}"] = tl;
  </script>
</template>
"""
    return html, sfx


_RB = set(re.findall(r"^\s{4}(\w+)\(tl, P", RB_JS, re.M))
_ACC = set(re.findall(r"^\s{4}(\w+)\(tl, P", LIB_JS, re.M)) | {"tache", "palomita"} | _RB


def hasattr_action(h):
    return h in _ACC


# ======================================================================
# Subtítulos
# ======================================================================
KEY_DEFAULT = set()


def musica_c11(escenas, total, meta, vol, md):
    """Música en tramos continuos (data-media-start): baja (ducking) en el número principal y en el error caro, y se corta
    0.7 s justo antes del error caro para que el golpe suene solo."""
    t_err = next((e["_t0"] for e in escenas if e["beat"] == "error"), None)
    duck = [(e["_t0"], e["_t0"] + e["_dur"]) for e in escenas if e["beat"] in ("numero", "error")]
    cortes = sorted({0.0, total} | {md * j for j in range(1, int(total / md) + 1)} | {a for a, _ in duck} | {b for _, b in duck} | ({t_err - 0.7, t_err} if t_err else set()))
    out = []
    for k, (a, b) in enumerate(zip(cortes, cortes[1:])):
        if b - a < 0.05 or (t_err and t_err - 0.7 <= a < t_err):
            continue
        v = vol * (0.45 if any(x <= a < y for x, y in duck) else 1.0)
        fi = 0.6 if a == 0 else (0.25 if t_err and abs(a - t_err) < 1e-6 else 0.08)
        fo = 2.0 if b >= total - 1e-6 else (0.3 if t_err and abs(b - (t_err - 0.7)) < 1e-6 else 0.08)
        out.append(f'<audio id="musica{k}" class="clip" src="assets/musica/{meta["file"]}" data-start="{a:.3f}" data-duration="{b - a:.3f}" '
                   f'data-media-start="{a % md:.3f}" data-track-index="{4 if k % 2 == 0 else 20}" data-volume="{v:.4f}" '
                   f'data-fade-in="{fi}" data-fade-out="{fo}"></audio>')
    return out


def subs_html(grupos_palabras, dur, clave):
    SW, SH = (HZ_W, HZ_H) if HZ else (W, H)
    SUB_POS = ("left: 1120px; width: 760px; top: 840px; height: 220px;" if HZ
               else f"left: 140px; width: 640px; top: {SUBS_TOP or 1066}px; height: 170px;")
    groups, cur = [], []
    for w in grupos_palabras:
        largo = len(" ".join(x["w"] for x in cur + [w]))
        if cur and (w["s"] - cur[-1]["e"] >= 0.15 or len(cur) >= 3 or largo > 18):
            groups.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.,!?;:]$", w["w"]):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    starts = [max(0.1, g[0]["s"] - 0.05) for g in groups]
    gh, gj = [], []
    for gi, g in enumerate(groups):
        s = starts[gi]
        e = min(starts[gi + 1], g[-1]["e"] + 0.6) if gi + 1 < len(groups) else min(dur - 0.05, g[-1]["e"] + 0.8)
        spans = []
        for wi, w in enumerate(g):
            k = norm(w["w"]) in clave
            spans.append(f'<span id="sb-g{gi}w{wi}" class="sw">{esc(w["w"])}</span>')
            gj.append(f'tl.fromTo("#sb-g{gi}w{wi}", {{scale:1}}, {{scale:1.08, duration:0.08, ease:"power2.out", yoyo:true, repeat:1}}, {w["s"]:.3f});')
            gj.append(f'tl.set("#sb-g{gi}w{wi}", {{color: "{"#facc15" if k else "#ffffff"}"}}, {w["s"]:.3f});')
        gh.append(f'<div id="sb-g{gi}" class="sg clip" data-start="{s:.3f}" data-duration="{e - s:.3f}">{" ".join(spans)}</div>')
        gj.append(f'tl.fromTo("#sb-g{gi}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.12, ease:"power2.out"}}, {s:.3f});')
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    .sg {{ position: absolute; {SUB_POS}
      display: flex; align-items: center; justify-content: center; flex-wrap: wrap; gap: 4px 38px;
      font-family: Montserrat, sans-serif; font-weight: 900; font-size: 66px; line-height: 1;
      text-transform: uppercase; overflow: visible; }}
    .sw {{ display: inline-block; flex: 0 0 auto; white-space: nowrap; color: #e5e7eb; -webkit-text-stroke: 12px #111827; paint-order: stroke fill; }}
  </style>
  <div id="root" data-composition-id="subs" data-width="{SW}" data-height="{SH}" data-layout-allow-overlap>
    {chr(10).join('    ' + h for h in gh)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in gj)}
    window.__timelines["subs"] = tl;
  </script>
</template>
""", len(groups)


def panel_horizontal(ep, escenas, total):
    """Panel derecho del formato horizontal: fondo + una tarjeta por capítulo (serie, número, título, lista)."""
    caps, cur = [], None
    for e in escenas:
        n = e.get("capitulo", 0)
        if n != cur:
            caps.append({"n": n, "titulo": ep["capitulos"][n], "inicio": round(e["_t0"], 3)})
            cur = n
    for i, c in enumerate(caps):
        c["fin"] = caps[i + 1]["inicio"] if i + 1 < len(caps) else total
    serie = esc(ep.get("serie", {}).get("nombre", ""))
    css = ("position:absolute;font-family:Montserrat,sans-serif;font-weight:900;")
    out = [f'<div id="panel-fondo" class="clip" data-start="0" data-duration="{total}" data-track-index="10" data-layout-allow-overflow '
           f'style="position:absolute;left:{W}px;top:0;width:{HZ_W - W}px;height:{HZ_H}px;background:#0f172a;z-index:1">'
           f'<div style="{css}left:50px;top:150px;font-size:30px;color:#facc15;letter-spacing:2px">{serie.upper()}</div></div>']
    for c in caps:
        lista = "".join(
            f'<div style="padding:5px 0;font-size:28px;color:{"#facc15" if k["n"] == c["n"] else "#64748b"}">'
            f'{"▶ " if k["n"] == c["n"] else ""}{k["n"]}. {esc(k["titulo"])}</div>' for k in caps if k["n"] > 0)
        cab = (f'<div style="{css}left:50px;top:205px;width:740px;color:#fff;font-size:{58 if c["n"] else 64}px;line-height:1.05">'
               + (f'<span style="color:#38bdf8;font-size:34px">CAPÍTULO {c["n"]}</span><br>' if c["n"] else "")
               + f'{esc(c["titulo"])}</div>')
        out.append(f'<div id="cap{c["n"]}" class="clip" data-start="{c["inicio"]:.3f}" data-duration="{c["fin"] - c["inicio"]:.3f}" '
                   f'data-track-index="11" data-layout-allow-overflow style="position:absolute;left:{W}px;top:0;width:{HZ_W - W}px;height:{HZ_H}px;z-index:1">'
                   f'{cab}<div style="{css}left:50px;top:390px;width:760px">{lista}</div>'
                   f'<div style="position:absolute;left:50px;top:820px;width:740px;height:4px;background:#1e293b"></div></div>')
    return "\n      ".join(out), [{"n": c["n"], "titulo": c["titulo"], "inicio": c["inicio"]} for c in caps]


# ======================================================================
def main():
    epdir = sys.argv[1]
    ep = json.load(open(os.path.join(epdir, "episode.json"), encoding="utf-8"))
    global HZ
    HZ = ep.get("formato") == "horizontal"
    global VIRAL
    VIRAL = ep.get("formato_viral")
    SW, SH = (HZ_W, HZ_H) if HZ else (W, H)
    CLAVE.update(norm(k) for k in ep.get("palabras_clave", []))
    prj = os.path.join(epdir, "proyecto")
    if not os.path.exists(os.path.join(prj, "hyperframes.json")):
        raise SystemExit(f"falta el proyecto HyperFrames: corre 'produce.py init' primero ({prj})")
    comp = os.path.join(prj, "compositions")
    if os.path.isdir(comp):
        shutil.rmtree(comp)
    os.makedirs(comp)
    adir = os.path.join(prj, "assets")
    for sub in ("voz", "sfx", "musica", "fondos"):
        os.makedirs(os.path.join(adir, sub), exist_ok=True)
    raiz = os.environ.get("BLOCKY_RAIZ") or os.getcwd()
    global SUBS_TOP, TITERE
    SUBS_TOP = ep.get("subs_top")
    global C11, LEAD, COLA, COLA_FINAL
    C11 = bool(ep.get("c11"))
    if C11:
        LEAD, COLA, COLA_FINAL = ep["c11"].get("lead", 0.08), ep["c11"].get("cola", 0.05), ep["c11"].get("cola_final", 1.2)
    if any(e.get("blocky") for e in ep["escenas"]):
        tdir = os.path.join(raiz, TITERE_DIR)
        TITERE = json.load(open(os.path.join(tdir, "titere.json"), encoding="utf-8"))
        os.makedirs(os.path.join(adir, "blocky"), exist_ok=True)
        for f_ in os.listdir(tdir):
            if f_.endswith((".png", "_tarjeta.jpg")) and not f_.startswith("hoja"):
                shutil.copy(os.path.join(tdir, f_), os.path.join(adir, "blocky", f_))
    for e in ep["escenas"]:
        if e.get("mundo") == "foto":
            shutil.copy(os.path.join(raiz, e["props"]["imagen"]), os.path.join(adir, "fondos", os.path.basename(e["props"]["imagen"])))
        if e.get("mundo") == "foto" and e["props"].get("destello"):
            im_ = e["props"]["destello"]["imagen"]
            shutil.copy(os.path.join(raiz, im_), os.path.join(adir, "fondos", os.path.basename(im_)))
        if e.get("mundo") == "croquis" and e["props"].get("textura"):
            shutil.copy(os.path.join(raiz, e["props"]["textura"]), os.path.join(adir, "fondos", os.path.basename(e["props"]["textura"])))

    sfx_man = json.load(open(os.path.join(GHOST, "sfx", "manifest.json"), encoding="utf-8"))
    mus_man = json.load(open(os.path.join(GHOST, "music", "manifest.json"), encoding="utf-8"))

    hosts, audios, words_all, sfx_all = [], [], [], []
    t0, mundo_prev = 0.0, None
    escenas = ep["escenas"]
    for i, e in enumerate(escenas):
        voz = json.load(open(os.path.join(epdir, "voz", f"{e['id']}.json"), encoding="utf-8"))
        shutil.copy(os.path.join(epdir, "voz", f"{e['id']}.mp3"), os.path.join(adir, "voz", f"{e['id']}.mp3"))
        if C11:                                          # C1.1: sin silencio muerto (pausa entre frases ≤ 0.35 s salvo golpe marcado)
            voz["duracion"] = min(voz["duracion"], voz["palabras"][-1]["e"] + C11_COLA_VOZ)
        dur = LEAD + voz["duracion"] + (COLA_FINAL if i == len(escenas) - 1 else COLA) + e.get("pausa", 0)
        P = e["id"] + "-"
        html, sfx = escena(e, voz, P, dur, mundo_prev, ep.get("energia", 2))
        mundo_prev = e.get("mundo", "obra")
        open(os.path.join(comp, f"{e['id']}.html"), "w", encoding="utf-8", newline="\n").write(html)
        hosts.append(f'<div id="{e["id"]}" data-composition-id="{e["id"]}" data-composition-src="compositions/{e["id"]}.html" '
                     f'data-start="{t0:.3f}" data-duration="{dur:.3f}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{W if HZ else H}" style="z-index:1"></div>')
        audios.append(f'<audio id="v-{e["id"]}" class="clip" src="assets/voz/{e["id"]}.mp3" data-start="{t0 + LEAD:.3f}" data-duration="{voz["duracion"]:.3f}" data-track-index="3" data-volume="1"></audio>')
        for w in voz["palabras"]:
            words_all.append({"w": w["w"], "s": round(t0 + LEAD + w["s"], 3), "e": round(t0 + LEAD + w["e"], 3)})
        for sid, vol, t in sfx:
            sfx_all.append((sid, vol, t0 + max(0.0, t)))
        e["_t0"], e["_dur"] = t0, dur
        t0 += dur
    total = round(t0, 3)
    panel, caps = panel_horizontal(ep, escenas, total) if HZ else ("", [])
    if not HZ and ep.get("capitulos"):                      # vertical con capítulos: solo la lista (tramos + descripción)
        caps = panel_horizontal(ep, escenas, total)[1]

    # subtítulos
    clave = {norm(k) for k in ep.get("palabras_clave", [])}
    sh, ngr = subs_html(words_all, total, clave)
    open(os.path.join(comp, "subs.html"), "w", encoding="utf-8", newline="\n").write(sh)

    # efectos: copia y coloca en carriles sin solaparse
    lanes, sfx_tags = [], []
    for k, (sid, vol, t) in enumerate(sorted(sfx_all, key=lambda x: x[2])):
        meta = sfx_man.get(sid)
        if not meta:
            print(f"  aviso: efecto '{sid}' no existe en la librería", file=sys.stderr)
            continue
        src = os.path.join(GHOST, "sfx", meta["file"])
        if not os.path.exists(src):
            print(f"  aviso: falta el archivo de '{sid}'", file=sys.stderr)
            continue
        shutil.copy(src, os.path.join(adir, "sfx", meta["file"]))
        d = meta.get("duration", 1.0) or 1.0
        lane = next((j for j, end in enumerate(lanes) if end <= t), None)
        if lane is None:
            lanes.append(0); lane = len(lanes) - 1
        lanes[lane] = t + d
        sfx_tags.append(f'<audio id="fx{k}" class="clip" src="assets/sfx/{meta["file"]}" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{5 + lane}" data-volume="{vol}"></audio>')

    mus = ep.get("musica")
    if mus and mus.get("pista"):
        meta = mus_man[mus["pista"]]
        shutil.copy(os.path.join(GHOST, "music", meta["file"]), os.path.join(adir, "musica", meta["file"]))
        md, xf, ts, k = float(meta["duration"]), 2.0, 0.0, 0
        if C11:
            audios += musica_c11(escenas, total, meta, mus.get("volumen", 0.07), md)
            ts = total
        while ts < total - 0.5:
            d = min(md, total - ts)
            fin = ts + d >= total - 0.01
            audios.append(f'<audio id="musica{k}" class="clip" src="assets/musica/{meta["file"]}" data-start="{ts:.3f}" data-duration="{d:.3f}" '
                          f'data-track-index="{4 if k % 2 == 0 else 20}" data-volume="{mus.get("volumen", 0.12)}" '
                          f'data-fade-in="{0.6 if k == 0 else xf}" data-fade-out="{2.5 if fin else xf}"></audio>')
            ts, k = ts + md - xf, k + 1

    marca = ep.get("marca_agua", MARCA_DEF)
    marca_tag = ""
    if marca:
        shutil.copy(marca, os.path.join(adir, "marca.png"))
        mp = dict(MARCA_POS, **({"x": 1130, "y": 40, "ancho": 230, "opacidad": 0.95} if HZ else {}), **ep.get("marca_pos", {}))
        marca_tag = (f'<img id="marca" class="clip" src="assets/marca.png" data-start="0" data-duration="{total}" data-track-index="9" '
                     f'data-layout-allow-overflow style="position:absolute;left:{mp["x"]}px;top:{mp["y"]}px;width:{mp["ancho"]}px;opacity:{mp["opacidad"]};z-index:9" />')
    barra, tl_main = "", ""
    if VIRAL:                                         # V-10: barra de progreso fina arriba
        barra = (f'<div id="progreso" class="clip" data-start="0" data-duration="{total}" data-track-index="10" '
                 f'style="position:absolute;left:0;top:0;width:{SW}px;height:12px;background:rgba(17,24,39,.55);z-index:10">'
                 f'<div id="progreso-barra" style="width:{SW}px;height:12px;background:#facc15"></div></div>')
        tl_main = f'window.__timelines["main"].fromTo("#progreso-barra", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {total}, ease: "none", transformOrigin: "0% 50%" }}, 0);'
    index = f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={SW}, height={SH}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {SW}px; height: {SH}px; overflow: hidden; background: #a68a64; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{SW}" data-height="{SH}">
      {chr(10).join('      ' + h for h in hosts)}
      {panel}
      {marca_tag}
      {barra}
      <div id="subs" data-composition-id="subs" data-composition-src="compositions/subs.html" data-start="0" data-duration="{total}"
           data-track-index="2" data-track-kind="captions" data-width="{SW}" data-height="{SH}" style="z-index:2"></div>
      {chr(10).join('      ' + a for a in audios)}
      {chr(10).join('      ' + a for a in sfx_tags)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
      {tl_main}
    </script>
  </body>
</html>
"""
    open(os.path.join(prj, "index.html"), "w", encoding="utf-8", newline="\n").write(index)
    json.dump({"duracion": total, "escenas": [{"id": e["id"], "beat": e["beat"], "t0": round(e["_t0"], 3), "dur": round(e["_dur"], 3),
                                               "golpe": bool(e.get("golpe")), "sb": e.get("sb")} for e in escenas], "capitulos": caps,
               "palabras": words_all if C11 else None},
              open(os.path.join(prj, "build-info.json"), "w", encoding="utf-8"))
    if ep.get("publicacion"):
        import publicacion
        publicacion.escribir(ep, epdir, total)
    print(f"OK  {len(escenas)} escenas  {total:.1f}s  {ngr} grupos de subtítulos  {len(sfx_tags)} efectos")


if __name__ == "__main__":
    main()
