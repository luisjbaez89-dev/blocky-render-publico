"""Dirección visual del piloto largo 01. Una idea = una imagen; la cámara siempre camina, nunca salta."""

COLA = {10: 16.0}      # segundos extra al final para la pantalla final de YouTube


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


# ======================================================================  capítulos 2 a 10 (cada uno es independiente)
def base(D, hora="dia", sala=False, blocky=False, mancha=True, patio="ventilado"):
    """Estado inicial de casa y pared."""
    if "casa" in D.usa_prev: D.pon("#cielo-dia", 0, opacity=int(hora == "dia")); D.pon("#cielo-tarde", 0, opacity=int(hora == "tarde")); D.pon("#cielo-noche", 0, opacity=int(hora == "noche"))
    if "casa" in D.usa_prev:
        D.pon("#noche-casa,#halo-casa,#ven-noche", 0, opacity=int(hora == "noche") * .9)
        D.pon("#g-lupita,#g-tono,#ahorro,#libreta-mini", 0, opacity=int(sala)); D.pon("#g-blocky", 0, opacity=int(blocky))
        D.pon("#p-tapa,#flama,#charco,#lamina", 0, opacity=int(patio == "cerrado")); D.pon("#chimenea", 0, opacity=int(patio != "cerrado"))
    if "pared" in D.usa_prev:
        D.pon("#g-mancha,#mano", 0, opacity=int(mancha)); D.pon("#g-mancha2", 0, opacity=int(mancha))


def preparar(D, *sets): D.usa_prev = set(sets); D.usa |= D.usa_prev


def toma(D, s, t, t2, a, b=None, trans=2.4):
    """Una toma: encuadre a → b muy despacio. Mismo escenario: la cámara camina; otro: fundido."""
    b = b or (a[0], a[1], a[2] * 1.06)
    if D.set is None:
        D.abre(s, *a); D.cam(.1, t2 - .15, *b)
    elif D.set != s:
        D.ver(s, t - .5, 1.2); D.corte(t - .52, *a); D.cam(t - .5, t2 - t + .4, *b)
    else:
        trans = min(trans, (t2 - t) * .6); D.cam(t, trans, *a); D.cam(t + trans, t2 - t - trans - .03, *b)


def corre(D, sel, t0, t1): D.a(f"#{sel} .corre", t0, t1 - t0, "none", strokeDashoffset=-round((t1 - t0) * 60))


def rodea(D, i, t, dur=3.0):
    D.sale("#" + i, t, .6); D.va("#" + i, t + dur, .8)


