"""Escenarios de «La mancha que siempre volvía» (misterio): 1920×1080 por panel; `recuerdos` tiene seis paneles, cada x+2200.
El baño nunca se dibuja junto a la mancha antes del capítulo 3."""
from largo_set import *  # noqa
import largo_set as B
from largo_set2 import g, rot, AMAR, AGUA, ROJO

SOFI = dict(piel="#c48a63", pelo="#3a2820", ropa="#d58a3a", pant="#4d5f86", mujer=True)
NICO = dict(piel="#c08660", pelo="#2c221c", ropa="#e0b93f", pant="#46698a", mujer=False)
BETO = dict(piel="#a9714c", pelo="#4a4441", ropa="#7a5a48", pant="#3d3833", mujer=False)
ABUELA = dict(piel="#cb9a76", pelo="#d5d1cb", ropa="#7f8fa8", pant="#555", mujer=True)
QUETA = dict(piel="#bd835d", pelo="#1f1a1d", ropa="#6d4579", pant="#3a2c40", mujer=True)
CHELA = dict(piel="#b87f59", pelo="#6b4a38", ropa="#5f8a72", pant="#444", mujer=True)
EVAR = dict(piel="#b98561", pelo="#c9c5bf", ropa="#8c8371", pant="#4b463f", mujer=False)
LINT = '<g transform="translate(57 -104) rotate(-8)">' + R(-6, -11, 46, 22, "#3f474f", 'rx="6"') + P("M38,-15 h18 l8,-6 v42 l-8,-6 h-18 Z", "#2c3238") + E(64, 0, 5, 19, "#fff3c4") + "</g>"
PLIEGUE = "#00000022"


def nino(i, x, y, e, extra="", **k):
    s = persona(i, x, y, e * .7, sentado=k.pop("sentado", False), extra=extra, **k)
    s = s.replace(f'<g id="{i}-cabeza">', f'<g transform="translate(0 -246) scale(1.3) translate(0 246)"><g id="{i}-cabeza">').replace(f'</g><g id="{i}-bd">', f'</g></g><g id="{i}-bd">')
    return s.replace(P("M-15,-267 q15,-9 30,0 q-15,-3 -30,0 Z", k["pelo"]), "")


def cara():
    """Dos huecos arriba y uno abajo: la mancha parece un rostro."""
    return "".join(E(x, y, a, b, "#1d140b", 'opacity=".86" filter="url(#dif2)"') for x, y, a, b in ((-54, -4, 23, 29), (48, -8, 25, 31), (0, 62, 34, 19))) + "".join(E(x, y, a, b, "#f1e6cf", 'opacity=".35" filter="url(#dif2)"') for x, y, a, b in ((-54, -32, 24, 5), (48, -38, 25, 5)))


