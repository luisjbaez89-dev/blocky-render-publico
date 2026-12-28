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
    serio(D, e(6), "nnic"); serio(D, e(7), "nton", "nlup", "nsof"); serio(D, 0, "nnib"); susto(D, e(19) - .5, None, "nnib", "nton", "nlup", "nsof")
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
    serio(D, e(11), "csof", "cnic", "clup2", "cabu", "cque"); susto(D, e(11, "Esta casa") + .8, e(14), "cnic", "csof"); alegre(D, e(12), "cton2"); serio(D, e(13), "cton2")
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
    serio(D, e(18), "cton2", "cche"); alegre(D, e(38), "cton2", "csof"); alegre(D, e(40), "cnic")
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


# ================================================================== capítulos 2 a 10: ayudas
base, preparar, corre, rodea = d1.base, d1.preparar, d1.corre, d1.rodea
POS = [(430, 270), (730, 250), (1030, 270), (430, 590), (1030, 590), (580, 880), (730, 570)]
GENTE = {"sala": ("ton", "lup", "sof", "nic", "chu", "bk"), "azotea": ("ton", "lup", "ing"), "bano": ("nic", "sof", "lu2"), "mural": ("ton", "sof")}
PRE = {"sala": "sa-", "azotea": "az-", "bano": "bn-", "mural": "mu-"}


def quien(D, s, t, q=""):
    """Solo se ve la gente nombrada en `q`."""
    v = set(q.split()); est = D.__dict__.setdefault("est", {}); ant = est.get(s, set()); est[s] = v
    if v - ant: D.sale(",".join("#" + PRE[s] + x for x in sorted(v - ant)), t, .5)
    if ant - v: D.va(",".join("#" + PRE[s] + x for x in sorted(ant - v)), t, .5)


def susto(D, t, t2, *ii):
    for i in ii:
        D.a(f"#{i}-susto", t, .18, opacity=1); D.a(f"#{i}-boca,#{i}-ojos", t, .12, opacity=0)
        if t2: D.a(f"#{i}-susto", t2, .3, opacity=0); D.a(f"#{i}-boca,#{i}-ojos", t2 + .1, .2, opacity=1)


def serio(D, t, *ii):
    for i in ii: D.js.append(f'tl.to("#{i}-boca",{{scaleY:-.7,transformOrigin:"50% 50%",duration:.4}},{t:.3f});')


def alegre(D, t, *ii):
    for i in ii: D.js.append(f'tl.to("#{i}-boca",{{scaleY:1.5,scaleX:1.2,transformOrigin:"50% 50%",duration:.4}},{t:.3f});')


def rie(D, t, i, n=5, g=5):
    for z in range(n): D.a(f"#{i}-cuerpo", t + z * .3, .15, y=-g); D.a(f"#{i}-cuerpo", t + .15 + z * .3, .15, y=0)


def vidas(D, t0, t1, *ii):
    for k, i in enumerate(ii): vida(D, i, t0, t1, .2 + k * .6)


def cuad(D, tachas=(), notas=()):
    D.pon(",".join(f"#fz{k}" for k in range(7)), 0, opacity=1)
    if tachas: D.pon(",".join(f"#tx{k}" for k in tachas), 0, opacity=1)
    if notas: D.pon(",".join("#cd-" + n for n in notas), 0, opacity=1)


def fz(D, k, t, t2, z=1.5, tacha=None):
    x, y = POS[k]; toma(D, "cuaderno", t, t2, (x * .6 + 304, y * .6 + 216, z), None, 1.1)
    if tacha: D.sale(f"#tx{k}", tacha, .35); D.son("golpe", tacha + .1, .12)


def flap(D, k, t, vol=.55):
    ox, oy = ((640, 830), (880, 760), (1130, 880))[k]
    D.a(f"#az-t{k}", t - .42, .36, "sine.out", rotation=-17, svgOrigin=f"{ox} {oy}"); D.a(f"#az-t{k}", t - .06, .08, "power2.in", rotation=0, svgOrigin=f"{ox} {oy}"); D.son("golpe", t, vol)


def goteo(D, t, t2, paso=1.5, vol=.4):
    while t < t2 - paso:
        D.js.append(f'tl.fromTo("#gota1",{{opacity:0,scale:.3,y:-18,transformOrigin:"50% 0%"}},{{opacity:1,scale:1,y:0,duration:{paso*.5:.2f},ease:"sine.out",immediateRender:false}},{t:.3f}).to("#gota1",{{y:400,duration:.42,ease:"power2.in"}},{t+paso*.55:.3f}).set("#gota1",{{opacity:0}},{t+paso*.55+.43:.3f});')
        D.son("tic", t + paso * .55 + .4, vol); t += paso


def toca(D, t, x, y, hueco, vol=1):
    D.a("#moneda", t - .5, .4, "power1.inOut", x=x, y=y); D.a("#moneda-g", t - .16, .08, "power1.out", y=-46); D.a("#moneda-g", t - .07, .07, "power2.in", y=0); D.son("hueco" if hueco else "seco", t, (.75 if hueco else .55) * vol)
    D.js.append(f'tl.fromTo("#onda",{{opacity:.9,scale:.4,transformOrigin:"50% 50%"}},{{opacity:0,scale:{1.9 if hueco else 1.1},duration:{.9 if hueco else .4},ease:"power1.out",immediateRender:false}},{t:.3f});')


def crece(D, t, dur, s): D.js.append(f'tl.to("#sa-crece",{{scale:{s},svgOrigin:"0 104",duration:{dur},ease:"sine.inOut"}},{t:.3f});')


def golpecito(D, i, t):
    brazo(D, i, "bd", t - .35, -112, .28); brazo(D, i, "bd", t - .06, -84, .08); D.son("golpe", t, .5)


# ================================================================== 2 · Los pasos en el techo
def cap02(D, en, S):
    e = lambda i, f=None, m=0.0: en(2, i, f, m); fin = en(2, "fin")
    usa(D, "noche", "recuerdos", "azotea", "fachada", "sala", "cuaderno"); cuad(D)
    D.pon("#n-pen", 0, opacity=.62); D.pon("#n-cara", 0, opacity=.5); vidas(D, 0, e(10), "nlup", "nton", "nsof", "nnic")
    toma(D, "noche", 0, e(1), (760, 640, 1.05), (740, 640, 1.12)); toma(D, "noche", e(1), e(5), (700, 640, 1.2), (690, 560, 1.4), 2)
    for i in (2, 3, 4): D.son("golpe", e(i) - .3, .6)
    susto(D, e(2), e(8) - .5, "nlup", "nton", "nsof", "nnic"); tension(D, e(1) - .4, e(9))
    toma(D, "recuerdos", e(5), e(7), (960, 540, 1.0), (980, 580, 1.14)); a = e(6)
    for z in range(7): D.sale(f"#hu{z}", a - 1.6 + z * .72, .3); D.son("golpe", a - 1.6 + z * .72, .24)
    toma(D, "noche", e(7), e(8), (820, 700, 1.7), (860, 710, 1.9)); D.a("#nnic", e(7) + .1, .8, y="+=62"); D.a("#nnic", e(10) - 1.5, .1, y="-=62")
    toma(D, "noche", e(8), e(10), (520, 660, 1.6), (560, 660, 1.75)); brazo(D, "nlup", "bi", e(8, "pero Lupita") - .1, 70, .5); serio(D, e(9), "nlup", "nton")
    # de día: la azotea
    D.pon("#fa-fam", 0, opacity=1); D.pon("#flup,#fton", 0, opacity=0); D.pon("#fa-azo", 0, opacity=1); vidas(D, e(10), e(12), "fsof", "fnic", "fazt", "fazl")
    toma(D, "fachada", e(10), e(12), (840, 560, 1.05), (800, 560, 1.3)); brazo(D, "fnic", "bd", e(11, "mientras"), -140, .6)
    quien(D, "azotea", e(12) - 1, "ton lup"); vidas(D, e(12), e(25), "azt", "azl")
    b = e(13); toma(D, "azotea", e(12), b, (960, 600, .98), (960, 640, 1.05)); toma(D, "azotea", b, e(14), (800, 700, 1.3), (780, 720, 1.4))
    t = e(13, "Algunas"); k = 0
    while t < e(14) - .4: flap(D, k % 3, t, .2); t += .8; k += 1
    toma(D, "azotea", e(14), e(16), (760, 740, 1.45), (780, 740, 1.55)); flap(D, 1, e(15, "golpeó"), .6); susto(D, e(15, "golpeó"), e(17), "azt")
    quien(D, "azotea", e(16) - .3, ""); toma(D, "azotea", e(16), e(19), (800, 820, 2.0), (830, 810, 2.25), 1); quien(D, "azotea", e(19) + .3, "ton lup")
    for i, q in ((16, 0), (17, 1), (18, 0)): flap(D, q, e(i) - .2, .6)
    toma(D, "azotea", e(19), e(22), (760, 700, 1.25), (740, 700, 1.35)); flap(D, 2, e(20, "golpeando"), .4); alegre(D, e(21), "azt", "azl")
    toma(D, "azotea", e(22), e(24), (560, 900, 1.6), (500, 930, 2.1)); serio(D, e(22), "azt"); quien(D, "azotea", e(23) - .4, "")
    # tío Beto tenía media razón
    toma(D, "comida", e(24), e(25), (330, 600, 1.7), (320, 590, 1.85)); usa(D, "comida"); alegre(D, e(24), "ctob"); D.pon("#cu-par1", 0, opacity=1)
    quien(D, "sala", e(25) - 1, "ton lup sof nic"); vidas(D, e(25), e(32), "ston4", "slup4", "ssof4", "snic4"); D.pon("#sa-lint", 0, opacity=0)
    toma(D, "sala", e(25), e(27), (900, 600, 1.0), (940, 610, 1.08)); brazo(D, "ssof4", "bi", e(26), 100)
    toma(D, "sala", e(27), e(28), (1180, 690, 1.7), (1180, 330, 1.6), 2.2); toma(D, "sala", e(28), e(30), (820, 620, 1.35), (760, 620, 1.45)); serio(D, e(28), "ston4")
    D.pon("#sa-raya", 0, opacity=0); toma(D, "sala", e(30), e(31), (760, 610, 1.35), (1000, 640, 1.35), 1.5)
    toma(D, "azotea", e(31), e(32), (1000, 700, 1.05), (960, 740, 1.2)); 
    fz(D, 0, e(32), e(33), 1.6, e(32, "tachó")); toma(D, "cuaderno", e(33), e(35), (880, 900, 1.45), (860, 910, 1.6), 1.4); D.sale("#cd-n1", e(34) - .1, 1.0)
    toma(D, "azotea", e(35), e(36), (900, 800, 1.2), (880, 780, 1.35)); D.a("#az-nueva", e(35, "Por eso Toño"), 3, opacity=.0); quien(D, "azotea", e(35, "Por eso Toño"), "ton")
    quien(D, "sala", e(36) - 1, ""); D.a("#sa-osc", e(36) - .8, .1, opacity=.35); toma(D, "sala", e(36), fin, (1100, 660, 1.35), (1180, 700, 1.9)); D.sale("#sa-cara", e(36), 2.5); D.son("tic", e(37, "tic") - .1, .8); tension(D, e(36) - .5, fin - .3); D.cierra(fin)