def cap02(D, en, S):
    e = lambda i, f=None, m=0.0: en(2, i, f, m); fin = en(2, "fin")
    preparar(D, "casa", "losa", "pared"); base(D, "tarde", patio="cerrado"); D.pon("#azo-lup,#azo-ton", 0, opacity=1)
    vida(D, "alup", 0, fin, .4); vida(D, "aton", 0, fin, 1.9)
    toma(D, "casa", 0, e(1), (1250, 330, 1.05), (1180, 330, 1.25))
    # 1 · el impermeabilizante y el charco
    a = e(1, "Cerca de la bajada"); toma(D, "casa", e(1), a, (1200, 330, 1.7), (1080, 345, 1.8))
    toma(D, "casa", a, e(2), (740, 410, 2.5), (720, 420, 2.9), 3); D.va("#azo-lup,#azo-ton", a, .8)
    # 2 · la sospecha
    D.sale("#azo-lup,#azo-ton", e(2) + .3, .9); D.va("#azo-lup,#azo-ton", e(3), 1.0); D.sale("#azo-lup,#azo-ton", e(6) - 1.4, .5); toma(D, "casa", e(2), e(3), (1080, 560, .98), (1050, 540, 1.04)); brazo(D, "aton", "bi", e(2), 60); brazo(D, "aton", "bi", e(2) + 3, 0)
    # 3 · cómo se vería una gotera, y por qué no coincide
    a = e(3, "Mancha el techo"); toma(D, "casa", e(3), e(3, "La mancha de Lupita"), (1450, 640, 1.35), (1600, 640, 1.6)); D.sale("#c-gotera", a, 1.6)
    b = e(3, "La mancha de Lupita"); D.va("#c-gotera", b, 1.2); toma(D, "casa", b, e(4), (1010, 770, 1.7), (960, 770, 1.95), 3); D.sale("#c-seco", e(3, "y del techo"), 1.0)
    # 4 · salió en temporada seca
    toma(D, "pared", e(4), e(5), (960, 540, 1.0), (1000, 600, 1.25)); D.nota(e(4, "plena temporada seca"), "Llevaba semanas sin llover", 6)
    # 5 · lo que sí va a pasar si no se arregla
    D.pon("#l-charco", 0, opacity=0); toma(D, "losa", e(5), e(6), (960, 560, .95), (960, 600, 1.14))
    for i, f in (("l-rot1", "Ese impermeabilizante"), ("l-rot2", "va a dejar pasar"), ("l-rot3", "al acero")): D.sale("#" + i, e(5, f), .7)
    D.sale("#l-charco", e(5, "levantado"), 1.2); D.sale("#l-baja", e(5, "va a llegar al acero"), 1.8); D.sale("#l-oxido", e(5, "El acero mojado"), 2.2); D.sale("#l-truena", e(5, "truena el concreto"), .9)
    # 6-7 · se apunta; el tinaco
    toma(D, "casa", e(6), e(7), (1250, 340, 1.6), (1300, 345, 1.7)); D.nota(e(6, "azotea"), "Azotea: si no la arreglo, empeora sola", 4.4)
    D.va("#c-seco", e(4), .5); D.va("#azo-lup,#azo-ton", e(7) + 1, 1.5)
    toma(D, "casa", e(7), e(8), (2300, 340, 1.1), (2620, 500, 1.35), 4); D.sale("#carga-mal", e(7, "Lleno"), 1.0)
    # 8 · muros y vigas; la tabla entre dos sillas
    D.sale("#carga-bien", e(8, "descanse cerca"), 1.0); a = e(8, "A media losa"); toma(D, "casa", e(8), a, (2560, 590, 1.12), (2560, 600, 1.18))
    toma(D, "losa", a, e(9), (3200, 560, .95), (3200, 580, 1.08)); t = a + .8
    D.a("#tabla", t, 3.2, attr={"d": "M2600,628 Q3200,712 3800,628"}); D.a("#tabla-p", t, 3.2, y=41)
    # 9 · lo revisa quien sabe; mientras, la lámpara
    a = e(9, "Lo que sí pueden"); D.va("#carga-mal,#carga-bien", e(9) - .5, .4); toma(D, "casa", e(9), a, (2751, 440, 1.5), (2751, 470, 1.65)); rodea(D, "f-tin", e(9) + 1, 4)
    D.pon("#rec-lup", a - 1, opacity=1); toma(D, "casa", a, e(10), (2750, 740, 1.7), (2750, 700, 1.95), 3); D.sale("#lampara", e(9, "con una lámpara"), 1.0); vida(D, "rlup", a, e(10))
    D.nota(e(9, "A la libreta"), "Tinaco: que lo revise alguien que sepa", 4.5)
    # 10 · falta el patio
    D.va("#lampara", e(10) - .5, .8); toma(D, "casa", e(10), fin, (1000, 640, .95), (330, 760, 1.5), 4); D.cierra(fin)


