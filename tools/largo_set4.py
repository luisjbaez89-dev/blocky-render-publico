"""Más escenarios de «La mancha que siempre volvía» (capítulos 2 a 10), 1920×1080 por panel, y añadidos a los que ya existían."""
from largo_set3 import *  # noqa
import math
from largo_set2 import flecha, gota, COBRE

CHUY = dict(piel="#a06a48", pelo="#3a3029", ropa="#40597a", pant="#33404f", mujer=False)
COMPA = dict(piel="#a9714c", pelo="#2b221d", ropa="#c98a3a", pant="#4d5a66", mujer=False)
INGE = dict(piel="#c99b78", pelo="#5b4030", ropa="#7a6fa0", pant="#3a3f4a", mujer=True)
ELEC = dict(piel="#b67c56", pelo="#1f1a18", ropa="#d0a02f", pant="#3a4250", mujer=False)
TEC = dict(piel="#c08a63", pelo="#54422f", ropa="#5a7f8c", pant="#38414a", mujer=False)
DOC = dict(piel="#b98561", pelo="#2b1f1a", ropa="#f1f3f2", pant="#7b98a0", mujer=True)
CASCO = P("M-45,-300 Q-44,-352 0,-354 Q44,-352 45,-300 Z", "#f0c02e") + R(-52, -304, 104, 10, "#d9a51c", 'rx="5"')
APARATO = L("M57,-100 V-70", TIN, 6) + C(57, -58, 17, "#4a5560") + C(57, -58, 9, "#9ed3e6")
TELEF = R(46, -128, 22, 40, "#22262b", 'rx="5"')
OCRE = "#a8905f"


def con_casco(i, x, y, e, **k): return persona(i, x, y, e, **k).replace(f'<g id="{i}-ojos">', CASCO + f'<g id="{i}-ojos">')


def tira(x, y, w): return P(f"M{x},{y} q{w*.5:.0f},-46 {w},-34 l10,26 q{-w*.5:.0f},-4 {-w-6},30 Z", "#c96a4d") + P(f"M{x+4},{y+20} q{w*.5:.0f},-30 {w+4},-28 l2,8 q{-w*.5:.0f},0 {-w-2},30 Z", "#6e2f20")


def onditas(c, xs, y, w=9, alto=70): return "".join(L(f"M{x},{y} q-24,-{alto/2:.0f} 0,-{alto} q24,-{alto/2:.0f} 0,-{alto}", c, w, 'opacity=".75"') for x in xs)


def cuarto_frente():
    return [R(-400, -300, 2720, 1200, "url(#muroF)"), P("M-400,860 H2320 V1500 H-400 Z", "#a07a58"), L(" ".join(f"M{960+(k-8)*170},860 L{960+(k-8)*330},1500" for k in range(17)) + " M-400,930 H2320 M-400,1040 H2320", "#00000026", 4), R(-400, 828, 2720, 34, "#f3ead8")]


def ventana_sala(i):
    return (R(190, 190, 330, 290, "#f7f3ea") + R(206, 206, 298, 258, "#a9cfe2") + P("M206,464 L340,206 H420 L290,464 Z", "#fff", 'opacity=".25"') + g(i, R(206, 206, 298, 258, "#1b2746") + C(420, 290, 38, "#f4ecd2") + "".join(C(230 + (k * 71) % 250, 220 + (k * 53) % 220, 2.6, "#fff") for k in range(12)))
            + L("M355,206 V464 M206,335 H504", "#f7f3ea", 9))


HUECO = "M1090,520 L1150,496 L1240,508 L1276,570 L1262,680 L1180,712 L1100,690 L1076,600 Z"