# ================================================================== 3 · La puerta
def cap03(D, en, S):
    e = lambda i, f=None, m=0.0: en(3, i, f, m); fin = en(3, "fin")
    usa(D, "bano", "obra", "sala", "azotea", "casa", "coladera", "cuaderno", "evapora"); preparar(D, "casa"); base(D, "dia"); cuad(D, (0,), ("n1",))
    H = "1480 550"; D.pon("#bn-osc", 0, opacity=.34); quien(D, "bano", 0, "nic"); vida(D, "bnic", 0, e(11), .5)
    D.a("#bn-nic", 0, .05, x=-330); toma(D, "bano", 0, e(2), (760, 600, 1.0), (800, 610, 1.1)); brazo(D, "bnic", "bi", e(1, "Se lavó"), 40, .4); brazo(D, "bnic", "bi", e(1, "se miró"), 0, .4); D.a("#bn-nic", e(1, "y salió") - .4, 1.8, x=0)
    toma(D, "bano", e(2), e(5), (1160, 600, 1.25), (1180, 600, 1.45)); brazo(D, "bnic", "bd", e(3) - .4, -76, .5)

    def jala(t, g=1.2): D.a("#bn-hoja", t, .14, rotation=g, svgOrigin=H); D.a("#bn-hoja", t + .16, .2, rotation=0, svgOrigin=H); D.son("golpe", t + .1, .28)
    jala(e(4, "suavemente"), .7); toma(D, "bano", e(5), e(8), (1180, 600, 1.55), (1190, 610, 1.7), 1)
    brazo(D, "bnic", "bi", e(6), -60, .4); susto(D, e(5), e(11), "bnic"); [jala(e(6, "con las") + k * .45, 1.5) for k in range(3)]
    tension(D, e(3) - .3, e(10) + .5); D.sale("#bn-pies", e(8) - .3, 1.4); D.a("#bn-osc", e(8) - .3, 1.2, opacity=.5); toma(D, "bano", e(8), e(9), (1230, 760, 2.0), (1300, 830, 2.5), 2.4)
    toma(D, "bano", e(9), e(12), (1160, 600, 1.25), (1180, 600, 1.35), 1.0)
    p = e(10, "empujar"); D.pon("#bn-lup", 0, opacity=0); D.pon("#bn-lup", p - .5, opacity=1); D.va("#bn-pies", p - .4, .3); [jala(p + k * .4, 1.6) for k in range(2)]
    o = e(10, "liberar"); D.js.append(f'tl.to("#bn-hoja",{{scaleX:.16,svgOrigin:"{H}",duration:.7,ease:"power2.out"}},{o:.3f});'); D.a("#bn-osc", o, .8, opacity=.12); D.son("golpe", o, .5)
    D.a("#bn-nic", e(11), .8, x=110); brazo(D, "bnic", "bd", e(11), -30); brazo(D, "blup", "bi", e(11) + .3, 30); vida(D, "blup", p, e(13)); toma(D, "bano", e(12), e(13), (1200, 640, 1.6), (1210, 640, 1.75), 1); serio(D, e(12), "bnic", "blup")
    # el compadre y las grietas
    toma(D, "obra", e(13), e(15), (960, 600, 1.0), (960, 590, 1.12)); vidas(D, e(13), e(16), "obt", "obc"); brazo(D, "obt", "bd", e(13, "contó"), -60)
    brazo(D, "obt", "bd", e(14), 0); D.sale("#ob-puerta", e(15), .8); brazo(D, "obc", "bi", e(15), 70); toma(D, "obra", e(15), e(16), (980, 480, 1.15), (960, 420, 1.3)); serio(D, e(15), "obt", "obc")
    quien(D, "sala", e(16) - 1, "ton"); D.pon("#sa-lint", 0, opacity=0); D.pon("#sa-osc", e(16) - 1, opacity=.3); D.a("#sa-ton", e(16) - 1, .05, x=390); toma(D, "sala", e(16), e(18), (560, 560, 1.15), (500, 520, 1.35)); D.sale("#sa-fis", e(17, "con una lámpara"), .8)
    toma(D, "sala", e(18), e(19), (420, 440, 2.0), (470, 510, 2.5)); quien(D, "sala", e(18) - .3, "")
    quien(D, "azotea", e(19) - 1, "ing"); vida(D, "azi", e(19), e(21)); toma(D, "azotea", e(19), e(20, "También"), (1260, 640, 1.2), (1280, 640, 1.35)); toma(D, "azotea", e(20, "También"), e(21), (1480, 600, 1.35), (1540, 610, 1.6)); D.sale("#az-foco", e(20, "el soporte"), .7); brazo(D, "azi", "bd", e(20, "También"), -80)
    # la pista de la puerta
    D.js.append(f'tl.set("#bn-hoja",{{scaleX:1,svgOrigin:"{H}"}},{e(21)-1:.3f});'); D.pon("#bn-osc,#bn-lup", e(21) - 1, opacity=0); D.pon("#bn-nic", e(21) - 1, x=-120); brazo(D, "bnic", "bd", e(21) - 1, 0, .1); brazo(D, "bnic", "bi", e(21) - 1, 0, .1)
    toma(D, "bano", e(21), e(22), (1260, 580, 1.1), (1270, 600, 1.2)); jala(e(21, "atorándose")); quien(D, "bano", e(22) - .4, "nic sof"); D.a("#bn-sof", e(22) - 1.5, .05, x=70); vidas(D, e(22), e(31), "bnic", "bsof"); toma(D, "bano", e(22), e(24), (960, 600, 1.15), (1000, 610, 1.25)); brazo(D, "bsof", "bd", e(23), -35)
    u = e(24, "pero abajo"); quien(D, "bano", e(24, "la parte superior") - .2, ""); toma(D, "bano", e(24), u, (1280, 420, 1.4), (1300, 300, 1.55)); D.sale("#bn-libre", e(24, "la parte superior"), .6); D.va("#bn-libre", u, .5); toma(D, "bano", u, e(26), (1260, 780, 1.9), (1290, 810, 2.2), 1.3); D.sale("#bn-roce", u + .4, .6)
    D.va("#bn-roce", e(25), .5); D.sale("#bn-hinch", e(25) - .2, 1.2); toma(D, "bano", e(26), e(27), (1290, 760, 1.7), (1310, 740, 1.95)); D.sale("#bn-sube", e(26, "absorbe"), .8); D.a("#bn-sube", e(26, "absorbe"), 6, y=-70)
    toma(D, "bano", e(27), e(29), (1200, 600, 1.1), (1240, 640, 1.3)); quien(D, "bano", e(27), "nic sof"); toma(D, "bano", e(29), e(31), (900, 600, 1.3), (880, 580, 1.5)); serio(D, e(29), "bsof", "bnic")
    # la casa cortada: la misma pared
    D.sale("#c-sofi", e(31) - 1, .3); D.a("#c-sofi", e(31) - 1, .05, x=60); toma(D, "casa", e(31), e(33), (900, 760, 1.5), (860, 780, 1.9)); D.a("#c-sofi", e(31, "caminó"), 1.6, x=0); D.sale("#muro-luz", e(32), .9)
    toma(D, "casa", e(33), e(34), (700, 780, 2.1), (680, 780, 2.2), 1.2); D.sale("#r-bano", e(33), .5); toma(D, "casa", e(34), e(35), (930, 830, 2.4), (910, 860, 2.7), 1.2); D.sale("#r-sala", e(34), .5)
    toma(D, "casa", e(35), e(37), (860, 780, 1.75), (850, 780, 1.95), 1.2); D.sale("#c-nico", e(35) - .3, .4); toma(D, "casa", e(37), e(39), (840, 760, 1.5), (840, 780, 1.7)); rodea(D, "f-fuga", e(38), 3)
    # la coladera
    D.pon("#co-agua", 0, opacity=0); toma(D, "coladera", e(39), e(42), (1000, 560, 1.0), (1040, 620, 1.18))
    for k in range(5): D.js.append(f'tl.fromTo("#cg{k}",{{opacity:0}},{{opacity:1,duration:.8,immediateRender:false}},{e(39)+k*.5:.3f});'); D.a(f"#cg{k}", e(39) + k * .5, e(42) - e(39) - k * .5, "none", x=(-30, -20, 0, 0, 0)[k], y=(0, 0, -30, -50, -50)[k])
    D.sale("#co-r1", e(41, "tenía seco"), .6); D.va("#co-r1", e(42) - .3, .4); D.sale("#co-jarra", e(42) - .2, .5); D.sale("#co-agua", e(42) + .5, 1.2); D.va("#co-gas", e(42) + 1, 1); D.sale("#co-gas2,#co-r2", e(42) + 1.4, .7)
    # lo que todavía huele
    quien(D, "sala", e(43) - 1, "nic sof"); D.pon("#sa-osc,#sa-fis", e(43) - 1, opacity=0); toma(D, "sala", e(43), e(45), (1000, 660, 1.35), (1040, 680, 1.55)); vidas(D, e(43), fin, "snic4", "ssof4"); D.sale("#sa-olor", e(43) + 1, 1); D.a("#sa-olor", e(43) + 1, 7, y=-40); serio(D, e(43), "snic4", "ssof4")
    toma(D, "cuaderno", e(45), e(47), (930, 740, 1.4), (940, 750, 1.55), 1.2); D.sale("#cd-n2", e(46), .6); D.sale("#cd-n3", e(47) - .1, .5); quien(D, "sala", e(48) - 1, ""); D.pon("#sa-osc", e(48) - .8, opacity=.35)
    toma(D, "sala", e(48), fin, (1180, 640, 1.5), (1180, 690, 1.9)); D.pon("#sa-cara", e(48) - .8, opacity=.8); tension(D, e(47), fin - .3); D.cierra(fin)