def cap03(D, en, S):
    e = lambda i, f=None, m=0.0: en(3, i, f, m); fin = en(3, "fin")
    preparar(D, "casa", "pared"); base(D, "tarde", patio="cerrado"); D.pon("#pat-lup,#pat-ton", 0, opacity=1); vida(D, "plup", 0, fin, .4); vida(D, "pton", 0, fin, 1.8)
    toma(D, "casa", 0, e(1), (250, 780, 1.45), (260, 780, 1.75))
    # 1 · cómo se fue cerrando
    D.va("#pat-lup,#pat-ton", e(1), .8); D.va("#p-tapa", e(1), .8); D.va("#lamina", e(1), .8)
    toma(D, "casa", e(1), e(2), (240, 740, 1.6), (260, 750, 1.7)); D.sale("#lamina", e(1, "techaron"), 1.4); D.sale("#p-tapa", e(1, "le pusieron una puerta"), 1.6); rodea(D, "f-cal", e(1, "está el calentador"), 3)
    # 2 · antes el humo se iba; ahora se queda
    D.va("#p-tapa", e(2), .8); D.va("#lamina", e(2), .8); D.sale("#humo-sube", e(2) + .8, 1.4); a = e(2, "Ahora vive")
    toma(D, "casa", e(2), a, (270, 700, 1.55), (270, 680, 1.6)); D.va("#humo-sube", a, 1); D.sale("#lamina", a, 1); D.sale("#p-tapa", a, 1); D.sale("#humo-queda", a + 1.2, 5)
    toma(D, "casa", a, e(3), (230, 770, 1.6), (230, 770, 1.7))
    # 3-4 · el monóxido
    toma(D, "casa", e(3), e(4), (260, 740, 1.75), (330, 740, 2.2), 3); D.nota(e(3, "monóxido de carbono"), "Monóxido de carbono: no se ve y no huele", 7)
    D.nota(e(3, "El monóxido da"), "Dolor de cabeza, mareo, náusea, sueño", 7)
    toma(D, "casa", e(4), e(5), (480, 750, 1.5), (600, 750, 1.8), 3); D.sale("#humo-bano", e(4) + 1, 5)
    # 5 · se apaga y se ventila
    a = e(5, "Apagan"); toma(D, "casa", e(5), e(5, "El calentador va"), (260, 760, 1.6), (270, 750, 1.75)); D.va("#flama", a + .3, .6)
    b = e(5, "abren todo"); D.va("#humo-queda,#humo-bano", b, 4.5); D.va("#p-tapa", b, 1.6); D.nota(e(5, "hasta que venga"), "Lo revisa un técnico de gas", 5)
    c = e(5, "El calentador va"); D.sale("#chimenea", c, 1.2); D.va("#lamina", c, 1.2); toma(D, "casa", c, e(6), (290, 660, 1.6), (300, 640, 1.75))
    D.nota(e(5, "se salen todos"), "Mareo con gas prendido: salir y llamar al 911 desde afuera", 6)
    # 6 · la pregunta de Toño
    m = e(6, "Si no arreglo la pared"); toma(D, "pared", e(6), m, (980, 560, 1.05), (1000, 640, 1.3)); toma(D, "casa", m, e(7), (620, 760, 1.15), (330, 740, 1.6), 5)
    D.nota(e(6, "la pregunta de Toño"), "¿Qué pasa si no lo arreglo?", 9)
    # 7 · el charco
    toma(D, "casa", e(7), e(8), (300, 880, 2.0), (360, 910, 2.4)); rodea(D, "f-patio", e(7) + 1.5, 5)
    # 8 · la prueba con lápiz
    D.pon("#pr-lup", e(8) - 1, opacity=1); vida(D, "wlup", e(8), e(9)); toma(D, "pared", e(8), e(9), (960, 560, 1.05), (960, 620, 1.2)); a = e(8, "Lupita marca")
    brazo(D, "wlup", "bd", a - .4, -52, .8); D.sale("#raya", a + .4, 1.8); brazo(D, "wlup", "bd", a + 4, 0, 1); D.va("#pr-lup", e(9) - .8, .8)
    # 9 · creció
    toma(D, "pared", e(9), e(10), (1000, 660, 1.5), (1010, 680, 1.75), 2); D.a("#g-mancha2", e(9) + .4, 5, scale=1.32, transformOrigin="50% 100%")
    D.nota(e(9, "Creció"), "Dos semanas sin lavar aquí, y creció", 5)
    # 10 · tampoco es el patio
    D.va("#charco", e(10), 1.5); toma(D, "casa", e(10), e(10, "Van dos"), (260, 880, 1.7), (270, 880, 1.8)); D.sale("#patio-pend", e(10, "con una pendiente"), 1.2)
    toma(D, "casa", e(10, "Van dos"), fin, (800, 720, 1.05), (930, 780, 1.45), 4); D.cierra(fin)


