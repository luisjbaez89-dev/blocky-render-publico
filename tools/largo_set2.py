"""Escenarios de detalle y añadidos de los capítulos 2 a 10 (1920×1080 cada panel; algunos sets tienen dos paneles, x+2200)."""
from largo_set import *  # noqa
import largo_set as B

COBRE, AGUA, AMAR, ROJO = "#b87333", "#5fa9c4", "#e8a93b", "#b2443c"


def g(i, cont, op=0, extra=""):
    return f'<g id="{i}" opacity="{op}" {extra}>{cont}</g>'


def flecha(x, y0, y1, c=ROJO, w=12):
    s = 1 if y1 > y0 else -1
    return L(f"M{x},{y0} V{y1-s*w*1.6:.0f}", c, w) + P(f"M{x-w*1.9:.0f},{y1-s*w*2.2:.0f} H{x+w*1.9:.0f} L{x},{y1} Z", c)


def rot(x, y, t, size=34, c=TIN):
    w = len(t) * size * .6 + 50
    return R(x - w / 2, y, w, size * 1.85, "#fbf6ea", 'rx="14" stroke="#00000022" stroke-width="3"') + T(x, y + size * 1.27, t, size, c, 'text-anchor="middle"')


def gota(s=1.0):
    return f'<g transform="scale({s})">{P("M0,-26 Q18,4 14,14 Q8,26 0,26 Q-8,26 -14,14 Q-18,4 0,-26 Z", AGUA)}{E(-5, 10, 3, 7, "#fff", chr(111)+"pacity=" + chr(34) + ".6" + chr(34))}</g>'


