"""Dirección de «Un mal viejo». Una sola amenaza que crece; ninguna imagen explica nada hasta el capítulo 11 (el 12 del guion)."""
import importlib.util, os
_o = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "misterio-01", "direccion.py")
_s = importlib.util.spec_from_file_location("dir_m1", _o); m1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m1)
vida, vidas, brazo, _toma, susto, serio, alegre, quien, usa, preparar, base, corre, rodea, tic, goteo = m1.vida, m1.vidas, m1.brazo, m1.toma, m1.susto, m1.serio, m1.alegre, m1.quien, m1.usa, m1.preparar, m1.base, m1.corre, m1.rodea, m1.tic, m1.goteo
NUEVOS, COLA = True, {12: 14.0}      # segundos finales libres para la pantalla de YouTube
MUSICA = [((0, 0), (0, 4), 2.5, 5), ((12, 0), (12, 8), 4, 5), ((12, 15), (12, "fin"), 1.5, 2)]     # nada de música mientras hay miedo, ni antes del último «Tic»
LIM = dict(sala=(-300, 2220), bano=(-280, 2180), calle=(-400, 2320), patio=(-300, 2220), cuarto=(-300, 2220), pasillo=(-300, 2220), chela=(-300, 2220))


def toma(D, s, t, t2, a, b=None, trans=2.4):
    """La toma de siempre, sin enseñar nunca el borde del dibujo."""
    def c(p):
        if not p or s not in LIM: return p
        x, y, z = p; i, f = LIM[s]; m = 960 / z; return (min(max(x, i + m), f - m), y, z)
    return m1.toma(D, s, t, t2, c(a), c(b), trans)


m1.PRE.update(calle="ca-", patio="pt-", cuarto="cr-")


def ini(n, en): return (lambda i, f=None, m=0.0: en(n, i, f, m)), en(n, "fin")
def mat(D, s, t=0): D.pon(s, t, opacity=0)
def pon(D, s, t=0, o=1): D.pon(s, t, opacity=o)
def crece(D, t, dur, s): D.js.append(f'tl.to("#sa-crece",{{scale:{s},svgOrigin:"0 104",duration:{dur},ease:"sine.inOut"}},{t:.3f});')
def tum(D, t, vol=.5): D.son("hueco", t, vol)


def parpadea(D, sel, t, base_=0.0, alto=.62):
    """La luz baja dos veces, despacio: nada de destellos."""
    for k in (0, .75): D.a(sel, t + k, .16, opacity=alto); D.a(sel, t + k + .3, .24, opacity=base_)


def respira(D, t, t2, i="#n-respira"):
    while t < t2 - 3.2:
        D.js.append(f'tl.to("{i}",{{scale:1.03,transformOrigin:"50% 100%",duration:1.6,ease:"sine.inOut"}},{t:.3f}).to("{i}",{{scale:1,duration:1.6,ease:"sine.inOut"}},{t+1.6:.3f});'); t += 3.2


def anda(D, i, t, t2, x, paso=.55):
    """Camina: avanza y sube apenas en cada paso."""
    D.a(i, t, t2 - t, "none", x=x); k = t
    while k < t2 - paso: D.a(i, k, paso / 2, y=-7); D.a(i, k + paso / 2, paso / 2, y=0); k += paso


def tienda_sin_mural(D): mat(D, "#ti-cielo,#ti-monte,#ti-casita,#ti-fant,#ti-raya")


# ================================================================== 0 · La primera noche
def cap00(D, en, S):
    e, fin = ini(0, en); usa(D, "fachada", "suenos", "tienda", "sombras")
    toma(D, "fachada", 0, e(1), (850, 560, 1.0), (850, 610, 1.15)); vidas(D, 0, e(2), "flup", "fton", "fsof", "fnic")
    tienda_sin_mural(D); mat(D, "#ti-osc,#ti-man"); [vidas(D, e(1), e(9, f) - .6, i) for i, f in (("tlup", "Se durmió Lupita"), ("tton", "Se durmió Toño"), ("tsof", "Se durmió Sofi"))]; vidas(D, e(1), fin, "tni1"); alegre(D, 0, "tlup", "tton", "tsof", "tni1")
    toma(D, "tienda", e(1), e(2), (900, 620, 1.05), (760, 700, 1.25))
    # los sueños
    b, c = e(2, "Sofi de diez"), e(2, "Y Nico"); mat(D, "#su-sofi,#su-nico"); vidas(D, e(2), e(3), "slup", "ston", "ssof", "snic")
    toma(D, "suenos", e(2), b, (960, 560, 1.0), (960, 560, 1.03)); D.sale("#su-piso", e(2, "color arena") - .4, 1.5); D.sale("#su-cocina", e(2, "abrir la cocina") - .2, 1.5)
    D.va("#slup,#ston", b - .5, .5); D.sale("#su-sofi", b - .3, .8); D.sale("#su-mural", e(2, "una pared") - .1, 1.6); toma(D, "suenos", b, c, (950, 560, 1.3), (945, 545, 1.36))
    D.sale("#su-nico", c - .2, .8); D.sale("#su-tienda", e(2, "La casa de campaña") - .3, 1.3); toma(D, "suenos", c, e(3), (955, 650, 1.31), (950, 670, 1.36))
    # sombras
    q = e(3, "Nico encendió"); toma(D, "tienda", e(3), q + 1.2, (760, 700, 1.2), (740, 720, 1.3)); D.a("#ti-osc", e(3) + .5, .7, opacity=.66); D.son("clic", e(3) + .5, .3); D.sale("#ti-halo", q + .2, .5); D.son("clic", q + .2, .25)
    mat(D, "#so-mancha"); a1, a2, a3 = e(3, "Un perro"), e(3, "Un pájaro"), e(3, "Un conejo"); s0 = min(q + 1.7, a1 - .4)
    toma(D, "sombras", s0, e(4), (960, 540, 1.0), (960, 560, 1.08))
    for i, a, z in (("perro", a1, a2), ("pajaro", a2, a3), ("conejo", a3, e(4) + .2)): D.sale(f"#so-{i}", a - .15, .35); D.va(f"#so-{i}", z - .15, .3)
    D.a("#so-pajaro", a2, max(.6, a3 - a2), y=-40); pon(D, "#so-mancha", a3 - .2)
    toma(D, "sombras", e(4), e(5), (960, 600, 1.15), (960, 680, 1.5)); toma(D, "sombras", e(5), e(7), (960, 760, 2.6), (960, 790, 4.2), 2.2)
    toma(D, "tienda", e(7), e(8), (520, 800, 1.6), (500, 800, 1.7), 1.2); serio(D, e(7), "tni1"); pon(D, "#ti-man", e(7) - 1)
    toma(D, "sombras", e(8), e(8, "Mañana la"), (960, 760, 2.4), (980, 780, 2.9)); D.pon("#so-dedo", 0, opacity=0, x=700); pon(D, "#so-dedo", e(8)); D.a("#so-dedo", e(8) + .4, 1.4, x=0); D.a("#so-dedo", e(8) + 2.1, .7, x=-40); D.a("#so-dedo", e(8, "Es una mancha") + .4, 1.5, x=900)
    toma(D, "tienda", e(8, "Mañana la"), e(9), (620, 800, 1.5), (620, 800, 1.55), 1); D.a("#ti-osc", e(9) - .3, 1.5, opacity=.76); D.a("#ti-halo", e(9), 2, opacity=.35)
    toma(D, "tienda", e(9), e(10), (600, 800, 1.35), (560, 810, 1.45))
    for i, f in (("tlup", "Se durmió Lupita"), ("tsof", "Se durmió Sofi"), ("tton", "Se durmió Toño")): duerme(D, i, e(9, f) + .5)
    toma(D, "tienda", e(10), e(13), (400, 840, 1.9), (370, 850, 2.4), 2.5); tic(D, e(11), .6); susto(D, e(11) + .5, e(13), "tni1")
    toma(D, "tienda", e(13), e(15), (460, 830, 1.8), (470, 830, 1.9), 1.3)
    toma(D, "tienda", e(15), fin, (380, 850, 2.2), (1000, 760, 1.05), .8); D.a("#tni1", e(15) + .2, 1.0, y="+=26"); D.a("#ti-halo", e(16), 1.8, opacity=0); D.cierra(fin)


def duerme(D, i, t, t2=None):
    D.a(f"#{i}-ojos", t, .5, scaleY=.08, transformOrigin="50% 50%"); D.a(f"#{i}-ojos", t + .6, .2, scaleY=.08); D.a(f"#{i}-cabeza", t, 1.2, rotation=9, svgOrigin="0 -246")