# ================================================================== 4 · El fantasma que no se ve
def cap04(D, en, S):
    e = lambda i, f=None, m=0.0: en(4, i, f, m); fin = en(4, "fin")
    usa(D, "bano", "casa", "co", "fachada", "medico", "comida", "sala"); preparar(D, "casa"); base(D, "tarde", patio="cerrado"); D.pon("#flama", 0, opacity=1); D.pon("#sa-lint", 0, opacity=0)
    D.pon("#bn-osc", 0, opacity=.2); D.pon("#bn-vapor", 0, opacity=.7); D.pon("#bn-sil", 0, opacity=.8); toma(D, "bano", 0, e(1), (560, 560, 1.15), (420, 540, 1.4)); D.a("#bn-vapor", 0, 26, "none", x=90)
    D.va("#bn-sil", e(1) + .3, .8); quien(D, "bano", e(1) - .2, "sof"); vida(D, "bsof", 0, e(4), .4); toma(D, "bano", e(1), e(3), (640, 620, 1.45), (640, 600, 1.6)); D.sale("#bn-mareo", e(1, "mareo"), .6); serio(D, e(1), "bsof", "blu2"); brazo(D, "bsof", "bi", e(1, "dolor"), 150)
    D.a("#bsof-cuerpo", e(1, "mareo"), 1.4, rotation=3, svgOrigin="0 0"); D.a("#bsof-cuerpo", e(1, "mareo") + 1.4, 1.6, rotation=-3, svgOrigin="0 0")
    quien(D, "bano", e(3) - .3, "lu2"); D.va("#bn-mareo", e(3) - .3, .4); toma(D, "bano", e(3), e(5), (980, 560, 1.4), (1000, 540, 1.6)); vida(D, "blu2", e(3), e(5)); quien(D, "bano", e(5) - .2, ""); D.a("#bn-osc", e(5), 3, opacity=.45); toma(D, "bano", e(5), e(8), (760, 560, 1.0), (760, 540, 1.12)); tension(D, e(5) - .3, e(12))
    # el patio cerrado
    a = e(9); D.sale("#pat-ton", e(8) - .8, .4); vida(D, "pton", e(8), e(18)); toma(D, "casa", e(8), a, (260, 780, 1.7), (240, 780, 1.9)); serio(D, e(8), "pton")
    D.va("#p-tapa,#lamina,#pat-ton", a - .1, .6); D.sale("#p-abierto", a - .1, .6); toma(D, "casa", a, e(10), (260, 720, 1.5), (240, 740, 1.7)); q = a + 1.4
    D.sale("#lamina,#p-tapa", q, .9); D.va("#p-abierto", q, .9); D.sale("#c-abre", q, .5); D.va("#c-abre", e(9, "cerraron una abertura"), .8)
    D.sale("#pat-ton", e(10) - .3, .5); rodea(D, "f-cal", e(10, "el calentador"), 4); toma(D, "casa", e(10), e(12), (300, 740, 2.0), (320, 730, 2.4)); toma(D, "casa", e(12), e(14), (260, 760, 1.8), (260, 760, 1.95)); D.sale("#humo-queda", e(12, "funcionando"), 3)
    susto(D, e(14), e(18), "pton"); toma(D, "casa", e(14), e(16), (300, 760, 1.6), (430, 760, 1.45)); D.sale("#humo-bano", e(15, "gases"), 3)
    # qué es el monóxido
    toma(D, "co", e(16), e(18), (960, 540, 1.0), (960, 540, 1.1)); vida(D, "coper", e(16), e(18)); serio(D, e(16), "coper"); D.sale("#co-sc", e(16, "no tiene color"), .5); D.sale("#co-so", e(16, "ni olor"), .5); D.va("#co-sc,#co-so", e(17) - .4, .4)
    for i, f in enumerate(("dolor", "mareo", "náusea", "confusión", "somnolencia")): D.sale(f"#co-s{i}", e(17, f), .5)
    # afuera, todos juntos
    D.pon("#fa-fam", 0, opacity=1); vidas(D, e(18), e(21), "flup", "fton", "fsof", "fnic"); D.a("#fa-fam", e(18) - .5, 2.2, x=-60); toma(D, "fachada", e(18), e(20), (860, 700, 1.25), (900, 690, 1.45)); D.sale("#fa-911", e(19), .5); brazo(D, "fton", "bd", e(19), -140, .6); serio(D, e(18), "flup", "fton", "fsof", "fnic")
    toma(D, "fachada", e(20), e(21), (860, 640, 1.1), (860, 640, 1.02))
    D.pon("#pat-ton,#humo-queda,#humo-bano,#flama", e(21) - 1, opacity=0); D.sale("#c-pat-tec", e(21) - 1, .3); vida(D, "ctec", e(21), e(22)); toma(D, "casa", e(21), e(22), (270, 770, 1.8), (290, 720, 2.0)); brazo(D, "ctec", "bd", e(21, "revisó"), -95); D.sale("#chimenea", e(21, "y la salida"), .9); D.va("#p-tapa", e(21, "la ventilación"), 1.2); D.sale("#flama,#humo-sube", e(21, "hasta quedar"), 1)
    D.sale("#c-detec", e(22) - .2, .7); toma(D, "casa", e(22), e(23), (680, 720, 2.0), (700, 700, 2.2), 1.6)
    toma(D, "medico", e(23), e(24), (820, 600, 1.05), (700, 610, 1.3)); vidas(D, e(23), e(24), "mto", "mlu", "mso", "mni", "mdo"); alegre(D, e(23, "Los niños"), "mso", "mni"); serio(D, e(23), "mlu")
    D.pon("#c-pat-tec,#c-detec,#humo-sube", e(24), opacity=0); toma(D, "comida", e(24), e(25), (1640, 600, 1.6), (1660, 590, 1.8)); vida(D, "cque", e(24), e(25)); D.pon("#cu-osc", 0, opacity=.3)
    toma(D, "casa", e(25), e(27), (300, 760, 1.5), (320, 730, 2.1)); rodea(D, "f-cal", e(26), 3.2); toma(D, "casa", e(27), e(28), (1300, 640, .72), (1300, 640, .78), 2)
    for i, m in (("f-cal", 0), ("f-azo", .7), ("f-fuga", 1.4)): rodea(D, i, e(27, "Una casa") + m, 4)
    # la raya de lápiz
    quien(D, "sala", e(28) - 1, "ton lup sof nic"); vidas(D, e(28), fin, "ston4", "slup4", "ssof4", "snic4"); toma(D, "sala", e(28), e(30), (1040, 640, 1.2), (1120, 670, 1.5)); toma(D, "casa", e(30), e(31), (560, 800, 1.2), (640, 840, 1.4))
    D.pon("#charco", e(30) - 1, opacity=1); D.va("#charco", e(31) - .2, .5)
    quien(D, "sala", e(31) - 1, "sof"); D.a("#sa-sof", e(31) - 1, .05, x=170); toma(D, "sala", e(31), e(33), (1100, 660, 1.4), (1180, 680, 1.7)); brazo(D, "ssof4", "bd", e(31, "Sofi dibujó"), -85, .6); D.sale("#sa-raya", e(31, "con lápiz"), 2.5)
    toma(D, "sala", e(33), e(34), (1100, 650, 1.35), (1100, 650, 1.42)); quien(D, "sala", e(34) - .3, "nic"); D.a("#sa-nic", e(34) - .3, .5, x=20)
    toma(D, "sala", e(34), e(38), (960, 620, 1.2), (1000, 640, 1.35))
    for i in (35, 36, 37): D.a("#sa-noche", e(i) - .35, .25, opacity=1); D.a("#sa-osc", e(i) - .35, .25, opacity=.5); D.a("#sa-osc,#sa-noche", e(i) + .15, .35, opacity=0)
    quien(D, "sala", e(38), "nic sof ton lup"); D.a("#sa-sof", e(38) - .6, .05, x=0); crece(D, e(34), 9, 1.3); toma(D, "sala", e(38), e(40), (820, 620, 1.2), (900, 620, 1.3), 1); brazo(D, "snic4", "bd", e(39) - .2, -100, .3); susto(D, e(39), None, "snic4", "ssof4", "slup4", "ston4"); tension(D, e(38), fin - .3)
    crece(D, e(40), 6, 1.42); toma(D, "sala", e(40), e(41), (1180, 700, 1.7), (1200, 700, 2.1), 1.3); toma(D, "casa", e(41), e(42), (300, 880, 1.8), (300, 900, 1.9)); D.pon("#sa-osc", e(42) - .8, opacity=.3); D.pon("#sa-cara", e(42) - .8, opacity=.8); toma(D, "sala", e(42), fin, (1180, 690, 1.7), (1180, 690, 2.1)); D.cierra(fin)