# ------------------------------------------------------------------ añadidos a la casa
def casa_mas():
    s = []
    # agua de lluvia que baja por la losa: así se delataría una gotera
    s.append(g("c-gotera", P("M1440,546 q60,34 150,20 q110,24 210,-8 l40,-12 v90 q-24,40 -60,10 q-40,-30 -90,-10 q-60,20 -110,-30 q-60,10 -140,-72 Z", "#8a7047", 'opacity=".6" filter="url(#dif)"')
               + L("M1760,600 V760 M1720,590 V690", "#7a5b30", 7, 'opacity=".5"')))
    s.append(g("c-seco", L("M902,560 V846", AMAR, 7, 'stroke-dasharray="4 20"') + rot(1010, 690, "seco", 28)))
    # patio: antes abierto, después encerrado
    s.append(g("p-abierto", R(-60, 380, 498, 186, "#a9cbdc") + R(-60, 380, 498, 186, "#cfe0e4", 'opacity=".5"')))
    s.append(g("p-tapa", R(2, 560, 436, 62, "#aeb8bb") + L(" ".join(f"M{x},560 v62" for x in range(22, 438, 24)), "#94a0a4", 3) + R(196, 626, 92, 374, "#94724f", 'rx="4"') + C(276, 820, 6, "#e6c46a"), 1))
    s.append(g("humo-sube", "".join(E(335 + (k % 3 - 1) * 22, 610 - k * 46, 30 + k * 7, 22 + k * 4, "#eceff0", 'opacity=".55" filter="url(#dif)"') for k in range(6))))
    s.append(g("humo-queda", "".join(E(60 + (k * 97) % 350, 640 + (k * 53) % 250, 92, 44, "#8b8f92", 'opacity=".42" filter="url(#dif)"') for k in range(12))))
    s.append(g("humo-bano", "".join(E(520 + (k * 71) % 240, 580 + (k * 47) % 260, 76, 38, "#8b8f92", 'opacity=".34" filter="url(#dif)"') for k in range(8))))
    s.append(g("flama", P("M335,742 q16,14 9,24 q-9,8 -18,0 q-7,-10 9,-24 Z", "#4aa6e0") + P("M335,752 q8,8 4,13 q-4,4 -8,0 q-4,-5 4,-13 Z", "#f7d25a"), 1))
    s.append(g("chimenea", R(325, 470, 20, 172, "#aeb6ba") + P("M312,470 h46 l-10,-18 h-26 Z", "#8d979c")))
    s.append(g("patio-pend", P("M0,1000 H440 V962 L0,990 Z", "#9b958b") + L("M400,950 L90,972", AMAR, 7) + P("M90,972 l26,-14 l3,26 Z", AMAR)))
    # agua: de la calle al tinaco y del tinaco a las llaves (recorrido general, sin ubicar la fuga)
    s.append(g("ruta-calle", L("M3300,1016 H3120 V360 H2832", "#3f86a6", 12) + L("M3300,1016 H3120 V360 H2832", "#9ed3e6", 5, 'class="corre" stroke-dasharray="26 26"') + rot(3270, 870, "de la calle", 30)))
    s.append(g("ruta-casa", L("M2600,448 H2140 V742 M2140,448 H700 V584", "#3f86a6", 12) + L("M2600,448 H2140 V742 M2140,448 H700 V584", "#9ed3e6", 5, 'class="corre" stroke-dasharray="26 26"') + rot(1400, 360, "del tinaco a las llaves", 30)))
    # peso del tinaco
    s.append(g("carga-mal", flecha(2751, 520, 700) + rot(2751, 712, "más de 1 tonelada", 28, ROJO)))
    s.append(g("carga-bien", f'<g opacity=".55">{P("M2350,440 V286 Q2354,250 2394,240 H2464 Q2504,250 2508,286 V440 Z", "#e8d3ab")}</g>' + flecha(2425, 512, 980, "#4d7a6b") + rot(2300, 330, "sobre un muro", 28, "#3c6557")))
    s.append(g("lampara", P("M2560,900 L2470,540 H3010 Z", "#ffe9b0", 'opacity=".42" filter="url(#dif)"') + R(2540, 892, 40, 20, TIN, 'rx="6"')))
    # humedad bajo el piso, y marcas de foco
    s.append(g("hum-piso", E(985, 1000, 150, 22, "#4c3a24", 'opacity=".75" filter="url(#dif)"') + E(980, 966, 120, 26, "#5e4b30", 'opacity=".5" filter="url(#dif)"')))
    for i, x, y, r in [("f-cal", 335, 715, 100), ("f-cable", 930, 830, 90), ("f-tin", 2751, 345, 130), ("f-azo", 1500, 452, 90), ("f-fuga", 870, 890, 100), ("f-patio", 340, 962, 90), ("f-piso", 1300, 965, 110), ("f-coc", 2130, 790, 150), ("f-san", 610, 868, 90)]:
        s.append(g(i, C(x, y, r, AMAR, 'fill-opacity=".16"') + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{AMAR}" stroke-width="9"/>'))
    s.append(g("muro-coc", R(1834, 494, 42, 512, AMAR, 'rx="6" opacity=".6"')))
    # gente en otros lugares
    s.append(g("azo-lup", persona("alup", 1010, 458, .92, **LUPITA)) + g("azo-ton", persona("aton", 1230, 458, .92, **TONO)))
    s.append(g("pat-lup", persona("plup", 236, 990, .92, **LUPITA)) + g("pat-ton", persona("pton", 120, 990, .92, **TONO)))
    s.append(g("coc-ton", persona("cton", 1690, 985, 1.0, **TONO)) + g("ban-plo", persona("bplo", 655, 985, .95, "#a06a48", "#3a3029", "#40597a", "#33404f", False)) + g("rec-lup", persona("rlup", 2950, 985, .95, **LUPITA)))
    return "".join(s)


def pared_mas(antes=False):
    """antes=True: lo que va detrás de la gente y de la noche."""
    s = []
    s.append(g("raya", L("M838,846 Q826,760 884,716 Q930,640 1000,650 Q1080,614 1130,668 Q1200,700 1196,846", "#4a4a4a", 5) + T(1206, 690, "12 feb", 40, "#4a4a4a", IT, fam="EB Garamond")))
    s.append(g("cable-ext", R(1440, 772, 116, 34, "#f0ede4", 'rx="8" stroke="#bdb39e" stroke-width="3"') + "".join(R(1454 + k * 34, 782, 20, 14, TIN, 'rx="3"') for k in range(3))
               + L("M1498,770 V750", "#eee", 7) + L("M1540,806 Q1500,872 1240,866 Q960,884 620,872 Q470,880 430,900", "#d9d3c4", 9) + L("M1610,740 Q1560,740 1520,776", TIN, 6)))
    s.append(g("calefactor", R(392, 846, 190, 150, "#5a6066", 'rx="14"') + "".join(R(410, 868 + k * 32, 154, 14, "#ef8a4a", 'rx="7"') for k in range(3)) + R(410, 990, 26, 18, TIN) + R(538, 990, 26, 18, TIN)))
    s.append(g("calor", C(1470, 788, 74, "#ef6a3a", 'opacity=".5" filter="url(#dif)"')))
    s.append(g("cruz", L("M960,560 L1040,630 M1040,560 L960,630", "#fbfbf5", 13) + L("M960,560 L1040,630 M1040,560 L960,630", "#8fa0ab", 3, 'opacity=".6"')))
    s.append(g("limpia", R(740, 520, 540, 326, "#e2d4b8", 'rx="60" filter="url(#dif)"')))
    s.append(g("resane", P("M850,846 Q840,640 1000,620 Q1180,630 1176,846 Z", "#cfc6b6", 'filter="url(#dif2)"')))
    s.append(g("pr-lup", persona("wlup", 700, 990, 1.95, **LUPITA)) + g("pr-ton", persona("wton", 1330, 990, 1.95, **TONO)))
    ap = L("M57,-100 V-70", TIN, 6) + C(57, -58, 17, "#4a5560") + C(57, -58, 9, "#9ed3e6")
    s.append(g("pr-plo", persona("wplo", 760, 990, 1.98, "#a06a48", "#3a3029", "#40597a", "#33404f", False, extra=ap) + ""))
    s.append(g("pr-bk", blocky("bw-", 640, 985, .62)))
    return "".join(s)


# ------------------------------------------------------------------ sets de detalle
def losa():
    """Panel 1: corte de la azotea. Panel 2 (x+2200): la tabla entre dos sillas."""
    s = [R(-300, -300, 2520, 900, "url(#dia)"), R(-300, 430, 2520, 330, "url(#conc)"), R(-300, 760, 2520, 700, "#efe4cf")]
    s.append(P("M-300,398 H620 Q700,398 760,360 Q830,322 900,352 Q960,384 1040,398 H2220 V430 H-300 Z", "#b0563d") + L("M-300,398 H620 Q700,398 760,360 Q830,322 900,352 Q960,384 1040,398 H2220", "#8f4330", 6))
    s.append("".join(C(x, 672, 21, "#5d666c") + C(x - 5, 666, 7, "#8a949a") for x in range(-160, 2200, 210)) + L("M-300,640 H2220", "#5d666c", 15))
    s.append(g("l-oxido", "".join(C(x, 672, 31, "#a4532a", 'opacity=".85" filter="url(#dif2)"') for x in (680, 890, 1100)) + L("M600,640 H1180", "#a4532a", 22, 'opacity=".9"')))
    s.append(g("l-charco", P("M560,398 Q700,404 760,372 Q820,346 900,364 Q980,404 1160,398 Q1100,376 1010,372 H640 Q590,376 560,398 Z", AGUA, 'opacity=".8"'), 1))
    s.append(g("l-baja", L("M880,380 Q860,470 890,560 Q900,610 890,640", AGUA, 15, 'opacity=".85"') + E(890, 600, 120, 60, "#4c6470", 'opacity=".45" filter="url(#dif)"')))
    s.append(g("l-truena", P("M720,760 l70,-54 l90,20 l80,-26 l110,60 Z", "#efe4cf") + L("M790,706 l-30,-50 M960,700 l26,-44 M880,726 l4,-40", TIN, 6) + "".join(P(f"M{x},{y} l34,-16 l20,24 l-30,16 Z", "#a9a59e") for x, y in ((760, 830), (900, 880), (1010, 822)))))
    s.append(g("l-rot1", rot(1440, 300, "impermeabilizante", 34)) + g("l-rot2", rot(1440, 520, "concreto", 34)) + g("l-rot3", rot(1440, 700, "acero", 34)))
    x = 2200
    s.append(R(x - 70, -300, 2600, 1700, "#e9dcc3") + R(x - 70, 850, 2600, 600, "#c6a27c") + R(x - 70, 838, 2600, 14, "#f3ead8"))
    for a in (x + 380, x + 1440):
        s.append(R(a, 640, 180, 26, "#7d5231", 'rx="6"') + R(a + 4, 666, 20, 260, "#7d5231") + R(a + 156, 666, 20, 260, "#7d5231"))
    s.append(R(x + 352, 410, 22, 516, "#8a5b36") + R(x + 1626, 410, 22, 516, "#8a5b36"))
    s.append(f'<path id="tabla" d="M{x+400},628 Q{x+1000},630 {x+1600},628" fill="none" stroke="#a8754a" stroke-width="30" stroke-linecap="round"/>')
    s.append(f'<g id="tabla-p">{persona("tbl", x + 1000, 614, 1.35, **TONO)}</g>')
    return "".join(s)


def tanque():
    """Tinaco en corte: nivel (#tq-agua), cinta (#tq-cinta) y cielo de día/noche."""
    s = [R(-300, -300, 2520, 1700, "url(#tarde)"), g("tq-noche", R(-300, -300, 2520, 1700, "url(#noc)") + "".join(C((k * 311) % 1900, (k * 173) % 620, 3 + k % 2, "#fff", 'opacity=".7"') for k in range(34))),
         g("tq-dia", R(-300, -300, 2520, 1700, "url(#dia)")), R(-300, 960, 2520, 500, "#b0563d"), R(-300, 960, 2520, 12, "#8f4330"), R(560, 900, 800, 62, "#8f8a82", 'rx="6"')]
    s.append(P("M540,900 V330 Q548,210 760,176 H1160 Q1372,210 1380,330 V900 Z", "#a8815c") + P("M572,880 V338 Q580,236 768,206 H1152 Q1340,236 1348,338 V880 Z", "#4b3a2b"))
    s.append('<clipPath id="cl-tq"><path d="M572,880 V338 Q580,236 768,206 H1152 Q1340,236 1348,338 V880 Z"/></clipPath><g clip-path="url(#cl-tq)"><g id="tq-agua">' + R(560, 430, 800, 700, "#4f9ab8") + R(560, 430, 800, 90, "#74b8d1") + R(560, 430, 800, 9, "#cdeaf2") + "</g></g>")
    s.append(f'<g id="tq-tapa">{R(840, 130, 240, 50, "#8a6644", "rx=" + chr(34) + "14" + chr(34))}</g>')
    s.append(L("M1380,300 H1560 V60", COBRE, 20) + g("tq-llave", C(1470, 300, 34, ROJO) + L("M1440,262 H1500", ROJO, 14), 1))
    s.append(L("M1380,850 H1640 V1300", COBRE, 20))
    s.append(g("tq-cinta", R(610, 416, 250, 28, "#f3f0e6", 'transform="rotate(-1.2 735 430)"') + R(610, 416, 40, 28, "#dcd6c4")))
    s.append(g("tq-dedo", L("M900,430 H990 M900,466 H990", "#fbf6ea", 6) + L("M945,430 V466", AMAR, 8) + rot(1130, 414, "medio dedo", 36)))
    s.append(g("tq-igual", rot(1130, 398, "exactamente en la cinta", 34, "#3c6557")))
    return "".join(s)


def medidor():
    s = [R(-300, -300, 2520, 900, "#d9c8a9"), R(-300, 560, 2520, 40, "#a9a59e"), R(-300, 600, 2520, 800, "#bdb8b0"), L("M200,600 L-60,1300 M1000,600 L1000,1300 M1760,600 L2040,1300", "#99948b", 6)]
    s.append(R(-300, 40, 700, 520, "#94724f") + L("M-60,40 V560 M160,40 V560", "#7a5b3c", 6))
    s.append(g("md-ton", persona("mton", 520, 1000, 1.75, sentado=True, **TONO), 1) + g("md-vec", persona("mvec", 1650, 905, 1.7, "#c99b78", "#8b8b8b", "#8a7a4a", "#4a4a55", False)))
    s.append(E(1060, 1000, 330, 40, "#000", 'opacity=".2"') + R(780, 470, 560, 520, "#5d666c", 'rx="40"') + R(560, 700, 230, 70, COBRE) + R(1330, 700, 230, 70, COBRE) + C(1060, 720, 220, "#f7f5ee", 'stroke="#3c4449" stroke-width="18"'))
    s.append("".join(R(938 + k * 50, 612, 44, 62, "#22262b", 'rx="5"') + T(960 + k * 50, 658, n, 42, "#fff", 'text-anchor="middle"') for k, n in enumerate("00482")) + T(1060, 712, "m³", 30, "#6a6a6a", 'text-anchor="middle"'))
    s.append(C(1060, 810, 74, "#fff", 'stroke="#b9b4a8" stroke-width="5"') + "".join(L(f"M1060,744 v12", "#777", 4, f'transform="rotate({a} 1060 810)"') for a in range(0, 360, 36)) + f'<g id="md-aguja">{L("M1060,822 V754", ROJO, 8)}{C(1060, 810, 11, ROJO)}</g>')
    s.append(g("md-nada", rot(1060, 380, "no se mueve", 40)))
    return "".join(s)


def electrico():
    """Panel 1: cable grueso y delgado. Panel 2 (x+2200): centro de carga con su pastilla."""
    s = [R(-300, -300, 2520, 1700, "#e4dcc9")]
    for y, h, c, n in ((330, 130, "#4d7a6b", "cable grueso"), (740, 46, "#b9b1a0", "cable delgado")):
        s.append(R(-300, y - h / 2, 2520, h, c) + R(-300, y - h / 2, 2520, h * .3, "#fff", 'opacity=".18"') + rot(300, y - h / 2 - 96, n, 36))
    s.append(g("e-rojo", R(-300, 700, 2520, 80, "#ef6a3a", 'opacity=".55" filter="url(#dif)"') + R(-300, 717, 2520, 46, "#d9552b")))
    s.append('<g id="e-f1">' + "".join(C(x, 330 + (k % 3 - 1) * 30, 13, "#ffe08a") for k, x in enumerate(range(-900, 2300, 90))) + '</g><g id="e-f2">' + "".join(C(x, 740, 12, "#ffe08a") for x in range(-900, 2300, 46)) + "</g>")
    x = 2200
    s.append(R(x - 70, -300, 2600, 1700, "#dfd3bb") + R(x + 620, 130, 680, 820, "#8b959b", 'rx="22"') + R(x + 660, 170, 600, 740, "#6d777d", 'rx="12"'))
    for k in range(3):
        y = 230 + k * 220
        i = ' id="pastilla"' if k == 1 else ""
        s.append(R(x + 720, y, 480, 170, "#25292e", 'rx="12"') + f'<g{i}>{R(x + 890, y + 45, 150, 80, "#f0ede4", "rx=" + chr(34) + "10" + chr(34))}</g>' + T(x + 760, y + 98, "ON", 30, "#8fd19e") + T(x + 1120, y + 98, "OFF", 28, "#b9b9b9"))
    s.append(g("e-grande", R(x + 700, 430, 520, 210, "#7a2f2a", 'rx="14"') + R(x + 840, 480, 220, 110, "#f0ede4", 'rx="12"') + rot(x + 1530, 480, "una más grande", 34, ROJO)))
    s.append(g("e-salta", rot(x + 1530, 480, "se bota: protege", 34)) + g("e-ok", rot(x + 1530, 480, "la correcta", 34, "#3c6557")))
    return "".join(s)


def piso():
    """Losetas en fuga hasta la pared. Las cinco junto a la pared (#ps-hueco) suenan huecas."""
    s = [R(-300, -300, 2520, 620, "url(#muroF)") + R(-300, 292, 2520, 34, "#f3ead8"), f'<g id="ps-m0"><g transform="translate(960 292) scale(1.5 1.25)">{mancha()}</g></g>' + R(-300, 292, 2520, 34, "#f3ead8", 'opacity=".75"')]
    ys = [326, 440, 610, 850, 1500]
    X = lambda k, y: 960 + (k - 3.5) * (250 + (y - 326) * .34)
    for r in range(4):
        for k in range(-1, 8):
            a, b = ys[r], ys[r + 1]
            c = ["#c9a079", "#c29a74", "#cfa780"][(k * 2 + r) % 3]
            q = f"M{X(k,a):.0f},{a} L{X(k+1,a):.0f},{a} L{X(k+1,b):.0f},{b} L{X(k,b):.0f},{b} Z"
            s.append(P(q, c, 'stroke="#8d6f52" stroke-width="7"'))
    hue = "".join(P(f"M{X(k,326):.0f},326 L{X(k+1,326):.0f},326 L{X(k+1,440):.0f},440 L{X(k,440):.0f},440 Z", "#5e4b30", 'opacity=".5"') for k in range(1, 6))
    s.append(g("ps-hueco", hue))
    s.append(g("ps-nuevas", "".join(P(f"M{X(k,ys[r]):.0f},{ys[r]} L{X(k+2,ys[r]):.0f},{ys[r]} L{X(k+2,ys[r+1]):.0f},{ys[r+1]} L{X(k,ys[r+1]):.0f},{ys[r+1]} Z", "#eadfca" if (k // 2 + r) % 2 else "#e4d7bf", 'stroke="#cdbfa4" stroke-width="4"') for r in range(4) for k in (-1, 1, 3, 5, 7))))
    s.append(g("ps-mancha", f'<g transform="translate(960 292) scale(1.7 1.5)">{mancha()}</g>'))
    s.append(g("ps-rota", P("M760,330 L900,326 L1120,330 L1200,470 L1090,600 L880,570 L720,480 Z", "#4c3a24") + L("M760,330 L620,300 M1200,470 L1380,520 M720,480 L560,560 M1090,600 L1140,760", "#6b5638", 7) + "".join(P(f"M{x},{y} l70,-22 l36,44 l-66,30 Z", "#eadfca", 'stroke="#a8977a" stroke-width="4"') for x, y in ((600, 620), (1240, 590), (1000, 690)))))
    s.append('<g id="moneda" opacity="0"><g id="moneda-g">' + E(0, 8, 46, 14, "#000", 'opacity=".25"') + C(0, -40, 44, "#c9a13b", 'stroke="#8f6f22" stroke-width="7"') + C(0, -40, 28, "#dcb955") + "</g>" + f'<g id="onda" opacity="0"><ellipse cx="0" cy="4" rx="80" ry="24" fill="none" stroke="#fbf6ea" stroke-width="7"/></g></g>')
    s.append(g("ps-oferta", '<g transform="translate(1500 700) rotate(5)">' + R(-230, -170, 460, 340, "#fbf6ea", 'rx="16" stroke="#00000022" stroke-width="3"') + R(-190, -130, 170, 170, "#e4d7bf", 'stroke="#cdbfa4" stroke-width="5"') + T(90, -60, "OFERTA", 44, ROJO, 'text-anchor="middle"') + T(90, 0, "hasta el", 32, TIN, 'text-anchor="middle"') + T(90, 42, "domingo", 38, TIN, 'text-anchor="middle"') + T(0, 118, "Loseta color arena", 34, TIN, 'text-anchor="middle"') + "</g>"))
    return "".join(s)


def muro():
    """Blocky en su lugar dentro de un muro de carga: la losa arriba, el peso bajando."""
    s = [R(-300, -300, 2520, 1700, "#e6e4d3"), R(-300, 90, 2520, 110, "url(#conc)"), R(-300, 980, 2520, 60, "url(#conc)"), R(-300, 1040, 2520, 400, "url(#tierra)")]
    bw, bh = 300, 195
    for r in range(4):
        for k in range(-1, 6):
            x, y = 360 + k * bw - (bw / 2 if r % 2 else 0), 200 + r * bh
            if x < 200 or x + bw > 1720 or (r == 2 and k == 2):
                continue
            s.append(R(x + 4, y + 4, bw - 8, bh - 8, "#a8a29e", 'rx="10" stroke="#8a847f" stroke-width="5"') + R(x + 40, y + 62, 84, 74, "#8f8983", 'rx="8"') + R(x + 176, y + 62, 84, 74, "#8f8983", 'rx="8"'))
    s.append(R(960, 590, 300, 195, "#4a4540") + g("m-bk", blocky("bm-", 1110, 782, .47), 1))
    s.append(g("m-peso", "".join(flecha(x, 210, 372) for x in (420, 760, 1110, 1460)) + rot(1110, 114, "el peso de la losa", 34)))
    s.append(g("m-ing", persona("ming", 240, 980, 1.9, "#c99b78", "#5b4030", "#7a6fa0", "#3a3f4a", True)) + g("m-viga", R(230, 200, 1460, 86, "#6d777d") + R(230, 200, 1460, 14, "#8b959b") + R(230, 270, 1460, 16, "#59636a")))
    return "".join(s)


def desague():
    s = [R(-300, -300, 2520, 1000, "#e6e4d3"), R(-300, 700, 2520, 80, "url(#conc)"), R(-300, 780, 2520, 600, "url(#tierra)")]
    s.append(R(140, 400, 420, 24, "#8b8479") + R(160, 424, 380, 276, "#d6b48a") + L("M350,424 V700", "#a98a63", 5) + L("M300,400 v-90 q0,-26 28,-26 h24 v28", "#8f999c", 14) + P("M280,424 h150 v40 q-75,30 -150,0 Z", "#c9d0d2"))
    s.append(R(1650, 560, 90, 760, "#cfd5d6") + R(1640, 540, 110, 30, "#b9c1c3"))
    s.append('<g id="ds-bien">' + L("M356,470 V806 L1690,920", "#dfe4e4", 64) + L("M356,470 V806 L1690,920", AGUA, 26, 'opacity=".85"') + L("M356,470 V806 L1690,920", "#e2f3f8", 8, 'class="corre" stroke-dasharray="26 26"') + "</g>")
    s.append(g("ds-cota", rot(1030, 960, "unos 2 cm de caída por cada metro", 38)))
    s.append(g("ds-mal", L("M356,470 V840 L1690,832", "#dfe4e4", 64) + L("M356,640 V840 L1500,833", "#7c7a4a", 44, 'opacity=".9"') + "".join(L(f"M{x},280 q-24,-36 0,-70 q24,-36 0,-70", "#7c8a52", 11, 'opacity=".6"') for x in (330, 420, 510)) + rot(1030, 960, "plano o de subida: se estanca", 38, ROJO)))
    return "".join(s)


def dentro():
    """El hueco en el muro: tubo viejo, unión que gotea; luego tubo nuevo y manómetro."""
    s = [R(-300, -300, 2520, 1700, "url(#muroF)")]
    s.append(P("M420,110 L980,70 L1500,130 L1560,520 L1500,960 L900,1010 L430,950 L380,560 Z", "#8f8a82") + P("M462,150 L980,116 L1456,168 L1512,520 L1456,920 L900,962 L472,908 L428,560 Z", "#3d3732"))
    s.append(P("M470,560 L900,560 L900,962 L472,908 L428,560 Z M1060,560 H1510 L1456,920 L1060,944 Z", "#5a4a38", 'opacity=".55"') + L("M446,420 H1500 M440,700 H1490", "#2c2723", 10))
    s.append('<g id="dn-viejo">' + R(905, 100, 130, 880, "#8a7a5c") + R(905, 100, 34, 880, "#fff", 'opacity=".12"') + "".join(E(930 + (k * 37) % 90, 180 + k * 74, 20, 11, "#5f7d6b", 'opacity=".6"') for k in range(10)) + R(874, 440, 192, 130, "#74664c", 'rx="14"') + L("M880,470 H1060 M880,540 H1060", "#584c38", 8) + E(1040, 560, 40, 18, "#a4532a", 'opacity=".8"') + "</g>")
    s.append('<g id="dn-humedo">' + P("M900,580 Q860,760 840,962 H1130 Q1100,760 1060,580 Z", "#1f1b18", 'opacity=".55" filter="url(#dif)"') + "</g>")
    s.append(f'<g transform="translate(1046 588)"><g id="gota1" opacity="0">{gota(1.0)}</g></g>')
    s.append(g("dn-nuevo", R(905, 100, 130, 880, "#e9eeee") + R(905, 100, 34, 880, "#fff", 'opacity=".6"') + L("M905,100 V980 M1035,100 V980", "#b9c4c6", 5) + R(884, 440, 172, 110, "#d3dcdd", 'rx="14"')))
    s.append(g("dn-man", R(1035, 470, 190, 46, COBRE) + C(1350, 494, 158, "#3c4449") + C(1350, 494, 136, "#fbf8ef") + "".join(L("M1350,374 v22", "#555", 6, f'transform="rotate({a} 1350 494)"') for a in range(-120, 121, 30)) + f'<g id="dn-aguja">{L("M1350,510 V396", ROJO, 9)}</g>' + C(1350, 494, 14, ROJO)))
    s.append(g("dn-hora", rot(1350, 684, "1 hora", 38)))
    return "".join(s)


HOJAS = [("h1", "Esto primero", "#b2443c", ["El calentador", "Los cables de la sala", "Revisar el tinaco"]), ("h2", "El agua", "#33749a", ["La fuga ✓", "La azotea", "Pendiente del patio"]),
         ("h3", "Lo escondido", "#7a6a3a", ["Tubos por el piso", "Cables por el muro"]), ("h4", "Lo que se ve", "#4d7a6b", ["El piso", "La pintura", "La cocina"])]


def hojas():
    s = [R(-900, -300, 3800, 1700, "url(#mesaG)"), "".join(L(f"M-900,{y} Q700,{y+26} 2900,{y-14}", "#00000018", 5) for y in range(-240, 1360, 74))]
    for k, (i, t, c, it) in enumerate(HOJAS):
        x = 60 + k * 460
        cont = R(12, 14, 420, 720, "#00000040", 'rx="12"') + R(0, 0, 420, 720, "#fbf7ea", 'rx="12"') + R(0, 0, 420, 96, c, 'rx="12"') + R(0, 60, 420, 36, c) + T(210, 64, t, 40, "#fff", 'text-anchor="middle"')
        cont += "".join(L(f"M24,{y} H396", "#a9c3d6", 2.5, 'opacity=".8"') for y in range(200, 700, 92))
        cont += "".join(g(f"{i}-{j}", T(30, 186 + j * 92, x_.replace(" ✓", ""), 37, "#2e2a28", IT, fam="EB Garamond") + (L("M196,172 l14,16 l30,-40", "#4d7a6b", 8) if "✓" in x_ else "")) for j, x_ in enumerate(it))
        s.append(g(i, f'<g transform="translate({x} {170 + (k % 2) * 26}) rotate({[-1.6, 1.2, -0.8, 1.5][k]} 210 360)">{cont}</g>'))
    return "".join(s)


def trato():
    s = [R(-300, -300, 2520, 1700, "url(#mesaG)"), R(556, 66, 840, 1000, "#00000040", 'rx="10"'), R(540, 50, 840, 1000, "#fdfbf4", 'rx="10"'), T(960, 150, "Presupuesto", 58, TIN, 'text-anchor="middle"'), L("M600,184 H1320", "#c9c0ad", 4)]
    for k, t in enumerate(["Qué incluye", "Qué no incluye", "Con qué material", "En cuánto tiempo", "Anticipo razonable", "Pagos conforme al avance"]):
        y = 262 + k * 104
        s.append(R(610, y - 40, 50, 50, "#fff", 'rx="8" stroke="#8d8573" stroke-width="5"') + g(f"tr-{k}", L(f"M618,{y-16} l14,18 l28,-42", "#4d7a6b", 10) + T(700, y, t, 40, TIN)))
    s.append(g("tr-firma", L("M640,980 q40,-60 70,-10 q20,30 50,-20 q30,-30 50,10 l60,-14", "#33506b", 6) + L("M1060,980 q30,-70 60,-10 q30,20 60,-30 q20,40 80,20", "#33506b", 6) + L("M620,1000 H880 M1040,1000 H1300", "#8d8573", 3)))
    return "".join(s)


SETS = {"losa": losa, "tanque": tanque, "medidor": medidor, "electrico": electrico, "piso": piso, "muro": muro, "desague": desague, "dentro": dentro, "hojas": hojas, "trato": trato}