# ================================================================== 1 · Volvió
def cap01(D, en, S):
    e, fin = ini(1, en); usa(D, "sala", "ropero", "cuarto"); mat(D, "#sa-lint,#sa-noche"); crece(D, 0, .05, .13); quien(D, "sala", 0, "ton"); D.a("#sa-ton", 0, .05, x=560); vida(D, "ston4", 0, e(5))
    toma(D, "sala", 0, e(1), (1050, 600, 1.15), (1100, 640, 1.3)); [brazo(D, "ston4", "bd", .8 + k * .5, -88 if k % 2 else -55, .45) for k in range(4)]; D.a("#sa-crece", e(0, "Quedó") - 1.0, .9, opacity=0); brazo(D, "ston4", "bd", e(0, "Quedó"), 0); alegre(D, e(0, "Quedó"), "ston4")
    quien(D, "sala", e(1) - .8, ""); toma(D, "sala", e(1), e(3), (1180, 720, 1.7), (1180, 760, 2.5), 2.0); crece(D, e(1) - .9, .05, .13); D.a("#sa-crece", e(1) + .1, 1.2, opacity=1); crece(D, e(2, "Era del tamaño de un plato") - .5, 1.8, .42)
    r = e(3); quien(D, "sala", r - .3, "ton"); toma(D, "sala", r, e(3, "Aunque llevaba"), (1060, 620, 1.25), (1080, 640, 1.35)); serio(D, r, "ston4"); [brazo(D, "ston4", "bd", e(3, "Raspó") + k * .45, -88 if k % 2 else -55, .4) for k in range(5)]
    D.a("#sa-crece", e(3, "pintó otra"), .8, opacity=0); toma(D, "sala", e(3, "Aunque llevaba"), e(4), (760, 480, 1.25), (1150, 440, 1.3), 1.6); brazo(D, "ston4", "bd", e(3, "Aunque llevaba"), 0)
    quien(D, "sala", e(4) - .7, ""); toma(D, "sala", e(4), e(5), (1180, 740, 2.2), (1180, 740, 2.4), 1.0); crece(D, e(4) - .9, .05, .62); D.a("#sa-crece", e(4), .8, opacity=1)
    # el ropero
    k = e(5, "Y para no"); quien(D, "sala", e(5) - .2, "ton"); toma(D, "sala", e(5), k, (1080, 620, 1.25), (1100, 620, 1.3)); [brazo(D, "ston4", "bd", e(5) + .6 + z * .5, -88 if z % 2 else -55, .45) for z in range(5)]; D.a("#sa-crece", k - .9, .8, opacity=0)
    D.pon("#sa-rop", 0, x=1100); pon(D, "#sa-rop", k - .1); D.a("#sa-ton", k - .2, .7, x=1220); toma(D, "sala", k, e(6), (1100, 560, 1.0), (1140, 560, 1.06)); D.a("#sa-rop", e(5, "empujó") - .3, 2.8, "power1.inOut", x=0); D.a("#sa-ton", e(5, "empujó") - .3, 2.8, "power1.inOut", x=240); D.son("golpe", e(5, "empujó") + 2.4, .4)
    toma(D, "sala", e(6), e(7), (1000, 560, 1.15), (1000, 560, 1.2), 1.1); alegre(D, e(6), "ston4")
    m = e(7, "Sofi empezó"); D.a("#sa-lup", e(7) - 1, .05, x=-210); quien(D, "sala", e(7) - .2, "lup"); vida(D, "slup4", e(7), e(8)); alegre(D, e(7), "slup4"); D.sale("#sa-muestra", e(7, "una muestra"), .6); toma(D, "sala", e(7), m, (560, 640, 1.35), (600, 680, 1.5)); pon(D, "#cr-sof,#cr-hoja"); vida(D, "crso", m, e(8)); alegre(D, m, "crso"); toma(D, "cuarto", m, e(8), (880, 660, 1.35), (920, 680, 1.5))
    # el olor
    quien(D, "sala", e(8) - 1, ""); pon(D, "#sa-noche", e(8) - 1); pon(D, "#sa-osc", e(8) - 1, .62); toma(D, "sala", e(8), e(10), (1100, 560, 1.0), (1180, 520, 1.45), 3); D.sale("#sa-olor2", e(8) + .6, 1.6); D.a("#sa-olor2", e(9), 7, y=-50); D.a("#sa-olor2", e(9, "y en la mañana"), 1.6, opacity=0); D.a("#sa-osc,#sa-noche", e(9, "y en la mañana"), 2.0, opacity=0)
    # por dentro
    toma(D, "ropero", e(10), e(12), (980, 560, 1.0), (1040, 640, 1.35), 3); D.pon("#ro-brazo", 0, x=1100); pon(D, "#ro-brazo", e(10)); D.a("#ro-brazo", e(10) + .3, 1.6, x=-120); D.a("#ro-brazo", e(10, "Estaba helada"), .5, x=-60); D.va("#ro-cob", e(10, "Tocó") - .4, .8); D.sale("#ro-negro", e(10, "Tocó") - .5, 1.2); D.a("#ro-brazo", e(10, "Tocó"), 1.0, x=0)
    pon(D, "#ro-hoyo", e(11)); D.a("#ro-brazo", e(11), 1.1, "power1.in", scale=.93, x=-20, transformOrigin="0% 50%"); D.a("#ro-brazo", e(11, "hundieron") + .3, .6, "power2.out", x=1200); D.a("#ro-osc", e(11), 1.5, opacity=.45)
    quien(D, "sala", e(12) - 1, "ton lup"); D.a("#sa-ton", e(12) - 1, .05, x=1360); D.a("#sa-lup", e(12) - 1, .05, x=230); crece(D, e(12) - 1, .05, 1.0); pon(D, "#sa-crece", e(12) - 1); pon(D, "#sa-osc", e(12) - 1, .22); serio(D, e(12) - 1, "slup4", "ston4")
    toma(D, "sala", e(12), e(13), (1000, 580, 1.02), (1020, 580, 1.06), 1); toma(D, "sala", e(13), e(14), (1150, 560, 1.0), (1180, 600, 1.12), 1.5); D.a("#sa-rop", e(13) + .1, 2.4, "power1.inOut", x=620); D.a("#sa-ton", e(13) + .1, 2.4, "power1.inOut", x=1500); D.sale("#sa-pudre", e(13, "Por atrás") - .6, .8)
    toma(D, "sala", e(14), e(15), (820, 600, 1.35), (820, 600, 1.4), 1); toma(D, "sala", e(15), fin, (1180, 700, 1.8), (1180, 700, 2.7), 2.4); quien(D, "sala", e(15), ""); D.js.append(f'tl.to("#sa-cae",{{y:96,rotation:50,opacity:0,duration:1.1,ease:"power1.in",transformOrigin:"50% 50%"}},{e(15,"Dos arriba")-.6:.3f});')
    D.a("#sa-cara", e(15, "Dos arriba"), 2.6, opacity=.95); D.a("#sa-osc", e(16) - .4, 2, opacity=.5); D.cierra(fin)


# ================================================================== 2 · El frío
def cap02(D, en, S):
    e, fin = ini(2, en); usa(D, "sala", "patio", "piso", "comida"); mat(D, "#sa-lint,#sa-noche"); pon(D, "#sa-cara", 0, .95); mat(D, "#sa-cae"); pon(D, "#sa-osc", 0, .1)
    quien(D, "sala", 0, "sof"); D.a("#sa-sof", 0, .05, x=190); toma(D, "sala", 0, e(1), (1080, 650, 1.25), (1200, 700, 1.7)); brazo(D, "ssof4", "bd", .8, -84); D.sale("#sa-raya", e(0, "una línea"), 2.0); vida(D, "ssof4", 0, e(3)); serio(D, 0, "ssof4")
    quien(D, "sala", e(1) - .3, "sof ton"); brazo(D, "ssof4", "bd", e(1) - .3, 0); vida(D, "ston4", e(1), e(3)); toma(D, "sala", e(1), e(2), (560, 600, 1.2), (580, 600, 1.25), 1); toma(D, "sala", e(2), e(3), (1090, 640, 1.7), (1100, 640, 1.8), 1)
    quien(D, "sala", e(3) - .5, ""); D.a("#sa-osc", e(3) - .4, .4, opacity=.5); D.a("#sa-osc", e(3) + .1, 1.6, opacity=0); toma(D, "sala", e(3), e(5), (1180, 690, 1.45), (1180, 700, 1.9)); crece(D, e(4) - .5, 2.2, 1.46)
    # frío
    quien(D, "sala", e(5) - .1, "lup"); D.a("#sa-lup", e(5) - .6, .05, x=200); vida(D, "slup4", e(5), e(6)); serio(D, e(5), "slup4"); D.a("#sa-osc", e(5), 2.4, opacity=.3); D.sale("#sa-frio", e(5, "Junto a la pared"), 1.4); D.a("#sa-frio", e(5, "Junto a la pared"), 14, x=-90)
    toma(D, "sala", e(5), e(5, "Lupita acercó"), (1050, 580, 1.05), (1150, 620, 1.3)); toma(D, "sala", e(5, "Lupita acercó"), e(6), (980, 640, 1.5), (1010, 660, 1.75)); brazo(D, "slup4", "bd", e(5, "Lupita acercó") + .2, -80, 1.4); brazo(D, "slup4", "bd", e(5, "y la quitó") - .1, 0, .3); susto(D, e(5, "y la quitó"), e(6), "slup4")
    quien(D, "sala", e(6) - .3, "ton"); toma(D, "sala", e(6), e(7), (380, 600, 1.4), (380, 600, 1.45), 1); D.sale("#sa-cinta", e(7, "Puso cinta") - .2, .7); brazo(D, "ston4", "bd", e(7), -140); toma(D, "sala", e(7), e(7, "Salió al patio"), (420, 520, 1.35), (380, 440, 1.7), 1.4)
    # el patio (el calentador y la ventanita están a la vista; nadie los nombra)
    p = e(7, "Salió al patio"); quien(D, "patio", p - 1, "ton"); vida(D, "pto", p, e(8)); toma(D, "patio", p, e(8), (960, 520, 1.0), (980, 440, 1.12)); brazo(D, "pto", "bd", p + 1, -165); brazo(D, "pto", "bi", p + 1.4, 160); D.pon("#pt-plast", 0, y=-420); pon(D, "#pt-plast", p); D.a("#pt-plast", e(7, "lo cerró") - .2, 2.4, y=0)
    quien(D, "sala", e(8) - 1, ""); toma(D, "sala", e(8), e(9), (1180, 640, 1.4), (1180, 670, 1.7)); D.a("#sa-osc", e(8), 1.5, opacity=.45)
    # un paso de más
    t = e(9); quien(D, "sala", t + .2, "ton"); pon(D, "#sa-noche", t - .3); D.a("#sa-osc", t - .3, 1.0, opacity=.68); D.a("#sa-ton", t - .4, .05, x=-330); brazo(D, "ston4", "bd", t - .4, 0, .05); mat(D, "#sa-frio", t); vida(D, "ston4", t, e(20))
    toma(D, "sala", t, e(10), (900, 560, 1.0), (820, 600, 1.12)); anda(D, "#sa-ton", e(9, "Cruzó la sala") - .2, e(9, "Cruzó la sala") + 1.6, -80)
    a = e(10); x = -80
    for f in ("Un paso", "Otro paso", "Otro"):
        q = e(10, f) if f != "Otro" else e(10, "Otro paso") + 1.0
        x += 90; D.a("#sa-ton", q, .5, x=x); D.son("golpe", q + .35, .3)
    toma(D, "sala", e(10), e(12), (560, 620, 1.35), (600, 620, 1.5), 1.4); susto(D, e(12) + .4, e(14), "ston4"); toma(D, "sala", e(12), e(14), (620, 600, 1.9), (640, 600, 2.1), 1.6)
    toma(D, "sala", e(14), e(16), (600, 700, 1.35), (600, 720, 1.4), 1); D.a("#sa-ton", e(14) + .2, .6, x=x + 100); tum(D, e(15) + .05, .55)
    pon(D, "#ps-hueco,#ps-mancha"); D.ver("piso", e(16) - .5, 1.0); pon(D, "#sa-osc", e(16)); oscuro(D, "piso", e(16) - .6, .74); D.corte(e(16) - .52, 960, 560, 1.15); D.cam(e(16) - .5, e(18) - e(16) + .3, 960, 470, 1.5); tum(D, e(17) + .05, .32)
    toma(D, "sala", e(18), e(18, "La cara lo"), (800, 600, 1.0), (900, 600, 1.08), 1); pon(D, "#sa-osc", e(18) - .6, .66); susto(D, e(18), e(20) + 1, "ston4"); toma(D, "sala", e(18, "La cara lo"), e(19), (1260, 690, 1.95), (1240, 700, 2.3), 1.4)
    toma(D, "sala", e(19), e(20), (640, 640, 1.15), (560, 640, 1.2), 1); D.a("#sa-ton", e(19) + .1, 1.2, x=-330); [tum(D, e(19) + z, v) for z, v in ((.35, .5), (.75, .5))]; r = e(19, "Y dos pasos"); [tum(D, r + z, v) for z, v in ((.4, .34), (.8, .34))]
    # desayuno
    mat(D, "#cu-osc,#cu-par1,#cu-par2,#cu-par3,#cu-cuchara", e(20) - 1); toma(D, "comida", e(20), e(21), (740, 590, 1.6), (720, 590, 1.7)); vidas(D, e(20), fin, "cton2", "clup2", "csof", "cnic"); serio(D, e(20) - 1, "cton2"); toma(D, "comida", e(21), e(22), (1300, 600, 1.7), (1310, 600, 1.85), 1.4)
    toma(D, "comida", e(22), fin, (980, 580, 1.2), (960, 580, 1.0), 1.0); susto(D, e(22, "caminaba"), None, "cton2", "clup2", "csof"); D.a("#cu-osc", e(22), 2, opacity=.35); D.cierra(fin)


def oscuro(D, s, t, o):
    """Oscurece un escenario que no trae noche propia."""
    D.a(f"#{s}-w", t, .05, "none", filter=f"brightness({1-o:.2f}) saturate(.7)")