# ------------------------------------------------------------------ la sala de día, con quien haga falta
def sala():
    s = cuarto_frente() + [ventana_sala("sa-noche")]
    s.append(P("M150,170 H560 L548,190 H162 Z", "#7d5231") + P("M150,180 q40,170 -6,330 h70 q26,-170 20,-330 Z M560,180 q-40,170 6,330 h-70 q-26,-170 -20,-330 Z", "#8a5f78"))
    s.append(g("sa-fis", L("M560,500 l34,38 l-10,34 l30,46 l-8,30 M594,538 l30,8 M148,500 l-26,36 l10,38", "#6f5a38", 6) + P("M700,1000 L470,420 H760 Z", "#fff1c2", 'opacity=".5" filter="url(#dif)"') + R(676, 990, 60, 26, TIN, 'rx="7"')))
    s.append(f'<g id="sa-mancha" transform="translate(1180 724)"><g id="sa-crece">{mancha(1.05)}{escamas("sa-")}<g id="sa-cara" opacity="0">{cara()}</g></g></g>')
    s.append(g("sa-sal", "".join(E(1180 + math.cos(a) * r1 * (1 + (k % 3) * .06), 730 - math.sin(a) * r2 * (1 + (k % 4) * .05), 5 + k % 5 * 2.2, 3.5 + k % 4 * 1.5, "#fffdf6", 'opacity=".92"') for k, a, r1, r2 in ((k, .12 + k * .083, 168, 112) for k in range(36)))))
    s.append(g("sa-limpia", R(930, 440, 520, 388, "#e2d4b8", 'rx="60" filter="url(#dif)"')))
    s.append(g("sa-raya", '<g transform="translate(170 -18) translate(1010 846) scale(1.13) translate(-1010 -846)">' + L("M838,846 Q826,760 884,716 Q930,640 1000,650 Q1080,614 1130,668 Q1200,700 1196,846", "#4a4a4a", 4.5) + "</g>" + T(1392, 660, "12 feb", 42, "#4a4a4a", 'font-style="italic"', fam="EB Garamond")))
    s.append(g("sa-frio", "".join(L(f"M{x},{y} q30,-22 60,0 t60,0", "#8fc4dc", 9) for x, y in ((960, 560), (1120, 520), (1280, 560), (1010, 480), (1230, 460)))))
    s.append(g("sa-olor", onditas("#7c8a52", (1060, 1180, 1300), 590)))
    s.append(g("sa-cruz", L("M1150,560 L1210,616 M1210,560 L1150,616", "#fbfbf5", 13) + L("M1150,560 L1210,616 M1210,560 L1150,616", "#8fa0ab", 3, 'opacity=".6"')))
    s.append(g("sa-hueco", P(HUECO, "#8f8a82", 'transform="translate(1180 600) scale(1.12) translate(-1180 -600)"') + P(HUECO, "#332d29") + R(1160, 502, 40, 206, "#8a7a5c") + R(1150, 580, 60, 40, "#74664c", 'rx="6"')))
    s.append(g("sa-nuevo", R(1160, 502, 40, 206, "#e9eeee") + R(1150, 580, 60, 36, "#d3dcdd", 'rx="6"')))
    s.append(g("sa-silla", R(1010, 852, 150, 16, "#7d5231") + R(1016, 868, 14, 130, "#7d5231") + R(1140, 868, 14, 130, "#7d5231")))
    s.append(g("sa-ton", persona("ston4", 300, 1000, 1.7, **TONO)) + g("sa-lup", persona("slup4", 540, 1000, 1.65, **LUPITA)) + g("sa-sof", nino("ssof4", 760, 1004, 1.8, **SOFI)) + g("sa-nic", nino("snic4", 930, 1006, 1.55, extra=g("sa-lint", LINT), **NICO)))
    s.append(g("sa-chu", persona("schu", 1560, 1000, 1.72, extra=g("sa-apar", APARATO), **CHUY)) + g("sa-bk", blocky("sb-", 1600, 1006, .84)))
    s.append(g("sa-vaso", P("M806,846 h34 l-5,54 h-24 Z", "#cfe6ef", 'opacity=".9"') + P("M808,866 h30 l-3,32 h-24 Z", AGUA, 'opacity=".7"')))
    s.append(R(-400, -300, 2720, 1900, "#0a1026", 'id="sa-osc" opacity="0"'))
    return "".join(s)


def azotea():
    s = [R(-500, -500, 2920, 1300, "url(#dia)"), g("az-noche", R(-500, -500, 2920, 1300, "url(#noc)") + C(420, 130, 60, "#f4ecd2") + "".join(C((k * 733) % 1900, (k * 389) % 480, 3, "#fff", 'opacity=".7"') for k in range(24)))]
    s.append(P("M-500,640 V470 L-100,330 L300,450 L800,250 L1300,430 L1800,300 L2420,460 V640 Z", "#7f93a3", 'opacity=".5"') + R(-500, 560, 2920, 90, "#d8cdb8") + R(-500, 548, 2920, 18, "#bdb09a"))
    s.append(P("M-500,650 H2420 V1600 H-500 Z", "#b0563d") + L("M-500,760 H2420 M-500,905 H2420", "#8f4330", 6))
    s.append("".join(P(f"M{x},{y} q60,-20 130,-6 q40,24 -10,40 q-90,14 -120,-34 Z", "#9b8f82", 'opacity=".75"') for x, y in ((140, 720), (1050, 700), (300, 860), (1300, 990))))
    s.append(g("az-marca", E(500, 960, 210, 46, "#7b6a55") + E(500, 960, 160, 32, "#a08c70") + E(500, 960, 100, 18, "#8c7a60") + C(300, 940, 24, "#2f2a26") + L("M282,940 H318 M300,924 V956", "#6d655c", 4), 1))
    s.append(g("az-nueva", P("M-500,650 H2420 V1600 H-500 Z", "#c5654a") + L("M-500,760 H2420 M-500,905 H2420", "#b2563d", 4) + C(300, 940, 24, "#2f2a26") + P("M-500,650 H2420 V690 H-500 Z", "#fff", 'opacity=".12"')))
    s.append(R(1440, 640, 330, 70, "#8f8a82") + L("M1550,640 V710 M1660,640 V710", "#6f6a62", 4) + P("M1450,640 V350 Q1458,290 1530,276 H1680 Q1752,290 1760,350 V640 Z", "#c9a27a") + R(1550, 246, 110, 32, "#a8815c", 'rx="8"') + L("M1452,410 H1758 M1452,490 H1758 M1452,570 H1758", "#ad8860", 7) + L("M1450,612 H1370 V760", COBRE, 12))
    s.append(g("az-foco", f'<ellipse cx="1605" cy="680" rx="230" ry="76" fill="none" stroke="{AMAR}" stroke-width="11"/>'))
    s.append(g("az-tiras", "".join(f'<g id="az-t{k}">{tira(x, y, w)}</g>' for k, (x, y, w) in enumerate(((640, 830, 240), (880, 760, 190), (1130, 880, 230)))), 1))
    s.append(g("az-ton", persona("azt", 420, 900, 1.45, **TONO)) + g("az-lup", persona("azl", 220, 900, 1.4, **LUPITA)) + g("az-ing", con_casco("azi", 1260, 900, 1.45, **INGE)))
    s.append(R(-500, -500, 2920, 2100, "#0a1026", 'id="az-osc" opacity="0"'))
    return "".join(s)