# ------------------------------------------------------------------ la casita por fuera
def fachada():
    s = [R(-900, -600, 3720, 1500, "url(#tarde)"), g("fa-noche", R(-900, -600, 3720, 1500, "url(#noc)") + "".join(C(-700 + (k * 733) % 3400, -400 + (k * 389) % 800, 2.5 + k % 3, "#fff", 'opacity=".75"') for k in range(40)) + C(1560, 60, 58, "#f4ecd2") + C(1536, 48, 50, "#17233f"))]
    s.append(P("M-900,760 V520 L-300,330 L200,470 L760,250 L1300,450 L1900,300 L2820,520 V760 Z", "#6d7c94", 'opacity=".6"'))
    for x, w, h, c in ((-420, 470, 330, "#b7a793"), (1560, 520, 360, "#bfae9a")): s.append(R(x, 850 - h, w, h, c) + R(x - 10, 836 - h, w + 20, 20, "#9d8d78") + R(x + 90, 930 - h, 120, 110, "#73879a"))
    s.append(R(-900, 850, 3720, 600, "#a9a49b") + R(-900, 850, 3720, 14, "#c5c0b6") + R(-900, 960, 3720, 500, "#6f6d6a"))
    # frente de la casa: pintura gastada
    s.append(R(330, 420, 1020, 430, "#dccaa8") + R(310, 392, 1060, 34, "#b99f7c") + "".join(P(f"M{x},{y} q30,-22 66,-6 q26,18 -4,34 q-44,14 -62,-28 Z", "#c7b28d", 'opacity=".8"') for x, y in ((420, 790), (1190, 760), (930, 480), (560, 470), (1270, 560))))
    s.append(L("M1290,428 l-16,50 l14,36 l-20,52", "#9b8564", 4) + R(1210, 268, 110, 124, "#c9a27a", 'rx="16"') + R(1238, 250, 54, 20, "#a8815c", 'rx="5"'))
    s.append(R(760, 560, 150, 290, "#7d5231", 'rx="4"') + C(888, 712, 8, "#e6c46a") + "".join(R(x, 560, 200, 160, "#f5efe2") + R(x + 12, 572, 176, 136, "#8fb3c6") + g(f"fa-luz{k}", R(x + 12, 572, 176, 136, "#ffd98c")) + L(f"M{x+100},572 V708", "#f5efe2", 7) for k, x in enumerate((460, 1010))))
    s.append("".join(P(f"M{x},850 q-8,-40 -22,-52 M{x},850 q2,-46 6,-66 M{x},850 q12,-34 26,-44", "none", 'stroke="#6c8250" stroke-width="7" stroke-linecap="round"') for x in (380, 690, 960, 1300)))
    s.append(g("fa-vende", R(1384, 660, 12, 200, "#6d4a2f") + R(1290, 620, 200, 100, "#fbf6ea", 'rx="8" stroke="#b2443c" stroke-width="8"') + T(1390, 684, "SE VENDE", 34, "#b2443c", 'text-anchor="middle"')))
    s.append(g("fa-fam", persona("fton", 1080, 930, .95, **TONO) + persona("flup", 930, 930, .92, **LUPITA) + nino("fsof", 800, 934, 1.0, **SOFI) + nino("fnic", 690, 936, .86, **NICO), 1))
    s.append(g("fa-azo", persona("fazt", 860, 392, .7, **TONO) + persona("fazl", 720, 392, .68, **LUPITA)))
    s.append(g("fa-911", R(1130, 560, 190, 110, "#fbf6ea", 'rx="22" stroke="#b2443c" stroke-width="7"') + T(1225, 636, "911", 64, "#b2443c", 'text-anchor="middle"')))
    s.append(g("fa-eva", persona("feva", 600, 934, .93, **EVAR) + R(640, 850, 74, 84, "#6d4a2f", 'rx="10"') + L("M660,850 q17,-24 34,0", "#4b3220", 6)))
    s.append(g("fa-osc", R(-900, -600, 3720, 2200, "#0a1026", 'opacity=".55"') + "".join(R(x + 12, 572, 176, 136, "#ffd98c", 'opacity=".9"') for x in (460,)) + E(560, 660, 260, 190, "url(#halo)", 'opacity=".5"')))
    return "".join(s)