# ================================================================== 3 · Lo que Lupita no dijo
def cap03(D, en, S):
    e, fin = ini(3, en); usa(D, "bano", "cuarto", "suenos", "sala", "fachada", "pasillo"); mat(D, "#bn-osc,#bn-bote,#cr-vnoc"); pon(D, "#bn-bote")
    pon(D, "#bn-vapor,#bn-empa", 0, .8); pon(D, "#bn-sof"); vida(D, "bsof", 0, e(1)); serio(D, 0, "bsof", "crso"); toma(D, "bano", 0, e(1), (820, 600, 1.05), (700, 620, 1.3))
    quien(D, "cuarto", e(1) - 1, "sof"); vida(D, "crso", e(1), e(4)); toma(D, "cuarto", e(1), e(2), (880, 640, 1.15), (800, 640, 1.5)); q = e(1, "se apretó"); D.a("#crso-bi,#crso-bd", q, .35, opacity=0); D.a("#crso-sien", q, .35, opacity=1); D.a("#crso-sien", e(4) - .4, .3, opacity=0); D.a("#crso-bi,#crso-bd", e(4) - .4, .3, opacity=1); brazo(D, "crlu", "bi", e(4) - .5, 0, .4); D.a("#crso-cabeza", q + .5, 1, rotation=7, svgOrigin="0 -246")
    quien(D, "cuarto", e(2) - .2, "sof lup"); vida(D, "crlu", e(2), e(4)); toma(D, "cuarto", e(2), e(4), (900, 640, 1.3), (930, 640, 1.4), 1.2); brazo(D, "crlu", "bi", e(3) - .2, 70)
    quien(D, "cuarto", e(4) - .1, "sof"); toma(D, "cuarto", e(4), e(4, "Se quedó"), (800, 640, 1.4), (790, 640, 1.5), 1.2); D.a("#crso-ojos", e(4, "Un sueño"), 1.6, scaleY=.3, transformOrigin="50% 50%")
    n = e(4, "Se quedó"); D.a("#cr-sof", n - .3, .6, opacity=0); D.sale("#cr-duer", n - .1, .7); duerme(D, "crdu", n - .8); D.sale("#cr-hoja", n, .6); toma(D, "cuarto", n, e(6), (820, 700, 1.4), (1060, 700, 1.75), 2); D.a("#cr-osc", n, 2.5, opacity=.35); D.a("#cr-vnoc", n, 2.5, opacity=1)
    quien(D, "cuarto", e(6) - .3, "ton lup"); D.a("#cr-osc", e(6) - .3, .6, opacity=.2); mat(D, "#cr-hoja", e(6)); D.va("#cr-duer", e(6) - .4, .4); vidas(D, e(6), e(8), "crlu", "crto"); toma(D, "cuarto", e(6), e(7), (1480, 600, 1.4), (1500, 600, 1.45), 1.2); toma(D, "cuarto", e(7), e(8), (1160, 580, 1.7), (1150, 580, 1.85), 1.4); serio(D, e(7), "crlu"); D.a("#crlu-cabeza", e(7) + .4, .4, y=8); D.a("#crlu-cabeza", e(7) + .8, .4, y=0)
    # Lupita
    b = e(8); mat(D, "#bn-sof,#bn-vapor,#bn-empa", b - 1); pon(D, "#bn-lu3", b - 1); vida(D, "blu3", b, e(11)); serio(D, b - 1, "blu3"); pon(D, "#bn-osc", b - 1, .18); toma(D, "bano", b, e(9), (860, 580, 1.05), (800, 480, 1.45)); D.sale("#bn-vapor", e(8, "Abrió el agua"), 3.5); D.sale("#bn-empa", e(8, "El espejo"), 3)
    t = e(9); toma(D, "bano", t, e(10), (820, 560, 1.35), (840, 600, 1.45)); D.a("#bano", t - .6, .6, scale=1.08); D.a("#bano", t, 1.6, rotation=2.4); D.a("#bano", t + 1.6, 1.8, rotation=-2.2); D.a("#bano", t + 3.4, 1.8, rotation=1.8); D.a("#bano", t + 5.2, 2.0, rotation=-1.4); D.a("#bano", t + 7.2, 2.2, rotation=0)
    toma(D, "bano", e(10), e(11), (780, 560, 1.6), (800, 520, 1.95)); D.a("#bn-lu3", e(10), 1.0, rotation=-5, svgOrigin="780 1010"); brazo(D, "blu3", "bi", e(10), 55); D.sale("#bn-mareo", e(10, "Le zumbaban"), 1); susto(D, e(10, "Que tenía"), e(11), "blu3")
    pon(D, "#pa-osc", e(11) - 1, .3); mat(D, "#pa-vaho,#pa-ton", e(11) - 1); pon(D, "#pa-lup", e(11) - 1); serio(D, 0, "palu"); vida(D, "palu", e(11), fin); toma(D, "pasillo", e(11), e(12), (960, 580, 1.25), (940, 570, 1.45))
    pon(D, "#cr-osc", e(12) - 1, .5); quien(D, "cuarto", e(12) - 1.2, ""); pon(D, "#cr-tcama", e(12) - 1); mat(D, "#cr-sof,#cr-duer", e(12) - 1.2); vida(D, "crtc", e(12), fin); toma(D, "cuarto", e(12), e(13), (700, 640, 1.3), (690, 640, 1.4), 1.2)
    # lo que piensa
    a, c = e(13, "Pensó en los nueve"), e(13, "Pensó en la cara"); mat(D, "#sa-lint"); pon(D, "#fa-noche"); toma(D, "pasillo", e(13), a, (930, 540, 1.7), (930, 540, 1.9), 1); toma(D, "fachada", a, c, (900, 640, 1.2), (900, 660, 1.35)); quien(D, "sala", c - 1, "nic"); pon(D, "#sa-osc", c - 1, .45); pon(D, "#sa-cara", c - 1, .95); susto(D, c - 1, None, "snic4"); toma(D, "sala", c, e(14), (1040, 640, 1.4), (1060, 640, 1.6))
    toma(D, "pasillo", e(14), fin, (980, 580, 1.25), (950, 570, 1.45)); D.a("#pa-osc", e(15, "apagó") + .3, .3, opacity=.93); mat(D, "#pa-raya,#pa-foco", e(15, "apagó") + .4); D.son("clic", e(15, "apagó") + .3, .3); D.cierra(fin)


# ================================================================== 4 · La puerta
def cap04(D, en, S):
    e, fin = ini(4, en); usa(D, "bano", "calle", "casa", "sala", "cuarto"); pon(D, "#bn-osc", 0, .16); pon(D, "#bn-nic"); D.pon("#bn-nic", 0, x=-200); vida(D, "bnic", 0, e(6)); mat(D, "#bn-sof")
    toma(D, "bano", 0, e(1), (900, 580, 1.0), (840, 620, 1.2)); toma(D, "bano", e(1), e(2), (900, 660, 1.45), (1080, 660, 1.5)); brazo(D, "bnic", "bi", e(1), 60); brazo(D, "bnic", "bi", e(1, "Jaló"), 0, .3); D.a("#bn-nic", e(1, "Se secó"), 1.0, x=20); brazo(D, "bnic", "bd", e(1, "Jaló") - .1, -72, .4)
    serio(D, e(2) - .3, "bnic"); jala(D, e(1, "Jaló") + .4); toma(D, "bano", e(2), e(3), (1160, 640, 1.7), (1180, 640, 1.8), 1)
    j = e(3); jala(D, j + .3); toma(D, "bano", j, e(3, "Como cuando"), (1180, 620, 1.55), (1200, 620, 1.65), 1.2); D.a("#bn-hoja", e(3, "se movió") - .1, .5, x=-12); D.a("#bn-hoja", e(3, "y regresó"), .25, "power2.in", x=0); D.son("golpe", e(3, "y regresó") + .2, .4); D.sale("#bn-pies", e(3, "Como cuando"), 1.6); D.a("#bn-osc", e(3, "Como cuando"), 2, opacity=.42); toma(D, "bano", e(3, "Como cuando"), e(4), (1300, 760, 1.8), (1310, 800, 2.3), 2); serio(D, j, "bnic")
    toma(D, "bano", e(4), e(6), (1080, 660, 1.6), (1080, 660, 1.75), 1.2); toma(D, "bano", e(6), e(7), (1080, 560, 1.05), (1080, 560, 1.1), 1); parpadea(D, "#bn-osc", e(6, "parpadeó"), .42, .8); susto(D, e(6) + .4, None, "bnic"); D.va("#bn-pies", e(6), 1)
    w = e(7); brazo(D, "bnic", "bd", w - .2, 0, .4); D.a("#bn-nic", w, 1.4, x=400); toma(D, "bano", w, e(7, "Y al voltear"), (1480, 640, 1.3), (1520, 640, 1.4), 1.2); D.a("#bn-cara", e(7, "Y al voltear"), 1.2, opacity=1); D.a("#bn-bote", e(7, "detrás del bote") - .1, 1.2, x=110); toma(D, "bano", e(7, "Y al voltear"), e(8), (1640, 690, 1.6), (1700, 730, 2.5), 2)
    # el grito; la puerta cede
    toma(D, "bano", e(8), e(9), (1480, 600, 1.15), (1460, 600, 1.2), .8); g = e(9); D.a("#bn-nic", g - .2, 1.0, x=10)
    toma(D, "bano", g, e(10), (1200, 600, 1.15), (1220, 600, 1.35), 1)
    for f in ("Lupita empujó", "Empujaron"): h = e(9, f) + .5; D.a("#bn-hoja", h, .1, x=9); D.a("#bn-hoja", h + .12, .2, x=0); D.son("golpe", h, .5)
    z = e(9, "se soltó"); D.a("#bn-hoja", z, .35, "power2.in", scaleX=.12, svgOrigin="1480 244"); pon(D, "#bn-lup", z - .2); D.son("golpe", z + .3, .7); D.a("#bn-nic", z + .6, .8, "power1.in", x=250, scale=.8, transformOrigin="50% 100%"); D.a("#bn-nic", z + 1.1, .4, opacity=0)
    serio(D, e(9), "blup"); vida(D, "blup", e(10), e(11)); toma(D, "bano", e(10), e(10, "Mirando"), (1320, 560, 1.5), (1330, 560, 1.6), 1.2); toma(D, "bano", e(10, "Mirando"), e(11), (1560, 660, 1.35), (1660, 700, 1.7), 1.4)
    # la misma pared: la mano la sigue
    preparar(D, "casa"); base(D, "noche"); mat(D, "#p-tapa,#lamina,#charco,#g-lupita,#g-tono"); pon(D, "#c-plast,#c-manb,#c-lub"); c = e(11); serio(D, 0, "cub", "cus", "blu3")
    toma(D, "casa", c, e(11, "fue caminando"), (690, 780, 2.2), (700, 780, 2.3)); brazo(D, "cub", "bd", c + .5, -75); s1 = e(11, "Salió del baño"); D.a("#c-lub", s1 - .2, 1.6, x=80); D.a("#c-lub", s1 + .8, .7, opacity=0); toma(D, "casa", e(11, "fue caminando"), e(12), (800, 770, 1.7), (870, 780, 1.9)); s2 = e(11, "Entró a la sala"); D.pon("#c-lus", 0, x=130); D.sale("#c-lus", s2 - .3, .7); D.a("#c-lus", s2, 1.8, x=20); brazo(D, "cus", "bi", s2 + .4, 78)
    mat(D, "#sa-lint"); quien(D, "sala", e(12) - 1, "lup"); D.a("#sa-lup", e(12) - 1, .05, x=250); crece(D, 0, .05, 1.35); pon(D, "#sa-raya"); pon(D, "#sa-cara", 0, .95); pon(D, "#sa-osc", 0, .42); pon(D, "#sa-noche"); brazo(D, "slup4", "bd", e(12) - 1, -82, .05); serio(D, 0, "slup4", "ston4"); toma(D, "sala", e(12), e(13), (980, 660, 1.6), (1040, 680, 1.85)); D.a("#sa-lup", e(12), 1.4, x=290)
    quien(D, "sala", e(13) - .3, "lup ton"); toma(D, "sala", e(13), e(14), (680, 600, 1.2), (700, 600, 1.3), 1); vidas(D, e(12), fin, "slup4", "ston4")
    toma(D, "casa", e(14), e(15), (840, 770, 1.45), (840, 780, 1.7)); D.a("#muro-luz", e(14) + .2, 1.2, opacity=.75); mat(D, "#c-lus", e(14) - .6)
    mat(D, "#bn-lup,#bn-nic,#bn-mareo", e(15) - 1); D.pon("#bn-hoja", e(15) - 1, scaleX=1); k = e(15, "El baño donde a"); toma(D, "bano", e(15), k, (1300, 640, 1.2), (1300, 640, 1.3)); pon(D, "#bn-sof", k - .4); serio(D, 0, "bsof"); toma(D, "bano", k, e(16), (640, 600, 1.4), (640, 600, 1.5), 1); D.sale("#bn-mareo", k + .3, .7)
    mat(D, "#bn-sof", e(16)); D.va("#bn-sof", e(16) - .3, .4); D.sale("#bn-lu3", e(16) - .1, .5); toma(D, "bano", e(16), e(17), (780, 560, 1.5), (780, 560, 1.7), 1); D.a("#bn-lu3", e(16), 2, rotation=-4, svgOrigin="780 1010")
    toma(D, "sala", e(17), e(18), (780, 560, 1.9), (790, 560, 2.1), 1); quien(D, "sala", e(17) - .4, "lup")
    pon(D, "#ca-noche"); quien(D, "calle", e(18) - 1, "nic"); susto(D, e(18) - 1, None, "cani"); [D.a("#ca-nic", e(18) + z * .16, .08, x=(3 if z % 2 else -3)) for z in range(20)]; toma(D, "calle", e(18), e(18, "Y otra vez"), (700, 760, 1.4), (640, 780, 1.7)); toma(D, "sala", e(18, "Y otra vez"), fin, (780, 570, 1.8), (780, 570, 1.95), 1); D.cierra(fin)


