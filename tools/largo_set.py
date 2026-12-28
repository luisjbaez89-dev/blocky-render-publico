"""Set del piloto largo 01: tres escenarios dibujados (SVG) para 16:9 a pantalla completa.
CASA   = la casa cortada como casa de muñecas (1 m = 200 u, piso en y=1000)
PARED  = la pared de la mancha vista de frente (1920×1080)
LIBRETA= la lista de pendientes sobre la mesa (1920×1080)
Todo elemento animable lleva id. No revela la causa de la mancha antes de su capítulo."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import build  # noqa: E402  (solo se usa rig_svg: el Blocky clásico)

TIN = "#2b2622"
IT = 'font-style="italic"'


def R(x, y, w, h, f, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{f}" {extra}/>'


def P(d, f, extra=""):
    return f'<path d="{d}" fill="{f}" {extra}/>'


def L(d, c, w=4, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def C(x, y, r, f, extra=""):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" {extra}/>'


def E(x, y, rx, ry, f, extra=""):
    return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry:g}" fill="{f}" {extra}/>'


def T(x, y, s, size, f=TIN, extra="", fam="Montserrat", w=700):
    return f'<text x="{x:g}" y="{y:g}" font-family="{fam}, sans-serif" font-weight="{w}" font-size="{size}" fill="{f}" {extra}>{s}</text>'


DEFS = """<defs>
<linearGradient id="dia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7db4d8"/><stop offset="1" stop-color="#f3e6cf"/></linearGradient>
<linearGradient id="tarde" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c6f9c"/><stop offset=".55" stop-color="#e79a6b"/><stop offset="1" stop-color="#f8d49a"/></linearGradient>
<linearGradient id="noc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1630"/><stop offset="1" stop-color="#2c3c63"/></linearGradient>
<linearGradient id="muroF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9dcc3"/><stop offset="1" stop-color="#d9c8a9"/></linearGradient>
<linearGradient id="madera" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8754a"/><stop offset="1" stop-color="#7d5231"/></linearGradient>
<linearGradient id="mesaG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8d6140"/><stop offset="1" stop-color="#5f3f28"/></linearGradient>
<radialGradient id="luzP" gradientUnits="userSpaceOnUse" cx="560" cy="430" r="1250"><stop offset="0" stop-color="#ffcf85" stop-opacity=".30"/><stop offset=".3" stop-color="#6b4a2a" stop-opacity=".22"/><stop offset=".62" stop-color="#141a33" stop-opacity=".66"/><stop offset="1" stop-color="#080d1f" stop-opacity=".9"/></radialGradient>
<radialGradient id="luzC" gradientUnits="userSpaceOnUse" cx="1400" cy="700" r="1500"><stop offset="0" stop-color="#ffcf85" stop-opacity=".16"/><stop offset=".25" stop-color="#6b4a2a" stop-opacity=".14"/><stop offset=".5" stop-color="#141a33" stop-opacity=".68"/><stop offset="1" stop-color="#080d1f" stop-opacity=".8"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#ffe2ab" stop-opacity=".9"/><stop offset="1" stop-color="#ffe2ab" stop-opacity="0"/></radialGradient>
<radialGradient id="hum"><stop offset="0" stop-color="#6f5a3c" stop-opacity=".78"/><stop offset=".7" stop-color="#8a7047" stop-opacity=".6"/><stop offset="1" stop-color="#8a6c3d" stop-opacity=".35"/></radialGradient>
<pattern id="tierra" patternUnits="userSpaceOnUse" width="90" height="90"><rect width="90" height="90" fill="#7b5c3e"/><circle cx="20" cy="26" r="5" fill="#664a30"/><circle cx="64" cy="58" r="7" fill="#8d6c4b"/><circle cx="44" cy="80" r="3" fill="#5a4029"/></pattern>
<pattern id="conc" patternUnits="userSpaceOnUse" width="60" height="60"><rect width="60" height="60" fill="#a9a59e"/><circle cx="14" cy="16" r="2.5" fill="#918d86"/><circle cx="42" cy="38" r="3" fill="#bab6af"/></pattern>
<pattern id="blk" patternUnits="userSpaceOnUse" width="30" height="80"><rect width="30" height="80" fill="#a29c93"/><path d="M0,0H30M0,40H30" stroke="#817b72" stroke-width="3"/></pattern>
<pattern id="azul" patternUnits="userSpaceOnUse" width="44" height="44"><rect width="44" height="44" fill="#cfe0df"/><path d="M0,0H44M0,0V44" stroke="#aac5c4" stroke-width="2.5"/></pattern>
<filter id="dif" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter><filter id="dif2" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2.2"/></filter>
</defs>"""


def persona(i, x, y, e, piel, pelo, ropa, pant, mujer, sentado=False, extra=""):
    """Adulto de 330 u de alto, pies en (x, y). Brazos girables: #i-bi, #i-bd (hombros en ∓44,-218)."""
    s = [f'<g id="{i}" transform="translate({x} {y}) scale({e})">', E(0, 0, 74, 10, "#000", 'opacity=".18"') if not sentado else ""]
    if not sentado:
        s += [R(-34, -120, 28, 114, pant, 'rx="10"'), R(6, -120, 28, 114, pant, 'rx="10"'),
              P("M-44,-2 q2,-16 20,-14 h16 v14 Z", "#3a302a"), P("M6,-2 v-14 h18 q18,0 20,14 Z", "#3a302a")]
    s += [f'<g id="{i}-cuerpo">']
    s += [f'<g id="{i}-bi"><path d="M-44,-212 Q-68,-168 -58,-120" stroke="{ropa}" stroke-width="25" fill="none" stroke-linecap="round"/>{C(-57,-108,13,piel)}</g>',
          P("M-52,-214 Q-48,-236 -14,-238 H14 Q48,-236 52,-214 L46,-104 Q0,-94 -46,-104 Z", ropa),
          P("M-52,-214 Q-48,-236 -14,-238 H0 V-98 Q-30,-98 -46,-104 Z", "#fff", 'opacity=".09"'),
          R(-12, -252, 24, 24, piel)]
    s += [f'<g id="{i}-cabeza">']
    if mujer:
        s.append(P("M-46,-290 Q-50,-340 0,-342 Q50,-340 46,-290 L50,-232 Q34,-222 26,-240 H-26 Q-34,-222 -50,-232 Z", pelo))
    s += [E(0, -288, 38, 42, piel), C(-38, -284, 7, piel) if not mujer else "", C(38, -284, 7, piel) if not mujer else "",
          P("M-40,-292 Q-42,-338 2,-338 Q44,-336 40,-292 Q30,-316 -4,-314 Q-30,-314 -40,-292 Z", pelo),
          f'<g id="{i}-ojos">{E(-14,-286,4.2,5.6,TIN)}{E(14,-286,4.2,5.6,TIN)}</g>',
          L("M-21,-300 q7,-5 14,-1", pelo, 4), L("M7,-301 q7,-4 14,1", pelo, 4),
          L("M-4,-276 q4,5 8,0", "#00000055", 3), L("M-10,-263 q10,6 20,0", "#8c4a3c", 3.6, f'id="{i}-boca"'),
          f'<g id="{i}-susto" opacity="0">{E(-14,-286,8.5,10,"#fff")}{E(14,-286,8.5,10,"#fff")}{C(-14,-286,3.8,TIN)}{C(14,-286,3.8,TIN)}{E(0,-261,6.5,8,"#5a2620")}</g>']
    if not mujer:
        s.append(P("M-15,-267 q15,-9 30,0 q-15,-3 -30,0 Z", pelo))
    s += ["</g>", f'<g id="{i}-bd"><path d="M44,-212 Q68,-168 58,-120" stroke="{ropa}" stroke-width="25" fill="none" stroke-linecap="round"/>{C(57,-108,13,piel)}{extra}</g>', "</g></g>"]
    return "".join(s)