# ================================================================== 5 · El frío y la luz
def cap05(D, en, S):
    e = lambda i, f=None, m=0.0: en(5, i, f, m); fin = en(5, "fin")
    usa(D, "comida", "sala", "evapora", "pared", "electrico", "cuaderno", "evaristo"); cuad(D, (0,), ("n1", "n2", "n3")); D.pon("#sa-lint", 0, opacity=0); D.pon("#sa-raya", 0, opacity=1); crece(D, 0, .05, 1.3)
    D.pon("#cu-noche", 0, opacity=1); D.pon("#cu-par1,#cu-par2,#cu-par3,#cu-cuchara", 0, opacity=0); D.pon("#cu-osc", 0, opacity=.12); vidas(D, 0, e(4), "cton2", "clup2", "csof", "cnic")
    toma(D, "comida", 0, e(4), (980, 600, 1.15), (980, 590, 1.35))
    for i, tt in ((0, e(0, "parpadeó")), (1, e(1)), (2, e(2))):
        D.a("#cu-osc", tt, .05, "none", opacity=.75); D.a("#cu-osc", tt + .14, .06, "none", opacity=.15); D.son("clic", tt, .18)
    D.a("#cu-osc", e(3, "se apagó"), .08, "none", opacity=.88); D.son("clic", e(3, "se apagó"), .3); susto(D, e(1), e(4), "cton2", "clup2", "csof", "cnic"); tension(D, e(1), e(8))
    D.pon("#sa-osc", 0, opacity=.4); D.pon("#sa-noche,#sa-cara", 0, opacity=1); quien(D, "sala", 0, "ton"); toma(D, "sala", e(4), e(5), (1160, 690, 1.6), (1180, 710, 2.2)); D.a("#sa-cara", e(4), 3.5, x=8, y=-6, rotation=5, transformOrigin="50% 50%")
    quien(D, "sala", e(5) - .3, "ton lup"); D.a("#sa-lup", e(5), 1.6, x=230); toma(D, "sala", e(5), e(8), (980, 640, 1.3), (1080, 640, 1.45)); vidas(D, e(5), e(8), "slup4", "ston4"); D.sale("#sa-frio", e(7), 1.0); D.a("#sa-frio", e(7), 6, x=-70); serio(D, e(6), "slup4")
    D.pon("#cu-par2", e(8) - 1, opacity=1); D.pon("#cu-noche", e(8) - 1, opacity=0); D.pon("#cu-osc", e(8) - 1, opacity=.45); toma(D, "comida", e(8), e(9), (1700, 590, 1.8), (1720, 580, 2.0)); susto(D, e(8), e(12), "cque")
    quien(D, "sala", e(9) - 1, "sof nic"); D.pon("#sa-noche,#sa-frio,#sa-cara", e(9) - 1, opacity=0); D.pon("#sa-osc", e(9) - 1, opacity=.0); vidas(D, e(9), e(15), "ssof4", "snic4"); toma(D, "sala", e(9), e(11), (840, 650, 1.6), (840, 650, 1.75)); D.sale("#sa-vaso", e(10), .4); brazo(D, "ssof4", "bd", e(10, "mojó"), -50); D.va("#sa-vaso", e(10, "mojó") + .8, .4)
    toma(D, "sala", e(11), e(15), (860, 640, 1.8), (890, 640, 1.95)); serio(D, e(12), "snic4")
    m = e(15, "Por eso sentimos"); toma(D, "evapora", e(15), e(16), (860, 540, 1.0), (900, 540, 1.14)); D.sale("#ev-sube", e(15, "utiliza calor") - .3, .9); D.a("#ev-sube", e(15), 9, y=-26); D.a("#ev-gotas", m, 5, opacity=.25)
    x = 2200; D.pon("#ev-hum", 0, opacity=.9); D.corte(e(16) - .5, 960 + x, 540, 1.0); D.js.append(f'tl.to("#negro",{{opacity:1,duration:.25}},{e(16)-.78:.3f});tl.to("#negro",{{opacity:0,duration:.5}},{e(16)-.48:.3f});'); D.cam(e(16) - .45, e(17) - e(16) + .3, 1000 + x, 560, 1.12); D.sale("#ev-aire", e(16) + .4, 1)
    toma(D, "sala", e(17), e(20), (1080, 660, 1.3), (1160, 690, 1.6)); D.a("#sa-sof", e(17) - 1, .05, x=-20)
    D.sale("#sa-sal", e(21) - .6, 1.4); toma(D, "sala", e(20), e(21), (1080, 660, 1.4), (1120, 660, 1.6)); quien(D, "sala", e(21) - .4, ""); quien(D, "sala", e(24) - 1, "sof nic"); toma(D, "sala", e(21), e(23), (1180, 660, 2.2), (1190, 650, 2.6), 1.6)
    D.va("#ev-aire", e(22), .1); D.ver("evapora", e(23) - .5, 1.0); D.corte(e(23) - .52, 1100 + x, 560, 1.05); D.cam(e(23) - .5, e(24) - e(23) + .3, 1180 + x, 600, 1.25); D.sale("#ev-pasa", e(23, "el agua había"), .9); D.sale("#ev-sal", e(23, "y dejado"), 1.2); D.sale("#ev-aire", e(23, "al evaporarse"), .8)
    toma(D, "sala", e(24), e(26), (1120, 670, 1.4), (1120, 660, 1.5))
    # la luz
    D.pon("#cable-ext", 0, opacity=1); D.pon("#mano-r,#g-mancha2", 0, opacity=0); D.pon("#pr-ton", 0, opacity=0); fz(D, 2, e(26), e(27), 1.7)
    toma(D, "pared", e(27), e(28), (1330, 640, 1.25), (1440, 720, 1.6)); D.sale("#calor", e(27, "había sentido"), 1.2); toma(D, "pared", e(28), e(29), (1300, 760, 1.3), (900, 790, 1.2), 2); D.sale("#calefactor", e(28, "y un calefactor") - .5, .8)
    D.ver("electrico", e(29) - .5, 1.2); D.corte(e(29) - .52, 960 + x, 540, 1.0); D.cam(e(29) - .45, e(31) - e(29) + .2, 1040 + x, 540, 1.15); D.sale("#e-grande", e(29, "una pastilla"), .8)
    D.js.append(f'tl.to("#negro",{{opacity:1,duration:.22}},{e(31)-.5:.3f});tl.to("#negro",{{opacity:0,duration:.5}},{e(31)-.2:.3f});'); D.corte(e(31) - .22, 960, 540, 1.0); D.cam(e(31) - .2, e(32) - e(31) - .2, 960, 640, 1.2); D.a("#e-f1,#e-f2", e(31) - .5, 9, "none", x=700); D.sale("#e-rojo", e(31, "se calienten"), 2)
    toma(D, "pared", e(32), e(34), (1200, 600, 1.05), (1300, 620, 1.25)); D.sale("#pr-ele", e(32, "Un electricista") - .3, .7); vida(D, "wele", e(32), e(34)); D.a("#pr-ele", e(32) - 1, .05, x=0); brazo(D, "wele", "bd", e(32, "revisó"), -50); D.va("#calor,#calefactor,#cable-ext", e(32, "y corrigió"), 1); alegre(D, e(33), "wele")
    fz(D, 2, e(34), e(35), 1.6, e(34, "tachó")); toma(D, "cuaderno", e(35), e(36), (880, 585, .9), (880, 585, .95), 1.4)
    toma(D, "cuaderno", e(36), e(41), (760, 520, 1.12), (760, 600, 1.16)); D.sale("#tx1", e(37), .35); D.sale("#tx5", e(39), .35); [D.son("golpe", e(i) + .1, .1) for i in (37, 39)]
    toma(D, "cuaderno", e(41), e(42), (900, 680, 1.4), (900, 680, 1.55), 1.3); toma(D, "sala", e(42), e(44), (1120, 660, 1.4), (1160, 680, 1.65))
    quien(D, "sala", e(42) - 1, ""); quien(D, "sala", e(44) - .3, "nic lup ton"); D.a("#sa-lup", e(44) - 1, .05, x=0); D.a("#sa-osc", e(44), 1.5, opacity=.4); toma(D, "sala", e(44), e(47), (800, 640, 1.25), (840, 640, 1.36)); serio(D, e(44), "snic4", "ston4"); tension(D, e(44), fin - .3)
    toma(D, "comida", e(47), e(48), (1540, 600, 1.7), (1540, 600, 1.8)); D.pon("#cu-osc", e(47) - 1, opacity=.35)
    toma(D, "evaristo", e(48), fin, (960, 600, 1.0), (1060, 640, 1.3)); vida(D, "eva", e(48), fin)
    for k, i in enumerate(("ev-am", "ev-az", "ev-ve")): a = e(48) + .6 + k * 1.3; D.sale("#" + i, a, .7); brazo(D, "eva", "bd", a - .3, -88, .45); brazo(D, "eva", "bd", a + .3, -58, .5)
    D.sale("#ev-sale", e(49, "seguramente"), 2.5); D.cierra(fin)


# ================================================================== 6 · Los colores de don Evaristo
def cap06(D, en, S):
    e = lambda i, f=None, m=0.0: en(6, i, f, m); fin = en(6, "fin")
    usa(D, "sala", "capas", "evaristo", "suenos", "piso", "loseta", "pistas", "casa", "fachada"); preparar(D, "casa"); base(D, "dia"); D.pon("#sa-lint", 0, opacity=0); D.pon("#sa-raya", 0, opacity=1); D.pon("#sa-sal", 0, opacity=.8); crece(D, 0, .05, 1.35)
    quien(D, "sala", 0, "ton lup"); vidas(D, 0, e(1), "ston4", "slup4"); D.a("#sa-ton", 0, .05, x=640); D.a("#sa-lup", 0, .05, x=60); toma(D, "sala", 0, e(1), (1000, 640, 1.2), (1100, 660, 1.5))
    toma(D, "capas", e(1), e(7), (960, 540, 1.0), (960, 550, 1.18)); D.sale("#cp-esp", e(1), .5); D.js.append(f'tl.set("#cp-esp",{{x:1500,y:300}},0);')
    for k, (i, f, c) in enumerate(((2, "un beige", "beige"), (4, "un verde", "verde"), (5, "un azul", "azul"), (6, "un amarillo", "amar"), (6, "un rosa", "rosa"))):
        t = e(i, f); D.a("#cp-esp", t - .7, .45, x=1300 - k * 60, y=420 + k * 20); D.a("#cp-esp", t - .2, .5, x=1080 - k * 30, y=560); D.js.append(f'tl.fromTo("#cp-{c}",{{opacity:0,scale:.7,svgOrigin:"960 560"}},{{opacity:1,scale:1,svgOrigin:"960 560",duration:.7,ease:"power2.out",immediateRender:false}},{t-.1:.3f});'); D.son("seco", t, .16)
    D.va("#cp-esp", e(7) - .3, .5); toma(D, "capas", e(7), e(10), (960, 540, 1.0), (960, 550, 1.12)); D.sale("#cp-n", e(8), .5)
    toma(D, "sala", e(10), e(13), (820, 620, 1.35), (800, 620, 1.5)); vidas(D, e(10), e(19), "ston4", "slup4"); serio(D, e(10), "slup4", "ston4"); D.a("#sa-ton", e(10) - 1, .05, x=500)
    toma(D, "evaristo", e(13), e(15), (960, 600, 1.05), (900, 600, 1.4)); vida(D, "eva", e(13), e(15)); D.sale("#ev-am", e(14, "La había cubierto"), .8); D.sale("#ev-az", e(14, "una y otra"), .8); D.sale("#ev-sale", e(14, "hasta que"), 1.6); serio(D, e(13), "eva")
    toma(D, "sala", e(15), e(17), (860, 620, 1.2), (740, 660, 1.5)); D.a("#sa-lup", e(16), 1.0, y=70); toma(D, "sala", e(17), e(19), (700, 620, 1.6), (720, 610, 1.75)); brazo(D, "ston4", "bi", e(18), 60)
    D.pon("#su-piso,#su-cocina,#su-mural,#su-tienda", 0, opacity=1); toma(D, "suenos", e(19), e(20), (960, 560, 1.0), (960, 560, 1.1)); D.a("#su-piso,#su-cocina,#su-mural,#su-tienda", e(19, "No para gastar"), 3.0, opacity=.12); serio(D, e(19, "No para"), "slup", "ston", "ssof", "snic")
    # la moneda
    D.pon("#moneda", 0, x=300, y=620); D.sale("#moneda", e(20, "una moneda"), .15); D.a("#moneda", e(20, "se le cayó"), .5, "power2.in", x=420, y=980); D.son("seco", e(20, "se le cayó") + .5, .5)
    toma(D, "piso", e(20), e(23), (960, 640, 1.0), (960, 520, 1.2)); D.a("#moneda", e(21), 2.2, "power1.out", x=960, y=400); D.son("seco", e(21) + 2.1, .3)
    toma(D, "piso", e(23), e(25), (960, 760, 1.25), (960, 760, 1.35)); toca(D, e(24) - .25, 960, 900, 0); toma(D, "piso", e(25), e(30), (960, 500, 1.35), (960, 440, 1.6)); toca(D, e(27) - .3, 960, 385, 1)
    toca(D, e(31) - .3, 750, 385, 1); toca(D, e(32) + .7, 1170, 385, 1); D.sale("#ps-hueco", e(33) - .2, 1.4); toma(D, "piso", e(30), e(34), (960, 480, 1.3), (960, 460, 1.2)); toca(D, e(33) + .3, 540, 385, 1, .6); toca(D, e(33) + 1.0, 1380, 385, 1, .6)
    toma(D, "loseta", e(34), e(37), (900, 600, 1.0), (980, 620, 1.2)); D.sale("#lo-r1", e(34) + .6, .6); D.sale("#lo-r2", e(34, "pero sí podía"), .7); D.sale("#lo-hum", e(35), 2)
    quien(D, "sala", e(37) - 1, ""); toma(D, "sala", e(37), e(38), (1150, 760, 1.4), (1160, 780, 1.6)); D.a("#sa-lup", e(37) - 1, .05, y=0)
    # las pistas juntas
    toma(D, "pistas", e(38), e(40), (960, 420, 1.12), (960, 640, 1.18), 2.5)
    for k, f in enumerate(("Moja", "Hincha", "Enfría", "Deja", "Puede", "Huele", "Y sigue")): D.sale(f"#pi{k}", e(39, f), .5)
    quien(D, "sala", e(40) - 1, "sof ton lup"); D.a("#sa-ton", e(40) - 1, .05, x=0); brazo(D, "ston4", "bi", e(40) - 1, 0, .1); D.a("#sa-lup", e(40) - 1, .05, x=0); D.a("#sa-sof", e(40) - 1, .05, x=100); vidas(D, e(40), fin, "ssof4", "slup4", "ston4", "snic4"); toma(D, "sala", e(40), e(41), (680, 620, 1.35), (700, 620, 1.4), 1)
    toma(D, "casa", e(41), e(42), (900, 760, 1.2), (860, 780, 1.4)); D.sale("#muro-luz", e(41) - .1, .5); D.sale("#r-bano,#r-sala", e(41), .5)
    toma(D, "sala", e(42), e(44), (500, 600, 1.5), (500, 600, 1.65)); toma(D, "sala", e(44), e(46), (860, 610, 1.6), (870, 600, 1.85), 1); alegre(D, e(45), "ssof4"); brazo(D, "ssof4", "bd", e(45) - .1, -120, .3)
    D.sale("#ruta-casa", e(45) + .2, .6)
    quien(D, "sala", e(46) - .3, "sof ton lup nic"); D.a("#sa-osc", e(46), 2, opacity=.42); D.a("#sa-sof", e(46) - .3, .5, x=-10); brazo(D, "ssof4", "bd", e(46) - .3, 0, .4); D.a("#sa-nic", e(46) - 1, .05, x=0); toma(D, "sala", e(46), e(49), (1000, 650, 1.25), (1180, 690, 1.9)); D.son("tic", e(48) - .55, 1.0); susto(D, e(48), None, "snic4", "slup4", "ston4", "ssof4"); tension(D, e(46), fin - .3)
    toma(D, "casa", e(49), fin, (1300, 640, .8), (1000, 760, 1.2), 2); corre(D, "ruta-casa", e(49) - .5, fin); D.cierra(fin)


