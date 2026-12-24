"""Dirección visual del piloto largo 01. Una idea = una imagen; la cámara siempre camina, nunca salta."""


def vida(D, i, t0, t1, fase=0.0):
    """Respiración y parpadeo tranquilos."""
    t, k = t0 + fase, 0
    while t < t1 - 4:
        D.a(f"#{i}-cabeza", t, 2.0, y=2.4); D.a(f"#{i}-cabeza", t + 2.0, 2.0, y=0)
        for q in (1.3 + (k % 3) * .7,):
            D.js.append(f'tl.to("#{i}-ojos",{{scaleY:.1,transformOrigin:"50% 50%",duration:.07}},{t+q:.3f}).to("#{i}-ojos",{{scaleY:1,duration:.1}},{t+q+.09:.3f});')
        t += 4.0; k += 1


def brazo(D, i, lado, t, giro, dur=.9):
    D.a(f"#{i}-{lado}", t, dur, rotation=giro, svgOrigin=("-44 -218" if lado == "bi" else "44 -218"))


def cap00(D, en, S):
    e = lambda i, f=None, m=0.0: en(0, i, f, m)
    # 0 · la pared, de noche. Un solo encuadre con acercamiento muy lento
    D.pon("#noche-pared", 0, opacity=1); D.pon("#halo-pared", 0, opacity=.55); D.pon("#mano-r,#g-mancha2", 0, opacity=0)
    D.ver("pared", 0); D.corte(0, 960, 540, 1.0)
    D.js.append('tl.to("#negro",{opacity:0,duration:2.2,ease:"sine.out"},0.1);')
    f1 = e(1)
    D.cam(0.2, f1 + .8, 1000, 640, 1.42)
    t = e(0, "se cae sola")
    D.a("#cae", t, .5, "sine.in", rotation=18, svgOrigin="28 26"); D.a("#cae", t + .5, .9, "power1.in", y=112, x=14, rotation=64)
    # 1 · Lupita y Toño en la mesa
    D.pon("#cielo-dia", f1 - 1, opacity=0); D.pon("#cielo-noche", f1 - 1, opacity=1); D.pon("#noche-casa,#halo-casa", f1 - 1, opacity=1); D.pon("#ven-noche", f1 - 1, opacity=.85); D.pon("#g-blocky", f1 - 1, opacity=0)
    D.ver("casa", f1 - .5, 1.6); D.corte(f1 - .55, 1520, 780, 2.0)
    q = e(1, "Y la pared"); D.cam(f1 - .5, q - f1 + .3, 1580, 770, 2.35)
    vida(D, "lup", f1, e(3), .3); vida(D, "ton", f1, e(3), 1.7)
    a = e(1, "Ella quiere"); brazo(D, "lup", "bi", a - .2, 62); brazo(D, "lup", "bi", a + 2.2, 0)
    a = e(1, "Él quiere"); brazo(D, "ton", "bd", a - .2, -78); brazo(D, "ton", "bd", a + 2.2, 0)
    D.cam(q - .1, 3.0, 985, 850, 2.6)
    # 2 · la casa completa, de la azotea al piso
    b = e(2); D.cam(b - .2, 4.0, 1500, 640, .62)
    a = e(2, "desde la azotea"); D.cam(a + .3 if a > b + 3.8 else b + 3.9, 3.0, 1500, 640, .72)
    a2 = e(2, "En el camino"); D.cam(max(a2, b + 7.0), 5.5, 1180, 770, 1.45)
    # 3 · Blocky se presenta, junto a la pared
    c = e(3); D.sale("#g-blocky", c - .6, 1.0); D.cam(c - .4, 3.6, 1290, 775, 2.1)
    fin = en(0, "fin"); h = fin - c
    D.js.append(f'BL.idle(tl,"bk-",{c:.2f},{h-.5:.2f});')
    w = e(3, "Yo soy Blocky"); D.js.append(f'BL.saludar(tl,"bk-",{w:.2f},{{n:2}});')
    w = e(3, "Puedes seguir"); D.js.append(f'BL.asentir(tl,"bk-",{w:.2f});')
    D.js.append(f'BL.mirar(tl,"bk-",{e(3, "de paredes"):.2f},{{dx:-12,dy:2}});BL.mirar(tl,"bk-",{e(3, "de paredes")+1.6:.2f},{{dx:0,dy:0}});')
    D.a("#noche-casa,#halo-casa", c + 5, 6, opacity=.55)
    return c


