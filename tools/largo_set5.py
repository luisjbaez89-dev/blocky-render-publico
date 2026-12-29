"""Escenarios de «Un mal viejo» (misterio-02), 1920×1080 cada uno, y añadidos a los que ya existían.
Nada de lo que se ve aquí nombra la causa: el calentador y la ventanita del baño están a la vista, sin señalarlos, hasta el capítulo 11."""
from largo_set4 import *  # noqa
import largo_set as B1, largo_set2 as B2, largo_set3 as B3, largo_set4 as B4

AMPARO = dict(piel="#b98561", pelo="#57494b", ropa="#2f6f73", pant="#3a3550", mujer=True)
BOMB = dict(piel="#b67c56", pelo="#2a211c", ropa="#c9a24a", pant="#b08c3c", mujer=False)
PARA = dict(piel="#c48a63", pelo="#2b1f1a", ropa="#e9eef0", pant="#33506b", mujer=True)
_G = P("M-42,-298 Q-44,-344 0,-346 Q44,-344 42,-298 Z", "#2f4a66") + P("M-46,-300 h92 q10,2 8,10 h-104 q-4,-8 4,-10 Z", "#263c54")
GORRA = f'<g transform="translate(0 -18)">{_G}</g>'
REBOZO = P("M-58,-206 Q0,-262 58,-206 L64,-150 Q0,-196 -64,-150 Z", "#8a4f6b") + L("M-34,-190 L-24,-96 M34,-190 L26,-96", "#8a4f6b", 17)
MASC = P("M-34,-290 Q0,-304 34,-290 V-262 Q20,-238 0,-236 Q-20,-238 -34,-262 Z", "#2a3036") + R(-26, -290, 52, 20, "#9ed3e6", 'rx="8"') + C(0, -248, 9, "#5d666c")
DETEC = R(40, -124, 34, 46, "#e8c33a", 'rx="6"') + R(46, -118, 22, 14, "#22262b") + f'<circle id="det-luz" cx="57" cy="-90" r="6" fill="#e5533d"/>'


def con(s, i, que):
    """Añade algo encima de la cabeza de una persona (gorra, casco, máscara)."""
    return s.replace(f'<g id="{i}-ojos">', que + f'<g id="{i}-ojos">')


def sobre(s, i, que): return s.replace(f'<g id="{i}-cabeza">', que + f'<g id="{i}-cabeza">')


def amparo(i, x, y, e, **k): return sobre(persona(i, x, y, e, **AMPARO, **k), i, REBOZO)
def chuy(i, x, y, e, extra="", **k): return persona(i, x, y, e, extra=extra, **CHUY, **k).replace(f'<g id="{i}-ojos">', g(i + "-gorra", GORRA, 1) + f'<g id="{i}-ojos">')


def piernas(x, y, e, c, z="#3a302a"):
    """Piernas de alguien sentado de frente; (x, y) es el asiento."""
    return f'<g transform="translate({x} {y}) scale({e})">' + R(-46, -14, 40, 92, c, 'rx="16"') + R(6, -14, 40, 92, c, 'rx="16"') + P("M-52,92 v-18 q24,-14 46,0 v18 Z M6,92 v-18 q24,-14 46,0 v18 Z", z) + "</g>"


def sentado(i, x, y, e, k, extra=""): return persona(i, x, y + 104 * e, e, sentado=True, extra=extra, **k) + piernas(x, y, e, k["pant"])
def sentadito(i, x, y, e, k, extra=""): return nino(i, x, y + 73 * e, e, sentado=True, extra=extra, **k) + piernas(x, y, e * .7, k["pant"])


def antes(s, marca, que):
    assert marca in s, marca
    return s.replace(marca, que + marca, 1)


def mini(x, y, e, i=""): return f'<g {"id=" + chr(34) + i + chr(34) if i else ""} transform="translate({x} {y}) scale({e})">{mancha()}</g>'