def bano():
    s = [R(-300, -300, 2520, 1200, "url(#azul)"), R(-300, 860, 2520, 700, "#b7c4c2"), L(" ".join(f"M{960+(k-8)*170},860 L{960+(k-8)*330},1500" for k in range(17)) + " M-300,960 H2220", "#94a5a3", 4), R(-300, 846, 2520, 16, "#e9efee")]
    s.append(L("M110,170 H520", "#9aa4a6", 12) + g("bn-sil", E(320, 420, 56, 66, "#24384a", 'filter="url(#dif)"') + P("M230,800 Q230,500 320,496 Q410,500 410,800 Z", "#24384a", 'filter="url(#dif)"')) + P("M130,180 H500 V860 " + " ".join(f"q-23,{-20 if k % 2 else 20} -46,0" for k in range(8)) + " Z", "#a9c9d2", 'opacity=".72"') + L(" ".join(f"M{x},182 V852" for x in range(176, 500, 46)), "#d6e8ec", 5, 'opacity=".5"'))
    s.append(R(650, 220, 220, 260, "#8a9b9e", 'rx="14"') + R(662, 232, 196, 236, "#d9ebee", 'rx="10"') + P("M670,460 L790,236 H830 L710,460 Z", "#fff", 'opacity=".5"') + R(630, 590, 260, 46, "#f7f6f2", 'rx="20"') + P("M700,636 h120 l-20,224 h-80 Z", "#f0efea") + L("M760,590 v-46 q0,-16 16,-16 h16", "#8f999c", 10))
    s.append(E(960, 1000, 60, 16, "#7d8a8c") + "".join(E(960 + dx, 1000, 6, 3, "#2f3a3c") for dx in (-36, -18, 0, 18, 36)))
    # puerta: bisagra a la derecha (x=1480), jaladera a la izquierda
    s.append(R(1126, 220, 380, 640, "#7d5231") + R(1150, 244, 330, 616, "#e8cf9c") + g("bn-lup", persona("blup", 1320, 880, 1.55, **LUPITA)))
    s.append('<g id="bn-hoja">' + R(1150, 244, 330, 608, "#a8754a") + R(1190, 290, 250, 230, "#97663e", 'rx="6"') + R(1190, 570, 250, 220, "#97663e", 'rx="6"') + C(1180, 545, 15, "#e0bb62")
             + g("bn-hinch", P("M1144,740 Q1138,820 1140,866 H1486 V760 Q1320,716 1144,740 Z", "#5f3c22", 'opacity=".75" filter="url(#dif2)"') + "".join(L(f"M{x},846 q-6,-30 4,-60 M{x+30},846 q8,-22 0,-44", "#432913", 5, 'opacity=".7"') for x in range(1170, 1460, 66))) + "</g>")
    s.append(g("bn-pies", P("M1150,852 H1480 V866 H1150 Z", "#ffd98c") + R(1230, 850, 60, 18, "#14100c") + R(1340, 850, 60, 18, "#14100c") + P("M1230,866 h60 l-30,150 h-90 Z M1340,866 h60 l60,150 h-90 Z", "#14100c", 'opacity=".45" filter="url(#dif)"')))
    s.append(g("bn-roce", L("M1140,872 H1486", ROJO, 12) + "".join(L(f"M{x},872 l-16,34", ROJO, 6) for x in range(1170, 1480, 50)) + rot(1000, 800, "aquí roza", 36, ROJO)))
    s.append(g("bn-libre", L("M1150,234 H1480", "#4d7a6b", 9) + rot(1320, 130, "arriba pasa bien", 34, "#3c6557")))
    s.append(g("bn-sube", "".join(f'<g transform="translate({x} {y})">{gota(1.3)}</g>' for x, y in ((1190, 800), (1260, 750), (1330, 806), (1400, 744), (1450, 800)))))
    s.append(g("bn-nic", nino("bnic", 1040, 1010, 1.62, **NICO)) + g("bn-sof", nino("bsof", 620, 1010, 1.85, **SOFI)) + g("bn-lu2", persona("blu2", 1000, 1010, 1.7, **LUPITA)))
    s.append(g("bn-mareo", "".join(L(f"M{x},{y} q30,-34 60,0 q-10,34 -40,20 q-12,-16 12,-20", "#7a6fa0", 7) for x, y in ((520, 330), (650, 290), (700, 390)))))
    s.append(g("bn-vapor", "".join(E(100 + (k * 263) % 1300, 200 + (k * 97) % 460, 220, 84, "#fff", 'opacity=".22" filter="url(#dif)"') for k in range(11))))
    s.append(R(-300, -300, 2520, 1900, "#0a1026", 'id="bn-osc" opacity="0"'))
    return "".join(s)