def jala(D, t, n=4, i="bn"):
    for z in range(n): D.a(f"#{i}-hoja", t + z * .16, .07, x=-5 if z % 2 else 2)
    D.son("golpe", t + .1, .28)


# ================================================================== 5 · Aquí espantan
def cap05(D, en, S):
    e, fin = ini(5, en); usa(D, "comida", "evaristo", "rendija", "fachada", "sala", "cuarto"); mat(D, "#cu-osc,#sa-lint"); D.pon("#cu-cuchara", 0, y=-60)
    vidas(D, 0, e(14), "ctob", "cabu", "cton2", "clup2", "csof", "cnic", "cche", "cque"); toma(D, "comida", 0, e(0, "Nadie se"), (960, 560, 1.0), (960, 570, 1.05)); crece(D, 0, .05, 1.45); pon(D, "#sa-raya"); pon(D, "#sa-cara", 0, .95); pon(D, "#sa-osc", 0, .25); toma(D, "sala", e(0, "Nadie se"), e(1), (1180, 640, 1.2), (1180, 680, 1.5))
    toma(D, "comida", e(1), e(3), (1640, 590, 1.5), (1660, 570, 2.0), 2); serio(D, e(1), "cque", "csof", "cnic", "clup2", "cabu"); k = e(1, "dejó la cuchara"); D.a("#cu-cuchara", k, .5, "sine.in", y=0); D.son("seco", k + .5, .35); D.a("#cu-osc", e(2) - .3, 2, opacity=.35)
    toma(D, "comida", e(3), e(4), (720, 590, 1.7), (720, 590, 1.78), 1.3); alegre(D, e(3), "cton2"); m1.rie(D, e(3), "cton2", 5); serio(D, e(3, "Se rio él"), "cton2")
    toma(D, "comida", e(4), e(6), (1500, 600, 1.5), (1520, 590, 1.8)); serio(D, e(4, "Y se puso"), "cche"); toma(D, "comida", e(6), e(7), (960, 580, 1.0), (960, 590, 1.12), 1.4); susto(D, e(6), e(7), "cnic", "csof")
    # don Evaristo
    f = e(7, "Hasta que un día"); mat(D, "#fa-fam"); pon(D, "#fa-eva"); toma(D, "fachada", e(7), f, (820, 640, 1.15), (760, 680, 1.35)); vida(D, "feva", e(7), f); vida(D, "eva", f, e(8)); toma(D, "evaristo", f, e(8), (960, 600, 1.0), (1060, 630, 1.22))
    for i, w in (("ev-am", "de amarillo"), ("ev-az", "de azul"), ("ev-ve", "Luego verde")): a = e(7, w); D.sale("#" + i, a, .9); brazo(D, "eva", "bd", a - .3, -88, .5); brazo(D, "eva", "bd", a + .3, -58, .6)
    D.sale("#ev-sale", e(7, "como si le"), 1.4)
    toma(D, "rendija", e(8), e(9), (960, 540, 1.0), (960, 560, 1.35)); respira(D, e(8, "Frente a"), e(9), "#rendija-w g") if False else None
    toma(D, "comida", e(9), e(10), (1120, 600, 1.7), (1130, 600, 1.8), 1); pon(D, "#fa-osc", e(10) - 1, .5); pon(D, "#fa-vende", e(10) - 1); toma(D, "fachada", e(10), e(10, "Y me dijo"), (880, 640, 1.2), (860, 660, 1.3)); D.a("#fa-eva", e(10) + .8, 5, x=-420); D.va("#fa-eva", e(10) + 4.6, 1)
    toma(D, "comida", e(10, "Y me dijo"), e(12), (1520, 590, 1.7), (1530, 580, 2.0)); D.a("#cu-osc", e(11), 2, opacity=.5); toma(D, "comida", e(12), e(13), (1530, 580, 2.05), (1530, 570, 2.35), 1.4); toma(D, "comida", e(13), e(14), (960, 580, 1.05), (960, 590, 1.12), 1.4)
    # Sofi y su mamá
    mat(D, "#cr-duer,#cr-hoja"); pon(D, "#cr-vnoc"); pon(D, "#cr-osc", 0, .42); quien(D, "cuarto", e(14) - 1, "sof lup"); vidas(D, e(14), fin, "crso", "crlu"); serio(D, 0, "crso", "crlu"); D.a("#cr-lup", e(14) - 1, .05, x=-90); toma(D, "cuarto", e(14), e(15), (900, 640, 1.15), (900, 640, 1.25)); toma(D, "cuarto", e(15), e(16), (780, 640, 1.6), (780, 640, 1.8), 1.4)
    brazo(D, "crlu", "bi", e(16), 114, 1.0); toma(D, "cuarto", e(16), e(17), (920, 620, 1.35), (960, 600, 1.55), 1.4); toma(D, "cuarto", e(17), fin, (1030, 560, 1.8), (1030, 560, 1.95), 1); D.cierra(fin)


# ================================================================== 6 · Debajo de la pintura
def capa(D, q, t): D.js.append(f'tl.fromTo("#cp-{q}",{{opacity:0,scale:.75,svgOrigin:"960 560"}},{{opacity:1,scale:1,svgOrigin:"960 560",duration:.6,ease:"power2.out",immediateRender:false}},{t:.3f});')


def cap06(D, en, S):
    e, fin = ini(6, en); usa(D, "sala", "capas", "rayas"); mat(D, "#sa-lint"); crece(D, 0, .05, 1.45); pon(D, "#sa-raya"); pon(D, "#sa-cara", 0, .95); pon(D, "#sa-osc", 0, .16); quien(D, "sala", 0, "ton"); D.a("#sa-ton", 0, .05, x=300); vidas(D, 0, fin, "ston4", "slup4", "ssof4", "snic4"); serio(D, 0, "ston4", "slup4", "ssof4", "snic4")
    toma(D, "sala", 0, e(1), (780, 580, 1.2), (860, 600, 1.4)); D.a("#sa-ton", e(1), 1.0, x=480, y=60); brazo(D, "ston4", "bd", e(1, "metió") - .3, -72); toma(D, "sala", e(1), e(2), (1000, 660, 1.4), (1090, 690, 1.65))
    pon(D, "#cp-osc", 0, .12); toma(D, "capas", e(2), e(3), (960, 540, 1.0), (960, 555, 1.25)); c = [e(2), e(2, "Debajo verde"), e(2, "azul"), e(2, "amarillo")]; [capa(D, q, t) for q, t in zip(("beige", "verde", "azul", "amar"), c)]; [D.son("golpe", t, .2) for t in c]
    for k, (i, _) in enumerate((("ra0", 0), ("ra1", 0), ("ra2", 0), ("ra3", 0), ("ra4", 0), ("ra-txt", 0))): pass
    toma(D, "rayas", e(3), e(4), (960, 760, 1.3), (960, 780, 1.6)); D.sale("#ra0", e(3, "una raya") - .5, 1.0)
    quien(D, "sala", e(4) - 1, "ton sof"); D.a("#sa-ton", e(4) - 1, .05, x=0, y=0); D.a("#sa-sof", e(4) - 1, .05, x=0); toma(D, "sala", e(4), e(5), (700, 620, 1.4), (720, 620, 1.5), 1); brazo(D, "ston4", "bd", e(4) - 1, 0, .05)
    toma(D, "rayas", e(5), e(6), (1040, 830, 1.8), (1080, 830, 2.0), 1.4)
    a = e(6, "Más arriba"); toma(D, "rayas", e(6), e(7), (980, 740, 1.4), (960, 560, 1.0), 5.5); D.sale("#ra1", a, .8); D.son("golpe", a - .5, .16); D.sale("#ra2", e(6, "Y luego"), .8); D.sale("#ra3", e(6, "Y otra"), .8)
    quien(D, "sala", e(7) - .8, "lup"); D.a("#sa-lup", e(7) - 1, .05, x=0); susto(D, e(7) + .3, e(10), "slup4"); toma(D, "sala", e(7), e(8), (540, 560, 1.7), (540, 560, 1.8), 1); toma(D, "rayas", e(8), e(9), (960, 600, 1.0), (960, 590, 1.08), 1.2)
    D.sale("#ra4", e(9), .9); toma(D, "rayas", e(9), e(10), (960, 540, 1.0), (960, 500, 1.1), 1.2); D.a("#ra-osc", e(9, "Y debajo"), 1.5, opacity=.28)
    quien(D, "sala", e(10) - 1, "ton sof nic"); toma(D, "sala", e(10), e(11), (320, 580, 1.6), (320, 580, 1.7)); D.son("seco", e(10, "dejó la") + .8, .3); toma(D, "sala", e(11), e(13), (640, 600, 1.2), (640, 600, 1.25), 1.2); toma(D, "sala", e(13), e(14), (880, 620, 1.7), (880, 620, 1.9), 1.3); susto(D, e(13) + .8, None, "ssof4")
    D.sale("#ra-txt", e(14) - .5, 1.0); toma(D, "rayas", e(14), fin, (960, 440, 1.5), (960, 430, 1.9), 1.0); D.cierra(fin)