LUPITA = dict(piel="#c98f68", pelo="#33241d", ropa="#a8433f", pant="#3f4d66", mujer=True)
TONO = dict(piel="#b67c56", pelo="#2a211c", ropa="#4d7a6b", pant="#4a4038", mujer=False)


def cuarto(x0, x1, pared, lado, piso, techo="#f1eadc", y0=500, y1=1000, d=105, a=46, b=74, fondo=""):
    X0, X1, Y0, Y1 = x0 + d, x1 - d, y0 + a, y1 - b
    s = [P(f"M{x0},{y0} H{x1} L{X1},{Y0} H{X0} Z", techo), P(f"M{x0},{y1} H{x1} L{X1},{Y1} H{X0} Z", piso),
         P(f"M{x0},{y0} L{X0},{Y0} V{Y1} L{x0},{y1} Z", lado), P(f"M{x1},{y0} L{X1},{Y0} V{Y1} L{x1},{y1} Z", lado),
         R(X0, Y0, X1 - X0, Y1 - Y0, pared)]
    s.append(P(f"M{x1},{y0} L{X1},{Y0} V{Y1} L{x1},{y1} Z", "#000", 'opacity=".07"'))
    s.append(L(f"M{X0},{Y0} V{Y1} M{X1},{Y0} V{Y1} M{X0},{Y1} H{X1}", "#00000022", 3))
    n = max(3, int((x1 - x0) / 130))                      # juntas del piso en fuga
    s.append(L(" ".join(f"M{x0+(x1-x0)*k/n:.0f},{y1} L{X0+(X1-X0)*k/n:.0f},{Y1}" for k in range(1, n)) + f" M{x0+d*.45:.0f},{y1-b*.45:.0f} H{x1-d*.45:.0f}", "#0000001f", 2.5))
    return "".join(s)