# ------------------------------------------------------------------ la sala vacía que se llena de sueños
def suenos():
    s = [R(-400, -300, 2720, 1100, "url(#muroF)"), P("M-400,770 H2320 V1500 H-400 Z", "#a98a6d"), L(" ".join(f"M{960+(k-8)*180},770 L{960+(k-8)*380},1500" for k in range(17)) + " M-400,850 H2320 M-400,980 H2320", "#00000024", 4)]
    s.append(g("su-piso", P("M-400,770 H2320 V1500 H-400 Z", "#e6d3ad") + L(" ".join(f"M{960+(k-6)*250},770 L{960+(k-6)*540},1500" for k in range(13)) + " M-400,870 H2320 M-400,1030 H2320", "#c9b083", 5) + P("M200,1080 L520,770 H760 L560,1080 Z", "#fff", 'opacity=".22"')))
    s.append(R(-400, 742, 2720, 32, "#f3ead8"))
    # muro que se abre hacia la cocina
    s.append(R(1330, -300, 990, 1042, "#d8c9ab"))
    s.append(g("su-cocina", R(1390, 210, 470, 532, "#e8e6d6") + R(1430, 560, 390, 182, "#d6b48a") + R(1416, 540, 418, 22, "#8b8479") + R(1430, 280, 250, 120, "#d6b48a") + L("M1555,280 V400 M1560,562 V742 M1690,562 V742", "#a98a63", 5) + L("M1600,540 v-52 q0,-18 20,-18 h12", "#8f999c", 8) + R(1376, 196, 498, 18, "#a8754a") + R(1376, 196, 16, 546, "#a8754a") + R(1858, 196, 16, 546, "#a8754a")))
    # mural
    s.append(g("su-mural", R(470, 150, 720, 480, "#24375f", 'rx="10"') + "".join(C(500 + (k * 137) % 660, 170 + (k * 83) % 220, 3 + k % 4, "#ffe9a8") for k in range(26)) + P("M470,630 V500 L620,360 L760,470 L900,310 L1080,480 L1190,410 V630 Z", "#3f8a74") + P("M470,630 V570 L680,480 L880,580 L1190,500 V630 Z", "#e08a4a") + C(1070, 240, 44, "#ffdf8a")))
    s.append(g("su-tienda", E(700, 985, 420, 40, "#000", 'opacity=".16"') + P("M330,980 L690,500 L1050,980 Z", "#d9653f") + P("M690,500 L1050,980 H1130 L770,500 Z", "#b34d2d") + P("M590,980 L690,640 L800,980 Z", "#ffdf98") + L("M330,980 L690,500 L1050,980", "#8d3a22", 7) + E(690, 860, 200, 150, "url(#halo)", 'opacity=".8"')))
    s.append(persona("slup", 150, 1010, 1.35, **LUPITA) + persona("ston", 1780, 1010, 1.38, **TONO) + g("su-sofi", nino("ssof", 1230, 1010, 1.42, **SOFI), 1) + g("su-nico", nino("snic", 1080, 1020, 1.2, **NICO), 1))
    return "".join(s)