# ================================================================== 7 · La noche de la trampa
COLA = {10: 16.0}


def cap07(D, en, S):
    e = lambda i, f=None, m=0.0: en(7, i, f, m); fin = en(7, "fin")
    usa(D, "llamada", "evapora", "casa", "tanque", "sala", "noche", "azotea"); preparar(D, "casa"); base(D, "dia"); D.pon("#sa-lint", 0, opacity=0); D.pon("#sa-raya", 0, opacity=1); D.pon("#sa-sal", 0, opacity=.8); crece(D, 0, .05, 1.35)
    for i in ("lton", "lchu"): brazo(D, i, "bd", 0, -152, .05)
    vidas(D, 0, e(4), "lton", "lchu"); toma(D, "llamada", 0, e(2), (960, 540, 1.0), (900, 540, 1.06)); toma(D, "llamada", e(2), e(4), (1100, 540, 1.12), (1180, 540, 1.2)); brazo(D, "lchu", "bi", e(3, "no vamos"), 70, .5); brazo(D, "lchu", "bi", e(3, "Primero"), 0, .6)
    x = 2200; D.pon("#ev-hum", 0, opacity=0); D.ver("evapora", e(4) - .5, 1.0); D.corte(e(4) - .52, 960 + x, 540, 1.0); D.cam(e(4) - .5, e(5) - e(4) + .4, 1060 + x, 580, 1.12); D.sale("#ev-hum", e(4, "se absorbe") - 3, 4); D.sale("#ev-aire", e(4, "o se evapora"), 1)
    toma(D, "casa", e(5), e(7), (1700, 600, .72), (1700, 600, .8)); D.sale("#ruta-calle", e(6) - .1, .8); corre(D, "ruta-calle", e(6), e(8)); rodea(D, "f-tin", e(6, "un tinaco"), 2.5); D.sale("#ruta-casa", e(6, "desde donde"), .8); corre(D, "ruta-casa", e(6, "desde donde"), e(8))
    # la prueba
    D.pon("#tq-dia", 0, opacity=1); D.pon("#tq-agua", 0, y=90); D.a("#tq-agua", e(8), 4, y=0); toma(D, "tanque", e(7), e(9), (980, 520, 1.0), (1040, 480, 1.12)); D.js.append(f'tl.to("#tq-llave",{{rotation:90,svgOrigin:"1470 300",duration:1.0,ease:"power1.inOut"}},{e(8,"cerrar"):.3f});')
    toma(D, "casa", e(9), e(11), (900, 740, 1.0), (760, 780, 1.3)); rodea(D, "f-san", e(9, "el sanitario"), 4); D.va("#ruta-calle,#ruta-casa", e(9) - .6, .1); toma
    D.pon("#sa-osc", 0, opacity=0); quien(D, "sala", e(11) - 1, "ton lup sof nic"); vidas(D, e(11), e(18), "ston4", "slup4", "ssof4", "snic4"); toma(D, "sala", e(11), e(12), (900, 610, 1.0), (900, 610, 1.08), 1.2)
    D.va("#tq-dia", e(12), .1) if False else None
    toma(D, "tanque", e(12), e(13), (900, 460, 1.3), (800, 440, 1.7)); D.sale("#tq-cinta", e(12, "con una cinta") - .3, .7)
    toma(D, "sala", e(13), e(16), (800, 620, 1.4), (820, 620, 1.55), 1.2); brazo(D, "ssof4", "bi", e(13), 60, .5); brazo(D, "ssof4", "bi", e(14), 0, .5); D.a("#sa-osc", e(13), 8, opacity=.22)
    D.pon("#cielo-dia", e(16) - 1, opacity=0); D.pon("#cielo-tarde", e(16) - 1, opacity=1); toma(D, "casa", e(16), e(18), (1500, 640, .8), (1100, 700, .95)); rodea(D, "f-san", e(17), 4); D.sale("#muro-luz", e(16), .1); D.va("#muro-luz", e(16), .1)
    # la noche
    D.pon("#n-pen", 0, opacity=.66); D.pon("#n-reloj,#n-fam", 0, opacity=1); D.pon("#n-cara", 0, opacity=.7); D.pon("#n-luz", 0, x=1040, y=900); vidas(D, e(18), e(48), "nlup", "nton", "nsof", "nnic")
    hora = lambda t, h, dur=.7: (D.a("#n-hora", t, dur, rotation=h * 30, svgOrigin="960 300"), D.a("#n-min", t, dur, rotation=(h - 11) * 360, svgOrigin="960 300"))
    hora(0, 11, .05); tension(D, e(18), e(44) + 1); toma(D, "noche", e(18), e(20), (900, 640, 1.02), (900, 640, 1.08)); toma(D, "noche", e(20), e(21), (1000, 640, 1.15), (1000, 600, 1.2), 1)
    toma(D, "noche", e(21), e(23), (960, 330, 1.9), (960, 330, 2.1), 1.2); hora(e(22) - .4, 12); D.son("clic", e(21), .2); D.son("clic", e(22), .2)
    D.pon("#az-noche", 0, opacity=1); D.pon("#az-osc", 0, opacity=.42); toma(D, "azotea", e(23), e(26), (900, 700, 1.15), (880, 760, 1.35)); flap(D, 0, e(24) - .25, .5); flap(D, 2, e(25) - .25, .5)
    toma(D, "noche", e(26), e(28), (700, 700, 1.4), (720, 710, 1.6)); D.a("#nnic", e(27), 1.2, x="-=50"); alegre(D, e(27) + 1, "nlup"); serio(D, e(26), "nnic")
    toma(D, "noche", e(28), e(29), (960, 330, 2.0), (960, 330, 2.1), .7); hora(e(28) - .3, 13); D.son("clic", e(28), .2); toma(D, "noche", e(29), e(32), (1000, 640, 1.0), (1180, 680, 1.35), 1.5)
    toma(D, "noche", e(32), e(35), (1400, 715, 2.0), (1420, 722, 2.6), 1.6); [D.son("tic", e(i) - .5, 1.0) for i in (32, 33, 34)]
    toma(D, "noche", e(35), e(37), (470, 700, 1.7), (450, 690, 1.9), 1.2); susto(D, e(35), e(44), "nlup", "nton", "nsof")
    n = e(37); D.a("#n-luz", n + .3, .2, opacity=1); D.a("#n-pen", n + .3, .2, opacity=0); D.son("clic", n + .3, .3); brazo(D, "nnic", "bd", n - .3, -70, .5); toma(D, "noche", n, e(38), (900, 680, 1.15), (920, 680, 1.2), 1)
    n = e(38); D.a("#n-nic1", n - .1, .5, opacity=0); D.a("#n-nic2", n + .1, .6, opacity=1); D.a("#n-nic2", n + .2, 3.4, x=80); luz(D, n, 1370, 720, 3); serio(D, 0, "nnib"); toma(D, "noche", n, e(40), (1220, 710, 1.45), (1290, 720, 1.9), 2.6); vida(D, "nnib", n, e(48)); brazo(D, "nnib", "bd", n + .4, -30, .8)
    D.son("tic", e(39) + 1.0, .7); D.son("tic", e(39) + 2.4, .7); toma(D, "noche", e(40), e(42), (1160, 700, 1.7), (1140, 700, 1.8), 1.2); toma(D, "noche", e(42), e(43), (760, 690, 1.6), (770, 690, 1.65), .8); toma(D, "noche", e(43), e(45), (1240, 710, 1.9), (1260, 715, 2.15), 1); alegre(D, e(44), "nnib"); D.son("tic", e(44, "goteando") + .9, .7)
    toma(D, "noche", e(45), e(48), (980, 660, 1.0), (1000, 660, 1.08), 1.6)
    # amanece
    D.pon("#tq-dia", e(11), opacity=1); D.pon("#tq-agua", e(48) - 1, y=38); toma(D, "tanque", e(48), e(50), (960, 500, 1.1), (860, 440, 1.8)); D.sale("#tq-dedo", e(49), .6); toma(D, "tanque", e(50), e(51), (960, 460, 1.4), (960, 460, 1.55))
    quien(D, "sala", e(51) - 1, "ton lup sof nic"); D.pon("#tq-agua", e(51) + .1, y=0) if False else None
    D.pon("#sa-osc", e(51) - 1, opacity=0); toma(D, "sala", e(51), e(52), (760, 610, 1.15), (760, 610, 1.25)); toma(D, "tanque", e(52), e(53), (880, 460, 1.6), (860, 450, 1.8), 1); D.a("#tq-agua", e(52), 1.0, y=62); serio(D, e(52), "ston4", "slup4")
    toma(D, "sala", e(53), e(55), (620, 620, 1.4), (620, 620, 1.55), 1); D.pon("#cielo-tarde", e(55) - 1, opacity=0); D.pon("#cielo-dia", e(55) - 1, opacity=1); D.pon("#ruta-casa", e(55) - 1, opacity=1); toma(D, "casa", e(55), e(58), (1700, 600, .75), (1500, 640, .86)); corre(D, "ruta-casa", e(55), e(58))
    for i, f in (("f-tin", "del tinaco"), ("f-azo", "de distribución"), ("f-san", "una válvula"), ("f-coc", "alguna otra")): rodea(D, i, e(56, f), 3)
    quien(D, "sala", e(58) - 1, ""); D.pon("#sa-osc", e(58) - 1, opacity=.4); D.pon("#sa-cara", e(58) - 1, opacity=.9); toma(D, "sala", e(58), fin, (1180, 690, 1.6), (1180, 700, 2.1)); D.son("tic", fin - 1.4, .7); D.cierra(fin)