def ventana(x, y, w, h):
    return (R(x - 8, y - 8, w + 16, h + 16, "#f7f3ea") + R(x, y, w, h, "#a9cfe2", 'class="vidrio"') + P(f"M{x},{y+h} L{x+w*.55},{y} H{x+w*.8} L{x+w*.25},{y+h} Z", "#fff", 'opacity=".25"')
            + L(f"M{x+w/2},{y} V{y+h}", "#f7f3ea", 7))


def mancha(s=1.0):
    """Mancha de humedad que sube desde el piso, centrada en (0,0), ~340×210 u: bordes difusos y cercos de secado."""
    return (f'<g transform="scale({s})"><g filter="url(#dif)">' + P("M-178,100 Q-196,38 -150,2 Q-128,-22 -112,-34 Q-84,-84 -34,-62 Q-6,-104 40,-84 Q70,-72 88,-54 Q126,-58 132,-14 Q176,16 172,100 Z", "url(#hum)")
            + P("M-138,100 Q-150,50 -112,26 Q-92,-22 -44,-18 Q-8,-52 36,-34 Q70,-30 86,4 Q124,26 126,100 Z", "#5e4b30", 'opacity=".5"')
            + P("M-96,100 Q-100,66 -62,54 Q-30,16 14,26 Q58,20 74,58 Q92,72 90,100 Z", "#43331f", 'opacity=".45"') + "</g>"
            + L("M-168,92 Q-182,40 -142,8 Q-120,-14 -106,-26 Q-80,-72 -34,-52 Q-4,-92 38,-74 Q66,-62 84,-44 Q118,-46 124,-8 Q164,20 162,92", "#6d4f26", 3, 'opacity=".38" filter="url(#dif2)"')
            + "".join(E(x, y, r, r * .55, "#f6f1e6", 'opacity=".5" filter="url(#dif2)"') for x, y, r in [(-122, 34, 12), (-84, -22, 9), (-20, -58, 11), (44, -60, 8), (98, -20, 12), (134, 40, 9)])
            + "</g>")