# ------------------------------------------------------------------ añadidos
def sala5():
    s = B4.sala()
    rop = (R(930, 838, 30, 34, "#4b3220") + R(1400, 838, 30, 34, "#4b3220") + R(910, 250, 540, 596, "url(#madera)", 'rx="8"') + R(890, 226, 580, 34, "#6b4428", 'rx="8"') + P("M900,226 Q1180,150 1460,226 Z", "#7d5231")
           + R(936, 286, 236, 520, "#8a5b36", 'rx="6"') + R(1188, 286, 236, 520, "#8a5b36", 'rx="6"') + R(962, 316, 184, 210, "#7a4e2d", 'rx="5"') + R(962, 556, 184, 220, "#7a4e2d", 'rx="5"') + R(1214, 316, 184, 210, "#7a4e2d", 'rx="5"') + R(1214, 556, 184, 220, "#7a4e2d", 'rx="5"') + C(1156, 556, 10, "#e0bb62") + C(1204, 556, 10, "#e0bb62"))
    pud = P("M910,560 Q960,470 1040,520 Q1130,440 1210,520 Q1310,470 1370,540 Q1430,520 1450,590 V846 H910 Z", "#1c140d", 'opacity=".72" filter="url(#dif2)"')
    s = antes(s, '<g id="sa-ton"', g("sa-olor2", onditas("#7c8a52", (1000, 1180, 1360), 250, 10, 60)) + f'<g id="sa-rop" opacity="0"><g id="sa-rop-m">{rop}{g("sa-pudre", pud)}</g></g>'
              + g("sa-muestra", '<g transform="translate(610 790) rotate(-6)">' + R(-60, -60, 120, 120, "#e6d3ad", 'rx="6" stroke="#c9b083" stroke-width="6"') + "</g>") + g("sa-cama", ""))
    s = antes(s, '<g id="sa-chu"', g("sa-amp", amparo("samp", 1500, 1000, 1.7)))
    s = s.replace(f'<g id="schu-ojos">', g("schu-gorra", GORRA, 1) + '<g id="schu-ojos">')
    neg = g("sa-negro", P(HUECO, "#0b0908"))
    k = s.index('<g id="sa-hueco"'); f = s.index("</g>", k) + 4; s = s[:f] + neg + s[f:]
    so = f'<g transform="translate(430 770) rotate(80)">{nino("scso", 0, 0, 1.75, **SOFI)}</g>'
    s = antes(s, '<g id="sa-fis"', g("sa-carga", persona("scar", 640, 1000, 1.75, **LUPITA) + so + L("M566,640 Q520,740 600,800", LUPITA["ropa"], 42) + L("M716,640 Q780,730 716,800", LUPITA["ropa"], 42) + C(612, 804, 22, LUPITA["piel"]) + C(704, 804, 22, LUPITA["piel"])))
    tapa = "".join(R(x, y, w, h, "#d9d3bf", 'opacity=".9"') for x, y, w, h in ((180, 184, 350, 18), (180, 470, 350, 18), (180, 184, 18, 300), (512, 184, 18, 300)))
    return antes(s, '<g id="sa-fis"', g("sa-cinta", tapa))


def bano5():
    s = B4.bano()
    cara2 = f'<g transform="translate(1700 742) scale(.95)">{mancha()}{escamas("bn-")}{cara()}</g>'
    bote = P("M1800,700 H1960 L1942,900 H1818 Z", "#c9b48c") + L("M1806,740 H1954 M1810,790 H1950 M1814,840 H1946", "#a98f63", 5) + P("M1790,700 q40,-50 90,-20 q60,-30 90,20 Z", "#7f8fa8")
    tina = P("M-150,-70 H150 L120,60 H-120 Z", "#8fb3c0") + E(0, -70, 150, 26, "#b9dbe4") + "".join(L(f"M{x},-74 q10,-26 26,-30", "#6c8250", 8) for x in (-80, -30, 20, 60))
    s = antes(s, '<g id="bn-nic"', g("bn-cara", cara2) + g("bn-bote", bote, 1) + g("bn-tina", f'<g transform="translate(330 930)">{tina}</g>' + L("M330,240 V850", "#cfe9f2", 12, 'opacity=".8" stroke-dasharray="40 14" class="corre"')))
    s = antes(s, '<g id="bn-mareo"', g("bn-sent", sentadito("bsen", 1540, 900, 2.1, SOFI)) + g("bn-lu3", persona("blu3", 780, 1010, 1.75, **LUPITA)) + g("bn-amp", amparo("bamp", 900, 1010, 1.72))
              + g("bn-bom", con(persona("bbom", 1000, 1010, 1.8, extra=DETEC, **BOMB), "bbom", MASC + CASCO.replace("#f0c02e", "#b2443c").replace("#d9a51c", "#8f3029"))) + g("bn-ton", persona("bton", 860, 1010, 1.75, **TONO)))
    # el espejo se empaña detrás de la gente
    return antes(s, '<g id="bn-nic"', g("bn-empa", R(662, 232, 196, 236, "#eef4f5", 'rx="10" opacity=".93"')))


def casa5(mas=""):
    s = B1.casa(mas)
    x = (R(441, 640, 28, 84, "#dcebee") + L("M441,682 H469", "#8fa2ac", 4)
         + g("c-plast", P("M-6,556 L452,518 V600 Q400,640 330,606 Q250,650 170,612 Q90,652 0,618 Z", "#cfe0e6", 'opacity=".78"') + P("M0,560 V1000 H26 V610 Z", "#cfe0e6", 'opacity=".6"') + L("M60,560 q10,30 -6,56 M190,548 q12,36 -4,66 M330,538 q10,34 -4,66", "#fff", 5, 'opacity=".7"'))
         + g("c-vent", "".join(E(400 + k * 34, 690 - (k % 2) * 16, 44, 22, "#8b8f92", 'opacity=".6" filter="url(#dif)"') for k in range(5)))
         + g("c-manb", '<g transform="translate(770 936) skewY(32) scale(.17 .44)">' + mancha() + "</g>")
         + g("c-lub", persona("cub", 660, 985, .95, **LUPITA)) + g("c-lus", persona("cus", 960, 985, .97, **LUPITA)) + g("c-sob", nino("csb", 640, 985, .98, **SOFI)))
    return antes(s, '<rect id="noche-casa"', x)