# ================================================================== 8 · Adentro de la pared
def cap08(D, en, S):
    e = lambda i, f=None, m=0.0: en(8, i, f, m); fin = en(8, "fin")
    usa(D, "sala", "casa", "llave", "capas", "ojo", "dentro", "evapora", "bano", "piso"); preparar(D, "casa"); base(D, "dia"); D.pon("#sa-lint", 0, opacity=0); D.pon("#sa-raya", 0, opacity=1); D.pon("#sa-sal", 0, opacity=.8); crece(D, 0, .05, 1.35)
    quien(D, "sala", 0, "ton chu"); D.pon("#sa-apar", 0, opacity=0); vidas(D, 0, e(12), "schu", "ston4"); toma(D, "sala", 0, e(1), (960, 600, 1.0), (1000, 600, 1.08)); D.sale("#sa-apar", e(1, "un equipo"), .5); toma(D, "sala", e(1), e(2), (1420, 620, 1.35), (1500, 640, 1.6)); brazo(D, "schu", "bd", e(1) + 1, -50)
    D.sale("#ban-plo", e(2) - .8, .4); vida(D, "bplo", e(2), e(4)); toma(D, "casa", e(2), e(4), (760, 760, 1.5), (740, 770, 1.7)); toma(D, "casa", e(4), e(7), (900, 760, 1.25), (1000, 760, 1.35)); D.va("#ban-plo", e(5), .6); D.pon("#coc-ton", 0, opacity=0)
    # la pared
    D.a("#sa-chu", e(7) - 1, .05, x=-180); brazo(D, "schu", "bi", e(7) - .8, 62, .1); brazo(D, "schu", "bd", e(7) - .9, 0, .1); quien(D, "sala", e(7) - 1, "chu"); toma(D, "sala", e(7), e(12), (1250, 630, 1.35), (1260, 630, 1.7)); serio(D, e(8), "schu"); D.son("tic", e(9) + .5, .5); D.a("#sa-chu", e(10), 1.2, x=-215); D.son("tic", e(11) + .6, .6)
    quien(D, "sala", e(12) - .4, "chu nic"); D.a("#sa-nic", e(12) - 1, .05, x=-60); vida(D, "snic4", e(12), e(26)); toma(D, "sala", e(12), e(14), (1080, 630, 1.25), (1080, 630, 1.4), 1.2); brazo(D, "snic4", "bd", e(12, "señaló"), -104, .4)
    toma(D, "sala", e(14), e(17), (1140, 620, 1.55), (1130, 620, 1.65), 1); alegre(D, e(16), "snic4"); toma(D, "sala", e(17), e(20), (1200, 630, 1.7), (1200, 610, 1.95)); D.son("tic", e(18) + .5, .8); alegre(D, e(19), "schu")
    D.sale("#sa-cruz", e(20) + .4, .6); toma(D, "sala", e(20), e(22), (1180, 600, 2.1), (1180, 600, 2.3), 1)
    toma(D, "llave", e(22), e(23), (960, 560, 1.0), (960, 560, 1.12)); corre(D, "ll-corre", e(22) - .5, e(22, "cerró") + 1.0); D.js.append(f'tl.to("#ll-mango",{{rotation:90,svgOrigin:"960 387",scaleX:.6,duration:1.2,ease:"power1.inOut"}},{e(22,"cerró"):.3f});'); D.va("#ll-corre", e(22, "cerró") + .8, .5); D.sale("#ll-r", e(22, "cerró") + 1.4, .6)
    quien(D, "sala", e(23) - 1, "ton lup sof nic chu"); D.a("#sa-chu", e(23) - 1, .05, x=0); brazo(D, "schu", "bi", e(23) - 1, 0, .1); brazo(D, "snic4", "bd", e(23) - 1, 0, .1); toma(D, "sala", e(23), e(25), (900, 600, 1.0), (880, 600, 1.06), 1.2); D.a("#sa-ton,#sa-sof,#sa-nic,#sa-lup", e(24), 1.6, x=-110)
    # capa por capa
    D.pon("#cp-osc", 0, opacity=.12); toma(D, "capas", e(25), e(34), (960, 540, 1.0), (960, 550, 1.3), 2)
    def cae(k, t, c=None, vol=.5):
        D.son("golpe", t, vol)
        D.js.append(f'tl.set("#ch{k}",{{x:{900+k*50},y:{420+k*40},opacity:1}},{t:.3f});tl.to("#ch{k}",{{y:1300,rotation:{120-k*50},duration:.9,ease:"power2.in"}},{t+.05:.3f});tl.set("#ch{k}",{{opacity:0}},{t+1:.3f});')
        for q in c or (): D.js.append(f'tl.fromTo("#cp-{q}",{{opacity:0,scale:.75,svgOrigin:"960 560"}},{{opacity:1,scale:1,svgOrigin:"960 560",duration:.45,ease:"power2.out",immediateRender:false}},{t:.3f});')
    cae(0, e(26), None); cae(1, e(27), ("beige",), .35); D.js.append(f'tl.fromTo("#cp-verde",{{opacity:0,scale:.75,svgOrigin:"960 560"}},{{opacity:1,scale:1,svgOrigin:"960 560",duration:.5,immediateRender:false}},{e(28)-.1:.3f});')
    cae(2, e(29), None); cae(3, e(31) - .1, ("azul",), .3); cae(4, e(32) - .1, ("amar",), .3); D.js.append(f'tl.fromTo("#cp-rosa",{{opacity:0,scale:.75,svgOrigin:"960 560"}},{{opacity:1,scale:1,svgOrigin:"960 560",duration:.5,immediateRender:false}},{e(33)-.1:.3f});')
    toma(D, "capas", e(34), e(36), (960, 550, 1.15), (960, 560, 1.35), 2); D.son("golpe", e(35), .5); D.js.append(f'tl.fromTo("#cp-hueco",{{opacity:0,scale:.5,svgOrigin:"960 560"}},{{opacity:1,scale:1,svgOrigin:"960 560",duration:.7,ease:"power2.out",immediateRender:false}},{e(35,"quedó"):.3f});')
    tension(D, e(36) - .4, e(50)); D.a("#cp-osc", e(36), 2.5, opacity=.5); toma(D, "capas", e(36), e(39), (960, 560, 1.4), (960, 565, 2.0), 2); D.sale("#cp-aire", e(38), 1.2); D.a("#cp-aire", e(38), 7, x=90); D.va("#cp-aire", e(39) - .8, .8)
    quien(D, "sala", e(39) - 1, "ton lup sof nic"); D.pon("#sa-hueco", e(39) - 1, opacity=1); D.pon("#sa-cruz,#sa-raya", e(39) - 1, opacity=0); D.pon("#sa-osc", e(39) - 1, opacity=.42); D.pon("#sa-lint", e(39) - 1, opacity=1); susto(D, e(39), None, "ston4", "slup4", "ssof4", "snic4"); toma(D, "sala", e(39), e(41), (740, 620, 1.25), (800, 620, 1.35), 1); brazo(D, "snic4", "bd", e(40), -95, .6)
    # el ojo
    D.pon("#oj-ojo", 0, opacity=0); toma(D, "ojo", e(41), e(46), (960, 540, 1.0), (960, 540, 1.8), 2); D.sale("#oj-ojo", e(41, "algo brilló"), .8)
    g1 = e(46); D.a("#oj-ojo", g1, 1.6, scale=1.5, transformOrigin="50% 50%"); D.js.append(f'tl.fromTo("#oj-gota",{{opacity:0,scale:.35,transformOrigin:"50% 40%"}},{{opacity:1,scale:.8,duration:1.8,ease:"sine.inOut",immediateRender:false}},{g1+.5:.3f});'); D.va("#oj-ojo", g1 + 1.2, .6)
    [D.a("#oj-gota", e(47) + z * .12, .1, x=(6 if z % 2 else -6)) for z in range(9)]; c = e(49) - .6; D.a("#oj-gota", c, .5, "power2.in", y=900); D.son("tic", c + .45, 1.0)
    toma(D, "ojo", e(46), e(50), (960, 540, 1.6), (960, 540, 1.7), 1)
    # era una gota
    toma(D, "dentro", e(50), e(54), (1000, 580, 1.7), (980, 570, 1.35)); goteo(D, e(50) + .6, e(53, "El agua ya"), 2.0, .5); goteo(D, e(53, "El agua ya") + .4, e(57), 3.2, .35)
    toma(D, "dentro", e(54), e(57), (970, 540, 1.6), (970, 530, 1.9)); toma(D, "dentro", e(57), e(63), (960, 550, 1.0), (980, 570, 1.25), 2); goteo(D, e(57) + .2, e(63), 1.7, .45); toma(D, "dentro", e(63), e(65), (970, 520, 1.7), (970, 520, 2.0), 1.4)
    # todo estaba conectado
    x = 2200; D.pon("#ev-hum", 0, opacity=0); D.ver("evapora", e(65) - .5, 1.0); D.corte(e(65) - .52, 960 + x, 540, 1.0); D.cam(e(65) - .5, e(66) - e(65) + .4, 1040 + x, 560, 1.12); D.sale("#ev-hum", e(65), 3); D.sale("#ev-pasa", e(65, "Los materiales"), 1)
    quien(D, "sala", e(66) - 1, ""); D.pon("#sa-osc", e(66) - 1, opacity=0); D.pon("#sa-raya", e(66) - 1, opacity=1); toma(D, "sala", e(66), e(68), (1180, 700, 1.7), (1180, 680, 1.95)); D.a("#sa-cae", e(66, "se desprendía"), .8, "power1.in", y=50)
    D.pon("#bn-osc", 0, opacity=0); D.pon("#bn-hinch", 0, opacity=1); toma(D, "bano", e(68), e(69), (1290, 720, 1.4), (1300, 760, 1.7)); D.sale("#bn-sube", e(68) + .6, .6); D.a("#bn-sube", e(68) + .6, 4, y=-60)
    D.pon("#sa-frio", e(69) - 1, opacity=1); toma(D, "sala", e(69), e(70), (1180, 640, 1.4), (1180, 640, 1.55)); D.a("#sa-frio", e(69), 4, x=-50); D.pon("#ps-hueco", 0, opacity=1); toma(D, "piso", e(70), e(71), (960, 520, 1.1), (960, 440, 1.4)); D.pon("#moneda", 0, x=750, y=385); D.sale("#moneda", e(70) + 1, .3); toca(D, e(70, "comenzaron"), 960, 385, 1, .6)
    D.pon("#g-lupita,#g-tono", 0, opacity=0); toma(D, "casa", e(71), e(72), (900, 760, 1.05), (900, 780, 1.15)); D.sale("#hum-piso", e(71), .5); rodea(D, "f-fuga", e(71), 2)
    D.pon("#sa-frio", e(72) - .8, opacity=0); toma(D, "sala", e(72), e(74), (1180, 700, 1.6), (1180, 700, 1.75), 1); toma(D, "dentro", e(74), e(75), (970, 520, 1.6), (970, 520, 1.9), 1)
    # la risa
    quien(D, "sala", e(75) - 1, "ton lup sof nic"); D.a("#ston4-susto,#slup4-susto,#ssof4-susto,#snic4-susto", e(75) - 1, .05, opacity=0); D.a("#ston4-boca,#slup4-boca,#ssof4-boca,#snic4-boca,#ston4-ojos,#slup4-ojos,#ssof4-ojos,#snic4-ojos", e(75) - 1, .05, opacity=1); D.pon("#sa-hueco", e(75) - 1, opacity=1); D.pon("#sa-lint", e(75) - 1, opacity=0); brazo(D, "snic4", "bd", e(75) - 1, 0, .05); D.a("#sa-ton,#sa-sof,#sa-nic,#sa-lup", e(75) - 1, .05, x=0); D.pon("#sa-raya", e(75) - 1, opacity=0)
    toma(D, "sala", e(75), e(79), (620, 640, 1.3), (640, 640, 1.4), 1.2); D.a("#sa-lup", e(75) + .3, .8, y=80); alegre(D, e(76), "slup4"); alegre(D, e(77), "ston4"); alegre(D, e(78), "ssof4"); rie(D, e(76) + .2, "slup4", 22); rie(D, e(77), "ston4", 18); rie(D, e(78), "ssof4", 16)
    toma(D, "sala", e(79), e(80), (820, 620, 1.1), (900, 620, 1.2)); vida(D, "snic4", e(79), fin); toma(D, "sala", e(80), e(82), (1040, 640, 1.6), (1080, 640, 1.8)); D.a("#sa-nic", e(80), 1.4, x=40); toma(D, "sala", e(82), fin, (1000, 640, 1.5), (1040, 640, 1.6)); D.cierra(fin)


