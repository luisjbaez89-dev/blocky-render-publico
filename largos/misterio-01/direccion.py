"""Dirección visual de «La mancha que siempre volvía». Cámara lenta; el miedo sale de la oscuridad y el silencio, nunca de un golpe."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("dir1", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "piloto-01", "direccion.py"))
if not os.path.exists(_s.origin): _s = importlib.util.spec_from_file_location("dir1", os.path.join(os.getcwd(), "largos", "piloto-01", "direccion.py"))
d1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(d1)
vida, brazo, toma = d1.vida, d1.brazo, d1.toma
COLA = {}


def usa(D, *s): D.usa |= set(s)


def luz(D, t, x, y, dur=1.6): D.a("#n-luz", t, dur, x=x, y=y)


def tic(D, t, vol=.9): D.son("tic", t, vol)


def tension(D, a, b): D.son("tension", a, round(b - a, 2))   # colchón grave: «vol» lleva la duración


def cap00(D, en, S):
    e = lambda i, f=None, m=0.0: en(0, i, f, m); fin = en(0, "fin")
    usa(D, "fachada", "suenos", "noche")
    # la casita, al atardecer
    toma(D, "fachada", 0, e(2), (850, 560, 1.0), (850, 610, 1.18)); vida(D, "flup", 0, e(3), .4); vida(D, "fton", 0, e(3), 1.7); vida(D, "fsof", 0, e(3), 1.0); vida(D, "fnic", 0, e(3), 2.3)
    toma(D, "fachada", e(2), e(3), (860, 700, 1.55), (860, 730, 1.75)); brazo(D, "fnic", "bd", e(2) + 1, -120, .7); brazo(D, "fnic", "bd", e(2) + 3.4, 0, .7)
    # los sueños
    b = e(3, "Sofi su hija"); c = e(3, "Y Nico")
    toma(D, "suenos", e(3), b, (960, 560, 1.0), (980, 590, 1.08)); D.pon("#su-sofi,#su-nico", 0, opacity=0)
    for i, f in (("slup", 3), ("ston", 3)): vida(D, i, e(3), e(5), 1.0 + (i == "ston"))
    D.sale("#su-piso", e(3, "un piso color arena") - .2, 1.6); D.sale("#su-cocina", e(3, "abrir la cocina") - .1, 1.6)
    D.sale("#su-sofi", b - .3, .9); D.sale("#su-mural", e(3, "una pared completa"), 1.8); toma(D, "suenos", b, c, (860, 470, 1.18), (840, 460, 1.26)); brazo(D, "ssof", "bi", b + 1.2, 118); brazo(D, "ssof", "bi", c, 0)
    vida(D, "ssof", b, e(5), .6)
    D.sale("#su-nico", c - .3, .9); D.sale("#su-tienda", e(3, "poner una casa de campaña"), 1.6); toma(D, "suenos", c, e(5), (860, 690, 1.22), (840, 730, 1.36)); vida(D, "snic", c, e(5), .8)
    brazo(D, "snic", "bi", e(3, "dormir ahí"), 110); brazo(D, "snic", "bi", e(4), 0)
    # cobijas; se apaga la luz
    ap = e(5, "apagaron las luces"); en_ = e(5, "encendió su lámpara")
    D.pon("#n-cara", 0, opacity=.8); D.pon("#n-luz", 0, x=1000, y=900)
    toma(D, "noche", e(5), en_, (760, 700, 1.12), (740, 720, 1.24))
    for k, i in enumerate(("nlup", "nton", "nsof", "nnic")): vida(D, i, e(5), e(12), .3 + k * .8)
    D.pon("#n-mancha", 0, opacity=0); D.a("#n-pen", ap + .3, .5, opacity=.74); D.son("clic", ap + .3, .3)
    for k in range(3): D.a("#n-fam", ap + 1.2 + k * .5, .25, y=-5); D.a("#n-fam", ap + 1.45 + k * .5, .25, y=0)
    D.a("#n-mancha", e(6) - .3, .9, opacity=1)
    D.a("#n-luz", en_, .25, opacity=1); D.a("#n-pen", en_, .25, opacity=0); D.son("clic", en_, .3)
    luz(D, en_ + .4, 460, 420, 1.5); luz(D, en_ + 2.0, 900, 360, 1.7); luz(D, e(6) - .1, 1400, 700, 1.5)
    # la mancha
    brazo(D, "nnic", "bd", en_ - .2, -70, .5)
    toma(D, "noche", e(6), e(8), (1000, 660, 1.05), (1160, 690, 1.35), 2.8)
    toma(D, "noche", e(8), e(10), (1370, 710, 1.8), (1410, 725, 2.7), 2.4)
    D.a("#n-cara", e(9, "Tenía dos"), 2.0, opacity=1); D.js.append(f'tl.to("#n-cae",{{y:96,x:10,rotation:50,duration:1.1,ease:"power1.in",transformOrigin:"50% 50%"}},{e(9, "se desprendía"):.3f});')
    toma(D, "noche", e(10), e(12), (1300, 690, 1.45), (1280, 690, 1.3))
    # Nico se acerca
    n = e(12); D.a("#n-nic1", n - .1, .6, opacity=0); D.a("#n-nic2", n + .3, .7, opacity=1); D.a("#n-nic2", n + .4, 2.6, x=-30); brazo(D, "nnib", "bd", n + .8, -78, .8)
    toma(D, "noche", n, e(14), (1240, 720, 1.4), (1260, 720, 1.55)); vida(D, "nnib", n, fin, .7)
    toma(D, "noche", e(14), e(16), (900, 720, 1.22), (920, 720, 1.27), 1.6); toma(D, "noche", e(16), e(18), (1330, 710, 1.7), (1390, 715, 2.1), 1.5)
    r = e(16) - .4                                                     # «respira»: apenas se nota
    while r < e(21) - 3: D.js.append(f'tl.to("#n-respira",{{scale:1.035,transformOrigin:"50% 100%",duration:1.6,ease:"sine.inOut"}},{r:.3f}).to("#n-respira",{{scale:1,duration:1.6,ease:"sine.inOut"}},{r+1.6:.3f});'); r += 3.2
    toma(D, "noche", e(18), e(21), (1390, 715, 2.2), (1420, 722, 3.0), 2.0)
    tic(D, e(19) - .55); tic(D, e(20) - .55)
    tension(D, e(6) - .6, fin - .5)
    # nadie durmió ahí: cobijas solas, la lámpara se apaga despacio
    t = e(21); D.va("#n-fam,#n-nic2", t - .3, 1.2); toma(D, "noche", t, fin, (1100, 690, 1.12), (1180, 700, 1.3)); luz(D, t, 1350, 690, 2.5); D.a("#n-luz", e(22, "llevaba años"), 2.4, scale=.62, transformOrigin="50% 50%"); tic(D, fin - 1.5, .5); D.cierra(fin)


def cap01(D, en, S):
    e = lambda i, f=None, m=0.0: en(1, i, f, m); fin = en(1, "fin"); T0 = en(1, 0) - 1.2
    usa(D, "noche", "comida", "pared", "evaristo", "fachada", "recuerdos", "cuaderno")
    # Blocky, de día, junto a la mancha
    D.ver("noche", T0, .4); D.js.append(f'tl.set("#negro",{{opacity:1}},{T0:.3f});tl.to("#negro",{{opacity:0,duration:1.1,ease:"sine.out"}},{T0+.15:.3f});')
    D.pon("#n-luz,#n-fam,#n-nic2,#n-pen", T0, opacity=0); D.pon("#n-blocky,#n-mancha,#n-dia", T0, opacity=1); D.pon("#n-cara", T0, opacity=.35)
    D.corte(T0, 1010, 720, 1.25); D.cam(T0 + .1, e(2) - T0, 1040, 740, 1.42); D.js.append(f'BL.idle(tl,"bk-",{T0:.2f},{e(4)-T0:.2f});BL.saludar(tl,"bk-",{e(0):.2f},{{n:2}});BL.mirar(tl,"bk-",{e(0,"descubrió"):.2f},{{dx:12,dy:2}});BL.mirar(tl,"bk-",{e(1)+1.6:.2f},{{dx:0,dy:0}});BL.asentir(tl,"bk-",{e(2,"pero sí sabe"):.2f});')
    tic(D, e(1) - .45, .7); D.cam(e(2), e(4) - e(2) - .1, 1160, 740, 1.3)
    # la comida
    toma(D, "comida", e(4), e(5), (960, 560, 1.0), (900, 580, 1.1))
    for k, i in enumerate(("ctob", "cabu", "cton2", "clup2", "csof", "cnic", "cche", "cque")): vida(D, i, e(4), e(15), .2 + k * .47)
    # los intentos
    toma(D, "pared", e(5), e(8), (980, 580, 1.05), (1010, 640, 1.3)); D.pon("#g-pintor", e(5) - 1, opacity=1, x=60); D.pon("#mano-r", e(5) - 1, opacity=0); brazo(D, "pin", "bd", e(5, "la había raspado") - .4, -66, .5)
    for k in range(4): brazo(D, "pin", "bd", e(5, "la había raspado") + k * .5, -88 if k % 2 else -60, .45)
    a = e(5, "pintura nueva"); D.js.append(f'tl.set("#mano-r",{{scaleX:0,opacity:1,transformOrigin:"0% 50%"}},{a-.3:.3f});tl.to("#mano-r",{{scaleX:1,duration:1.8,ease:"sine.inOut"}},{a-.1:.3f});'); D.a("#g-pintor", a - .1, 1.8, x=330); D.va("#g-pintor", a + 1.9, .6)
    D.sale("#panel", e(5, "un panel de madera"), 1.0); D.sale("#panel-olor", e(6) - .1, .7)
    q = e(7); D.pon("#mano-r", q - .1, opacity=0); D.a("#panel", q, 1.0, opacity=0); D.pon("#g-mancha", q - .1, scale=1.0); D.js.append(f'tl.set("#g-mancha",{{transformOrigin:"50% 100%"}},{q-.1:.3f});tl.to("#g-mancha",{{scale:1.35,duration:2.4,ease:"sine.inOut"}},{e(7,"Más grande")-.3:.3f});')
    # opiniones: la cámara recorre la mesa
    toma(D, "comida", e(8), e(9), (330, 600, 1.7), (300, 600, 1.8)); brazo(D, "ctob", "bd", e(8) + .5, -150, .7); brazo(D, "ctob", "bd", e(8) + 3.2, 0, .7)
    toma(D, "comida", e(9), e(10), (480, 600, 1.7), (500, 600, 1.8)); toma(D, "comida", e(10), e(12), (1620, 600, 1.6), (1640, 580, 2.05), 2.8)
    k = e(10, "dejó la cuchara"); D.js.append(f'tl.set("#cu-cuchara",{{y:-60}},0);tl.to("#cu-cuchara",{{y:0,duration:.5,ease:"sine.in"}},{k:.3f});'); D.son("seco", k + .5, .35); D.a("#cu-osc", e(11) - .3, 2.2, opacity=.42)
    toma(D, "comida", e(12), e(13), (720, 590, 1.75), (720, 590, 1.8), 1.3)
    for z in range(3): D.a("#cton2-cuerpo", e(12) + z * .3, .15, y=-5); D.a("#cton2-cuerpo", e(12) + .15 + z * .3, .15, y=0)
    toma(D, "comida", e(13), e(14), (960, 580, 1.05), (960, 590, 1.12), 1.4); toma(D, "comida", e(14), e(15), (1500, 600, 1.55), (1520, 600, 1.65))
    # don Evaristo
    toma(D, "evaristo", e(15), e(16), (960, 600, 1.0), (1060, 640, 1.2)); vida(D, "eva", e(15), e(16), .5)
    for i, f in (("ev-am", "Un año de amarillo"), ("ev-az", "otro de azul"), ("ev-ve", "después de verde")):
        a = e(15, f); D.sale("#" + i, a, .9); brazo(D, "eva", "bd", a - .3, -88, .5); brazo(D, "eva", "bd", a + .3, -58, .6)
    D.sale("#ev-sale", e(16) - 1.1, .8)
    D.pon("#fa-fam", e(16) - 1, opacity=0); D.pon("#fa-eva", e(16) - 1, opacity=1); toma(D, "fachada", e(16), e(17), (880, 640, 1.2), (840, 660, 1.3)); D.sale("#fa-vende", e(16, "vendió la casa") - .2, .7); D.a("#fa-eva", e(16, "vendió la casa") + .6, 3.6, x=-420); D.va("#fa-eva", e(16, "vendió la casa") + 3.0, 1.0)
    toma(D, "comida", e(17), e(18), (1500, 600, 1.6), (1520, 600, 1.72))
    # lo que recordaron
    toma(D, "comida", e(18), e(19), (960, 590, 1.1), (960, 600, 1.2)); D.a("#cu-osc", e(18), 2.2, opacity=.6)
    rec = [(0, 19, 20), (1, 20, 21), (2, 21, 22), (3, 22, 23), (4, 23, 24)]
    D.ver("recuerdos", e(19) - .5, 1.0); D.corte(e(19) - .52, 960, 540, 1.0); D.cam(e(19) - .5, e(20) - e(19) + .3, 960, 560, 1.12)
    for p, a, b in rec[1:]: D.corte(e(a) - .25, 960 + p * 2200, 540, 1.0); D.cam(e(a) - .24, e(b) - e(a) - .05, 960 + p * 2200, 560, 1.12)
    # cada recuerdo entra desde negro, no de golpe
    for p, a, b in rec[1:]: D.js.append(f'tl.to("#negro",{{opacity:1,duration:.24,ease:"none"}},{e(a)-.5:.3f});tl.to("#negro",{{opacity:0,duration:.5,ease:"none"}},{e(a)-.24:.3f});')
    for z in range(7): D.sale(f"#hu{z}", e(19) + .1 + z * .34, .25); D.son("golpe", e(19) + .1 + z * .34, .22)
    for z in range(6): D.a("#re-perilla", e(20) + .6 + z * .18, .09, x=5 if z % 2 else -5)
    D.son("hueco", e(20) + .7, .22)
    for z, o in ((.5, .15), (.68, 1), (1.1, .1), (1.22, .9), (1.5, .3), (1.75, 1)): D.a("#re-luz,#re-foco", e(21) + z, .06, "none", opacity=o)
    for z in range(5): D.sale(f"#fr{z}", e(22) + .5 + z * .35, .9); D.a(f"#fr{z}", e(22) + .5, 4.6, x=70)
    for z in range(5): D.sale(f"#ol{z}", e(23) + .4 + z * .35, 1.0); D.a(f"#ol{z}", e(23) + .4, 5.0, y=-46)
    tension(D, e(18) - .5, e(26) + 1.5)
    # Sofi
    D.a("#cu-osc", e(24) - 1.4, .1, opacity=.35); toma(D, "comida", e(24), e(25), (1060, 600, 1.7), (1100, 600, 1.95))
    D.ver("recuerdos", e(25) - .4, 1.2); D.corte(e(25) - .42, 960 + 5 * 2200, 540, 1.0); D.cam(e(25) - .4, e(26) - e(25) + .2, 960 + 5 * 2200, 500, 1.2)
    D.a("#ba-sombra", e(25, "siento que hay"), 2.6, opacity=.85); D.va("#ba-sombra", e(25, "Me empieza"), 2.4)
    # duermen juntos; el cuaderno
    D.pon("#fa-noche,#fa-osc", e(26) - 1, opacity=1); D.pon("#fa-eva,#fa-vende", e(26) - 1, opacity=0); toma(D, "fachada", e(26), e(28), (760, 560, 1.0), (640, 620, 1.35))
    D.pon("#cd-osc", 0, opacity=.3); toma(D, "cuaderno", e(28), e(29), (900, 540, 1.0), (860, 500, 1.1))
    pos = [(430, 270), (730, 250), (1030, 270), (430, 590), (1030, 590), (580, 880), (730, 570)]
    for q in range(7):
        a = e(29 + q); f = e(30 + q); x, y = pos[q]; D.sale(f"#fz{q}", a - .1, .9)
        D.cam(a - .3, f - a, x * .55 + 760 * .45, y * .55 + 540 * .45, 1.42)
        if q == 6: tic(D, e(35, "tic") - .15, .5)
    v = e(36); D.a("#cd-osc", v - .2, 2.0, opacity=0); D.cam(v, 3.2, 880, 585, .84)
    # la decisión
    D.pon("#cu-osc,#cu-par1,#cu-par2,#cu-par3,#cu-cuchara", e(37) - 1, opacity=0); toma(D, "comida", e(37), e(38), (1100, 600, 1.6), (1120, 600, 1.7)); toma(D, "comida", e(38), e(40), (700, 590, 1.7), (720, 590, 1.78), 1.3); toma(D, "comida", e(40), e(42), (1120, 600, 1.7), (1125, 600, 1.85), 1.3)
    for k, i in enumerate(("cton2", "clup2", "csof", "cnic")): vida(D, i, e(37), e(42), .2 + k * .6)
    brazo(D, "csof", "bd", e(40), -140, .6)
    toma(D, "cuaderno", e(42), fin, (880, 585, .86), (730, 580, 1.5), 1.2); tic(D, fin - 1.6, .6); D.cierra(fin)