def cap04(D, en, S):
    e = lambda i, f=None, m=0.0: en(4, i, f, m); fin = en(4, "fin")
    preparar(D, "casa", "pared", "electrico", "hojas"); base(D, "dia"); D.pon("#raya,#cable-ext,#calefactor", 0, opacity=1); D.js.append('tl.set("#g-mancha2",{scale:1.32,transformOrigin:"50% 100%"},0);')
    toma(D, "casa", 0, e(0, "y ya descartamos"), (1240, 720, 1.0), (1080, 760, 1.35)); toma(D, "pared", e(0, "y ya descartamos"), e(1), (1000, 600, 1.2), (1040, 620, 1.3))
    a = e(1, "Un multicontacto"); toma(D, "pared", e(1), a, (1330, 700, 1.5), (1420, 740, 1.8)); toma(D, "pared", a, e(2), (1380, 790, 1.7), (620, 830, 1.5), 3)
    D.pon("#pr-lup", e(2) - 1, opacity=1); D.pon("#wlup", e(2) - 1, attr={"transform": "translate(1290 985) scale(1.7)"}); toma(D, "pared", e(2), e(3), (1240, 640, 1.2), (1340, 690, 1.45)); vida(D, "wlup", e(2), e(3))
    a = e(2, "Lupita pone"); brazo(D, "wlup", "bd", a, -34, 1.0); D.sale("#calor", a + 1.6, .8); brazo(D, "wlup", "bd", e(2, "y la quita"), 0, .35)
    # 3 · el cable como tubo
    toma(D, "electrico", e(3), e(4), (960, 540, .96), (960, 600, 1.08)); D.a("#e-f1", e(3) - .5, 12, "none", x=720); D.a("#e-f2", e(3) - .5, 12, "none", x=720); D.sale("#e-rojo", e(3, "Uno delgado"), 3)
    # 4 · la pastilla
    toma(D, "electrico", e(4), e(5), (3160, 540, 1.0), (3160, 540, 1.12), 1.6); t = e(4, "se bota para"); D.a("#pastilla", t, .16, "power2.in", x=66); D.son("clic", t + .1, .35); D.sale("#e-salta", t, .5)
    t = e(4, "puso una más grande"); D.va("#e-salta", t - .8, .5); D.sale("#e-grande", t, .9)
    a = e(5, "Lo que sigue"); toma(D, "electrico", e(5), a, (3160, 560, 1.12), (3160, 560, 1.18)); toma(D, "pared", a, e(6), (900, 640, 1.05), (1100, 700, 1.2)); D.pon("#pr-lup,#calor", a - 1, opacity=0)
    # 6 · agua y electricidad
    b = e(6, "Mientras averiguan"); toma(D, "pared", e(6), b, (1180, 700, 1.4), (1230, 710, 1.6)); D.va("#cable-ext,#calefactor", e(6, "desconectan"), 1.2)
    c = e(6, "bajan la pastilla"); toma(D, "pared", b, c, (1100, 660, 1.2), (1100, 660, 1.25)); D.pon("#pastilla", c - 1, x=0); D.va("#e-grande", c + 4, .8)
    toma(D, "electrico", c, e(7), (3160, 540, 1.05), (3160, 540, 1.2)); D.a("#pastilla", c + .8, .16, "power2.in", x=66); D.son("clic", c + .9, .35); D.sale("#e-ok", e(6, "regrese la pastilla"), .7); D.nota(e(6, "llaman a un electricista"), "Lo revisa un electricista", 5)
    # 7-8 · la hoja «esto primero»
    D.pon("#h1", e(7) - 1, opacity=1); D.sale("#h1-0", e(7) + .4, .8); D.sale("#h1-1", e(7) + 2.4, .8); toma(D, "hojas", e(7), e(8), (290, 440, 1.35), (280, 420, 1.55)); toma(D, "pared", e(8), fin, (960, 560, 1.0), (1000, 620, 1.2)); D.cierra(fin)