def dentro5():
    m = P("M-300,900 Q300,820 640,850 Q860,850 1010,862 Q1120,866 1140,890 Q1120,916 1010,914 L900,930 Q800,1000 560,1010 Q200,1030 -300,1100 Z", NICO["piel"]) + P("M780,858 Q860,800 930,812 Q950,832 900,862 Z", NICO["piel"]) + L("M700,930 Q820,900 940,890", "#00000022", 7)
    d = P("M2300,300 Q1800,330 1500,400 Q1300,430 1120,470 Q1060,486 1066,508 Q1080,526 1150,516 L1330,500 Q1200,540 1096,552 Q1060,566 1074,588 Q1100,600 1180,588 Q1400,580 1560,620 Q1900,640 2300,640 Z", CHUY["piel"])
    return B2.dentro() + g("dn-mano", m) + g("dn-dedos", d)


def tienda5():
    s = B4.tienda()
    return s.replace(P("M60,1040 L560,250 L1060,1040 Z", "#d9653f"), g("ti-man", mini(1480, 812, .2)) + P("M60,1040 L560,250 L1060,1040 Z", "#d9653f"), 1)


# ------------------------------------------------------------------ sombras con la lámpara
def sombras():
    s = [R(-300, -300, 2520, 1160, "#241f2c"), P("M-300,860 H2220 V1500 H-300 Z", "#1c1720"), '<radialGradient id="soG"><stop offset="0" stop-color="#ffe6b0"/><stop offset=".72" stop-color="#f0cc88" stop-opacity=".92"/><stop offset="1" stop-color="#8a6a3c" stop-opacity="0"/></radialGradient>', E(960, 500, 620, 520, "url(#soG)")]
    s.append(R(-300, 828, 2520, 34, "#e8d7ae", 'opacity=".5"'))
    n = "#33241d"
    s.append(g("so-perro", P("M640,900 Q700,700 760,600 Q760,470 850,420 L880,300 L960,400 Q1040,410 1090,460 L1270,480 Q1300,520 1260,540 L1130,550 L1240,590 Q1230,630 1170,626 L1060,620 Q1000,720 980,900 Z", n) + C(1000, 470, 13, "#f0cc88")))
    s.append(g("so-pajaro", P("M960,620 Q930,560 960,500 Q880,470 760,300 Q640,280 560,360 Q700,400 740,500 Q800,590 910,620 L880,760 H1040 L1010,620 Q1120,590 1180,500 Q1220,400 1360,360 Q1280,280 1160,300 Q1040,470 960,500 Z", n)))
    s.append(g("so-conejo", P("M700,900 Q720,700 840,640 Q800,520 880,480 Q800,300 850,200 Q920,240 940,460 L970,460 Q980,240 1060,190 Q1110,310 1040,480 Q1130,540 1080,640 Q1190,700 1200,900 Z", n) + C(1010, 550, 13, "#f0cc88")))
    s.append(g("so-mancha", mini(960, 818, .16), 1))
    s.append(g("so-dedo", P("M2300,980 Q1700,900 1300,850 Q1130,826 1040,812 Q1000,806 1004,790 Q1020,776 1100,784 L1330,800 Q1800,800 2300,760 Z", TONO["piel"])))
    return "".join(s)


# ------------------------------------------------------------------ el ropero por dentro
def ropero():
    s = [R(-300, -300, 2520, 1700, "#5f3f28"), R(330, -300, 1260, 1360, "#3a281a"), P("M330,-300 H470 V900 L330,1060 Z", "#2e1f14") + P("M1590,-300 H1450 V900 L1590,1060 Z", "#2e1f14") + R(470, -300, 980, 1200, "#6b4a2f") + L("M720,-300 V900 M960,-300 V900 M1200,-300 V900", "#553a24", 5), P("M330,1060 L470,900 H1450 L1590,1060 Z", "#4b3220")]
    s.append(g("ro-negro", P("M560,900 Q540,620 690,560 Q760,380 940,430 Q1120,340 1230,500 Q1400,560 1380,900 Z", "#15100b", 'opacity=".9" filter="url(#dif)"') + "".join(E(620 + (k * 173) % 680, 560 + (k * 97) % 300, 26, 13, "#6f7a5a", 'opacity=".5" filter="url(#dif2)"') for k in range(14))))
    s.append(L("M330,60 H1590", "#9aa4a6", 18) + "".join(P(f"M{x},70 q-90,30 -100,90 V{y} h200 V160 q-10,-60 -100,-90 Z", c) for x, y, c in ((520, 560, "#7f8fa8"), (1400, 600, "#a8433f"))))
    s.append(g("ro-cob", "".join(R(560, 800 - k * 74, 420, 70, c, 'rx="26"') + L(f"M590,{835-k*74} H950", "#00000022", 5) for k, c in enumerate(("#c98a5a", "#6f86a8", "#d8cbb0"))), 1))
    s.append(g("ro-hoyo", "".join(E(1010 + k * 46, 640 + abs(k - 1.5) * 12, 20, 32, "#050302") + L(f"M{1000+k*46},{606+abs(k-1.5)*12} l-14,-30", "#050302", 5) for k in range(4))))
    s.append('<g id="ro-brazo" opacity="0">' + P("M2400,420 Q1800,520 1560,590 L1600,770 Q1900,760 2400,800 Z", LUPITA["ropa"]) + P("M1580,596 Q1400,610 1250,620 " + " ".join(f"L{1040},{y} Q{1016},{y+18} {1040},{y+34} L1230,{y+36}" for y in (606, 646, 686, 726)) + " Q1400,800 1600,764 Z", LUPITA["piel"]) + "</g>")
    s.append(R(-300, -300, 2520, 1700, "#0a1026", 'id="ro-osc" opacity=".25"'))
    return "".join(s)