def obra():
    """Toño platica con su compadre en una obra; las grietas que preocupan."""
    s = [R(-300, -300, 2520, 1200, "url(#dia)"), R(-300, 860, 2520, 700, "url(#tierra)")]
    for r in range(5):
        for k in range(-1, 9):
            x = 420 + k * 170 - (85 if r % 2 else 0)
            if 300 < x < 1500: s.append(R(x + 3, 380 + r * 96 + 3, 164, 90, "#a8a29e", 'rx="6" stroke="#8a847f" stroke-width="4"'))
    s.append("".join(L(f"M{x},220 V860", "#7a4a34", 9) for x in (270, 300, 1560, 1590)) + L("M260,260 H310 M260,330 H310 M1550,260 H1600 M1550,330 H1600", "#7a4a34", 6))
    s.append(P("M1560,860 l60,-120 h200 l70,120 Z", "#c9b48c") + g("ob-ton", persona("obt", 700, 990, 1.8, **TONO), 1) + g("ob-com", con_casco("obc", 1200, 990, 1.82, **COMPA), 1))
    s.append(g("ob-puerta", '<g transform="translate(960 40) scale(.85)">' + R(-250, -30, 500, 330, "#fbf6ea", 'rx="26" stroke="#00000022" stroke-width="4"') + R(-90, 40, 180, 260, "#7d5231") + '<g transform="rotate(-4 0 170)">' + R(-76, 54, 152, 240, "#a8754a") + C(54, 180, 8, "#e0bb62") + "</g>" + L("M90,40 l40,-30 l10,-26 l30,-10 M-90,40 l-34,-20 l-12,-24", "#6b5636", 6) + "</g>"))
    return "".join(s)


def llamada():
    s = [R(-300, -300, 1260, 1700, "#e9dcc3"), R(960, -300, 1260, 1700, "#b9c7cc"), R(-300, 900, 1260, 600, "#b98f68"), R(960, 900, 1260, 600, "#7f8b8f"), R(948, -300, 24, 1700, "#fbf6ea")]
    s.append(R(130, 180, 240, 200, "#f7f3ea") + R(146, 196, 208, 168, "#a9cfe2"))
    s.append("".join(L(d, c, w) for d, c, w in (("M1240,140 H1840", "#6d777d", 14), ("M1300,150 V300", COBRE, 16), ("M1400,150 V250 H1460 V330", COBRE, 16), ("M1560,150 V300", "#e9eeee", 18), ("M1680,150 v60 a34,34 0 1 0 40,0 v-60", "#8f999c", 14))))
    s.append(persona("lton", 480, 1060, 2.3, extra=TELEF, **TONO) + persona("lchu", 1440, 1060, 2.32, extra=TELEF, **CHUY))
    return "".join(s)


def coladera():
    """Corte de una coladera: el sello de agua detiene los gases del drenaje."""
    s = [R(-300, -300, 2520, 800, "url(#azul)"), R(-300, 480, 2520, 40, "#b7c4c2"), R(-300, 520, 2520, 130, "url(#conc)"), R(-300, 650, 2520, 900, "url(#tierra)")]
    s.append(P("M820,480 H1100 V760 Q1100,860 1200,860 Q1290,860 1290,770 Q1290,700 1370,700 H2220 V800 H1400 Q1390,800 1390,820 Q1370,960 1200,960 Q1000,950 1000,760 V620 H820 Z", "#cfd5d6") + P("M846,500 H1074 V770 Q1080,886 1200,886 Q1316,880 1316,770 Q1320,726 1370,726 H2220 V776 H1390 Q1364,776 1362,820 Q1340,932 1200,932 Q1028,922 1026,760 V600 H846 Z", "#3a3f40"))
    s.append(g("co-agua", P("M1026,776 H1074 Q1080,886 1200,886 Q1316,880 1316,776 H1364 Q1364,800 1362,820 Q1340,932 1200,932 Q1028,922 1026,776 Z", AGUA)))
    s.append("".join(R(840 + k * 34, 470, 18, 22, "#8f999c", 'rx="4"') for k in range(8)))
    s.append(g("co-gas", "".join(f'<g id="cg{k}">{L(d, "#8b9a55", 15)}</g>' for k, d in enumerate(("M1900,750 q-60,-26 -120,0 t-120,0 t-120,0", "M1300,830 q-60,70 -130,66 q-80,-10 -110,-70", "M1050,740 q-24,-40 0,-80 t0,-80", "M900,440 q-26,-44 0,-88 t0,-88", "M1010,440 q-26,-44 0,-88 t0,-88"))), 1))
    s.append(g("co-gas2", L("M1900,750 q-60,-26 -120,0 t-120,0 t-120,0", "#8b9a55", 15) + L("M1420,700 V800", ROJO, 16)))
    s.append(g("co-r1", rot(1500, 560, "sello de agua seco", 38, ROJO)) + g("co-r2", rot(1500, 560, "con agua, el olor no pasa", 38, "#3c6557")))
    s.append(g("co-jarra", '<g transform="rotate(38 700 220)">' + R(600, 130, 170, 190, "#dfeaea", 'rx="16"') + R(610, 200, 150, 112, AGUA, 'rx="10" opacity=".8"') + "</g>" + L("M800,300 Q910,330 930,470", AGUA, 20)))
    return "".join(s)