def cap05(D, en, S):
    e = lambda i, f=None, m=0.0: en(5, i, f, m); fin = en(5, "fin")
    preparar(D, "casa", "medidor", "tanque"); base(D, "noche")
    toma(D, "casa", 0, e(1), (1500, 690, .62), (1300, 720, .85))
    toma(D, "casa", e(1), e(2), (1000, 760, 1.4), (840, 780, 1.8), 4); D.a("#muro-luz", e(1, "Y acuérdate"), 1.4, opacity=.5); D.a("#muro-luz", e(2) + 1, 1.4, opacity=0)
    toma(D, "casa", e(2), e(3), (1000, 740, 1.2), (1100, 720, 1.1))
    # 3 · primera prueba: el medidor
    D.a("#cielo-noche,#noche-casa,#ven-noche,#halo-casa", e(3) - .8, 2.5, opacity=0); D.pon("#cielo-dia", e(3) - .9, opacity=1)
    a = e(3, "y Toño sale"); toma(D, "casa", e(3), a, (2700, 640, .8), (2850, 640, .95), 3); D.sale("#ruta-calle", e(3) + 1.5, .8); corre(D, "ruta-calle", e(3) + 1.5, a)
    toma(D, "medidor", a, e(4), (960, 560, 1.0), (1000, 620, 1.12)); vida(D, "mton", a, e(5)); toma(D, "medidor", e(4), e(5), (1000, 590, 1.0), (1060, 690, 1.35), 2); D.sale("#md-vec", e(4, "con el vecino"), .9); vida(D, "mvec", e(4, "con el vecino"), e(5)); D.sale("#md-nada", e(4, "El medidor no"), .7)
    # 5 · falta la otra mitad del camino
    b = e(5, "y luego baja"); D.pon("#ruta-calle", e(5) - 1, opacity=0); toma(D, "casa", e(5), b, (2300, 620, .72), (2200, 640, .75)); D.sale("#ruta-calle", e(5, "El agua llega"), .7); corre(D, "ruta-calle", e(5, "El agua llega"), b)
    toma(D, "casa", b, e(6), (1500, 600, .85), (1450, 600, .9), 3); D.va("#ruta-calle", b, .8); D.sale("#ruta-casa", b, .8); corre(D, "ruta-casa", b, e(6))
    # 6 · la cinta en el tinaco
    toma(D, "tanque", e(6), e(6, "Nadie usa"), (960, 540, .92), (900, 480, 1.25)); D.a("#tq-llave", e(6, "cierran la llave"), .8, rotation=90, transformOrigin="50% 50%"); D.a("#tq-tapa", e(6) + 3, 1, x=-330, y=-10); D.sale("#tq-cinta", e(6, "con un pedazo"), .7); D.a("#tq-tapa", e(6, "y vuelve a poner"), 1.2, x=0, y=0)
    n = e(6, "Nadie usa"); D.sale("#tq-noche", n, 3); D.a("#tq-agua", n + 1, e(7) - n, "none", y=36); toma(D, "tanque", n, e(7), (960, 520, 1.05), (960, 500, 1.12))
    # 7-9 · en la mañana
    D.pon("#ruta-casa", e(6) + 1, opacity=0); D.pon("#azo-ton", e(7) - 1, opacity=1); D.pon("#aton", e(7) - 1, attr={"transform": "translate(2570 458) scale(.92)"}); D.pon("#rec-lup", e(7) - 1, opacity=1)
    toma(D, "casa", e(7), e(8) - .2, (2650, 520, 1.1), (2680, 420, 1.4)); D.pon("#tq-dia", e(8) - 1, opacity=1); vida(D, "aton", e(7), e(8)); brazo(D, "rlup", "bd", e(7, "Lupita le grita"), -120)
    toma(D, "tanque", e(8), e(9), (900, 450, 1.7), (940, 450, 1.9)); D.sale("#tq-dedo", e(8) + .4, .8)
    a = e(9, "En algún lugar"); toma(D, "tanque", e(9), a, (960, 470, 1.6), (960, 540, 1.05)); toma(D, "casa", a, e(10), (1500, 600, .8), (1300, 680, 1.0)); D.pon("#azo-ton,#rec-lup", a - .6, opacity=0); D.sale("#ruta-casa", a, 1); corre(D, "ruta-casa", a, e(10))
    # 10-11 · descartar el sanitario
    D.va("#ruta-casa", e(10), .8); toma(D, "casa", e(10), e(10, "En la mañana"), (640, 800, 1.7), (620, 830, 2.1)); rodea(D, "f-san", e(10, "porque un sanitario"), 9); D.nota(e(10, "con la llavecita"), "Segunda noche: llave del sanitario cerrada", 5)
    toma(D, "tanque", e(10, "En la mañana"), e(11), (900, 460, 1.5), (930, 450, 1.7)); toma(D, "casa", e(11), e(12), (1100, 700, 1.0), (1050, 720, 1.1)); D.sale("#ruta-casa", e(11, "Es un tubo"), .6); corre(D, "ruta-casa", e(11), e(12) + 1)
    # 12-13
    toma(D, "tanque", e(12), e(13), (960, 520, 1.0), (880, 460, 1.4)); D.nota(e(12, "Un pedazo de cinta"), "Un pedazo de cinta y una noche", 6)
    D.pon("#ruta-casa", e(13) - 1, opacity=0); toma(D, "casa", e(13), fin, (1200, 760, 1.2), (1150, 850, 1.6), 3); D.cierra(fin)