# ================================================================== 7 · Amparo
def cap07(D, en, S):
    e, fin = ini(7, en); usa(D, "calle", "sala", "bano", "mesa", "fachada"); mat(D, "#sa-lint"); pon(D, "#fa-noche"); pon(D, "#ca-noche,#ca-dentro"); mat(D, "#ca-hoja"); pon(D, "#ca-abierta")
    crece(D, 0, .05, 1.5); pon(D, "#sa-raya"); pon(D, "#sa-cara", 0, .95); pon(D, "#sa-osc", 0, .46); pon(D, "#sa-noche"); serio(D, 0, "slup4", "ston4", "samp", "bamp", "blup", "mto5", "mlu5", "mam", "mso5", "mni5")
    toma(D, "mesa", 0, e(1), (960, 560, 1.35), (960, 560, 1.6)); vidas(D, 0, e(1), "mam"); quien(D, "sala", e(1) - 1, "ton lup"); vidas(D, e(1), e(5), "ston4", "slup4", "samp"); toma(D, "sala", e(1), e(2), (420, 580, 1.4), (400, 580, 1.55))
    toma(D, "fachada", e(2), e(2, "Cruzó la sala"), (900, 600, 1.1), (900, 660, 1.35)); mat(D, "#fa-fam"); quien(D, "sala", e(2, "Cruzó la sala") - 1, "amp"); a = e(2, "Cruzó la sala"); D.a("#sa-amp", a - 1, .05, x=-1200); toma(D, "sala", a, e(3), (700, 600, 1.0), (860, 600, 1.1)); anda(D, "#sa-amp", a, e(3) - .2, -660, .8)
    q = a + .5
    while q < e(3) - .4: tum(D, q, .3); q += .8
    toma(D, "sala", e(3), e(4), (1000, 640, 1.4), (1060, 660, 1.7)); brazo(D, "samp", "bd", e(3, "Le puso"), -80, 1.0); D.a("#samp-ojos", e(3, "Y cerró"), .5, scaleY=.08, transformOrigin="50% 50%"); toma(D, "sala", e(4), e(5), (900, 580, 1.9), (900, 580, 2.0), 1)
    preparar(D, "bano"); mat(D, "#bn-sof,#bn-lu2"); pon(D, "#bn-osc", 0, .28); pon(D, "#bn-vapor,#bn-empa", 0, .8); pon(D, "#bn-cara"); D.pon("#bn-bote", 0, x=110); h = e(5, "Hasta el baño"); toma(D, "sala", e(5), h, (700, 600, 1.1), (500, 600, 1.2)); anda(D, "#sa-amp", e(5), h + .3, -1300, .8); brazo(D, "samp", "bd", e(5) - .1, 0); toma(D, "bano", h, e(6), (900, 540, 1.0), (840, 480, 1.25))
    D.sale("#bn-amp", e(6), .7); vida(D, "bamp", e(6), e(10)); toma(D, "bano", e(6), e(7), (900, 580, 1.15), (900, 540, 1.6)); D.a("#bn-amp", e(6, "Dos") - .6, 2.4, rotation=3, svgOrigin="900 1010")
    D.a("#bn-amp", e(7) - .1, 1.2, x=160); toma(D, "bano", e(7), e(9), (1060, 560, 1.6), (1070, 550, 1.9)); brazo(D, "bamp", "bd", e(7, "Se recargó"), -58); D.va("#bn-pies", 0, .1)
    quien(D, "sala", e(9) - 1, "lup"); mat(D, "#sa-amp", e(9) - 1); D.a("#sa-lup", e(9) - 1, .05, x=0); toma(D, "sala", e(9), e(10), (540, 560, 1.7), (540, 560, 2.0)); susto(D, e(9) + 1, None, "slup4")
    # la mesa
    vidas(D, e(10), fin, "mto5", "mlu5", "mam", "mni5", "mso5"); toma(D, "mesa", e(10), e(11), (960, 560, 1.0), (960, 570, 1.15)); toma(D, "mesa", e(11), e(12), (960, 560, 1.5), (960, 540, 1.95), 2); toma(D, "mesa", e(12), e(13), (480, 580, 1.7), (480, 580, 1.75), 1); toma(D, "mesa", e(13), e(14), (960, 540, 2.1), (960, 540, 2.3), 1)
    toma(D, "mesa", e(14), e(15), (1200, 600, 1.7), (1200, 600, 1.8), 1); D.a("#mni5", e(14), 1.0, x="-=70"); toma(D, "mesa", e(15), e(17), (1030, 560, 1.7), (1000, 550, 2.0), 1.6); alegre(D, e(15), "mam"); toma(D, "mesa", e(17), e(18), (1500, 580, 1.8), (1500, 580, 1.9), 1)
    mat(D, "#bn-amp", e(18) - 1); pon(D, "#bn-osc", e(18) - 1, .5); toma(D, "bano", e(18), e(19), (1300, 560, 1.2), (1310, 560, 1.45)); serio(D, e(18), "mam"); D.a("#mam-boca", e(18), .1, scaleY=-.6); toma(D, "mesa", e(19), fin, (960, 540, 2.0), (960, 530, 2.4), 1.2); D.cierra(fin)


# ================================================================== 8 · La peor noche
def cap08(D, en, S):
    e, fin = ini(8, en); usa(D, "mesa", "sala", "patio", "bano", "calle", "fachada", "pasillo"); mat(D, "#sa-lint"); serio(D, 0, "mam", "mlu5", "mto5", "mso5", "mni5", "slup4", "bsof", "bsen", "blu3", "clus", "csos", "cato", "calu")
    vidas(D, 0, e(1), "mam", "mlu5", "mso5"); toma(D, "mesa", 0, e(1), (960, 620, 1.3), (960, 680, 1.8))
    crece(D, 0, .05, 1.5); pon(D, "#sa-raya,#sa-noche,#sa-cinta"); pon(D, "#sa-cara", 0, .95); pon(D, "#sa-osc", 0, .5); quien(D, "sala", e(1) - 1, "lup"); D.a("#sa-lup", e(1) - 1, .05, x=-60); vida(D, "slup4", e(1), e(2)); a, b = e(1, "Las ventanas"), e(1, "El plástico")
    toma(D, "fachada", e(1), a - .9 if a - e(1) > 3 else a, (900, 560, 1.0), (900, 580, 1.08)); pon(D, "#fa-noche"); mat(D, "#fa-fam"); toma(D, "sala", a - .9 if a - e(1) > 3 else a, b, (440, 460, 1.3), (430, 440, 1.45), 1.2); brazo(D, "slup4", "bi", a, 130); pon(D, "#pt-plast,#pt-noche"); pon(D, "#pt-osc", 0, .42); pon(D, "#pt-luz"); toma(D, "patio", b, e(2), (900, 480, 1.0), (880, 460, 1.12))
    # el baño
    pon(D, "#bn-osc", 0, .14); pon(D, "#bn-cara"); D.pon("#bn-bote", 0, x=110); D.sale("#bn-tina", e(2) - 1, .1); corre(D, "bn-tina", e(2), e(9) + 1); D.sale("#bn-vapor", e(2, "abrió el agua"), 4); D.sale("#bn-empa", e(2, "el vapor"), 3); toma(D, "bano", e(2), e(2, "Sofi entró"), (500, 640, 1.2), (560, 640, 1.3)); D.sale("#bn-sof", e(2, "Sofi entró") - .2, .7); vida(D, "bsof", e(2), e(3)); toma(D, "bano", e(2, "Sofi entró"), e(3), (900, 580, 1.05), (1000, 580, 1.12), 1.4)
    # el pasillo: Lupita ante la puerta cerrada
    pon(D, "#pa-lup"); serio(D, 0, "palu", "pato"); mat(D, "#pa-ton"); pon(D, "#pa-osc", 0, .26); vida(D, "palu", e(3), e(13)); toma(D, "pasillo", e(3), e(4), (1060, 580, 1.15), (1080, 580, 1.3), 1); toma(D, "pasillo", e(4), e(6), (1090, 570, 1.35), (1090, 565, 1.5), 1.4)
    D.a("#palu-cabeza", e(6), .4, y=-7); toma(D, "pasillo", e(6), e(8), (950, 540, 1.8), (950, 540, 2.0), 1.4); susto(D, e(7) + .5, None, "palu"); toma(D, "pasillo", e(8), e(10), (1100, 570, 1.45), (1120, 570, 1.6), 1.2); toma(D, "pasillo", e(10), e(11), (960, 550, 1.9), (960, 550, 2.0), .8)
    j = e(11); toma(D, "pasillo", j, e(13), (1080, 600, 1.5), (1090, 600, 1.65), 1); brazo(D, "palu", "bd", j, -72, .3); jala(D, e(11, "Jaló") + .1, i="pa"); D.a("#pa-hoja", e(11, "se movió"), .5, x=-12); D.a("#pa-hoja", e(11, "y regresó"), .25, "power2.in", x=0); D.son("golpe", e(11, "y regresó") + .2, .5)
    parpadea(D, "#pa-osc", e(13), .3, .75); D.a("#pa-osc", e(14), .35, opacity=.84); mat(D, "#pa-foco,#pa-raya", e(14) + .1); D.son("clic", e(14), .45); toma(D, "pasillo", e(13), e(15), (1040, 580, 1.15), (1040, 580, 1.2), 1)
    t = e(15, "En lo oscuro"); D.a("#pa-osc", e(15) + .8, 1.5, opacity=.62); D.sale("#pa-ton", t - .2, .4); D.a("#pa-lup", t - .5, .7, x=-560); brazo(D, "palu", "bd", t - .5, 0); toma(D, "pasillo", e(15), e(16), (960, 580, 1.2), (1040, 580, 1.35), 1.4)
    for f in ("Una vez", "Otra", "A la tercera"): h = e(15, f) + .3; D.a("#pa-ton", h - .25, .25, "power2.in", x=400); D.a("#pa-ton", h, .3, x=260); D.son("golpe", h, .7 if f[0] != "A" else .9)
    D.sale("#pa-vaho", e(15, "tronó"), .4); D.a("#pa-hoja", e(15, "tronó"), .35, "power2.in", scaleX=.1, svgOrigin="1410 244")
    # Sofi en el piso
    c = e(16); pon(D, "#bn-sof", c - .4, 0); D.pon("#bn-hoja", c - .4, scaleX=1); pon(D, "#bn-sent", c - .4); D.pon("#bn-bote", c - .4, x=230); D.a("#bsen-ojos", c - .4, .05, scaleY=.35, transformOrigin="50% 50%"); D.a("#bsen-cabeza", c - .4, .05, rotation=8, svgOrigin="0 -246"); D.va("#bn-tina", c - .5, .1)
    D.a("#bn-osc", c - .4, .05, opacity=.5)
    toma(D, "bano", c, e(18), (1360, 660, 1.2), (1560, 680, 1.65), 1)
    # corre a la calle
    h = e(18); quien(D, "sala", h - 1, ""); D.pon("#sa-carga", 0, x=780); pon(D, "#sa-carga", h - 1); D.a("#scso-ojos", h - 1, .05, scaleY=.3, transformOrigin="50% 50%"); D.a("#sa-osc", h - 1, .05, opacity=.66); toma(D, "sala", h, e(18, "Y no paró"), (900, 600, 1.0), (700, 600, 1.08), 1); r = e(18, "cruzó la sala") - .3; anda(D, "#sa-carga", r, r + 3.6, -700, .45); [tum(D, e(18, "tum tum tum") + z * .42, .45) for z in range(3)]; susto(D, h - 1, None, "scar")
    pon(D, "#ca-noche,#ca-abierta"); mat(D, "#ca-hoja"); y = e(18, "Y no paró"); quien(D, "calle", y - 1, "lupsof ton"); vidas(D, y, fin, "clus", "csos", "cato"); D.a("#csos-ojos", y - 1, .05, scaleY=.35, transformOrigin="50% 50%"); toma(D, "calle", y, e(19), (760, 640, 1.0), (620, 720, 1.2)); toma(D, "calle", e(19), e(20), (520, 760, 1.6), (530, 760, 1.85)); D.a("#csos-ojos", e(19, "Poco a poco"), 1.6, scaleY=1); toma(D, "calle", e(20), e(22), (440, 720, 1.6), (430, 700, 2.0), 1.6)
    toma(D, "calle", e(22), e(23), (1290, 640, 1.6), (1290, 640, 1.7), 1); toma(D, "calle", e(23), e(24), (440, 700, 1.7), (440, 700, 2.0), 1.4); toma(D, "calle", e(24), e(25), (800, 700, 1.05), (800, 700, 1.1), 1.2); toma(D, "calle", e(25), e(26), (780, 700, 1.1), (900, 640, 1.3), 1.4); susto(D, e(25) + 1, None, "cato", "clus")
    toma(D, "calle", e(26), e(26, "Y adentro"), (920, 600, 1.4), (920, 600, 2.1), 2); D.a("#ca-ton", e(26), 1.0, x=130)
    n = e(26, "Y adentro"); quien(D, "sala", n - 1, "nic"); mat(D, "#sa-carga", n - 1); D.a("#sa-nic", n - 1, .05, x=110); D.a("#sa-osc", n - 1, .05, opacity=.62); D.a("#snic4-cabeza", n - 1, .05, rotation=16, svgOrigin="0 -246"); toma(D, "sala", n, e(27), (1040, 600, 1.05), (1090, 660, 1.6), 2.5); serio(D, 0, "snic4")
    toma(D, "calle", e(27), e(28), (1260, 620, 1.5), (1250, 620, 1.6), 1); toma(D, "sala", e(28), e(29), (1090, 650, 1.6), (1090, 660, 1.7), 1.2); D.a("#snic4-cabeza", e(29), 1.0, rotation=0, svgOrigin="0 -246"); toma(D, "sala", e(29), e(31), (1040, 640, 1.8), (1040, 640, 2.1), 1.4); toma(D, "sala", e(31), fin, (1120, 660, 1.5), (1170, 690, 1.9), 1.4); D.cierra(fin)