def escamas(ids=""):
    """Pintura inflada: ampollas y placas levantadas; la última (#cae) se desprende."""
    pl = [(-84, -2, "-30,-12 -12,-22 14,-18 30,-4 22,14 0,9 -20,16"), (4, -38, "-34,-6 -10,-18 22,-14 32,4 12,13 -14,8 -28,12"), (74, 6, "-22,-14 6,-20 26,-8 22,12 2,8 -18,14"), (-42, 52, "-28,-10 -4,-18 24,-10 28,8 4,6 -20,12")]
    s = ""
    for x, y, q in pl:
        s += (f'<g transform="translate({x} {y})"><polygon points="{q}" fill="#3f301d" opacity=".5" transform="translate(5 9)" filter="url(#dif2)"/><polygon points="{q}" fill="#a88f66"/>'
              f'<polygon points="{q}" fill="#eadcc0" transform="translate(-2 -4) scale(.94 .86)"/></g>')
    q = "-24,-12 2,-18 24,-6 18,12 -2,8 -18,13"
    return s + f'<g id="{ids}cae"><g transform="translate(34 36)"><polygon points="{q}" fill="#a88f66"/><polygon points="{q}" fill="#eadcc0" transform="translate(-2 -4) scale(.94 .86)"/></g></g>'


def blocky(i, x, y, e):
    """Blocky clásico dentro de un SVG: pies en (x, y); e = escala sobre el dibujo de 600×700."""
    g = build.rig_svg(i, {"x": 300, "y": 556, "escala": 1})
    g = g[g.index(">", g.index("<svg")) + 1: g.rindex("</svg>")]
    return f'<g transform="translate({x - 300*e:.1f} {y - 556*e:.1f}) scale({e})">{g}</g>'


def etiqueta(i, x, y, txt, sub=""):
    w = max(len(txt) * 19, len(sub) * 14) + 56
    h = 92 if sub else 62
    return (f'<g id="{i}" opacity="0"><rect x="{x-w/2:.0f}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fbf6ea" stroke="#00000022" stroke-width="3"/>'
            + T(x, y + 42, txt, 31, TIN, 'text-anchor="middle"') + (T(x, y + 75, sub, 22, "#7a6a58", 'text-anchor="middle"', w=600) if sub else "") + "</g>")