# ================================================================== 9 · Los fantasmas que sí había
def cap09(D, en, S):
    e = lambda i, f=None, m=0.0: en(9, i, f, m); fin = en(9, "fin")
    usa(D, "dentro", "sala", "evapora", "cuaderno", "azotea", "bano", "coladera", "casa", "pared", "suenos", "fachada", "evaristo", "comida", "piso"); preparar(D, "casa"); base(D, "dia", patio="cerrado"); D.pon("#flama", 0, opacity=1); cuad(D, (0, 1, 2, 5), ("n1", "n2", "n3"))
    toma(D, "dentro", 0, e(2), (970, 540, 1.3), (970, 520, 1.6)); toma(D, "dentro", e(2), e(3), (960, 540, 1.0), (960, 540, 1.12)); r = e(2, "realizó"); D.va("#dn-viejo,#dn-humedo", r, 1.2); D.sale("#dn-nuevo", r + .2, 1.2)
    p = e(3, "una prueba"); toma(D, "dentro", e(3), e(6), (1180, 520, 1.25), (1250, 510, 1.65), 3); D.sale("#dn-man", p, .7); D.pon("#dn-aguja", 0, rotation=-120, svgOrigin="1350 494"); D.a("#dn-aguja", p + .8, 2.4, rotation=35, svgOrigin="1350 494")
    # todavía no se tapa
    D.pon("#sa-lint,#sa-apar", 0, opacity=0); D.pon("#sa-hueco,#sa-nuevo", 0, opacity=1); crece(D, 0, .05, 1.35); D.a("#sa-ton", 0, .05, x=520); quien(D, "sala", e(6) - 1, "ton chu"); vidas(D, e(6), e(16), "ston4", "schu"); toma(D, "sala", e(6), e(8), (1180, 600, 1.15), (1180, 600, 1.25)); brazo(D, "schu", "bi", e(8), 62); toma(D, "sala", e(8), e(9), (1300, 620, 1.45), (1320, 620, 1.6)); brazo(D, "schu", "bi", e(8, "Si lo tapa"), 0)
    x = 2200; D.pon("#ev-hum", 0, opacity=1); D.ver("evapora", e(9) - .5, 1.0); D.corte(e(9) - .52, 960 + x, 540, 1.0); D.cam(e(9) - .5, e(11) - e(9) + .4, 1060 + x, 570, 1.15); D.sale("#ev-aire", e(9) + 1, 1); D.a("#ev-hum", e(9) + 2, 8, opacity=.35)
    toma(D, "sala", e(11), e(13), (1180, 620, 1.35), (1180, 640, 1.6)); quien(D, "sala", e(11) - .9, ""); D.a("#sa-crece", e(11), 10, opacity=.5); quien(D, "sala", e(13) - .6, "ton chu"); toma(D, "sala", e(13), e(16), (1180, 610, 1.25), (1190, 610, 1.4), 1.2); alegre(D, e(15), "schu", "ston4")
    # uno por uno
    toma(D, "cuaderno", e(16), e(18), (880, 585, .88), (880, 585, .93))
    q = [0, 1, 4, 3, 2, 5, 6]
    for j, k in enumerate(q): D.js.append(f'tl.to("#fz{k}",{{x:{POS[k][0]},y:{POS[k][1]-16},duration:.2}},{e(18+j)-.05:.3f}).to("#fz{k}",{{y:{POS[k][1]},duration:.25}},{e(18+j)+.17:.3f});')
    toma(D, "cuaderno", e(18), e(26), (780, 560, 1.0), (780, 600, 1.08), 1.2)
    toma(D, "azotea", e(26), e(27), (860, 760, 1.35), (860, 790, 1.55), 1); flap(D, 0, e(26) + 1.2, .4); flap(D, 1, e(26) + 2.4, .4)
    D.pon("#bn-hinch", 0, opacity=1); toma(D, "bano", e(27), e(28), (1290, 720, 1.4), (1300, 750, 1.6), 1); toma(D, "coladera", e(28), e(29), (1000, 600, 1.1), (1080, 680, 1.25), 1); D.pon("#co-agua", 0, opacity=0); D.sale("#co-r1", e(28) + 1, .5)
    D.pon("#humo-queda", 0, opacity=1); toma(D, "casa", e(29), e(30), (300, 760, 1.7), (320, 740, 2.0), 1); D.pon("#sa-sal,#sa-frio", e(30) - 1, opacity=1); D.pon("#sa-hueco,#sa-nuevo", e(30) - 1, opacity=0); D.a("#sa-crece", e(30) - 1, .05, opacity=1); quien(D, "sala", e(30) - 1, ""); toma(D, "sala", e(30), e(31), (1180, 650, 1.6), (1180, 650, 1.8), 1); D.a("#sa-frio", e(30), 4, x=-40)
    D.pon("#cable-ext,#calefactor,#calor", 0, opacity=1); D.pon("#mano-r,#g-mancha2", 0, opacity=0); toma(D, "pared", e(31), e(32), (1220, 700, 1.25), (1320, 720, 1.4), 1)
    toma(D, "cuaderno", e(32), e(34), (880, 585, .9), (800, 585, 1.05), 1.4); D.sale("#tx3", e(32), .35); D.sale("#tx4", e(32) + .5, .35); D.sale("#tx6", e(33), .35); [D.son("golpe", t, .12) for t in (e(32) + .1, e(32) + .6, e(33) + .1)]
    # el orden
    D.a("#sa-ton", e(34) - 1, .05, x=0); D.pon("#sa-hueco,#sa-nuevo", e(34) - 1, opacity=1); D.pon("#sa-sal,#sa-frio", e(34) - 1, opacity=0); D.a("#sa-crece", e(34) - 1, .05, opacity=.5); quien(D, "sala", e(34) - .9, "ton lup"); vidas(D, e(34), e(39), "slup4", "ston4"); toma(D, "sala", e(34), e(36), (480, 600, 1.5), (480, 600, 1.6), 1); toma(D, "sala", e(36), e(39), (560, 600, 1.65), (570, 600, 1.8), 1)
    toma(D, "casa", e(39), e(40), (420, 740, 1.3), (900, 740, 1.2), 1); D.va("#humo-queda", e(39), 1); D.va("#p-tapa", e(39), 1); D.sale("#chimenea", e(39), .8); rodea(D, "f-cal", e(39), 2.2); rodea(D, "f-cable", e(39, "eléctrica") - .4, 2)
    toma(D, "dentro", e(40), e(41), (960, 540, 1.15), (960, 540, 1.25), .9); D.va("#dn-man", e(39), .3)
    toma(D, "azotea", e(41), e(41, "y el patio"), (1000, 700, 1.05), (1300, 680, 1.25)); D.sale("#az-foco", e(41, "El tinaco"), .7); D.pon("#charco", e(41) - 1, opacity=1); toma(D, "casa", e(41, "y el patio"), e(42), (300, 880, 1.7), (300, 890, 1.9), 1); D.sale("#patio-pend", e(41, "corregir"), .9); D.va("#charco", e(41, "corregir") + .6, 1); D.pon("#ps-hueco", 0, opacity=1); toma(D, "piso", e(42), e(43), (960, 520, 1.1), (960, 460, 1.3), 1)
    # los sueños esperan
    D.pon("#su-piso,#su-cocina,#su-mural", 0, opacity=1); vidas(D, e(43), e(47), "slup", "ston", "ssof", "snic"); toma(D, "suenos", e(43), e(47), (960, 560, 1.0), (960, 560, 1.12)); D.a("#su-piso", e(44), 1.2, opacity=.12); D.a("#su-cocina", e(45), 1.2, opacity=.12); D.a("#su-mural", e(46), 1.4, opacity=.12)
    D.pon("#fa-fam", 0, opacity=1); vidas(D, e(47), e(49), "flup", "fton", "fsof", "fnic"); toma(D, "fachada", e(47), e(49), (860, 640, 1.15), (860, 660, 1.35)); alegre(D, e(48), "flup", "fton", "fsof", "fnic")
    m = e(49, "Pero una fuga"); toma(D, "evaristo", e(49), m, (1000, 600, 1.05), (1060, 620, 1.15), 1); D.sale("#ev-am", e(49) + .6, .6); brazo(D, "eva", "bd", e(49) + .3, -80, .5); toma(D, "dentro", m, e(49, "un problema"), (970, 540, 1.3), (970, 540, 1.4), .8); D.pon("#dn-nuevo", m - 1, opacity=0); D.pon("#dn-viejo,#dn-humedo", m - 1, opacity=1); toma(D, "pared", e(49, "un problema"), e(49, "o una instalación"), (1300, 720, 1.4), (1340, 730, 1.5), .8); D.pon("#p-tapa,#humo-queda", m, opacity=1); D.pon("#chimenea,#patio-pend", m, opacity=0); toma(D, "casa", e(49, "o una instalación"), e(50), (300, 740, 1.8), (320, 730, 2.1), 1)
    toma(D, "evaristo", e(50), e(51), (1100, 600, 1.2), (1150, 620, 1.3), 1); D.sale("#ev-ve", e(50), .8); D.sale("#ev-sale", e(50, "más cara"), .9); toma(D, "dentro", e(51), e(52), (970, 540, 1.4), (970, 540, 1.7), 1)
    # el domingo
    vidas(D, e(52), fin, "ctob", "cabu", "cton2", "clup2", "csof", "cnic", "cche", "cque"); toma(D, "comida", e(52), e(53), (960, 560, 1.0), (1000, 570, 1.08)); D.a("#cque", e(53) - .2, 1.0, y="+=0"); toma(D, "comida", e(53), e(55), (1640, 590, 1.6), (1660, 590, 1.8)); serio(D, e(53), "cque")
    n = e(55); toma(D, "comida", n, e(57), (1260, 590, 1.35), (1300, 590, 1.6), 1.2); D.a("#cnic", n, .4, opacity=0); D.a("#cnic", e(55, "y regresó"), .5, opacity=1); D.sale("#cu-frasco", e(55, "con un frasco"), .4); toma(D, "comida", e(57), e(59), (1380, 590, 1.8), (1390, 590, 2.0), 1); D.a("#cu-frasco", e(57), .6, y=-50); brazo(D, "cnic", "bd", e(57), -100, .6); alegre(D, e(57), "cnic")
    toma(D, "comida", e(59), e(60), (1600, 590, 1.6), (1620, 590, 1.7), 1); alegre(D, e(60), "cque", "cche", "csof", "clup2", "cton2"); rie(D, e(60), "cque", 7, 6); rie(D, e(60) + .4, "cche", 6); toma(D, "comida", e(60), fin, (1300, 580, 1.2), (1200, 580, 1.1), 1); D.cierra(fin)