# ================================================================== 9 · El plomero
def cap09(D, en, S):
    e, fin = ini(9, en); usa(D, "calle", "sala", "patio", "chela", "fachada"); mat(D, "#sa-lint"); serio(D, 0, "calu", "cato", "caso", "cani", "chc", "cach")
    pon(D, "#fa-noche"); mat(D, "#fa-fam"); mat(D, "#ch-man,#chc"); toma(D, "fachada", 0, e(1), (900, 560, 1.05), (900, 600, 1.2)); pon(D, "#ca-abierta"); mat(D, "#ca-hoja"); quien(D, "calle", e(1) - 1, "ton lup sof nic"); vidas(D, e(1), fin, "calu", "cato", "caso", "cani")
    toma(D, "calle", e(1), e(2), (760, 640, 1.0), (900, 640, 1.15)); toma(D, "calle", e(2), e(3), (1200, 620, 1.7), (1200, 620, 1.8), 1); toma(D, "calle", e(3), e(4), (300, 620, 1.7), (310, 620, 1.85), 1.2); D.a("#calu-cabeza", e(3) + .5, .5, y=9); D.a("#calu-cabeza", e(3) + 1.1, .5, y=0)
    pon(D, "#pt-plast"); toma(D, "patio", e(4), e(4, "Así que"), (960, 520, 1.0), (980, 560, 1.15)); toma(D, "calle", e(4, "Así que"), e(5), (1200, 620, 1.45), (1200, 620, 1.55), 1)
    # don Chuy
    c = e(5); D.pon("#ca-bici", 0, x=900); pon(D, "#ca-bici", c - .8); D.a("#ca-bici", c - .4, 2.4, "power1.out", x=330); D.pon("#ca-chu", 0, x=840); pon(D, "#ca-chu", c - .4); D.a("#ca-chu", c - .3, 2.4, "power1.out", x=230); vida(D, "cach", c, e(7)); alegre(D, c, "cach"); toma(D, "calle", c, e(5, "Nadie le"), (1300, 640, 1.0), (1440, 640, 1.2)); toma(D, "calle", e(5, "Nadie le"), e(6), (740, 660, 1.2), (740, 660, 1.25), 1.2); toma(D, "calle", e(6), e(7), (1420, 640, 1.35), (1410, 640, 1.42), 1)
    w = e(7); anda(D, "#ca-chu", w - .2, w + 1.8, -460); D.a("#ca-chu", w + 1.5, .5, opacity=0); toma(D, "calle", w, e(8), (1240, 640, 1.15), (1040, 620, 1.35), 1); D.a("#ca-ton", e(8) - .5, 1.0, x=60); toma(D, "calle", e(8), e(9), (780, 660, 1.05), (780, 660, 1.15), 1.2)
    toma(D, "calle", e(9), e(10), (920, 620, 1.6), (920, 600, 1.95), 1.4); [tum(D, e(9, "Tum") + z, .4) for z in (0, .75, 1.5)]
    toma(D, "calle", e(10), e(11), (920, 600, 2.1), (920, 590, 2.5), 1); toma(D, "calle", e(11), e(12), (620, 640, 1.4), (620, 640, 1.5), 1.2); susto(D, e(11) + .8, None, "calu", "caso", "cani")
    toma(D, "calle", e(12), e(13), (920, 600, 1.9), (920, 590, 2.3), 1.4); [D.son("golpe", e(12, f) + .2, .45) for f in ("rompiéndose", "Un jalón")]; D.son("golpe", e(12, "Un jalón") + 1.2, .4)
    # sale
    z = e(13); mat(D, "#cach-pan", z - 1); D.a("#ca-chu", z - 1, .05, x=-460); D.a("#ca-chu", z - .1, .3, opacity=1); serio(D, z - 1, "cach"); D.a("#cach-boca", z - 1, .05, scaleY=-.7); anda(D, "#ca-chu", z, z + 1.5, -260, .4); vida(D, "cach", z, fin); toma(D, "calle", z, e(14), (1000, 640, 1.2), (860, 640, 1.08), 1); D.a("#ca-ton", z - 1, .05, x=150); brazo(D, "cach", "bi", e(13, "Los contó"), 80); [D.a("#cach-bi", e(13, "Los contó") + .9 + q * .4, .2, rotation=80 - q * 5, svgOrigin="-44 -218") for q in range(4)]
    toma(D, "calle", e(14), e(15), (1110, 620, 1.8), (1110, 620, 1.9), 1); brazo(D, "cach", "bi", e(14), 0); toma(D, "calle", e(15), e(16), (1300, 640, 1.6), (1300, 640, 1.65), 1); toma(D, "calle", e(16), e(17), (1110, 610, 1.9), (1110, 610, 2.0), 1); toma(D, "calle", e(17), e(18), (380, 660, 1.6), (390, 660, 1.75), 1.2)
    toma(D, "calle", e(18), e(20), (1110, 600, 1.8), (1110, 590, 2.2), 1.4); D.a("#cach-gorra", e(18, "la gorra") - .3, .9, y=-34, opacity=0); brazo(D, "cach", "bd", e(18) + .3, -155, .7); brazo(D, "cach", "bd", e(18) + 2.2, 0, .7)
    toma(D, "calle", e(20), e(21), (1310, 640, 1.6), (1310, 640, 1.7), 1); q = e(21); pon(D, "#cach-tel", q - .6); brazo(D, "cach", "bd", q - .4, -168, .5); toma(D, "calle", q, fin, (1080, 610, 1.7), (1060, 610, 2.0), 1.2); D.cierra(fin)


# ================================================================== 10 · Adentro
def cap10(D, en, S):
    e, fin = ini(10, en); usa(D, "calle", "bano", "medico", "sala", "capas", "ojo", "rayas"); serio(D, 0, "calu", "cato", "caso", "cani", "cach"); pon(D, "#ca-abierta"); mat(D, "#ca-hoja"); pon(D, "#ca-lup,#ca-sof,#ca-nic"); vidas(D, 0, e(7), "calu", "caso", "cani", "cach"); mat(D, "#cach-pan")
    pon(D, "#ca-bom"); D.a("#ca-rojo", 0, .05, opacity=0); [D.a("#ca-rojo", k * 2.4, 1.2, opacity=.8) or D.a("#ca-rojo", k * 2.4 + 1.2, 1.2, opacity=.15) for k in range(int(e(2) / 2.4))]; a = e(0, "Uno llevaba"); toma(D, "calle", 0, a, (900, 640, 1.0), (1080, 640, 1.2)); D.a("#ca-bom", a - .9, .8, opacity=0)
    pon(D, "#bn-osc", 0, .38); pon(D, "#bn-cara"); D.pon("#bn-bote", 0, x=110); pon(D, "#bn-bom", a - 1); D.pon("#bn-hoja", 0, scaleX=.12, svgOrigin="1480 244"); toma(D, "bano", a, e(1), (1040, 580, 1.15), (1060, 600, 1.55)); brazo(D, "bbom", "bd", a + .4, -58); p = e(0, "cómo pitaba")
    for k in range(12): D.a("#det-luz", p + k * .42, .08, opacity=.15); D.a("#det-luz", p + k * .42 + .2, .08, opacity=1); D.son("clic", p + k * .42, .16) if k % 2 == 0 else None
    b = e(1, "Se los llevaron"); pon(D, "#ca-par", e(1) - 1); vida(D, "capa", e(1), b); serio(D, 0, "capa"); toma(D, "calle", e(1), b, (600, 680, 1.25), (520, 680, 1.6)); D.sale("#ca-masc", e(1, "Le puso"), .5); vidas(D, b, e(2), "mto", "mlu", "mso", "mni", "mdo"); toma(D, "medico", b, e(2), (900, 580, 1.0), (860, 600, 1.15))
    # la tarde
    c = e(2); mat(D, "#ca-par,#ca-masc,#ca-rojo", c - 1); pon(D, "#ca-vent,#ca-tarde,#ca-dentro,#ca-chu,#ca-ton", c - 1); D.pon("#ca-ton", c - 1, x=-190); D.pon("#ca-chu", c - 1, x=160); toma(D, "calle", c, e(3), (960, 640, 1.0), (1060, 640, 1.12)); toma(D, "calle", e(3), e(4), (1530, 620, 1.7), (1530, 620, 1.8), 1.2); toma(D, "calle", e(4), e(5), (760, 640, 1.35), (860, 640, 1.5), 1.2); alegre(D, e(4), "cato"); brazo(D, "cach", "bd", e(5) + .2, -160, .5); toma(D, "calle", e(5), e(7), (1530, 610, 1.75), (1530, 600, 2.1), 1.2); brazo(D, "cach", "bd", e(6) - .2, 0, .5); serio(D, e(6), "cato")
    # frente a la cara
    mat(D, "#sa-lint,#sa-apar"); crece(D, 0, .05, 1.5); pon(D, "#sa-raya"); pon(D, "#sa-cara", 0, .95); pon(D, "#sa-osc", 0, .36); t = e(7); quien(D, "sala", t - 1, "ton lup sof nic chu"); vidas(D, t, e(14), "ston4", "slup4", "ssof4", "snic4", "schu"); serio(D, 0, "ston4", "slup4", "ssof4", "snic4", "schu"); toma(D, "sala", t, e(8), (900, 580, 1.0), (960, 600, 1.06)); D.a("#sa-osc", t, 5, opacity=.46)
    D.a("#sa-chu", e(8), 1.2, x=-190, y=70); D.a("#sa-ton,#sa-lup,#sa-sof,#sa-nic", e(8), 1.2, x=-110); toma(D, "sala", e(8), e(9), (1220, 650, 1.4), (1240, 660, 1.6)); brazo(D, "schu", "bi", e(8, "Pasó la mano"), 82, .8); [D.a("#schu-bi", e(8, "Pasó la mano") + .9 + k * .9, .85, rotation=(98 if k % 2 == 0 else 74), svgOrigin="-44 -218") for k in range(3)]
    toma(D, "sala", e(9), e(10), (1330, 620, 1.6), (1330, 620, 1.7), 1.2); brazo(D, "schu", "bi", e(9), 0); toma(D, "sala", e(10), e(11), (300, 600, 1.5), (300, 600, 1.55), 1); toma(D, "sala", e(11), e(12), (820, 640, 1.9), (820, 640, 2.0), 1); toma(D, "sala", e(12), e(13), (1120, 620, 1.2), (1120, 620, 1.3), 1); D.a("#sa-nic", e(13) - .8, .9, x=60); toma(D, "sala", e(13), e(14), (1090, 640, 1.5), (1130, 650, 1.75), 1.4); brazo(D, "snic4", "bd", e(13), -96, .7)
    toma(D, "sala", e(14), e(15), (1200, 640, 1.8), (1190, 640, 2.0), 1.2); D.a("#sa-nic", e(14), .8, x=-110); brazo(D, "snic4", "bd", e(14), 0); brazo(D, "schu", "bi", e(14), 84, .6)
    # los golpes
    def cae(k, t_, cs=(), vol=.6):
        D.son("golpe", t_, vol); D.js.append(f'tl.set("#ch{k}",{{x:{900+k*50},y:{420+k*40},opacity:1}},{t_:.3f});tl.to("#ch{k}",{{y:1300,rotation:{120-k*50},duration:.9,ease:"power2.in"}},{t_+.05:.3f});tl.set("#ch{k}",{{opacity:0}},{t_+1:.3f});')
    g1, g2, g3 = e(15) + .1, e(17) + .1, e(19) + .1; pon(D, "#cp-osc", 0, .3); toma(D, "capas", e(15), e(18, "La letra"), (960, 540, 1.0), (960, 550, 1.3), 2); cae(0, g1); cae(1, g1 + .1, vol=.01); capa(D, "beige", g1); capa(D, "verde", e(16)); capa(D, "azul", e(16, "El azul")); cae(2, g2); capa(D, "amar", e(18))
    pon(D, "#ra0,#ra1,#ra2,#ra3,#ra4,#ra-txt"); pon(D, "#ra-osc", 0, .3); l = e(18, "La letra"); toma(D, "rayas", l, e(19), (960, 450, 1.5), (960, 440, 1.6), 1); D.a("#ra-txt", e(18, "se partió"), .7, "power2.in", rotation=9, y=60, opacity=.0, transformOrigin="20% 50%"); D.son("golpe", e(18, "se partió"), .3)
    toma(D, "capas", e(19), e(22), (960, 550, 1.2), (960, 562, 1.7), 1.6); cae(3, g3, vol=.7); D.js.append(f'tl.fromTo("#cp-hueco",{{opacity:0,scale:.5,svgOrigin:"960 560"}},{{opacity:1,scale:1,svgOrigin:"960 560",duration:.6,ease:"power2.out",immediateRender:false}},{e(20,"hasta el fondo")-.2:.3f});'); D.a("#cp-osc", e(21), 2, opacity=.5); toma(D, "capas", e(22), e(23), (960, 560, 1.5), (960, 565, 2.0), 1.6); D.sale("#cp-aire", e(22), 1.2); D.a("#cp-aire", e(22), 7, x=90)
    m = e(23); pon(D, "#sa-hueco,#sa-negro", m - 1); mat(D, "#sa-raya", m - 1); pon(D, "#sa-osc", m - 1, .52); D.a("#sa-chu", m - 1, .05, x=0, y=0); brazo(D, "schu", "bi", m - 1, 0, .05); toma(D, "sala", m, e(24), (900, 600, 1.0), (900, 600, 1.08)); toma(D, "sala", e(24), e(26), (980, 620, 1.3), (1060, 620, 1.7), 1.6); D.a("#sa-nic", e(24), 1.6, x=30); D.sale("#sa-lint", e(25) - .3, .3); D.son("clic", e(25), .25); brazo(D, "snic4", "bd", e(25), -92, .8)
    toma(D, "sala", e(26), e(27), (560, 580, 1.5), (560, 580, 1.65), 1.2); susto(D, e(26), None, "slup4", "ssof4"); toma(D, "sala", e(27), e(28), (960, 640, 2.0), (960, 640, 2.2), 1.2); susto(D, e(27), None, "snic4"); D.a("#sa-nic", e(28), .5, x=-140); D.a("#sa-lup,#sa-sof", e(28), .8, x=-260); D.a("#sa-ton", e(28) + .2, 1.2, x=560); toma(D, "sala", e(28), e(29), (900, 600, 1.35), (940, 600, 1.6), 1)
    mat(D, "#oj-ojo"); toma(D, "ojo", e(29), e(31), (960, 540, 1.0), (960, 540, 1.7), 2.5); D.sale("#oj-ojo", e(29, "algo brillaba"), 1.0); toma(D, "ojo", e(31), fin, (960, 540, 1.7), (960, 540, 1.85), 1.2)
    [D.a("#oj-ojo", e(31) + z * .13, .11, x=(5 if z % 2 else -5)) for z in range(10)]; k = e(32); D.a("#oj-ojo", k - .2, 1.5, scale=1.6, transformOrigin="50% 50%"); D.js.append(f'tl.fromTo("#oj-gota",{{opacity:0,scale:.35,transformOrigin:"50% 40%"}},{{opacity:1,scale:.8,duration:1.4,ease:"sine.inOut",immediateRender:false}},{k+.5:.3f});'); D.va("#oj-ojo", k + 1.0, .6); D.a("#oj-gota", e(33) + .1, .55, "power2.in", y=900); tic(D, e(34) - .5, .9); D.cierra(fin)