# ------------------------------------------------------------------ la sala de noche, con lámpara
def noche():
    s = [R(-300, -300, 2520, 1200, "url(#muroF)"), P("M-300,860 H2220 V1500 H-300 Z", "#a07a58"), L(" ".join(f"M{960+(k-8)*170},860 L{960+(k-8)*330},1500" for k in range(17)) + " M-300,930 H2220 M-300,1040 H2220", "#00000026", 4), R(-300, 828, 2520, 34, "#f3ead8")]
    s.append(R(190, 190, 330, 290, "#f7f3ea") + R(206, 206, 298, 258, "#1b2746") + C(420, 290, 38, "#f4ecd2") + "".join(C(230 + (k * 71) % 250, 220 + (k * 53) % 220, 2.6, "#fff") for k in range(12)) + g("n-dia", R(206, 206, 298, 258, "#a9cfe2") + P("M206,464 L340,206 H420 L290,464 Z", "#fff", 'opacity=".25"')) + L("M355,206 V464 M206,335 H504", "#f7f3ea", 9))
    s.append(P("M150,170 H560 L548,190 H162 Z", "#7d5231") + P("M150,180 q40,170 -6,330 h70 q26,-170 20,-330 Z M560,180 q-40,170 6,330 h-70 q-26,-170 -20,-330 Z", "#8a5f78"))
    s.append(f'<g id="n-mancha" transform="translate(1420 724)"><g id="n-respira">{mancha(1.05)}{escamas("n-")}<g id="n-cara">{cara()}</g></g></g>')
    s.append(g("n-blocky", S_BLOCKY))
    s.append(g("n-reloj", C(960, 300, 104, "#7d5231") + C(960, 300, 88, "#fbf6ea") + "".join(L("M960,222 v13", TIN, 5, f'transform="rotate({a} 960 300)"') for a in range(0, 360, 30)) + f'<g id="n-hora">{L("M960,300 V254", TIN, 10)}</g><g id="n-min">{L("M960,300 V232", TIN, 6)}</g>' + C(960, 300, 8, ROJO)))
    # cobijas, almohadas y la familia (de la cintura para arriba, tras las cobijas)
    fam = [persona("nlup", 560, 1030, 1.22, sentado=True, **LUPITA), persona("nton", 330, 1030, 1.25, sentado=True, **TONO), nino("nsof", 770, 1034, 1.36, sentado=True, **SOFI)]
    s.append(g("n-fam", "".join(fam) + g("n-nic1", nino("nnic", 950, 1036, 1.2, sentado=True, extra=LINT, **NICO), 1) + P("M150,1080 Q170,880 420,900 Q640,868 840,908 Q1040,888 1090,1080 V1300 H150 Z", "#6f86a8") + "".join(L(f"M{x},1080 q{20},-90 {60},-150", "#5a7092", 6) for x in (260, 470, 690, 880)) + P("M150,1080 Q170,1010 420,1024 Q700,990 1090,1080 V1300 H150 Z", "#c98a5a", 'opacity=".9"'), 1))
    s.append(g("n-nic2", nino("nnib", 1130, 1016, 1.36, extra=LINT, **NICO)))
    # oscuridad: pareja y con hueco de luz que se mueve
    s.append(R(-300, -300, 2520, 1800, "#0a1026", 'id="n-pen" opacity="0"'))
    s.append('<radialGradient id="hueco" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="640"><stop offset="0" stop-color="#ffdf9a" stop-opacity=".10"/><stop offset=".34" stop-color="#5a4020" stop-opacity=".18"/><stop offset=".62" stop-color="#0a1026" stop-opacity=".74"/><stop offset="1" stop-color="#070b1c" stop-opacity=".91"/></radialGradient>')
    s.append(f'<g id="n-luz" opacity="0">{R(-3200, -3200, 6400, 6400, "url(#hueco)")}</g>')
    return "".join(s)


S_BLOCKY = blocky("bk-", 900, 1010, .74)


# ------------------------------------------------------------------ la comida del domingo
def comida():
    s = [R(-400, -300, 2720, 1300, "#e9d9bb"), R(-400, 560, 2720, 14, "#d2bf9b"), R(720, 110, 400, 250, "#f7f3ea") + R(736, 126, 368, 218, "#a9cfe2") + P("M736,344 L920,126 H1000 L820,344 Z", "#fff", 'opacity=".25"') + L("M920,126 V344", "#f7f3ea", 9)]
    s.append(R(230, 160, 170, 210, "#8a5b36") + R(246, 176, 138, 178, "#cbd8c8") + C(315, 262, 40, "#87a08c") + L("M1500,-300 V120", "#5b4a3a", 6) + P("M1420,190 Q1500,60 1580,190 Z", "#d98f3e"))
    pers = [("ctob", 150, 1.62, BETO), ("cabu", 400, 1.5, ABUELA), ("cton2", 655, 1.6, TONO), ("clup2", 905, 1.55, LUPITA)]
    s += [g("cu-par1", "".join(persona(i, x, 900, e, sentado=True, **k) for i, x, e, k in pers[:2]) + E(400, 402, 30, 24, "#d5d1cb"), 1)] + [persona(i, x, 900, e, sentado=True, **k) for i, x, e, k in pers[2:]]
    s += [nino("csof", 1125, 880, 1.75, sentado=True, **SOFI), nino("cnic", 1310, 880, 1.6, sentado=True, **NICO)]
    s.append(g("cu-par2", persona("cche", 1535, 900, 1.55, sentado=True, **CHELA) + persona("cque", 1785, 900, 1.6, sentado=True, **QUETA) + L("M1712,560 q74,60 146,0", "#d9b45a", 9), 1))                     # chongo de la abuela y collar de la tía
    s.append(P("M-400,740 H2320 V1500 H-400 Z", "#f3ead6") + R(-400, 740, 2720, 16, "#d9c9a8") + "".join(L(f"M{x},760 V1500", "#e2d3b4", 5) for x in range(-300, 2300, 130)))
    pl = lambda q: "".join(E(x, 822, 84, 24, "#fff") + E(x, 818, 56, 14, "#c9794a") + R(x + 96, 776, 34, 50, "#cfe3ea", 'rx="6" opacity=".9"') for x in q)
    s.append(pl((655, 905, 1125, 1310)) + g("cu-par3", pl((150, 400, 1535, 1785)), 1))
    s.append(E(770, 900, 150, 34, "#8a5b36") + E(770, 890, 124, 24, "#d9a05c") + E(1220, 905, 110, 30, "#4d6f7d") + E(1220, 897, 90, 20, "#7fa35c"))
    s.append(f'<g id="cu-cuchara">{L("M1700,756 l70,34", "#9aa2a8", 9)}{E(1690, 750, 20, 12, "#aab2b8")}</g>')
    s.append(g("cu-noche", R(736, 126, 368, 218, "#1b2746") + C(1040, 180, 26, "#f4ecd2") + L("M920,126 V344", "#f7f3ea", 9)))
    s.append(g("cu-frasco", R(1390, 560, 96, 130, "#e6f2f4", 'rx="14" opacity=".85" stroke="#9fb6bc" stroke-width="5"') + R(1396, 540, 84, 26, "#b9573c", 'rx="6"') + R(1422, 596, 30, 84, "#8a7a5c") + R(1414, 624, 46, 28, "#74664c", 'rx="5"')))
    s.append(R(-400, -300, 2720, 1800, "#1a1233", 'id="cu-osc" opacity="0"'))
    return "".join(s)