def cap06(D, en, S):
    e = lambda i, f=None, m=0.0: en(6, i, f, m); fin = en(6, "fin")
    preparar(D, "piso", "casa", "pared"); base(D, "dia")
    toma(D, "piso", 0, e(1), (1000, 560, 1.0), (1080, 600, 1.12)); D.sale("#ps-oferta", 1.6, .9); D.sale("#ps-nuevas", e(0, "Quería ponerla"), 1.6)
    a = e(1, "Si la de abajo"); toma(D, "piso", e(1), e(2), (960, 640, 1.05), (960, 560, 1.2)); D.va("#ps-oferta", e(1), .8); D.va("#ps-nuevas", a - 2, 1.6)
    # la moneda: el sonido explica solo
    toma(D, "piso", e(2), e(3), (960, 640, 1.1), (960, 660, 1.25)); D.sale("#moneda", e(2, "una moneda"), .6)

    def toca(t, x, y, hueco):
        D.a("#moneda", t - .55, .45, "power1.inOut", x=x, y=y); D.a("#moneda-g", t - .16, .08, "power1.out", y=-46); D.a("#moneda-g", t - .07, .07, "power2.in", y=0); D.son("hueco" if hueco else "seco", t, .75 if hueco else .55)
        D.js.append(f'tl.fromTo("#onda",{{opacity:.9,scale:.4,transformOrigin:"50% 50%"}},{{opacity:0,scale:{1.9 if hueco else 1.1},duration:{.9 if hueco else .4},ease:"power1.out",immediateRender:false}},{t:.3f});')
    D.pon("#moneda", 0, x=700, y=900)
    b = e(2, "suena seca"); toca(b + 1.35, 700, 900, 0)
    b = e(2, "suena hueca"); toca(b + 1.0, 960, 385, 1); b = e(2, "Toño y Lupita"); [toca(b + 1.0 + k * 1.15, x, y, 0) for k, (x, y) in enumerate([(520, 960), (900, 960), (1320, 740)])]
    toma(D, "piso", e(3), e(4), (960, 760, 1.1), (960, 420, 1.45), 2.5)
    toca(e(3, "Cerca de la puerta") + 1.6, 900, 1000, 0); toca(e(3, "En medio") + 1.4, 960, 720, 0); h = e(3, "hay cinco losetas")
    for k in range(5): toca(h + .3 + k * .72, 540 + k * 210, 385, 1)
    D.sale("#ps-hueco", h, 3)
    toma(D, "casa", e(4), e(5), (1000, 860, 1.7), (980, 910, 2.1)); D.sale("#hum-piso", e(4, "También"), 1.6)
    # 5 · el otro camino
    t = e(5); D.va("#moneda", t - 1, .3); toma(D, "piso", t, e(6), (960, 640, 1.0), (960, 500, 1.2)); D.sale("#ps-nuevas", e(5, "la ponen"), 1.4); D.sale("#ps-mancha", e(5, "la mancha vuelve"), 1.8); D.sale("#ps-rota", e(5, "hay que romper"), 1.0); D.nota(e(5, "Tres cobros"), "Tres cobros por un tubo", 3)
    # 6-8
    toma(D, "casa", e(6), e(7), (1300, 780, 1.05), (1200, 800, 1.2)); a = e(7, "pregunta qué hay"); toma(D, "pared", e(7), e(8), (980, 560, 1.0), (1000, 640, 1.2)); D.nota(a, "¿Qué hay detrás? ¿Qué hay debajo?", 5.5); D.nota(e(7, "El acabado va"), "El acabado va hasta el final", 6)
    D.pon("#ps-nuevas,#ps-mancha,#ps-rota,#ps-hueco", e(8) - 1, opacity=0); toma(D, "piso", e(8), fin, (1200, 640, 1.1), (1200, 640, 1.12)); D.sale("#ps-oferta", e(8) - .3, .4); D.va("#ps-oferta", e(8) + .8, 1.2); D.cierra(fin)


def cap07(D, en, S):
    e = lambda i, f=None, m=0.0: en(7, i, f, m); fin = en(7, "fin")
    preparar(D, "casa", "muro", "desague", "hojas"); base(D, "dia"); D.pon("#coc-ton", 0, opacity=1); vida(D, "cton", 0, e(3))
    toma(D, "casa", 0, e(1), (1850, 760, 1.35), (1880, 760, 1.6)); brazo(D, "cton", "bd", e(0, "Quiere tirar"), -80); brazo(D, "cton", "bd", e(1), 0); D.sale("#muro-coc", e(0, "Quiere tirar"), 1.0)
    toma(D, "casa", e(1), e(2), (1850, 740, 1.7), (1855, 740, 1.9))
    a = e(2, "Por fuera"); toma(D, "casa", e(2), a, (1640, 720, .95), (1700, 720, 1.05)); toma(D, "casa", a, e(3), (1850, 720, 1.6), (1850, 720, 1.85))
    # 3 · Blocky en su lugar
    t = e(3); toma(D, "muro", t, e(4), (960, 560, .96), (1080, 600, 1.3)); D.js.append(f'BL.idle(tl,"bm-",{t:.2f},{e(4)-t:.2f});BL.asentir(tl,"bm-",{t+1.2:.2f});')
    D.sale("#m-peso", e(3, "arriba de mí"), 1.2); q = e(3, "Antes de quitarme"); D.js.append(f'BL.mirar(tl,"bm-",{q:.2f},{{dx:0,dy:-14}});BL.mirar(tl,"bm-",{q+2.6:.2f},{{dx:0,dy:0}});')
    toma(D, "muro", e(4), e(5), (860, 560, .98), (820, 560, 1.06)); D.sale("#m-ing", e(4) + .3, 1.0); D.va("#m-peso", e(4, "qué viga") - 1, .6); D.sale("#m-viga", e(4, "qué viga"), 1.2); D.nota(e(4) + 1, "Lo decide un estructurista", 6)
    # 5-6 · el desagüe
    toma(D, "desague", e(5), e(6), (960, 640, .95), (1000, 720, 1.08)); corre(D, "ds-bien", e(5), e(6) + 3); D.sale("#ds-cota", e(5, "Unos dos"), .8)
    a = e(6, "Entonces alguien"); toma(D, "desague", e(6), e(7), (1000, 700, 1.0), (900, 660, 1.08)); D.va("#ds-bien,#ds-cota", a, 1.0); D.sale("#ds-mal", a + .4, 1.2)
    # 7-8
    b = e(7, "La cocina se va"); toma(D, "casa", e(7), b, (2100, 760, 1.4), (2130, 780, 1.6)); D.pon("#h4,#h4-0,#h4-1", b - 1, opacity=1); D.sale("#h4-2", b + .6, .8); toma(D, "hojas", b, e(8), (1630, 460, 1.4), (1640, 440, 1.55))
    D.pon("#coc-ton,#muro-coc", b, opacity=0); toma(D, "casa", e(8), fin, (1100, 740, 1.2), (930, 840, 1.9)); D.cierra(fin)