# ================================================================== 10 · Silencio
def cap10(D, en, S):
    e = lambda i, f=None, m=0.0: en(10, i, f, m); fin = en(10, "fin") + 0
    usa(D, "sala", "mural", "azotea", "casa", "tienda", "muro", "evaristo", "causas", "pared", "expertos", "co", "recuerdos", "piso", "dentro", "coladera"); preparar(D, "casa"); base(D, "dia"); D.pon("#sa-lint", 0, opacity=0); D.pon("#sa-hueco,#sa-nuevo", 0, opacity=1); crece(D, 0, .05, 1.35); D.pon("#sa-raya", 0, opacity=1)
    D.a("#sa-crece", 0, .05, opacity=.5); toma(D, "sala", 0, e(3), (1150, 620, 1.15), (1180, 640, 1.4)); D.a("#sa-crece", e(1), 7, opacity=.1); D.sale("#sa-limpia", e(2), 1.4); D.va("#sa-crece,#sa-hueco,#sa-nuevo", e(2), 1.4)
    quien(D, "sala", e(2) - .3, "ton"); D.a("#sa-ton", 0, .05, x=520); brazo(D, "ston4", "bd", e(2, "y finalmente"), -80); vida(D, "ston4", e(2), e(4)); alegre(D, e(3), "ston4"); D.a("#sa-raya", 0, .05, opacity=.75)
    # la montaña
    toma(D, "mural", e(4), e(6), (960, 560, 1.03), (870, 580, 1.1)); vidas(D, e(4), e(12), "muton", "musof"); quien(D, "mural", e(5) - .3, "ton"); brazo(D, "muton", "bd", e(5), -86, .6); quien(D, "mural", e(6) - .4, "sof"); brazo(D, "musof", "bd", e(6), -70, .5)
    toma(D, "mural", e(6), e(8), (820, 620, 1.2), (900, 600, 1.1)); D.sale("#mu-monte", e(7, "convirtió"), 2.2); D.a("#mu-raya", e(7, "convirtió") + 1, 1.4, opacity=.5); D.va("#mu-fecha", e(8), .8); quien(D, "mural", e(7), "sof")
    toma(D, "mural", e(8), e(9), (960, 540, 1.0), (980, 540, 1.04), 1.2); D.sale("#mu-cielo", e(8), 1.4); D.sale("#mu-casita", e(8, "una casa"), 1.0); toma(D, "mural", e(9), e(12), (1360, 700, 1.7), (1400, 730, 2.4), 2); D.sale("#mu-fant", e(9, "dibujó"), .8)
    w = e(11); [D.js.append(f'tl.to("#mu-mano1400",{{rotation:{-16 if z%2 else 14},svgOrigin:"70 -10",duration:.28,ease:"sine.inOut"}},{w-.2+z*.3:.3f});') for z in range(6)]
    # un plan
    D.pon("#az-tiras,#az-marca", 0, opacity=0); D.pon("#az-nueva", 0, opacity=1); quien(D, "azotea", 0, "ton lup"); vidas(D, e(12), e(13), "azt", "azl"); alegre(D, 0, "azt", "azl"); toma(D, "azotea", e(12), e(12, "y corrigieron"), (960, 540, 1.0), (930, 560, 1.05)); D.pon("#chimenea,#flama", 0, opacity=1); D.pon("#patio-pend", 0, opacity=1); D.pon("#mancha-casa", 0, opacity=0); toma(D, "casa", e(12, "y corrigieron"), e(13), (300, 820, 1.5), (320, 840, 1.7), 1); toma(D, "casa", e(13), e(16), (1500, 640, .74), (1500, 640, .82))
    # el sueño de Nico
    toma(D, "tienda", e(16), e(21), (960, 560, 1.0), (760, 660, 1.2)); D.pon("#ti-osc", 0, opacity=.1); vidas(D, e(16), fin, "tlup", "tton", "tsof", "tni1", "tni2"); alegre(D, 0, "tlup", "tton", "tsof", "tni1"); D.a("#ti-osc", e(21) + .3, .6, opacity=.6); D.son("clic", e(21) + .3, .3); D.sale("#ti-halo", e(21) + .6, .8)
    toma(D, "tienda", e(21), e(22), (760, 660, 1.2), (780, 660, 1.22), .8); D.va("#ti-nic1", e(22) - .2, .4); D.sale("#ti-nic2", e(22), .5); D.a("#ti-nic2", e(22), 1.6, x=80); toma(D, "tienda", e(22), e(27), (1040, 700, 1.4), (1090, 720, 1.75)); alegre(D, e(26), "tni2")
    D.va("#ti-nic2", e(27), .5); D.sale("#ti-nic1", e(27) + .3, .5); toma(D, "tienda", e(27), e(29), (560, 800, 1.5), (560, 820, 1.7), 1.6); D.son("golpe", e(28) - .35, .7); susto(D, e(28), e(32) + 1, "tlup", "tton", "tsof", "tni1"); D.a("#tni1", e(30), .5, y="-=30")
    # Blocky, adentro de la pared
    v = e(32); D.sale("#m-bk", 0, .05); toma(D, "muro", v, e(35), (1100, 680, 2.0), (1090, 660, 1.7), 1.6); D.js.append(f'BL.idle(tl,"bm-",{v:.2f},{e(35)-v:.2f});BL.saludar(tl,"bm-",{v+.2:.2f},{{n:2}});BL.asentir(tl,"bm-",{e(33)+.5:.2f});')
    D.pon("#ev-am", 0, opacity=0); toma(D, "evaristo", e(35), e(36), (960, 600, 1.05), (1040, 620, 1.2), 1.2); [D.sale("#" + i, e(35, f), .6) for i, f in (("ev-am", "tercera"), ("ev-az", "cuarta"), ("ev-ve", "quinta"))]; [brazo(D, "eva", "bd", e(35, "tercera") + z * .5, -88 if z % 2 else -60, .45) for z in range(5)]; D.sale("#ev-sale", e(35, "sin investigar"), 1)
    toma(D, "causas", e(36), e(38), (960, 540, 1.0), (960, 540, 1.04))
    for k, f in enumerate(("una filtración", "de humedad", "de agua que", "o de una")): D.sale(f"#ca{k}", e(36, f), .7)
    D.a("#sa-crece,#sa-raya", e(38) - 1, .05, opacity=1); D.pon("#sa-limpia", e(38) - 1, opacity=0); D.pon("#sa-sal", e(38) - 1, opacity=1); quien(D, "sala", e(38) - 1, "bk"); D.js.append(f'BL.idle(tl,"sb-",{e(38)-1:.2f},{e(39)-e(38)+1:.2f});BL.mirar(tl,"sb-",{e(38):.2f},{{dx:-12,dy:2}});'); toma(D, "sala", e(38), e(39), (1300, 640, 1.2), (1280, 660, 1.4))
    toma(D, "expertos", e(39), e(42), (960, 560, 1.0), (960, 560, 1.06)); vidas(D, e(39), e(42), "ex0", "ex1", "ex2", "ex3"); D.sale("#ex-x1", e(39, "eléctricas"), .5); D.sale("#ex-x2", e(39, "o de gas"), .5); D.sale("#ex-x0", e(40, "un plomero"), .5); D.sale("#ex-x3", e(41, "estructurales"), .5)
    toma(D, "co", e(42), e(43), (960, 540, 1.0), (960, 540, 1.06), 1.2); serio(D, e(42), "coper"); D.sale("#co-sal", e(42, "sal de inmediato"), .5)
    # las señales
    D.pon("#sa-osc", e(43) - 1, opacity=.4); D.pon("#sa-cara", e(43) - 1, opacity=.9); quien(D, "sala", e(43) - .9, ""); toma(D, "sala", e(43), e(44), (1180, 690, 1.5), (1180, 690, 1.7)); D.a("#sa-cara", e(43, "que es un fantasma") - .6, 1.6, opacity=0); D.a("#sa-osc", e(43, "que es un fantasma") - .6, 1.6, opacity=.1)
    toma(D, "dentro", e(44), e(45), (970, 560, 1.3), (970, 560, 1.4), .9); goteo(D, e(44) + .3, e(45) + .5, 1.6, .4); D.pon("#ps-hueco", 0, opacity=1); toma(D, "piso", e(45), e(46), (960, 500, 1.2), (960, 470, 1.35), .9); toma(D, "coladera", e(46), e(47), (960, 560, 1.1), (960, 600, 1.2), .9); D.pon("#co-agua", 0, opacity=0)
    D.pon("#cielo-dia", e(47) - 1, opacity=0); D.pon("#cielo-tarde", e(47) - 1, opacity=1); toma(D, "casa", e(47), e(49), (1500, 640, .72), (1300, 680, .85)); D.pon("#sa-osc", e(49) - 1, opacity=0); toma(D, "sala", e(49), e(51), (1180, 680, 1.4), (1180, 690, 1.8))
    toma(D, "dentro", e(51), e(54), (970, 560, 1.1), (970, 560, 1.45)); goteo(D, e(51) + .4, e(54), 2.2, .35)
    # despedida
    D.a("#m-peso", 0, .05, opacity=0); toma(D, "muro", e(54), fin, (1110, 640, 1.35), (1100, 640, 1.6), 1.5); D.js.append(f'BL.idle(tl,"bm-",{e(54)-.5:.2f},{fin-e(54)-.5:.2f});BL.senalar(tl,"bm-",{e(54,"Cuéntame"):.2f},{{dir:"derecha"}});BL.saludar(tl,"bm-",{e(57):.2f},{{n:2}});BL.asentir(tl,"bm-",{e(59):.2f});'); D.son("tic", e(58, "un tic") + .9, .8); D.cierra(fin)