# ------------------------------------------------------------------ don Evaristo pintando la misma pared
def evaristo():
    s = [R(-300, -300, 2520, 1200, "url(#muroF)"), P("M-300,860 H2220 V1500 H-300 Z", "#a07a58"), R(-300, 828, 2520, 34, "#f3ead8")]
    s.append(f'<g transform="translate(1240 724)">{mancha(1.05)}{escamas("ev-")}</g>')
    for i, c in (("ev-am", "#e6c766"), ("ev-az", "#7fa3bd"), ("ev-ve", "#8fae86")): s.append(g(i, R(930, 330, 640, 500, c, 'rx="24"')))
    s.append(g("ev-sale", f'<g transform="translate(1240 724)">{mancha(1.05)}</g>'))
    rod = L("M57,-100 V-34", "#8a8f94", 6) + R(30, -36, 54, 26, "#f3efe4", 'rx="8" stroke="#c9bfa8" stroke-width="2"')
    s.append(persona("eva", 720, 1000, 2.0, extra=rod, **EVAR) + "".join(R(420 + k * 74, 930 - k % 2 * 8, 62, 74, c, 'rx="8"') + R(416 + k * 74, 924 - k % 2 * 8, 70, 12, "#8a8f94", 'rx="4"') for k, c in enumerate(("#e6c766", "#7fa3bd", "#8fae86"))))
    s.append(R(-300, -300, 2520, 1800, "#4a3a22", 'opacity=".16"'))
    return "".join(s)