def casa(mas=""):
    s = []
    for i, g in (("cielo-dia", "dia"), ("cielo-tarde", "tarde"), ("cielo-noche", "noc")):
        s.append(f'<g id="{i}" {"" if i == "cielo-dia" else "opacity=%s0%s" % (chr(34), chr(34))}>{R(-2600, -1500, 8400, 2540, f"url(#{g})")}'
                 + ("".join(C(-1500 + (k * 733) % 6200, -900 + (k * 389) % 1300, 3 + k % 3, "#fff", 'opacity=".7"') for k in range(50)) if g == "noc" else "") + "</g>")
    # cerros y casas vecinas (sin tocar): tonos apagados
    s.append(P("M-2600,1000 V640 L-1700,430 L-1250,560 L-700,250 L-430,330 L-180,190 L180,420 L700,340 L1500,560 L2300,380 L2900,520 L3700,300 L4600,520 L5800,420 V1000 Z", "#7f93a3", 'opacity=".55"'))
    for x, w, h, c in [(-900, 360, 520, "#b9ab98"), (-520, 420, 600, "#c4b7a4"), (3180, 430, 590, "#bfae9a"), (3640, 380, 500, "#c9bcaa"), (4050, 420, 610, "#b8aa97")]:
        s.append(R(x, 1000 - h, w, h, c) + R(x - 12, 1000 - h - 18, w + 24, 20, "#a3947f") + R(x + 60, 1000 - h + 130, 100, 110, "#8397a3") + R(x + w - 150, 1000 - h + 130, 90, 110, "#8397a3"))
    s.append(R(-2600, 1000, 8400, 1900, "url(#tierra)") + R(-2600, 1000, 8400, 16, "#5f7a45"))
    # losa de piso y cimientos
    s.append(R(-30, 1000, 3120, 34, "url(#conc)"))
    for x in (-30, 440, 810, 1840, 2410, 3060):
        s.append(P(f"M{x-6},1034 H{x+36} L{x+62},1130 H{x-32} Z", "#8f8a82"))
    # ---- patio
    s.append(R(-30, 560, 30, 440, "url(#blk)") + R(0, 560, 440, 440, "#cfc3ae") + P("M0,1000 H440 V930 H0 Z", "#b4ada2"))
    s.append(P("M250,952 H440 V976 Q340,984 250,952 Z", "#7fa3b0", 'opacity=".75" id="charco"'))
    s.append(R(300, 640, 70, 150, "#f2f2ee", 'rx="12"') + R(316, 742, 38, 26, "#4a5560") + C(335, 700, 9, "#c7c3ba") + L("M318,790 V860 M352,790 V860", "#b87333", 6))       # calentador
    s.append(R(60, 800, 130, 150, "#eceae4", 'rx="8"') + C(125, 884, 42, "#8fa2ac", 'stroke="#c9c5bb" stroke-width="8"') + R(74, 812, 102, 16, "#cfcbc0"))
    s.append('<g id="lamina">' + P("M-46,556 L452,520 V534 L-46,570 Z", "#93a1a8") + L(" ".join(f"M{x},{556-(x+46)*.072:.0f} v13" for x in range(-30, 450, 26)), "#76858d", 3) + "</g>")
    # ---- baño · sala-comedor · cocina · recámara
    s.append(cuarto(470, 810, "url(#azul)", "#bcd1d0", "#b7c4c2", d=70))
    s.append(P("M560,936 v-52 q0,-16 16,-16 h44 q16,0 16,16 v10 q-4,30 -26,34 v8 Z", "#f7f6f2") + R(556, 800, 40, 74, "#f7f6f2", 'rx="7"') + L("M700,926 V610 q0,-26 -26,-26 h-10", "#9aa4a6", 8) + P("M640,584 h36 l8,16 h-52 Z", "#9aa4a6"))
    s.append(cuarto(840, 1840, "#efe1c6", "#e2d0ae", "#c6a27c", d=120))
    s.append(ventana(1140, 600, 190, 150) + R(1140, 600, 190, 150, '#1b2746', 'id="ven-noche" opacity="0"'))
    s.append(f'<g id="mancha-casa" transform="translate(884 936) skewY(-32) scale(.21 .5)">{mancha()}</g>')
    s.append(L("M1360,546 V600", "#5b4a3a", 5) + P("M1316,636 Q1360,574 1404,636 Z", "#d98f3e") + E(1360, 638, 30, 9, "#fff1cf"))
    s.append(f'<ellipse id="halo-casa" cx="1360" cy="690" rx="330" ry="230" fill="url(#halo)" opacity="0"/>')
    # sala: sillón y mueble; comedor: mesa
    s.append(R(978, 842, 28, 70, "#6d4a2f") + R(1000, 838, 186, 92, "#6f8790", 'rx="18"') + R(984, 872, 218, 62, "#7e97a0", 'rx="16"') + L("M1093,876 V930", "#66808a", 4))
    s.append(f'<g id="g-lupita">{persona("lup", 1470, 968, 1.0, sentado=True, **LUPITA)}</g><g id="g-tono">{persona("ton", 1650, 968, 1.0, sentado=True, **TONO)}</g>')
    s.append(P("M1385,846 H1735 L1765,874 H1355 Z", "#a8754a") + R(1355, 874, 410, 16, "#7d5231") + R(1378, 890, 18, 96, "#7d5231") + R(1724, 890, 18, 96, "#7d5231"))
    s.append(f'<g id="ahorro">{R(1540, 800, 46, 56, "#dfeaea", 'rx="8" opacity=".9"')}{R(1546, 820, 34, 34, "#c9a13b", 'rx="5"')}{R(1536, 792, 54, 12, "#8a5b36", 'rx="4"')}</g>')
    s.append(P("M1610,852 l70,-4 l10,16 l-76,4 Z", "#fbf8ef", 'id="libreta-mini"') + L("M1622,858 l48,-3", "#8aa", 3))
    s.append(cuarto(1870, 2410, "#e6e4d3", "#d6d3bd", "#b9b0a0", d=90))
    s.append(R(1985, 790, 320, 14, "#8b8479") + R(1990, 804, 310, 122, "#d6b48a") + L("M2092,804 V926 M2196,804 V926", "#a98a63", 4) + R(1985, 580, 180, 92, "#d6b48a") + L("M2075,580 V672", "#a98a63", 4)
             + R(2210, 700, 86, 226, "#dfe2e2", 'rx="8"') + L("M2210,782 H2296", "#b9bebe", 4) + L("M2050,790 v-34 q0,-14 16,-14 h8", "#8f999c", 6))
    s.append(cuarto(2440, 3060, "#dfd6e0", "#cfc4d0", "#bfa283", d=100) + ventana(2820, 610, 130, 130))
    s.append(R(2560, 850, 300, 80, "#8a6a86", 'rx="12"') + R(2548, 790, 24, 146, "#7d5231") + R(2572, 832, 84, 34, "#f4f0ea", 'rx="12"') + R(2850, 860, 16, 76, "#7d5231"))
    # muros en corte
    for x in (440, 810, 1840, 2410, 3060):
        s.append(R(x, 500, 30, 500, "url(#blk)"))
    s.append(f'<rect id="muro-luz" x="804" y="494" width="42" height="512" rx="6" fill="#f2b84b" opacity="0"/>')
    # losa, impermeabilizante, pretiles
    s.append(R(430, 466, 2670, 34, "url(#conc)") + R(430, 458, 2670, 9, "#b0563d") + L("M900,456 q16,-16 34,-2 M1210,456 q12,-14 28,-2 M2160,456 q18,-18 36,-2 M1600,456 q12,-12 26,-2", "#8f4330", 6))
    s.append(E(720, 459, 120, 6, "#7b6a55", 'opacity=".8"') + E(720, 459, 82, 4, "#a08c70"))
    s.append(R(430, 396, 26, 70, "#d8cdb8") + R(3070, 396, 26, 70, "#d8cdb8") + R(424, 388, 38, 10, "#bdb09a") + R(3064, 388, 38, 10, "#bdb09a"))
    # tinaco a media losa
    s.append(R(2676, 440, 150, 18, "#8f8a82") + P("M2672,440 V286 Q2676,250 2716,240 H2786 Q2826,250 2830,286 V440 Z", "#c9a27a") + R(2716, 222, 70, 20, "#a8815c", 'rx="6"') + L("M2674,320 H2828 M2674,366 H2828 M2674,410 H2828", "#ad8860", 5) + L("M2672,424 H2600 V458", "#b87333", 7))
    s.append(P("M2690,430 V292 q6,-26 26,-34 l-4,172 Z", "#fff", 'opacity=".18"'))
    s.append(mas)
    # rótulos de cuartos y sospechosos
    for i, x, t in [("r-sala", 1340, "Sala y comedor"), ("r-cocina", 2140, "Cocina"), ("r-rec", 2750, "Recámaras"), ("r-bano", 640, "Baño"), ("r-patio", 215, "Patio")]:
        s.append(etiqueta(i, x, 1050, t))
    for i, x, y, t, u in [("o-azotea", 1150, 330, "La azotea", "dice el cuñado"), ("o-salitre", 1010, 600, "El salitre", "dice la vecina"), ("o-pintura", 1590, 560, "La pintura", "dice el de la tienda"), ("o-patio", 215, 660, "El patio", "dice Lupita")]:
        s.append(etiqueta(i, x, y, t, u))
    s.append(f'<g id="g-blocky">{blocky("bk-", 1240, 992, .36)}</g>')
    s.append(f'<rect id="noche-casa" x="-2600" y="-1500" width="8400" height="4400" fill="url(#luzC)" opacity="0"/>')
    return "".join(s)