# ------------------------------------------------------------------ el patio chiquito, el del lavadero
def patio():
    s = [R(-300, -300, 2520, 1200, "#cfc3ae"), "".join(L(f"M{-300+k*0},{y} H2220", "#bdb09a", 3) for k, y in enumerate(range(380, 860, 96))), P("M-300,860 H2220 V1500 H-300 Z", "#a9a49b"), L("M-300,960 H2220 M-300,1100 H2220", "#8f8a82", 4)]
    s.append(R(-300, -300, 2520, 620, "url(#dia)") + g("pt-noche", R(-300, -300, 2520, 620, "url(#noc)") + "".join(C(100 + (k * 233) % 1700, -20 + (k * 71) % 280, 3, "#fff") for k in range(20))) + R(-300, 316, 2520, 26, "#a3947f"))
    # calentador
    s.append(R(330, 420, 170, 330, "#f2f2ee", 'rx="26"') + R(366, 650, 98, 60, "#30373e", 'rx="8"') + C(415, 560, 22, "#c7c3ba") + L("M375,750 V880 M455,750 V880", COBRE, 14) + R(396, 380, 38, 44, "#aeb6ba"))
    s.append(g("pt-flama", P("M415,660 q26,20 14,40 q-14,12 -28,0 q-12,-20 14,-40 Z", "#e8a93b") + P("M390,672 q14,12 8,26 q-8,8 -16,0 q-6,-14 8,-26 Z M440,672 q14,12 8,26 q-8,8 -16,0 q-6,-14 8,-26 Z", "#d9653f"), 1))
    s.append(g("pt-chim", R(398, 60, 34, 330, "#aeb6ba") + P("M376,60 h78 l-16,-30 h-46 Z", "#8d979c")))
    # lavadero y ventanita del baño
    s.append(R(760, 610, 340, 44, "#b9b4a8", 'rx="8"') + R(780, 654, 300, 240, "#a9a49b") + P("M790,618 h130 v30 h-130 Z", "#8fa2ac") + L("M940,618 v30 M970,618 v30 M1000,618 v30 M1030,618 v30", "#8f8a82", 6) + L("M850,560 V500 q0,-16 18,-16 h16 v18", "#8f999c", 10))
    s.append(R(1330, 440, 230, 190, "#f7f3ea") + R(1346, 456, 198, 158, "#b9cfd6") + g("pt-luz", R(1346, 456, 198, 158, "#ffd98c")) + L("M1346,510 H1544 M1346,562 H1544", "#f7f3ea", 7))
    s.append(g("pt-fven", f'<rect x="1312" y="422" width="266" height="226" rx="14" fill="none" stroke="{AMAR}" stroke-width="12"/>') + g("pt-fcal", f'<rect x="300" y="390" width="232" height="380" rx="26" fill="none" stroke="{AMAR}" stroke-width="12"/>'))
    s.append(g("pt-humo", "".join(E(330 + (k * 157) % 1200, 330 + (k * 61) % 250, 200, 80, "#7f8386", 'opacity=".34" filter="url(#dif)"') for k in range(16))))
    s.append(g("pt-entra", "".join(E(1290 + k * 34, 500 + (k % 3) * 30, 70, 34, "#6d7275", 'opacity=".55" filter="url(#dif)"') for k in range(7))))
    s.append(g("pt-sale", "".join(E(415 + (k % 3 - 1) * 26, 20 - k * 46, 40 + k * 8, 28 + k * 4, "#eceff0", 'opacity=".7" filter="url(#dif)"') for k in range(6))))
    pl = P("M-300,-300 H2220 V330 Q2000,390 1800,336 Q1560,400 1340,338 Q1100,402 880,340 Q640,400 420,338 Q180,392 -300,330 Z", "#dbe8ec", 'opacity=".8"') + "".join(L(f"M{x},-300 q{26 if k%2 else -26},300 0,620", "#fff", 9, 'opacity=".6"') for k, x in enumerate(range(-100, 2200, 190)))
    s.append(g("pt-plast", pl + "".join(R(x, 300, 120, 34, "#b9ad8c", f'transform="rotate({-4 + k % 3 * 4} {x} 300)"') for k, x in enumerate(range(-40, 2000, 330)))))
    s.append(g("pt-roto", P("M-300,-300 H60 Q120,60 30,300 L-60,420 Q-160,470 -300,430 Z M2220,-300 H1800 Q1720,40 1830,280 L1900,430 Q2040,470 2220,400 Z", "#dbe8ec", 'opacity=".85"') + P("M700,1000 Q900,900 1100,960 Q1300,900 1420,1010 Q1100,1060 700,1000 Z", "#dbe8ec", 'opacity=".9"')))
    s.append(g("pt-ton", persona("pto", 1180, 1020, 1.75, extra=C(60, -112, 22, "#b9ad8c", 'stroke="#8d8265" stroke-width="7"'), **TONO)) + g("pt-chu", chuy("pch", 1180, 1020, 1.75)) + g("pt-tec", persona("pte", 660, 1020, 1.75, **TEC)))
    s.append(R(-300, -300, 2520, 1800, "#0a1026", 'id="pt-osc" opacity="0"'))
    return "".join(s)