def co():
    s = [R(-300, -300, 2520, 1700, "#2d3947"), "".join(C((k * 331) % 1900, (k * 197) % 1060, 26 + k % 4 * 9, "#fff", 'opacity=".035"') for k in range(40))]
    s.append(g("co-per", persona("coper", 960, 1130, 2.6, **LUPITA), 1))
    s.append(g("co-sc", rot(400, 330, "sin color", 56)) + g("co-so", rot(1520, 330, "sin olor", 56)))
    for i, x, y, t in (("s0", 420, 240, "dolor de cabeza"), ("s1", 1500, 240, "mareo"), ("s2", 400, 480, "náusea"), ("s3", 1520, 480, "confusión"), ("s4", 420, 720, "mucho sueño")): s.append(g("co-" + i, rot(x, y, t, 46)))
    s.append(g("co-sal", rot(1500, 720, "sal y llama al 911", 46, ROJO)))
    return "".join(s)


def medico():
    s = [R(-300, -300, 2520, 1200, "#d5e4df"), R(-300, 860, 2520, 700, "#a9bdb8"), R(-300, 846, 2520, 18, "#f3f6f4"), R(1500, 200, 260, 300, "#fbf8ef", 'rx="10"') + P("M1610,270 h40 v60 h60 v40 h-60 v60 h-40 v-60 h-60 v-40 h60 Z", "#c25a50")]
    s.append(persona("mto", 260, 990, 1.72, **TONO) + persona("mlu", 480, 990, 1.67, **LUPITA) + nino("mso", 700, 994, 1.82, **SOFI) + nino("mni", 880, 996, 1.56, **NICO))
    s.append(persona("mdo", 1240, 990, 1.75, **DOC) + L("M1194,610 q0,110 46,120 q46,-10 46,-120", "#3f4a55", 7) + C(1240, 742, 13, "#8f999c"))
    return "".join(s)


def evapora():
    """Panel 1: el brazo mojado. Panel 2 (x+2200): el agua camina por dentro del muro y deja sales."""
    s = [R(-300, -300, 2430, 1700, "#dfeaf0"), P("M-300,660 Q300,560 900,590 Q1300,600 1700,560 Q1860,540 1900,600 Q1910,680 1800,700 Q1300,800 900,800 Q300,820 -300,900 Z", "#c48a63") + P("M-300,660 Q300,560 900,590 L900,620 Q300,590 -300,700 Z", "#fff", 'opacity=".16"')]
    s.append(g("ev-gotas", "".join(f'<g transform="translate({x} {y}) scale(1 .62)">{gota(1.5)}</g>' for x, y in ((420, 640), (560, 700), (700, 630), (860, 690), (1010, 640), (1160, 700))), 1))
    s.append(g("ev-sube", "".join(flecha(x, 560, 300, "#7fb3cc", 13) for x in (480, 740, 1000, 1250)) + rot(870, 170, "al secarse, se lleva calor", 44)))
    x = 2200
    s.append(R(x - 70, -300, 2600, 1700, "#efe4cf") + R(x + 200, -300, 760, 1700, "url(#conc)") + R(x + 960, -300, 60, 1700, "#d9c8a9") + R(x + 1020, -300, 14, 1700, "#f1e7d2") + T(x + 580, 200, "por dentro del muro", 44, TIN, 'text-anchor="middle"') + T(x + 1420, 200, "la sala", 44, TIN, 'text-anchor="middle"'))
    s.append(g("ev-hum", '<radialGradient id="evG"><stop offset="0" stop-color="#3f4e53" stop-opacity=".8"/><stop offset="1" stop-color="#3f4e53" stop-opacity="0"/></radialGradient>' + E(x + 625, 660, 360, 400, "url(#evG)")))
    s.append(g("ev-pasa", "".join(L(f"M{x+420},{y} H{x+930}", AGUA, 13) + P(f"M{x+926},{y-26} L{x+980},{y} L{x+926},{y+26} Z", AGUA) for y in (520, 660, 800))))
    s.append(g("ev-aire", "".join(L(f"M{x+1080},{y} q60,-40 120,0 t120,0 t120,0", "#8fc4dc", 11) for y in (500, 640, 780))))
    s.append(g("ev-sal", "".join(C(x + 1034 + (k * 13) % 26, 440 + k * 13, 7 + k % 4 * 3, "#fff", 'stroke="#c9c4b4" stroke-width="2"') for k in range(32)) + rot(x + 1360, 880, "el agua se va, la sal se queda", 38)))
    return "".join(s)