def pared(mas=""):
    s = [R(-200, -200, 2320, 1100, "url(#muroF)")]
    s.append("".join(E((k * 397) % 1920, (k * 211) % 820, 60 + k % 5 * 18, 26, "#fff", 'opacity=".05"') for k in range(26)))
    s.append(P("M-200,880 H2120 V1300 H-200 Z", "#b98f68") + L(" ".join(f"M{960+(k-8)*170},880 L{960+(k-8)*330},1300" for k in range(17)) + " M-200,940 H2120 M-200,1040 H2120", "#00000026", 4))
    s.append(R(-200, 846, 2320, 36, "#f3ead8") + R(-200, 878, 2320, 7, "#00000022"))
    s.append(R(1240, 210, 250, 190, "#6d4a2f") + R(1258, 228, 214, 154, "#dbe5df") + P("M1258,382 L1330,300 L1380,350 L1420,310 L1472,382 Z", "#87a08c") + C(1420, 268, 16, "#efc873"))
    # manos de pintura (parches), mancha y pintura levantada
    s.append(f'<g id="g-mancha" transform="translate(1010 742)"><g id="mancha">{mancha(1.05)}</g><g id="escamas">{escamas()}</g></g>')
    s.append(f'<g id="mano"><rect id="mano-r" x="770" y="560" width="480" height="288" rx="40" fill="#ebdfc6"/></g>')
    s.append(f'<g id="g-mancha2" transform="translate(1010 742)" opacity="0">{mancha(1.05)}{escamas("b-")}</g>')
    s.append('<g id="panel" opacity="0">' + R(700, 470, 618, 378, "#6b4a2d") + "".join(R(700 + k * 62, 470, 58, 378, "#b08357" if k % 2 else "#a5784d") for k in range(10)) + R(692, 458, 634, 16, "#7d5231") + '<g id="panel-olor" opacity="0">' + "".join(L(f"M{x},440 q-22,-34 0,-66 q22,-34 0,-66", "#7c8a52", 9, 'opacity=".55"') for x in (860, 1000, 1140)) + "</g></g>")
    # contacto y mueble (derecha), lámpara y sillón (izquierda)
    s.append(R(1470, 690, 56, 78, "#fbfaf6", 'rx="8" stroke="#cbbfa8" stroke-width="4"') + R(1487, 710, 6, 16, TIN) + R(1503, 710, 6, 16, TIN) + C(1498, 744, 5, TIN))
    s.append(R(1600, 700, 420, 176, "url(#madera)") + R(1592, 688, 436, 18, "#8a5b36") + L("M1800,706 V872", "#6b4428", 5) + R(1650, 470, 400, 222, "#22262b", 'rx="10"') + P("M1650,692 L1800,470 H1880 L1730,692 Z", "#fff", 'opacity=".05"'))
    s.append(E(300, 1010, 330, 34, "#000", 'opacity=".16"') + R(-60, 600, 380, 300, "#6f8790", 'rx="46"') + R(-80, 760, 460, 200, "#7e97a0", 'rx="40"') + R(300, 690, 96, 270, "#6a838c", 'rx="36"') + R(0, 950, 26, 50, "#5b3d26") + R(330, 950, 26, 50, "#5b3d26"))
    s.append(L("M560,900 V420", "#4d4036", 11) + E(560, 904, 66, 14, "#4d4036") + P("M470,430 L508,290 H612 L650,430 Z", "#e8b872"))
    # meses que duró cada mano
    for i, t in (("m1", "5 meses"), ("m2", "7 meses")):
        s.append(f'<g id="{i}" opacity="0">{R(890, 440, 240, 74, "#fbf6ea", 'rx="14"')}{T(1010, 491, t, 38, TIN, 'text-anchor="middle"')}</g>')
    rod = L("M57,-100 V-34", "#8a8f94", 6) + R(30, -36, 54, 26, "#f3efe4", 'rx="8" stroke="#c9bfa8" stroke-width="2"')
    s.append(f'<g id="g-pintor" opacity="0">{persona("pin", 330, 985, 2.05, extra=rod, **TONO)}</g>')
    s.append(mas)
    s.append(R(-200, -200, 2320, 1500, "url(#luzP)", 'id="noche-pared" opacity="0"') + f'<ellipse id="halo-pared" cx="560" cy="420" rx="420" ry="340" fill="url(#halo)" opacity="0"/>')
    return "".join(s)