# ------------------------------------------------------------------ la banqueta, frente a la puerta
def calle():
    s = [R(-400, -400, 2720, 1300, "#dccaa8"), "".join(P(f"M{x},{y} q50,-36 110,-10 q40,30 -8,56 q-70,22 -102,-46 Z", "#c7b28d", 'opacity=".7"') for x, y in ((120, 180), (560, 640), (1200, 780), (1700, 250), (240, 700))), R(-400, 900, 2720, 130, "#a9a49b") + R(-400, 900, 2720, 10, "#c5c0b6") + L("M200,910 L140,1030 M900,910 L900,1030 M1600,910 L1660,1030", "#8f8a82", 5) + R(-400, 1030, 2720, 24, "#d8d2c4") + R(-400, 1054, 2720, 600, "#6f6d6a")]
    s.append(R(740, 250, 360, 660, "#7d5231", 'rx="6"') + R(764, 274, 312, 632, "#17120f") + g("ca-dentro", R(764, 274, 312, 632, "#e2d0ae") + P("M764,906 V820 H1076 V906 Z", "#a07a58")) + f'<g id="ca-hoja">{R(764, 274, 312, 632, "#94653f")}{R(800, 320, 240, 220, "#7d5231", "rx=" + chr(34) + "6" + chr(34))}{R(800, 590, 240, 260, "#7d5231", "rx=" + chr(34) + "6" + chr(34))}{C(1040, 566, 13, "#e6c46a")}</g>' + g("ca-abierta", P("M764,274 L650,310 V930 L764,906 Z", "#94653f")))
    s.append(R(1330, 330, 380, 330, "#f5efe2") + R(1350, 350, 340, 290, "#73879a") + g("ca-vent", R(1350, 350, 340, 290, "#2c2622") + P("M1350,350 L1270,372 V668 L1350,640 Z M1690,350 L1770,372 V668 L1690,640 Z", "#8fb3c6")) + L("M1520,350 V640", "#f5efe2", 9))
    s.append(g("ca-tarde", R(-400, -400, 2720, 2100, "#e07a3a", 'opacity=".22"')) + g("ca-noche", R(-400, -400, 2720, 2100, "#0a1026", 'opacity=".66"') + E(460, 760, 620, 420, "url(#halo)", 'opacity=".38"')))
    s.append(g("ca-rojo", E(1700, 500, 900, 700, "#e5533d", 'opacity=".28" filter="url(#dif)"')))
    # bicicleta con su caja
    b = "".join(C(x, 0, 92, "none", 'stroke="#2f3338" stroke-width="13"') + "".join(L(f"M{x},0 v-86", "#8f999c", 3, f'transform="rotate({a} {x} 0)"') for a in range(0, 360, 45)) for x in (-140, 160)) + L("M-140,0 L-40,-130 H100 L160,0 M-40,-130 L20,0 L100,-130 M-140,0 H20 M-40,-130 l-10,-40 M100,-130 l-6,-50 h50", "#b2443c", 13) + R(-86, -186, 74, 20, TIN, 'rx="9"') + R(-230, -190, 130, 80, "#5d666c", 'rx="8"') + L("M-190,-190 v-18 h50 v18", "#3c4449", 8)
    s.append(g("ca-bici", f'<g transform="translate(1500 960)">{b}</g>'))
    # la familia
    abr = L("M-42,-206 Q-70,-140 10,-122", LUPITA["ropa"], 26) + C(20, -120, 13, LUPITA["piel"])
    s.append(g("ca-lupsof", sentado("clus", 420, 930, 1.65, LUPITA) + f'<g transform="rotate(-9 560 1000)">{sentadito("csos", 565, 935, 1.75, SOFI)}</g>'))
    s.append(g("ca-ton", persona("cato", 1210, 1020, 1.75, **TONO)) + g("ca-lup", persona("calu", 300, 1020, 1.7, **LUPITA)) + g("ca-sof", nino("caso", 470, 1024, 1.85, extra="", **SOFI)) + g("ca-nic", nino("cani", 620, 1026, 1.6, **NICO)))
    s.append(g("ca-masc", P("M446,676 q26,-12 52,0 v26 q-26,26 -52,0 Z", "#cfe9ee", 'opacity=".92" stroke="#7fa3ad" stroke-width="4"') + L("M472,722 q20,60 90,70", "#9fb6bc", 7)))
    pan = E(72, -112, 34, 22, "#d9a05c") + L("M52,-118 l14,-10 M68,-122 l14,-8", "#b57c3c", 4)
    s.append(g("ca-chu", chuy("cach", 1380, 1020, 1.78, extra=g("cach-pan", pan, 1) + g("cach-tel", R(46, -128, 22, 40, "#22262b", 'rx="5"')))))
    s.append(g("ca-bom", "".join(con(persona(i, x, 1020, 1.8, extra=ex, **BOMB), i, MASC + CASCO.replace("#f0c02e", "#b2443c").replace("#d9a51c", "#8f3029")) for i, x, ex in (("cab1", 1010, DETEC.replace("det-luz", "det-luz2")), ("cab2", 1290, "")))))
    s.append(g("ca-par", persona("capa", 860, 1020, 1.72, **PARA)))
    return "".join(s)