# ================================================================== 11 · Un mal viejo
def cap11(D, en, S):
    e, fin = ini(11, en); usa(D, "dentro", "sala", "evapora", "pisada", "bano", "contacto", "electrico", "patio", "casa", "calle"); mat(D, "#sa-lint,#sa-apar,#sa-raya"); pon(D, "#sa-hueco"); crece(D, 0, .05, 1.5); pon(D, "#sa-osc", 0, .3)
    toma(D, "dentro", 0, e(2), (980, 570, 1.7), (980, 570, 1.25)); goteo(D, .5, e(2), 3.4, .5); D.pon("#dn-dedos", 0, x=700); pon(D, "#dn-dedos", e(2) - .2); toma(D, "dentro", e(2), e(3), (1080, 540, 1.3), (1060, 530, 1.5)); D.a("#dn-dedos", e(2), 1.3, x=0); D.a("#dn-dedos", e(2, "y los sacó"), 1.1, x=900); toma(D, "dentro", e(3), e(4), (980, 520, 1.5), (970, 540, 1.8), 1.6); goteo(D, e(3), e(4), 3.2, .4)
    quien(D, "sala", e(4) - 1, "ton lup sof nic chu"); vidas(D, e(4), fin, "ssof4", "slup4", "ston4", "snic4", "schu"); toma(D, "sala", e(4), e(5), (780, 620, 1.4), (780, 610, 1.85), 1.4)
    # la cara
    quien(D, "sala", e(5) - .4, ""); mat(D, "#sa-hueco", e(5) - .4); pon(D, "#sa-cara", e(5) - .4, .95); D.a("#sa-osc", e(5) - .4, .8, opacity=.12); toma(D, "sala", e(5), e(8), (1180, 690, 1.6), (1180, 690, 1.95)) if e(7) - e(5) < 3 else toma(D, "sala", e(5), e(7), (1180, 690, 1.6), (1180, 690, 1.95)); D.a("#sa-cara", e(6, "Lo demás"), 2.0, opacity=0)
    # el frío
    x = 2200; mat(D, "#ev-hum"); D.sale("#ev-hum", e(7), 2); D.ver("evapora", e(7) - .5, 1.0); D.corte(e(7) - .52, 960 + x, 540, 1.0); D.cam(e(7) - .5, e(8, "Es el mismo") - e(7) + .3, 1060 + x, 560, 1.12); D.sale("#ev-pasa", e(8), 1); D.sale("#ev-aire", e(8, "se lleva"), 1)
    D.js.append(f'tl.to("#negro",{{opacity:1,duration:.22,ease:"none"}},{e(8,"Es el mismo")-.3:.3f});tl.to("#negro",{{opacity:0,duration:.4,ease:"none"}},{e(8,"Es el mismo")-.06:.3f});'); D.corte(e(8, "Es el mismo") - .07, 900, 560, 1.0); D.cam(e(8, "Es el mismo") - .05, e(9) - e(8, "Es el mismo"), 900, 570, 1.12); D.sale("#ev-sube", e(8, "Es el mismo") + .4, .8)
    # los pasos
    toma(D, "pisada", e(9), e(11), (900, 480, 1.0), (880, 520, 1.2)); a, b = e(10, "Don Chuy pisó"), e(10, "Levantó"); D.pon("#pi-pie", 0, y=-420); D.a("#pi-pie", a, .8, "power1.in", y=0); D.a("#pi-pie,#pi-l0", e(10, "Tum") - .12, .12, "power2.in", y=22); tum(D, e(10, "Tum"), .6); D.a("#pi-pie", b + .1, .8, y=-420); t2 = e(10, "La humedad") - 1.1; D.a("#pi-l0", t2 - .1, .12, y=0); tum(D, t2, .4)
    for k in range(2): q = e(10, "Bajaban con") + k * 2.2; D.a("#pi-pie", q - .3, .5, y=0); D.a("#pi-pie,#pi-l0", q + .2, .12, y=22); D.a("#pi-pie", q + 1.1, .6, y=-420); D.a("#pi-l0", q + 1.2, .14, y=0)
    quien(D, "sala", e(11) - 1, "ton"); pon(D, "#sa-osc", e(11) - 1, .3); pon(D, "#sa-hueco", e(11) - 1); toma(D, "sala", e(11), e(12), (300, 580, 1.6), (300, 580, 1.8)); D.a("#ston4-ojos", e(11), .4, scaleY=.08, transformOrigin="50% 50%"); [D.a("#ston4-ojos", e(11) + z * .4, .2, scaleY=.08) for z in range(1, 9)]
    # la puerta y la luz
    mat(D, "#bn-osc"); pon(D, "#bn-hinch"); toma(D, "bano", e(12), e(14), (1300, 680, 1.35), (1310, 760, 1.8)); D.sale("#bn-sube", e(13), .6); D.a("#bn-sube", e(13), 4, y=-50); D.sale("#bn-roce", e(13, "se atoró"), .5)
    p = e(15, "Por eso"); toma(D, "contacto", e(14), p, (900, 640, 1.0), (1180, 700, 1.35)); D.sale("#cn-agua", e(15), 1.4); D.sale("#cn-foco", e(15, "un contacto") + .5, .6); D.ver("electrico", p - .4, .9); D.corte(p - .42, 960 + x, 540, 1.0); D.cam(p - .4, e(16) - p + .3, 1080 + x, 540, 1.25); D.a("#pastilla", e(15, "se botó"), .12, x=-62); D.son("clic", e(15, "se botó"), .5); D.sale("#e-salta", e(15, "se botó") + .5, .6)
    # lo de Sofi
    D.pon("#ston4-ojos", e(16) - 1, scaleY=1); quien(D, "sala", e(16) - 1, "sof lup chu ton nic"); D.a("#sa-osc", e(16) - 1, .05, opacity=.26); serio(D, 0, "ssof4", "slup4", "ston4", "schu", "snic4"); toma(D, "sala", e(16), e(17), (780, 610, 1.6), (780, 610, 1.75)); D.a("#sa-chu", e(17), 1.2, x=-40, y=110); toma(D, "sala", e(17), e(19), (1060, 640, 1.2), (1120, 660, 1.4), 1.5)
    mat(D, "#pt-plast"); quien(D, "patio", 0, ""); pt = e(19); toma(D, "patio", pt, e(19, "Pero alguien"), (640, 540, 1.2), (560, 540, 1.35)); D.sale("#pt-fcal", pt + .4, .6); D.va("#pt-fcal", pt + 3.4, .6); D.sale("#pt-sale", e(19, "y ese humo"), .8); D.a("#pt-sale", e(19, "y ese humo"), 4, y=-60); D.pon("#pt-plast", 0, y=-420); y = e(19, "Pero alguien"); pon(D, "#pt-plast", y - .2); D.a("#pt-plast", y, 1.5, y=0); D.va("#pt-sale", y + .6, .6); D.sale("#pt-humo", y + 1.0, 2); toma(D, "patio", y, e(20), (900, 520, 1.0), (900, 520, 1.05), 1.4)
    toma(D, "sala", e(20), e(21), (300, 580, 1.8), (300, 580, 1.95), 1); susto(D, e(20), e(22), "ston4"); u = e(21, "Se llama"); toma(D, "patio", e(21), u, (1200, 520, 1.25), (1360, 540, 1.6)); D.sale("#pt-entra", e(21, "Se metía"), 1); D.a("#pt-entra", e(21, "Se metía"), 5, x=60); D.sale("#pt-fven", e(21, "la ventana"), .6)
    preparar(D, "casa"); base(D, "noche"); mat(D, "#p-tapa,#lamina,#charco,#g-lupita,#g-tono"); pon(D, "#c-plast,#humo-queda,#c-vent,#c-sob"); mat(D, "#humo-bano"); toma(D, "casa", u, e(22), (430, 780, 1.35), (560, 780, 1.9)); D.sale("#humo-bano", u + .5, 3); serio(D, 0, "csb"); D.a("#csb-ojos", e(21, "Luego da"), 1.5, scaleY=.15, transformOrigin="50% 50%")
    toma(D, "sala", e(22), e(23), (340, 590, 1.6), (330, 590, 1.75), 1); toma(D, "dentro", e(23), e(24), (980, 560, 1.5), (980, 560, 1.7), 1); mat(D, "#humo-bano,#humo-queda,#c-vent,#c-sob", e(24) - .8); toma(D, "casa", e(24), e(25), (860, 800, 1.6), (640, 740, 1.05)); rodea(D, "f-fuga", e(24) + .3, 3)
    quien(D, "sala", e(25) - .8, "sof lup"); D.a("#sa-lup", e(25) - .8, .05, x=100); brazo(D, "slup4", "bd", e(25), -40); toma(D, "sala", e(25), e(26), (700, 600, 1.6), (690, 590, 1.9)); D.a("#sa-osc", e(26) - .8, .6, opacity=.42); pon(D, "#sa-noche", e(26) - .8)
    brazo(D, "slup4", "bd", e(26) - .8, 0, .05); D.a("#sa-chu", e(26) - .9, .05, x=230, y=0); quien(D, "sala", e(26) - .7, "ton lup sof nic amp"); D.a("#sa-lup", e(26) - .7, .05, x=0); vida(D, "samp", e(26), fin); D.pon("#sa-amp", 0, x=60); serio(D, 0, "samp"); toma(D, "sala", e(26), e(27), (1160, 600, 1.05), (1300, 600, 1.35)); alegre(D, e(26, "Y sonrió"), "samp"); toma(D, "sala", e(27), e(28), (1540, 580, 1.7), (1540, 580, 1.8), 1.2); toma(D, "sala", e(28), e(29), (770, 600, 1.7), (770, 600, 1.8), 1); toma(D, "sala", e(29), e(30), (540, 580, 1.6), (540, 580, 1.75), 1)
    c = e(30); pon(D, "#ca-noche,#ca-abierta,#ca-dentro,#ca-bici"); mat(D, "#ca-hoja,#cach-pan"); quien(D, "calle", c - 1, "chu"); D.pon("#ca-chu", 0, x=-120); vida(D, "cach", c, e(31)); D.a("#cach-cabeza", c + .6, .5, rotation=12, svgOrigin="0 -246"); D.a("#cach-cabeza", c + 1.6, .6, rotation=-12, svgOrigin="0 -246"); toma(D, "calle", c, e(31), (1300, 660, 1.15), (1290, 660, 1.35))
    h = e(31); D.pon("#dn-mano", 0, x=-900); pon(D, "#dn-mano", h - .6); D.a("#dn-mano", h - .4, 1.4, x=80); toma(D, "dentro", h, e(32), (960, 640, 1.2), (980, 700, 1.4)); q = e(31, "La última gota"); D.js.append(f'tl.fromTo("#gota1",{{opacity:0,scale:.3,y:-18,transformOrigin:"50% 0%"}},{{opacity:1,scale:1.2,y:0,duration:1.2,ease:"sine.out",immediateRender:false}},{q-.3:.3f}).to("#gota1",{{y:250,duration:.38,ease:"power2.in"}},{q+1.2:.3f}).set("#gota1",{{opacity:0}},{q+1.6:.3f});'); tic(D, q + 1.56, .5)
    quien(D, "sala", e(32) - .8, "ton lup sof nic"); toma(D, "sala", e(32), e(33), (930, 640, 1.8), (930, 640, 1.95), 1.4); toma(D, "sala", e(33), fin, (660, 600, 1.2), (660, 600, 1.1), 1.6); alegre(D, e(33), "ston4", "slup4", "ssof4", "snic4"); D.cierra(fin)