ITEMS = ["Piso de la sala", "Abrir la cocina", "Fachada", "Contacto de la tele", "Puerta del baño", "Impermeabilizar", "Escalón de la entrada"]


def libreta():
    s = [R(-300, -300, 2520, 1700, "url(#mesaG)"), "".join(L(f"M-300,{y} Q700,{y+26} 2220,{y-14}", "#00000018", 5) for y in range(-240, 1360, 74))]
    s.append(C(1620, 260, 132, "#e9e2d4") + C(1620, 260, 108, "#f8f3e8") + C(1620, 260, 88, "#4b2d1b") + E(1596, 236, 34, 18, "#7a4c2f", 'opacity=".7"') + L("M1744,214 q74,40 6,96", "#e9e2d4", 24))
    s.append('<g transform="rotate(-2.2 860 540)">' + R(436, 76, 880, 1120, "#00000040", 'rx="14"') + R(420, 60, 880, 1120, "#fbf7ea", 'rx="14"'))
    s.append("".join(L(f"M440,{y} H1280", "#a9c3d6", 2.5, 'opacity=".8"') for y in range(212, 1180, 84)) + L("M540,70 V1170", "#d98d86", 3))
    s.append("".join(C(860 + (k - 6.5) * 62, 72, 11, "#5b4632") + L(f"M{860+(k-6.5)*62:g},74 v-40", "#b9b9b9", 8) for k in range(14)))
    s.append(T(572, 172, "Arreglos de la casa", 56, "#33506b", fam="EB Garamond", extra=IT))
    for k, t in enumerate(ITEMS):
        y = 284 + k * 84
        s.append(f'<clipPath id="cl{k}"><rect id="clr{k}" x="540" y="{y-62}" width="720" height="86"/></clipPath><g clip-path="url(#cl{k})">{T(572, y, "– " + t, 58, "#2e2a28", fam="EB Garamond", extra=IT)}</g>')
    s.append(f'<g id="mas" opacity="0">{T(572, 284 + 7*84, "… catorce en total", 54, "#a8433f", fam="EB Garamond", extra=IT)}</g>')
    s.append(f'<clipPath id="clq"><rect id="clrq" x="540" y="900" width="740" height="150"/></clipPath><g clip-path="url(#clq)">{T(572, 284 + 8*84, "¿Qué pasa si no lo arreglo?", 66, "#a8433f", fam="EB Garamond", extra=IT)}{L("M574,976 q300,14 600,-4", "#a8433f", 5)}</g>')
    s.append("</g>")
    s.append(f'<g id="lapiz"><g transform="rotate(132)">{R(-15, -330, 30, 280, "#e3a63a")}{R(-5, -330, 10, 280, "#f0bd5c")}{P("M-15,-50 L0,0 L15,-50 Z", "#ecd2a6")}{P("M-5,-17 L0,0 L5,-17 Z", TIN)}{R(-15, -356, 30, 28, "#c56b62")}</g></g>')
    return "".join(s)