# ------------------------------------------------------------------ la mesa de la cocina, de noche
def mesa():
    s = [R(-400, -300, 2720, 1700, "#cdbd9c"), R(-400, 560, 2720, 10, "#b5a482") + R(1560, 180, 300, 300, "#8a6a48") + L("M1710,180 V480", "#6b4f34", 5) + R(120, 160, 260, 220, "#f7f3ea") + R(136, 176, 228, 188, "#1b2746")]
    s.append(L("M960,-300 V130", "#4d4036", 7) + P("M860,210 Q960,60 1060,210 Z", "#b9793a") + E(960, 212, 52, 17, "#fff1cf"))
    s.append(persona("mto5", 330, 920, 1.6, sentado=True, **TONO) + persona("mlu5", 620, 920, 1.55, sentado=True, **LUPITA) + amparo("mam", 960, 930, 1.72, sentado=True) + nino("mni5", 1270, 900, 1.6, sentado=True, **NICO) + nino("mso5", 1540, 900, 1.75, sentado=True, **SOFI))
    s.append(P("M-400,760 H2320 V1500 H-400 Z", "#8a5f3c") + R(-400, 760, 2720, 18, "#a8754a") + "".join(R(x, 780, 74, 60, "#e9e2d4", 'rx="12"') + E(x + 37, 784, 34, 9, "#4b2d1b") for x in (420, 700)) + E(960, 860, 90, 22, "#e9e2d4") + "".join(L(f"M{x},850 q12,-60 {k*8},-90", "#6c8250", 9) for k, x in enumerate((930, 950, 970, 990))))
    s.append('<radialGradient id="mesG" gradientUnits="userSpaceOnUse" cx="960" cy="520" r="1150"><stop offset="0" stop-color="#ffcf85" stop-opacity=".12"/><stop offset=".45" stop-color="#3a2a30" stop-opacity=".45"/><stop offset="1" stop-color="#080d1f" stop-opacity=".92"/></radialGradient>' + R(-400, -300, 2720, 1700, "url(#mesG)"))
    return "".join(s)


# ------------------------------------------------------------------ lo que midió don Evaristo
def rayas():
    s = [R(-300, -300, 2520, 1700, "url(#muroF)"), P("M120,1080 L60,560 L190,260 L420,110 L760,60 L1130,40 L1500,120 L1760,300 L1870,620 L1800,1080 Z", "#fbf6ea") + P("M160,1080 L104,570 L222,290 L440,146 L766,98 L1126,78 L1480,154 L1722,324 L1826,628 L1758,1080 Z", "#bcb5a6"), "".join(E(200 + (k * 317) % 1540, 200 + (k * 173) % 800, 40, 16, "#a9a292", 'opacity=".5"') for k in range(24))]
    s.append(E(960, 1010, 520, 300, "#5e4b30", 'opacity=".45" filter="url(#dif)"') + f'<g transform="translate(960 930) scale(1.1)">{cara()}</g>')
    for k, (e, f, x, y) in enumerate(((.95, "3 mayo", 1200, 900), (1.35, "20 agosto", 1260, 790), (1.8, "11 enero", 1320, 660), (2.3, "2 junio", 1370, 530), (2.9, "9 octubre", 1420, 360))):
        s.append(g(f"ra{k}", f'<g transform="translate(960 1080) scale({e}) translate(-1016 -846)">{L(MONTE, "#4a4a4a", round(6/e, 2))}</g>' + T(x, y, f, 44, "#4a4a4a", 'font-style="italic"', fam="EB Garamond")))
    s.append(g("ra-txt", '<g transform="rotate(-3 960 440)">' + T(960, 442, "Sigue ahí adentro", 88, "#3a3330", 'text-anchor="middle" font-style="italic"', fam="EB Garamond") + "</g>"))
    s.append(R(-300, -300, 2520, 1700, "#0a1026", 'id="ra-osc" opacity="0"'))
    return "".join(s)


# ------------------------------------------------------------------ don Evaristo, por la rendija de la cortina
def rendija():
    s = [R(-300, -300, 2520, 1200, "#cdb990"), P("M-300,800 H2220 V1500 H-300 Z", "#7d5c42"), R(-300, 776, 2520, 26, "#e0cfa8"), f'<g transform="translate(960 690) scale(1.25)">{mancha()}{escamas("rj-")}{cara()}</g>']
    s.append(R(840, 700, 240, 26, "#4b3220") + L("M850,560 V960 M1070,560 V960 M850,600 H1070 M850,650 H1070", "#4b3220", 16) + P("M830,900 Q820,660 880,620 Q960,580 1040,620 Q1100,660 1090,900 Z", EVAR["ropa"]) + R(936, 560, 48, 60, EVAR["piel"]) + E(960, 520, 62, 70, EVAR["pelo"]) + C(898, 530, 11, EVAR["piel"]) + C(1022, 530, 11, EVAR["piel"]) + P("M848,900 H1072 V960 H848 Z", EVAR["pant"]))
    s.append(R(-300, -300, 2520, 1800, "#1a1233", 'opacity=".34"') + P("M-300,-300 H700 Q760,300 690,700 Q660,1100 720,1500 H-300 Z", "#2b1f2c") + P("M2220,-300 H1240 Q1170,300 1230,700 Q1270,1100 1200,1500 H2220 Z", "#2b1f2c") + "".join(L(f"M{x},-300 Q{x+40},400 {x-10},1500", "#3a2b3a", 16) for x in (100, 330, 560, 1400, 1640, 1880)))
    return "".join(s)