def cap08(D, en, S):
    e = lambda i, f=None, m=0.0: en(8, i, f, m); fin = en(8, "fin")
    preparar(D, "casa", "pared", "dentro", "tanque"); base(D, "dia"); D.pon("#raya", 0, opacity=1); D.js.append('tl.set("#g-mancha2",{scale:1.32,transformOrigin:"50% 100%"},0);')
    a = e(0, "Trae un aparato"); D.sale("#ban-plo", e(0, "se mete al baño") - .4, 1.0); vida(D, "bplo", e(0, "se mete al baño"), a); toma(D, "casa", 0, a, (900, 700, 1.1), (740, 760, 1.7)); D.pon("#pr-plo", a - 1, opacity=1); vida(D, "wplo", a, e(1))
    toma(D, "pared", a, e(1), (900, 540, 1.0), (930, 580, 1.15)); brazo(D, "wplo", "bd", a, -88, 1.2); D.sale("#cruz", e(0, "Marca una cruz"), 1.0); brazo(D, "wplo", "bd", e(0, "y dice"), 0, 1)
    D.va("#pr-plo", e(1) - .6, .8); toma(D, "pared", e(1), e(2), (1000, 600, 1.7), (1000, 600, 2.3), 1.2); D.son("golpe", e(1) + .7, .3); D.son("golpe", e(1) + 1.6, .3)
    # 2 · la gota. Sin golpe de efecto: se deja oír
    toma(D, "dentro", e(2), e(3), (960, 540, .98), (980, 560, 1.35)); t = e(2, "cuelga una gota") + .5; k = 0
    while t < e(4) - .8:
        paso = 1.25 if k else 2.2
        D.js.append(f'tl.fromTo("#gota1",{{opacity:0,scale:.3,y:-18,transformOrigin:"50% 0%"}},{{opacity:1,scale:1,y:0,duration:{paso*.5:.2f},ease:"sine.out",immediateRender:false}},{t:.3f}).to("#gota1",{{y:400,duration:.42,ease:"power2.in"}},{t+paso*.55:.3f}).set("#gota1",{{opacity:0}},{t+paso*.55+.43:.3f});')
        D.son("gota", t + paso * .55 + .4, .42 if t < e(3) else .3); t += paso; k += 1
    toma(D, "dentro", e(3), e(4), (970, 560, 1.3), (970, 570, 1.5))
    toma(D, "pared", e(4), e(5), (980, 560, 1.05), (1000, 640, 1.3)); D.pon("#cruz", e(4) - 1, opacity=1)
    # 5-6 · cambiar, probar, esperar
    a = e(5, "Y antes de tapar"); toma(D, "dentro", e(5), a, (960, 540, 1.0), (960, 540, 1.1)); c = e(5, "Cambian el tramo"); D.va("#dn-viejo,#dn-humedo", c, 1.2); D.sale("#dn-nuevo", c, 1.2)
    toma(D, "dentro", a, e(7), (1200, 520, 1.25), (1250, 520, 1.6), 3); D.sale("#dn-man", e(5, "ponen un manómetro"), .8); D.pon("#dn-aguja", 0, rotation=-120, svgOrigin="1350 494"); D.a("#dn-aguja", e(5, "ponen un manómetro") + 1, 2.4, rotation=35, svgOrigin="1350 494"); D.sale("#dn-hora", e(5, "y esperan"), .7)
    # 7 · dejar secar
    D.pon("#cruz,#g-mancha,#mano", e(7) - 1, opacity=0); D.pon("#g-mancha2", e(7) - 1, opacity=0); D.pon("#resane", e(7) - 1, opacity=1); toma(D, "pared", e(7), e(8), (960, 560, 1.0), (1000, 620, 1.22)); D.a("#resane", e(7, "Hay que dejarlo"), 8, opacity=.35); D.nota(e(7, "Puede tomar semanas"), "Secar puede tomar semanas", 4.5)
    # 8 · la cinta otra vez
    n = e(8, "En la mañana"); D.pon("#tq-noche,#tq-cinta", 0, opacity=1); toma(D, "tanque", e(8), fin, (900, 470, 1.25), (930, 450, 1.6)); D.sale("#tq-dia", n - .4, 1.4); D.sale("#tq-igual", e(8, "exactamente"), .8); D.cierra(fin)