# ------------------------------------------------------------------ lo que todos recordaron (seis paneles)
def recuerdos():
    s = []
    def pan(k, c): s.append(f'<g transform="translate({k*2200} 0)">{c}</g>')
    n = lambda c="#16203c": R(-140, -300, 2200, 1700, c)
    huella = lambda k: f'<g id="hu{k}" opacity="0" transform="translate({300+k*220} {650 + (k%2)*120}) rotate(90) scale(1.15 1.5)">{E(0, -6, 25, 44, "#1a0f14")}{E(3, 58, 18, 20, "#1a0f14")}</g>'
    pan(0, n("url(#noc)") + C(1500, 210, 80, "#f4ecd2") + "".join(C((k * 733) % 1900, (k * 389) % 480, 3, "#fff", 'opacity=".7"') for k in range(24)) + R(-140, 540, 2200, 900, "#5b3a36") + R(-140, 520, 2200, 24, "#7d4c42") + R(1500, 330, 190, 200, "#7d654c", 'rx="26"') + "".join(huella(k) for k in range(7)))
    pan(1, n("#1d2036") + P("M-140,1400 L620,900 H1300 L2060,1400 Z", "#2b2a3d") + R(690, 200, 540, 720, "#3a3044") + R(720, 230, 480, 690, "#6d4a33") + R(780, 300, 360, 240, "#5c3d2a") + R(780, 600, 360, 240, "#5c3d2a") + f'<g id="re-perilla">{C(1150, 580, 20, "#e0bb62")}</g>' + R(720, 914, 480, 10, "#ffd98c") + P("M720,924 H1200 L1420,1130 H500 Z", "#ffd98c", 'opacity=".22"'))
    pan(2, n("#1a1c2e") + g("re-luz", E(960, 560, 900, 620, "url(#halo)", 'opacity=".75"'), 1) + L("M960,-300 V260", "#4d4036", 9) + P("M810,430 Q960,170 1110,430 Z", "#b9793a") + E(960, 432, 78, 26, "#fff1cf", 'id="re-foco"') + E(960, 1010, 520, 60, "#3b2b24") + R(480, 940, 960, 70, "#6d4a33", 'rx="12"'))
    pan(3, n("#26324a") + f'<g transform="translate(960 700) scale(1.75)">{mancha()}{cara()}</g>' + R(-140, 880, 2200, 600, "#1c2232") + R(-140, 868, 2200, 30, "#55627c") + "".join(f'<g id="fr{k}" opacity="0">{L(f"M{420+k*230},{520-(k%2)*90} q60,-40 120,0 t120,0", "#bfe0f2", 12)}</g>' for k in range(5)))
    pan(4, n("#232033") + R(-140, 820, 2200, 700, "#3a2c22") + "".join(E((k * 331) % 1900, 880 + (k * 71) % 180, 26, 11, "#503c2c") for k in range(18)) + "".join(f'<g id="ol{k}" opacity="0">{L(f"M{520+k*220},800 q-50,-70 0,-140 q50,-70 0,-140 q-50,-70 0,-140", "#8aa06a", 15)}</g>' for k in range(5)))
    pan(5, n("#24384a") + R(-140, 860, 2200, 600, "#31475a") + L(" ".join(f"M{x},-300 V860" for x in range(-60, 2060, 120)) + " " + " ".join(f"M-140,{y} H2060" for y in range(-220, 860, 120)), "#34506a", 4) + L("M560,170 H1370", "#9aa4a6", 14)
        + P("M600,180 H1330 V900 " + " ".join(f"q-30,{-26 if k % 2 else 26} -61,0" for k in range(12)) + " Z", "#a9c9d2", 'opacity=".55"') + L(" ".join(f"M{x},180 V890" for x in range(660, 1330, 61)), "#d6e8ec", 5, 'opacity=".45"') + g("ba-sombra", E(1010, 420, 78, 92, "#0d1826", 'filter="url(#dif)"') + P("M860,900 Q860,520 1010,520 Q1160,520 1160,900 Z", "#0d1826", 'filter="url(#dif)"')) + "".join(E(300 + (k * 263) % 1400, 220 + (k * 97) % 380, 190, 70, "#dfeaf0", 'opacity=".12" filter="url(#dif)"') for k in range(9)))
    return "".join(s)


# ------------------------------------------------------------------ el cuaderno de Sofi
FANT = [("los pasos", 430, 270), ("la puerta", 730, 250), ("la luz", 1030, 270), ("el frío", 430, 590), ("el olor", 1030, 590), ("el baño", 580, 880), ("tic", 730, 570)]