COLORES = [("cp-beige", "#dcc59b"), ("cp-verde", "#8fae86"), ("cp-azul", "#7fa3bd"), ("cp-amar", "#e6c766"), ("cp-rosa", "#d9959a")]


def capas():
    """La pared de cerca: cada capa de pintura debajo de la otra y, al final, el hueco."""
    q = "M-560,-40 L-470,-250 L-250,-330 L-60,-290 L160,-350 L400,-270 L540,-90 L500,160 L330,300 L80,340 L-190,320 L-430,230 Z"
    s = [R(-300, -300, 2520, 1700, "url(#muroF)"), P(q, "#6f5a3c", 'transform="translate(960 560) scale(1.16)" opacity=".5" filter="url(#dif)"')]
    for k, (i, c) in enumerate(COLORES):
        e = 1.02 - k * .15
        s.append(g(i, P(q, "#00000055", f'transform="translate({966} {568}) rotate({k*23}) scale({e})" filter="url(#dif2)"') + P(q, c, f'transform="translate(960 560) rotate({k*23}) scale({e})" stroke="#fbf6ea" stroke-width="{7/e:.0f}" stroke-linejoin="round"')))
    s.append(g("cp-hueco", P(q, "#8f8a82", 'transform="translate(960 560) rotate(8) scale(.5 .72)"') + P(q, "#14100d", 'transform="translate(960 560) rotate(8) scale(.44 .65)"')))
    s.append(g("cp-aire", "".join(L(f"M{x},{y} q70,-40 140,0 t140,0", "#9fb08a", 11, 'opacity=".7"') for x, y in ((1180, 420), (1240, 560), (1180, 700)))))
    s.append('<g id="cp-cae">' + "".join(g(f"ch{k}", '<polygon points="-60,-26 10,-44 66,-10 44,36 -20,28 -52,38" fill="%s" stroke="#fbf6ea" stroke-width="5"/>' % c) for k, c in enumerate(("#f3ead8", "#dcc59b", "#8fae86", "#7fa3bd", "#e6c766"))) + "</g>")
    s.append(g("cp-esp", P("M-24,0 L-60,-150 H60 L24,0 Z", "#b9c2c6", 'transform="rotate(200)"') + R(-20, -10, 40, 190, "#7d5231", 'rx="16" transform="rotate(20)"')))
    s.append(g("cp-n", rot(960, 60, "cinco capas de pintura", 46)))
    s.append(R(-300, -300, 2520, 1700, "#0a1026", 'id="cp-osc" opacity="0"'))
    return "".join(s)


def loseta():
    s = [R(-300, -300, 2520, 1000, "url(#muroF)"), R(-300, 690, 2520, 260, "url(#conc)"), R(-300, 950, 2520, 600, "url(#tierra)")]
    for k in range(-1, 6):
        x = k * 400 - 100; h = 26 if k in (2, 3) else 0
        s.append(R(x + 6, 600 - h, 388, 56, "#c9a079", 'stroke="#8d6f52" stroke-width="5"') + ("" if h else R(x + 6, 656, 388, 34, "#d8d3c8")))
        if h: s.append(R(x + 6, 630, 388, 34, "#1d1814") + P(f"M{x+6},690 v-18 q60,-14 120,0 t120,0 t148,0 v18 Z", "#d8d3c8"))
    s.append(g("lo-r1", rot(500, 420, "pegada: suena firme", 40, "#3c6557") + flecha(500, 500, 588, "#4d7a6b")) + g("lo-r2", rot(1150, 420, "despegada: suena hueca", 40, ROJO) + flecha(1150, 500, 562)))
    s.append(g("lo-hum", E(1100, 700, 520, 70, "#3b4a50", 'opacity=".5" filter="url(#dif)"')))
    return "".join(s)


PISTAS = ["Moja la pared", "Hincha la puerta", "Enfría", "Deja polvito blanco", "¿Afecta el piso?", "Huele a tierra mojada", "Pasa aunque no llueva"]


def pistas():
    s = [R(-900, -400, 3800, 2000, "url(#mesaG)"), '<g transform="rotate(-1.4 960 560)">', R(456, 36, 1040, 1080, "#00000040", 'rx="16"'), R(440, 20, 1040, 1080, "#fbf7ea", 'rx="16"'), "".join(L(f"M460,{y} H1460", "#a9c3d6", 2.5, 'opacity=".6"') for y in range(240, 1090, 110)), T(560, 136, "Pistas", 84, "#33506b", 'font-style="italic"', fam="EB Garamond")]
    s += [g(f"pi{k}", T(570, 232 + k * 110, "– " + t, 66, "#2e2a28", 'font-style="italic"', fam="EB Garamond")) for k, t in enumerate(PISTAS)]
    s.append("".join(C(440, 80 + k * 76, 11, "#5b4632") for k in range(14)) + "</g>")
    return "".join(s)