# ------------------------------------------------------------------ la loseta que contesta
def pisada():
    s = [R(-300, -300, 2520, 1000, "url(#muroF)"), R(-300, 690, 2520, 260, "url(#conc)"), R(-300, 950, 2520, 600, "url(#tierra)"), R(-300, 540, 2520, 30, "#f3ead8", 'opacity=".5"')]
    for x in (-300, 100, 1300, 1700): s.append(R(x + 6, 600, 388, 56, "#c9a079", 'stroke="#8d6f52" stroke-width="5"') + R(x + 6, 656, 388, 34, "#d8d3c8"))
    s.append(R(506, 620, 788, 70, "#1d1814") + "".join(f'<g id="pi-l{k}">{R(506 + k * 400, 578, 388, 56, "#c9a079", "stroke=" + chr(34) + "#8d6f52" + chr(34) + " stroke-width=" + chr(34) + "5" + chr(34))}</g>' for k in range(2)) + E(900, 700, 480, 40, "#3b4a50", 'opacity=".5" filter="url(#dif)"'))
    s.append('<g id="pi-pie">' + R(640, -300, 130, 820, CHUY["pant"]) + P("M630,500 H780 Q800,540 900,556 Q930,566 926,578 H630 Z", "#3a302a") + "</g>")
    return "".join(s)


# ------------------------------------------------------------------ el contacto mojado
def contacto():
    s = [R(-300, -300, 2520, 1300, "url(#muroF)"), R(-300, 960, 2520, 36, "#f3ead8"), R(-300, 996, 2520, 500, "#a07a58"), f'<g transform="translate(470 760) scale(2)">{mancha()}</g>']
    s.append(g("cn-agua", P("M700,700 Q900,560 1100,600 Q1300,560 1420,680 Q1440,840 1280,860 Q1000,900 720,860 Z", "#6f5a3c", 'opacity=".62" filter="url(#dif)"') + "".join(f'<g transform="translate({x} {y})">{gota(1.2)}</g>' for x, y in ((820, 740), (960, 700), (1080, 760)))))
    s.append(R(1170, 560, 200, 280, "#fbfaf6", 'rx="22" stroke="#cbbfa8" stroke-width="8"') + "".join(R(1222, y, 18, 46, TIN) + R(1300, y, 18, 46, TIN) + C(1270, y + 74, 13, TIN) for y in (596, 716)))
    s.append(g("cn-foco", f'<rect x="1130" y="520" width="280" height="360" rx="34" fill="none" stroke="{ROJO}" stroke-width="13"/>'))
    return "".join(s)


# ------------------------------------------------------------------ recámara: Sofi en la orilla de la cama
def cuarto5():
    s = [R(-300, -300, 2520, 1160, "#dfd6e0"), P("M-300,860 H2220 V1500 H-300 Z", "#a88a6c"), R(-300, 836, 2520, 26, "#f5eff5"), R(1330, 170, 330, 270, "#f7f3ea") + R(1346, 186, 298, 238, "#e79a6b") + g("cr-vnoc", R(1346, 186, 298, 238, "#1b2746")) + L("M1495,186 V424", "#f7f3ea", 9)]
    s.append(R(240, 470, 60, 480, "#7d5231", 'rx="14"') + R(280, 700, 1130, 200, "#8a6a86", 'rx="34"') + R(280, 820, 1130, 130, "#6f5470") + R(300, 640, 270, 110, "#f4f0ea", 'rx="40"') + R(1380, 620, 44, 330, "#7d5231", 'rx="12"'))
    s.append(g("cr-hoja", '<g transform="translate(1110 700) rotate(-7)">' + R(-130, -80, 260, 160, "#fff", 'stroke="#c9c0ad" stroke-width="4"') + P("M-110,60 V20 L-40,-40 L20,10 L70,-20 L110,30 V60 Z", "none", 'stroke="#3f8a74" stroke-width="6"') + C(70, -48, 12, "none", 'stroke="#e8a93b" stroke-width="5"') + "</g>"))
    sien = g("crso-sien", L("M-34,-212 L-74,-250 L-37,-300", SOFI["ropa"], 19) + L("M34,-212 L74,-250 L37,-300", SOFI["ropa"], 19) + C(-33, -304, 11, SOFI["piel"]) + C(33, -304, 11, SOFI["piel"]))
    s.append(g("cr-sof", con(sentadito("crso", 760, 790, 2.0, SOFI), "crso", sien)) + g("cr-lup", persona("crlu", 1120, 1010, 1.72, **LUPITA)) + g("cr-ton", persona("crto", 1640, 1010, 1.75, **TONO)))
    s.append(g("cr-duer", '<g transform="translate(470 800) rotate(-82)">' + nino("crdu", 0, 246, 1.75, sentado=True, **SOFI) + "</g>" + P("M640,720 Q900,680 1390,730 V900 H640 Z", "#6f86a8")))
    s.append(g("cr-tcama", persona("crtc", 560, 960, 1.6, sentado=True, **TONO) + P("M300,850 Q700,760 1400,820 V950 H300 Z", "#6f86a8")))
    s.append(R(-300, -300, 2520, 1800, "#0a1026", 'id="cr-osc" opacity="0"'))
    return "".join(s)