def fantasma(i, x, y, t, k):
    cuerpo = P("M-70,86 V-10 Q-70,-88 0,-88 Q70,-88 70,-10 V86 q-18,-24 -35,0 q-17,22 -35,0 q-18,-22 -35,0 q-17,24 -35,0 Z", "#fff", 'stroke="#4a4a58" stroke-width="6" stroke-linejoin="round"')
    rostro = "" if k == 6 else E(-22, -22, 9, 13, "#33333f") + E(22, -22, 9, 13, "#33333f") + E(0, 14, 11, 14, "#33333f")
    ic = {0: E(-30, 52, 9, 15, "#7a6a58") + E(-6, 58, 9, 15, "#7a6a58"), 1: R(12, 30, 32, 48, "#a8754a", 'rx="3"') + C(38, 55, 3, TIN), 2: P("M20,40 l-14,24 h12 l-8,20 l26,-28 h-12 l8,-16 Z", "#e8a93b"),
          3: L("M28,38 v36 M12,47 l32,18 M44,47 l-32,18", "#5fa9c4", 5), 4: L("M6,74 q-8,-10 0,-20 q8,-10 0,-20 M28,74 q-8,-10 0,-20 q8,-10 0,-20", "#7c8a52", 5), 5: L("M10,34 h30 v8", "#7f8f98", 6) + L("M30,52 v10 M42,52 v10 M36,66 v10", "#5fa9c4", 4), 6: ""}[k]
    return (f'<g id="{i}" opacity="0" transform="translate({x} {y})">{cuerpo}{rostro}{ic}' + T(0, 142, t, 46, "#33506b", 'text-anchor="middle" font-style="italic"', fam="EB Garamond") + "</g>")


def cuaderno():
    s = [R(-900, -400, 3800, 2000, "url(#mesaG)"), "".join(L(f"M-900,{y} Q700,{y+26} 2900,{y-14}", "#00000018", 5) for y in range(-340, 1560, 74))]
    s.append('<g transform="rotate(1.6 760 560)">' + R(276, 36, 960, 1120, "#00000040", 'rx="16"') + R(260, 20, 960, 1120, "#fbf7ea", 'rx="16"') + "".join(L(f"M280,{y} H1200", "#a9c3d6", 2.5, 'opacity=".55"') for y in range(120, 1140, 70)))
    s += [fantasma(f"fz{k}", x, y, t, k) for k, (t, x, y) in enumerate(FANT)]
    s += [g(f"tx{k}", L(f"M{x-92},{y+70} L{x+92},{y-74}", "#b2443c", 11) + L(f"M{x-88},{y-66} L{x+90},{y+78}", "#b2443c", 11)) for k, (t, x, y) in enumerate(FANT)]
    it = 'font-style="italic"'
    s.append(g("cd-n1", T(700, 920, "El agua no siempre", 50, "#a8433f", it, fam="EB Garamond") + T(700, 978, "viene de la lluvia", 50, "#a8433f", it, fam="EB Garamond")))
    s.append(g("cd-n2", T(940, 786, "drenaje ✓", 42, "#4d7a6b", it, fam="EB Garamond")) + g("cd-n3", T(940, 834, "tierra ¿?", 42, "#a8433f", it, fam="EB Garamond")))
    s.append("".join(C(260, 80 + k * 76, 11, "#5b4632") for k in range(14)) + "</g>")
    s.append("".join(f'<g transform="translate({1380+k*70} {300+k*40}) rotate({18+k*9})">{R(-12, 0, 24, 230, c, "rx=" + chr(34) + "4" + chr(34))}{P("M-12,0 L0,-34 L12,0 Z", "#ecd2a6")}{P("M-5,-20 L0,-34 L5,-20 Z", c)}</g>' for k, c in enumerate(("#5fa9c4", "#e8a93b", "#b2443c", "#7c8a52"))))
    s.append(R(-900, -400, 3800, 2000, "#0a1026", 'id="cd-osc" opacity="0"'))
    return "".join(s)


SETS3 = {"fachada": fachada, "suenos": suenos, "noche": noche, "comida": comida, "evaristo": evaristo, "recuerdos": recuerdos, "cuaderno": cuaderno}