def cap09(D, en, S):
    e = lambda i, f=None, m=0.0: en(9, i, f, m); fin = en(9, "fin")
    preparar(D, "casa", "hojas", "piso", "trato"); base(D, "tarde", sala=True); D.pon("#mancha-casa,#ps-m0", 0, opacity=0); D.pon("#ahorro", 0, opacity=1); vida(D, "lup", 0, e(1), .3); vida(D, "ton", 0, e(1), 1.7)
    toma(D, "casa", 0, e(1), (1520, 760, 1.7), (1570, 760, 2.1)); D.nota(e(0, "qué pasa si no"), "¿Qué pasa si no lo arreglo?", 3)
    X = [270, 730, 1190, 1650]; Y = [530, 556, 530, 556]

    def hoja(k, t, t2, frases):
        toma(D, "hojas", t, t2, (X[k], Y[k] - 60, 1.35), (X[k] + 20, Y[k] - 70, 1.5)); D.sale(f"#h{k+1}", t - .3, .8)
        for j, f in enumerate(frases): D.sale(f"#h{k+1}-{j}", f, .8)
    hoja(0, e(1), e(2), [e(1, "El calentador"), e(1, "y los cables"), e(1, "Junto va")])
    m = e(2, "El agua es paciente"); hoja(1, e(2), m, [e(2, "La fuga"), e(2, "Sigue la azotea"), e(2, "y la pendiente")]); toma(D, "casa", m, e(3), (1000, 700, .85), (900, 760, 1.05)); D.pon("#g-lupita,#g-tono", m - 1, opacity=0)
    for i, t in (("f-fuga", m + .6), ("f-azo", m + 1.4), ("f-patio", m + 2.2)): rodea(D, i, t, 5)
    hoja(2, e(3), e(4), [e(3, "van a pasar un tubo"), e(3, "o un cable")]); hoja(3, e(4), e(5), [e(4, "El piso"), e(4, "la pintura"), e(4, "la cocina")])
    toma(D, "hojas", e(5), e(6), (960, 540, .98), (960, 540, 1.05), 3)
    # 6 · la obra grande
    b = e(6, "El piso completo"); toma(D, "casa", e(6), b, (1500, 520, .9), (1500, 460, 1.2)); rodea(D, "f-azo", e(6, "Es la azotea"), 5); toma(D, "piso", b, e(6, "Arreglar lo invisible"), (960, 560, 1.0), (960, 460, 1.3)); D.sale("#ps-hueco", b + 1, 1.2)
    toma(D, "casa", e(6, "Arreglar lo invisible"), e(7), (1500, 680, .7), (1500, 680, .78))
    # 7 · por escrito
    toma(D, "trato", e(7), fin, (960, 520, 1.0), (960, 640, 1.12))
    for k, f in enumerate(["Qué incluye", "qué no incluye", "con qué material", "y en cuánto", "Dan un anticipo", "lo van pagando"]): D.sale(f"#tr-{k}", e(7, f), .7)
    D.sale("#tr-firma", e(7, "Un trato claro"), 1.4); D.cierra(fin)


def cap10(D, en, S):
    e = lambda i, f=None, m=0.0: en(10, i, f, m); fin = en(10, "fin")
    preparar(D, "pared"); base(D, "noche", mancha=False); D.pon("#raya", 0, opacity=.8); D.pon("#noche-pared", 0, opacity=1); D.pon("#halo-pared", 0, opacity=.55)
    toma(D, "pared", 0, e(1), (960, 540, 1.0), (980, 580, 1.1)); toma(D, "pared", e(1), e(2), (1010, 720, 1.6), (1020, 740, 1.8), 3.5); toma(D, "pared", e(2), e(4), (980, 600, 1.15), (960, 560, 1.05), 4)
    t = e(4); D.sale("#pr-bk", t - .8, 1.2); D.a("#noche-pared", t - 1, 3, opacity=.8); toma(D, "pared", t, fin, (860, 600, 1.12), (880, 610, 1.18)); D.js.append(f'BL.idle(tl,"bw-",{t-.8:.2f},{fin-t-1:.2f});')
    D.js.append(f'BL.saludar(tl,"bw-",{e(4,"Que descanses"):.2f},{{n:2}});'); D.cierra(fin)