def llave():
    s = [R(-300, -300, 2520, 1700, "#d9d3c6"), L("M-300,600 H2220", "#7d4d22", 100), L("M-300,600 H2220", COBRE, 86), L("M-300,578 H2220", "#fff", 14, 'opacity=".25"'), R(780, 520, 360, 160, "#a5a9aa", 'rx="20"'), R(910, 400, 100, 130, "#8f9596")]
    s.append(g("ll-corre", L("M-300,600 H2220", "#bfe6f2", 14, 'class="corre" stroke-dasharray="40 40"'), 1) + '<g id="ll-mango">' + R(660, 350, 600, 74, ROJO, 'rx="36"') + C(960, 387, 46, "#8f3029") + "</g>" + g("ll-r", rot(960, 800, "agua cerrada", 48)))
    return "".join(s)


def ojo():
    s = [R(-300, -300, 2520, 1700, "#0b0908"), P("M420,110 L980,70 L1500,130 L1560,520 L1500,960 L900,1010 L430,950 L380,560 Z", "#15110e"), E(960, 540, 520, 420, "url(#halo)", 'opacity=".13"')]
    s.append(g("oj-ojo", E(960, 540, 58, 38, "#cfe9f2", 'filter="url(#dif2)"') + C(960, 540, 24, "#0b0908") + C(950, 530, 8, "#fff")))
    s.append('<g transform="translate(960 540)"><g id="oj-gota" opacity="0">' + P("M0,-190 Q100,-10 92,70 Q70,150 0,150 Q-70,150 -92,70 Q-100,-10 0,-190 Z", "#7fbdd4") + P("M0,-190 Q100,-10 92,70 Q70,150 0,150 Q-20,60 0,-190 Z", "#3f86a6", 'opacity=".55"') + E(-34, 50, 18, 40, "#fff", 'opacity=".85"') + C(20, 60, 30, "#12313d", 'opacity=".55"') + "</g></g>")
    return "".join(s)


def fantasmita(x, y, e): return f'<g transform="translate({x} {y}) scale({e})">' + P("M-70,86 V-10 Q-70,-88 0,-88 Q70,-88 70,-10 V86 q-18,-24 -35,0 q-17,22 -35,0 q-18,-22 -35,0 q-17,24 -35,0 Z", "#fff") + E(-22, -22, 9, 13, "#33333f") + E(22, -22, 9, 13, "#33333f") + L("M-16,10 q16,18 32,0", "#33333f", 7) + f'<g id="mu-mano{int(x)}">{P("M62,0 Q110,-20 118,-66 Q100,-84 88,-62 Q80,-34 58,-30 Z", "#fff")}</g></g>'


MONTE = "M838,846 Q826,760 884,716 Q930,640 1000,650 Q1080,614 1130,668 Q1200,700 1196,846"


def pintura_mural(k):
    """El mural de Sofi: la raya de la mancha es la montaña. `k` da ids a cada parte."""
    z = lambda c: f'<g transform="translate(960 846) scale(1.75) translate(-1016 -846)">{c}</g>'
    return (g(k + "cielo", R(330, 60, 1260, 786, "#24375f", 'rx="26"') + C(1420, 180, 62, "#ffdf8a") + "".join(C(370 + (q * 137) % 1180, 90 + (q * 83) % 330, 4 + q % 4, "#ffe9a8") for q in range(34)))
            + g(k + "monte", z(P(MONTE + " Z", "#3f8a74") + P("M900,846 Q960,740 1040,760 Q1130,770 1196,846 Z", "#357562")))
            + g(k + "casita", R(1290, 640, 220, 206, "#e9c48a") + P("M1264,646 L1400,540 L1536,646 Z", "#b9573c") + R(1340, 690, 120, 110, "#ffe7a3") + L("M1340,745 H1460", "#b98a4a", 5))
            + g(k + "fant", fantasmita(1400, 752, .5)) + z(g(k + "raya", L(MONTE, "#4a4a4a", 4.5), 1)))


def mural():
    s = [R(-400, -300, 2720, 1200, "#ece0c8"), P("M-400,860 H2320 V1500 H-400 Z", "#a07a58"), R(-400, 828, 2720, 34, "#f3ead8")]
    s.append(pintura_mural("mu-") + T(1360, 480, "12 feb", 44, "#4a4a4a", 'font-style="italic" id="mu-fecha"', fam="EB Garamond"))
    s.append(g("mu-ton", persona("muton", 170, 1010, 1.8, extra=L("M57,-100 V-70", "#8a8f94", 6) + R(34, -78, 46, 26, "#fff", 'rx="5"'), **TONO)) + g("mu-sof", nino("musof", 560, 1016, 1.9, extra=L("M57,-108 L82,-172", "#a8754a", 8) + P("M76,-168 l18,-30 l8,34 Z", "#e08a4a"), **SOFI)))
    return "".join(s)