# ================================================================== 12 · La última noche
def cap12(D, en, S):
    e, fin = ini(12, en); usa(D, "dentro", "patio", "casa", "sala", "cuarto", "mural", "tienda", "sombras", "chela", "pared")
    g, el = e(0, "Un técnico"), e(0, "Un electricista"); toma(D, "dentro", 0, g, (970, 540, 1.3), (970, 530, 1.5)); D.va("#dn-viejo,#dn-humedo", .8, 1.2); D.sale("#dn-nuevo", 1.0, 1.2); D.sale("#dn-man", e(0, "y lo probó") - .2, .6); D.pon("#dn-aguja", 0, rotation=-120, svgOrigin="1350 494"); D.a("#dn-aguja", e(0, "y lo probó") + .3, 1.6, rotation=35, svgOrigin="1350 494")
    quien(D, "patio", 0, "tec"); pon(D, "#pt-chim"); vida(D, "pte", g, el); d = e(0, "y puso un detector"); toma(D, "patio", g, d, (760, 520, 1.05), (640, 500, 1.2)); D.sale("#pt-sale", g + 1.4, .8); D.a("#pt-sale", g + 1.4, 5, y=-50); brazo(D, "pte", "bi", g + .6, 70)
    preparar(D, "casa"); base(D, "dia"); mat(D, "#p-tapa,#lamina,#charco,#g-lupita,#g-tono"); pon(D, "#c-detec,#chimenea,#flama"); toma(D, "casa", d, el, (640, 740, 2.0), (700, 720, 2.4), 1.2); pon(D, "#pr-ele"); mat(D, "#mano-r,#g-mancha2,#cable-ext,#calefactor,#calor"); vida(D, "wele", el, e(1)); toma(D, "pared", el, e(1), (1340, 620, 1.25), (1360, 640, 1.35))
    # secar
    mat(D, "#sa-lint,#sa-apar"); pon(D, "#sa-hueco,#sa-nuevo,#sa-raya"); crece(D, 0, .05, 1.5); quien(D, "sala", 0, ""); toma(D, "sala", e(1), e(2), (1150, 600, 1.1), (1180, 620, 1.4)); D.a("#sa-crece", e(1), 9, opacity=.25)
    quien(D, "cuarto", e(2) - 1, "sof"); pon(D, "#cr-hoja"); vida(D, "crso", e(2), e(3)); alegre(D, 0, "crso"); toma(D, "cuarto", e(2), e(3), (880, 650, 1.35), (900, 660, 1.5))
    # la montaña
    l = e(3, "La línea"); s = e(3, "Sofi la"); toma(D, "mural", e(3), l, (960, 560, 1.03), (900, 580, 1.1)); quien(D, "mural", e(3) - 1, "ton"); brazo(D, "muton", "bd", e(3), -86, .6); vidas(D, e(3), e(4), "muton", "musof"); alegre(D, 0, "muton", "musof"); D.va("#mu-ton", l - .5, .4); toma(D, "mural", l, s, (980, 640, 1.3), (1000, 640, 1.4), 1.2); quien(D, "mural", s - .4, "sof"); brazo(D, "musof", "bd", s, -70, .5)
    toma(D, "mural", s, e(4), (960, 560, 1.05), (1100, 600, 1.25), 1.4); D.sale("#mu-monte", s + .6, 1.6); D.a("#mu-raya", s + 1.4, 1.2, opacity=.5); D.va("#mu-fecha", s + 1.4, .8); D.sale("#mu-cielo", e(3, "Encima"), 1.2); D.sale("#mu-casita", e(3, "una casita") - .2, .9); D.sale("#mu-fant", e(3, "un fantasma") - .1, .8)
    # la casa de campaña
    mat(D, "#ti-man"); pon(D, "#ti-osc", 0, .08); [vidas(D, e(4), e(7, f) - .6, i) for i, f in (("tlup", "Se durmió Lupita"), ("tton", "Se durmió Toño"), ("tsof", "Se durmió Sofi"))]; vidas(D, e(4), e(11), "tni1", "tni2"); D.a("#ti-nic2", 0, .05, filter="brightness(.7)"); alegre(D, 0, "tlup", "tton", "tsof", "tni1", "tni2"); toma(D, "tienda", e(4), e(5), (960, 560, 1.0), (860, 620, 1.15)); q = e(5, "Nico hizo"); toma(D, "tienda", e(5), q, (760, 700, 1.25), (740, 720, 1.3), 1); D.a("#ti-osc", e(5) + .4, .6, opacity=.62); D.son("clic", e(5) + .4, .3); D.sale("#ti-halo", e(5) + .8, .6)
    mat(D, "#so-mancha"); toma(D, "sombras", q, e(7), (960, 540, 1.0), (960, 600, 1.2)); z = [e(5, "un perro"), e(5, "un pájaro"), e(5, "un conejo"), e(5, "Bajó")]
    for i, a, b in zip(("perro", "pajaro", "conejo"), z, z[1:]): D.sale(f"#so-{i}", a - .1, .3); D.va(f"#so-{i}", b - .1, .3)
    toma(D, "tienda", e(7), e(8), (600, 800, 1.35), (560, 810, 1.45)); [duerme(D, i, e(7, f) + .5) for i, f in (("tlup", "Se durmió Lupita"), ("tsof", "Se durmió Sofi"), ("tton", "Se durmió Toño"))]
    D.va("#ti-nic1", e(8) - .1, .4); D.sale("#ti-nic2", e(8) + .1, .5); D.a("#ti-nic2", e(8) + .1, 1.6, x=80); toma(D, "tienda", e(8), e(10), (1040, 700, 1.4), (1100, 720, 1.8)); D.a("#tni2-cabeza", e(8, "puso la oreja"), .8, rotation=14, svgOrigin="0 -246"); toma(D, "tienda", e(10), e(11), (1000, 700, 1.5), (860, 700, 1.25), 1.2); D.a("#tni2-cabeza", e(10), .6, rotation=0, svgOrigin="0 -246"); D.va("#ti-nic2", e(10, "y se fue"), .5); D.sale("#ti-nic1", e(10, "y se fue") + .3, .5)
    # enfrente
    mat(D, "#ch-bote"); vida(D, "chc", e(11), fin); m = e(11, "En la pared"); toma(D, "chela", e(11), m, (560, 600, 1.2), (580, 620, 1.35)); serio(D, m, "chc"); toma(D, "chela", m, e(12), (1450, 740, 1.8), (1450, 790, 3.0), 2); toma(D, "chela", e(12), e(13), (820, 640, 1.2), (900, 660, 1.3), 1.2); D.a("#chc", e(12), .5, opacity=0); D.a("#chc", e(12) + 1.1, .5, opacity=1); D.sale("#ch-bote", e(12) + 1.1, .5)
    toma(D, "chela", e(13), e(15) - 2.6, (1450, 780, 2.4), (1450, 800, 4.0), 2); tic(D, e(14), .7); D.a("#negro", e(14) + 1.1, 1.0, opacity=1)
    # cierre: una sola frase, tranquila, sobre la casa
    f = e(15); pon(D, "#cielo-noche", f - 1.4); mat(D, "#cielo-dia,#c-detec,#mancha-casa", f - 1.4); D.ver("casa", f - 1.4, .2); D.corte(f - 1.35, 1500, 600, .66); D.cam(f - 1.3, fin - f + 1.2, 1500, 620, .74); D.a("#negro", f - .5, 1.2, opacity=0); D.cierra(fin)