def boca(D, en, S, c, i, clave="bk-"):
    pass


def cap01(D, en, S):
    e = lambda i, f=None, m=0.0: en(1, i, f, m)
    # 0 · la casa de día; cada cuarto dice su nombre cuando se menciona
    t = e(0); D.a("#noche-casa,#halo-casa", t - 1.6, 3.0, opacity=0); D.a("#cielo-noche,#ven-noche", t - 1.6, 3.0, opacity=0); D.a("#cielo-dia", t - 1.7, .1, opacity=1)
    D.va("#g-blocky", t - 1.2, 1.0); D.va("#g-lupita,#g-tono", t - 1.4, 1.0)
    D.cam(t - 1.4, 4.4, 1530, 655, .60)
    rot = [("r-sala", "Sala y comedor"), ("r-cocina", "cocina"), ("r-rec", "dos recámaras"), ("r-bano", "un baño"), ("r-patio", "un patio")]
    for i, f in rot: D.sale("#" + i, e(0, f) - .1, .7)
    # 1 · la pared compartida
    t = e(1); D.va(",".join("#" + i for i, _ in rot[1:3]) + ",#r-patio", t, .8); D.cam(t - .2, 3.4, 850, 780, 1.55)
    D.a("#muro-luz", t + .6, 1.2, opacity=.55); D.a("#muro-luz", e(1, "Guarda ese dato") + .8, 1.4, opacity=0)
    # 2 · las tres veces que la pintaron
    t = e(2)
    D.pon("#noche-pared,#halo-pared", t - 1, opacity=0); D.pon("#mano-r", t - 1, opacity=1); D.pon("#mano", t - 1, opacity=1)
    D.js.append(f'tl.set("#mano-r",{{scaleX:0,transformOrigin:"0% 50%"}},{t-1:.3f});tl.set("#g-mancha2",{{opacity:0}},{t-1:.3f});tl.set("#cae",{{x:0,y:0,rotation:0}},{t-1:.3f});')
    D.ver("pared", t - .5, 1.3); D.corte(t - .55, 960, 540, 1.04); D.cam(t - .5, e(3) - t, 980, 560, 1.14)

    def pinta(a, dur):
        D.js.append(f'tl.set("#mano-r",{{scaleX:0,transformOrigin:"0% 50%"}},{a-.02:.3f});')
        D.pon("#g-pintor", a - .6, x=0); D.sale("#g-pintor", a - .5, .5)
        brazo(D, "pin", "bd", a - .4, -62, .4); D.a("#g-pintor", a, dur, x=390); D.a("#mano-r", a, dur, scaleX=1)
        n = max(2, int(dur / .9))
        for k in range(n):
            brazo(D, "pin", "bd", a + k * dur / n, -92, dur / n / 2); brazo(D, "pin", "bd", a + (k + .5) * dur / n, -58, dur / n / 2)
        D.va("#g-pintor", a + dur + .1, .5)

    def vuelve(a, dur):
        D.a("#g-mancha2", a, dur, opacity=1)
    a = e(2, "puso sellador"); f = e(2, "Duró cinco"); pinta(a - .7, max(1.6, f - a + .1))
    D.sale("#m1", f, .5); vuelve(f + .5, 1.2); D.va("#m1", f + 1.9, .4)
    a = e(2, "pintura contra humedad"); f = e(2, "Duró siete")
    D.va("#g-mancha2", a - .9, .5); pinta(a - .3, max(1.8, f - a - .3)); D.sale("#m2", f, .5); vuelve(f + .3, 1.0); D.va("#m2", f + 1.6, .4)
    a = e(2, "un panel"); D.sale("#panel", a - .2, 1.2); D.a("#panel-olor", e(2, "empezó a oler"), 1.0, opacity=1)
    b = e(2, "lo tuvieron que quitar"); D.a("#panel", b, 1.2, opacity=0)
    # 3 · cada quien con su sospechoso, sobre la casa
    t = e(3); D.va("#r-sala,#r-bano", t - 1, .1); D.ver("casa", t - .4, 1.3); D.corte(t - .45, 1180, 660, .86); D.cam(t - .4, e(4) - t, 960, 650, .95)
    for i, f in (("o-azotea", "El cuñado"), ("o-salitre", "La vecina"), ("o-pintura", "El de la tienda"), ("o-patio", "Y Lupita")):
        D.sale("#" + i, e(3, f) + .3, .7)
    # 4 · dejar que la casa conteste
    t = e(4); a = e(4, "Lo que vamos"); D.cam(t + .2, a - t, 1000, 665, .90)
    D.va("#o-azotea,#o-salitre,#o-pintura,#o-patio", a, 1.6); D.cam(a + .3, e(5) - a, 940, 860, 2.0)
    # 5 · la libreta
    t = e(5); D.ver("libreta", t - .3, 1.2); D.corte(t - .35, 900, 500, 1.02)
    for k in range(7): D.js.append(f'tl.set("#clr{k}",{{scaleX:0,transformOrigin:"0% 50%"}},{t-1:.3f});')
    D.js.append(f'tl.set("#clrq",{{scaleX:0,transformOrigin:"0% 50%"}},{t-1:.3f});'); D.pon("#lapiz", t - 1, x=1230, y=520)
    fr = ["Piso", "cocina", "fachada", "el contacto", "la puerta", "impermeabilizar", "el escalón"]
    for k, f in enumerate(fr):
        a = e(5, f); y = 284 + k * 84; w = [330, 340, 210, 420, 400, 370, 480][k]
        s = min(1.0, (e(5, fr[k + 1]) - a) * .72) if k < 6 else 1.1
        D.a("#lapiz", a - .22, .2, x=575, y=y - 6 + 8); D.a(f"#clr{k}", a, s, "none", scaleX=(w + 50) / 720); D.a("#lapiz", a, s, "none", x=575 + w, y=y - 8)
        D.a(f"#clr{k}", a + s + .05, .1, scaleX=1)
    a = e(5, "y dinero para uno"); D.sale("#mas", a - 1.6, .6); D.a("#lapiz", a - 1.6, .8, x=1240, y=880)
    # 6 · la pregunta
    t = e(6); D.cam(e(5) + .4, t - e(5), 900, 540, 1.06); D.cam(t, 6.0, 890, 700, 1.14)
    a = e(6, "qué pasa si no lo arreglo"); D.cam(a - 2.4, 4.2, 900, 860, 1.42)
    D.a("#lapiz", a - .5, .5, x=590, y=962); D.a("#clrq", a, 2.0, "none", scaleX=1); D.a("#lapiz", a, 2.0, "none", x=1210, y=938); D.a("#lapiz", a + 2.2, .8, x=1290, y=880)
    # 7 · suben a la azotea, al atardecer
    t = e(7); D.pon("#cielo-tarde", t - 1.2, opacity=1); D.pon("#cielo-dia", t - 1.2, opacity=0)
    D.ver("casa", t - .4, 1.4); D.corte(t - .45, 1500, 780, 1.2)
    fin = en(1, "fin"); D.cam(t - .4, max(3.0, fin - t + .2), 1700, 380, 1.12)
    D.js.append(f'tl.set("#negro",{{opacity:0}},{fin-1.2:.3f});tl.to("#negro",{{opacity:1,duration:.9,ease:"sine.in"}},{fin-1.0:.3f});')