def tienda():
    s = [R(-400, -300, 2720, 1200, "#ece0c8"), P("M-400,860 H2320 V1500 H-400 Z", "#a07a58"), R(-400, 828, 2720, 34, "#f3ead8")]
    s.append(f'<g transform="translate(1390 828) scale(.62) translate(-960 -846)">{pintura_mural("ti-").replace("opacity=" + chr(34) + "0" + chr(34), "opacity=" + chr(34) + "1" + chr(34)).replace("mu-mano", "ti-mano")}</g>')
    s.append(P("M60,1040 L560,250 L1060,1040 Z", "#d9653f") + P("M560,250 L1060,1040 H1150 L650,250 Z", "#b34d2d") + P("M250,1040 L560,400 L870,1040 Z", "#ffe2a4") + L("M60,1040 L560,250 L1060,1040", "#8d3a22", 9))
    s.append(persona("tlup", 440, 1070, 1.05, sentado=True, **LUPITA) + persona("tton", 580, 1070, 1.08, sentado=True, **TONO) + nino("tsof", 700, 1072, 1.15, sentado=True, **SOFI) + g("ti-nic1", nino("tni1", 330, 1072, 1.0, sentado=True, **NICO), 1) + P("M230,1060 Q400,940 560,960 Q740,940 890,1060 V1200 H230 Z", "#6f86a8") + P("M230,1060 Q400,1010 560,1020 Q740,1004 890,1060 V1200 H230 Z", "#c98a5a"))
    s.append(R(-400, -300, 2720, 1900, "#0a1026", 'id="ti-osc" opacity="0"') + g("ti-halo", E(560, 880, 520, 330, "url(#halo)", 'opacity=".45"')))
    s.append(g("ti-nic2", nino("tni2", 1020, 1030, 1.4, **NICO)))
    return "".join(s)


def causas():
    s = [R(-300, -300, 2520, 1700, "#d9cdb6")]
    for k, (t, c) in enumerate((("una filtración", R(20, 60, 780, 70, "#b0563d") + "".join(f'<g transform="translate({x} {y})">{gota(1.5)}</g>' for x, y in ((300, 180), (390, 240), (480, 190)))),
                                ("humedad del suelo", R(20, 300, 780, 100, "url(#tierra)") + "".join(flecha(x, 330, 170, AGUA, 13) for x in (250, 400, 550))),
                                ("agua de afuera", "".join(L(f"M{x},{y} l-26,70", AGUA, 9) for x, y in ((120, 80), (200, 150), (110, 220), (240, 70), (300, 180))) + R(400, 40, 90, 360, "url(#conc)") + L("M330,280 H540", AGUA, 13) + P("M530,254 L584,280 L530,306 Z", AGUA)),
                                ("una instalación", L("M20,220 H800", "#7d4d22", 60) + L("M20,220 H800", COBRE, 50) + R(360, 176, 100, 88, "#74664c", 'rx="10"') + f'<g transform="translate(410 310)">{gota(1.7)}</g>'))):
        x, y = 90 + (k % 2) * 900, 50 + (k // 2) * 510
        s.append(g(f"ca{k}", f'<g transform="translate({x} {y})">' + R(0, 0, 820, 470, "#fbf6ea", 'rx="24"') + f'<svg x="0" y="0" width="820" height="400" viewBox="0 0 820 400">{c}</svg>' + T(410, 445, t, 42, TIN, 'text-anchor="middle"') + "</g>"))
    return "".join(s)


def expertos():
    s = [R(-300, -300, 2520, 1200, "#d8e0df"), R(-300, 860, 2520, 700, "#9fadac"), R(-300, 846, 2520, 18, "#f3f6f4")]
    for i, x, f, k, t in (("x0", 330, persona, CHUY, "plomero"), ("x1", 750, persona, ELEC, "electricista"), ("x2", 1170, persona, TEC, "técnico de gas"), ("x3", 1590, con_casco, INGE, "estructurista")): s.append(g("ex-" + i, f("e" + i, x, 940, 1.75, **k) + rot(x, 966, t, 38)))
    return "".join(s)


# ------------------------------------------------------------------ añadidos a escenarios que ya existían
def casa_mas4():
    s = [g("c-sofi", nino("csf", 1075, 985, .98, **SOFI)) + g("c-nico", nino("cnc", 1170, 985, .84, **NICO)) + g("c-pat-tec", persona("ctec", 215, 990, .95, **TEC)) + g("c-detec", R(770, 640, 34, 44, "#fff", 'rx="7" stroke="#b9c1c3" stroke-width="3"') + C(787, 656, 5, "#4fae6a") + rot(660, 700, "detector", 26))]
    s.append(g("c-abre", R(300, 580, 130, 44, "#a9cbdc") + L("M300,602 q30,-14 60,0 t60,0", "#fff", 5)))
    return "".join(s)


def pared_mas4(): return g("pr-ele", persona("wele", 1230, 990, 1.95, extra=L("M57,-108 V-60", ROJO, 9) + L("M57,-64 V-40", "#c9cfd2", 6), **ELEC))


SETS4 = dict(sala=sala, azotea=azotea, bano=bano, obra=obra, llamada=llamada, coladera=coladera, co=co, medico=medico, evapora=evapora, capas=capas, loseta=loseta, pistas=pistas, llave=llave, ojo=ojo, mural=mural, tienda=tienda, causas=causas, expertos=expertos)