# ------------------------------------------------------------------ el pasillo, del otro lado de la puerta del baño
def pasillo():
    s = [R(-300, -300, 2520, 1160, "#d9c7a2"), P("M-300,860 H2220 V1500 H-300 Z", "#8a6549"), R(-300, 832, 2520, 30, "#f3ead8"), "".join(L(f"M{x},862 L{960+(x-960)*2.2:.0f},1500", "#76553d", 4) for x in range(-300, 2300, 200))]
    s.append(R(330, 250, 230, 280, "#7d5231", 'rx="6"') + R(350, 270, 190, 240, "#f0e4cb") + P("M350,510 V440 L420,360 L480,430 L510,400 L540,440 V510 Z", "#7fa08a") + C(490, 320, 18, "#e8b45a"))
    s.append(L("M1700,-300 V60", "#4d4036", 7) + P("M1630,130 Q1700,20 1770,130 Z", "#b9793a") + g("pa-foco", E(1700, 134, 36, 12, "#fff1cf") + E(1700, 330, 700, 460, "#ffe0a0", 'opacity=".16" filter="url(#dif)"'), 1))
    s.append(R(1050, 214, 390, 640, "#6f4a2e", 'rx="4"') + R(1080, 244, 330, 610, "#cfe0de") + "".join(L(f"M1080,{y} H1410", "#b5cbc9", 3) for y in range(300, 850, 60)) + "".join(L(f"M{x},244 V854", "#b5cbc9", 3) for x in range(1140, 1410, 60)) + g("pa-vaho", "".join(E(1170 + k * 37, 380 + (k * 97) % 380, 60, 50, "#f4f8f8", 'opacity=".6" filter="url(#dif)"') for k in range(5))))
    s.append('<g id="pa-hoja">' + R(1080, 244, 330, 600, "#a8754a") + R(1120, 290, 250, 230, "#97663e", 'rx="6"') + R(1120, 570, 250, 220, "#97663e", 'rx="6"') + C(1110, 545, 15, "#e0bb62") + "</g>" + g("pa-raya", R(1084, 845, 322, 9, "#ffe9a8"), 1))
    s.append(g("pa-ton", persona("pato", 640, 1010, 1.75, **TONO)) + g("pa-lup", persona("palu", 930, 1010, 1.75, **LUPITA)))
    s.append(R(-300, -300, 2520, 1900, "#0a1026", 'id="pa-osc" opacity="0"'))
    return "".join(s)


# ------------------------------------------------------------------ la cocina de doña Chela
def chela():
    s = [R(-300, -300, 2520, 1160, "#cfd8c4"), P("M-300,860 H2220 V1500 H-300 Z", "#a9876a"), R(-300, 832, 2520, 30, "#eef0e4"), R(180, 160, 340, 280, "#f7f3ea") + R(196, 176, 308, 248, "#1b2746") + C(420, 250, 30, "#f4ecd2") + L("M350,176 V424", "#f7f3ea", 9)]
    s.append(R(640, 470, 330, 22, "#8a5b36") + "".join(R(x, 410, 44, 60, c, 'rx="10"') for x, c in ((670, "#c9794a"), (740, "#7f8fa8"), (810, "#c9a13b"), (880, "#5f8a72"))) + L("M960,-300 V120", "#4d4036", 6) + P("M880,190 Q960,60 1040,190 Z", "#d98f3e"))
    s.append(mini(1450, 806, .24, "ch-man") + persona("chc", 620, 1000, 1.72, **CHELA) + g("ch-bote", R(1130, 900, 120, 130, "#e9e2d4", 'rx="8"') + R(1122, 888, 136, 20, "#8a8f94", 'rx="6"') + L("M1130,900 Q1190,820 1250,900", "#8a8f94", 6) + R(1130, 940, 120, 44, "#8fae86")))
    s.append(R(150, 860, 380, 24, "#7d5231") + R(180, 884, 22, 180, "#7d5231") + R(478, 884, 22, 180, "#7d5231") + g("ch-taza", R(330, 806, 70, 54, "#fff", 'rx="10"') + L("M400,818 q26,6 0,28", "#fff", 9), 1))
    s.append('<radialGradient id="chG" gradientUnits="userSpaceOnUse" cx="960" cy="520" r="1250"><stop offset="0" stop-color="#ffcf85" stop-opacity=".1"/><stop offset=".5" stop-color="#3a2a30" stop-opacity=".34"/><stop offset="1" stop-color="#080d1f" stop-opacity=".86"/></radialGradient>' + R(-300, -300, 2520, 1700, "url(#chG)"))
    return "".join(s)


SETS5 = dict(sala=sala5, bano=bano5, dentro=dentro5, tienda=tienda5, sombras=sombras, ropero=ropero, patio=patio, calle=calle, mesa=mesa, rayas=rayas, rendija=rendija, pisada=pisada, contacto=contacto, cuarto=cuarto5, chela=chela, pasillo=pasillo)
