"""Mundo «croquis»: detalles técnicos dibujados a línea sobre papel de plano azul, con cotas, que se trazan en pantalla.
Se alimenta con las medidas del dibujo 2D real del proyecto (planos del caso). Cada dibujo devuelve grupos en orden;
build.py reparte el tiempo de cada grupo (o lo ata a una palabra con props["en"][<grupo>]).

Zona útil 9:16: dibujo en y 360–1110, subtítulos en 1240–1410 (subs_top del episodio) y ficha técnica en y 1450–1710.
Tipos de elemento: trazo (se dibuja), relleno (aparece), cota (línea + texto), texto (aparece)."""
from html import escape

AZUL, LINEA, CYAN, AMAR, ROJO, VERDE = "#0b2a5b", "#e6f0ff", "#7dd3fc", "#facc15", "#f87171", "#4ade80"
FUENTE = "Montserrat, sans-serif"
Y_FICHA = 1450        # ficha bajo los subtítulos (el episodio de caso real sube los subtítulos a 1240)


class Dibujo:
    def __init__(self, P):
        self.P, self.n, self.grupos, self.defs = P, 0, [], []

    def grupo(self, nombre):
        self.grupos.append((nombre, []))
        return self

    def _add(self, tipo, svg_fn):
        eid = f"{self.P}k{self.n}"; self.n += 1
        self.grupos[-1][1].append((eid, tipo))
        return svg_fn(eid)

    def trazo(self, d, color=LINEA, ancho=4, guion=None):
        if guion:                                  # punteada: aparece (el trazo animado usaría el mismo dasharray)
            return self.relleno(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-dasharray="{guion}"/>')
        extra = ""
        return self._add("trazo", lambda i: f'<path id="{i}" d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" '
                                            f'stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"{extra}/>')

    def rect(self, x, y, w, h, **k):
        return self.trazo(f"M{x:.1f},{y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z", **k)

    def relleno(self, svg_sin_id):
        return self._add("relleno", lambda i: f'<g id="{i}" opacity="0">{svg_sin_id}</g>')

    def texto(self, x, y, t, tam=30, color=LINEA, ancla="middle", peso=800, fondo=None):
        t = escape(t)
        caja = ""
        if fondo:
            w = 0.62 * tam * len(t) + 24
            x0 = x - w / 2 if ancla == "middle" else (x - w if ancla == "end" else x - 12)
            caja = f'<rect x="{x0:.1f}" y="{y - tam * 0.95:.1f}" width="{w:.1f}" height="{tam * 1.3:.1f}" rx="8" fill="{fondo}"/>'
        return self._add("texto", lambda i: f'<g id="{i}" opacity="0">{caja}<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-family="{FUENTE}" '
                                            f'font-weight="{peso}" font-size="{tam}" text-anchor="{ancla}">{t}</text></g>')

    def cota_h(self, x1, x2, y, t, color=AMAR, tam=28, arriba=True):
        ty = y - 12 if arriba else y + tam + 6
        def s(i):
            return (f'<g id="{i}" opacity="0"><path d="M{x1},{y}H{x2}M{x1},{y - 14}V{y + 14}M{x2},{y - 14}V{y + 14}'
                    f'M{x1 - 8},{y + 8}L{x1 + 8},{y - 8}M{x2 - 8},{y + 8}L{x2 + 8},{y - 8}" stroke="{color}" stroke-width="3" fill="none"/>'
                    f'<text x="{(x1 + x2) / 2:.1f}" y="{ty}" fill="{color}" font-family="{FUENTE}" font-weight="800" font-size="{tam}" text-anchor="middle">{escape(t)}</text></g>')
        return self._add("cota", s)

    def cota_v(self, x, y1, y2, t, color=AMAR, tam=28, izq=True):
        tx = x - 14 if izq else x + 14
        def s(i):
            return (f'<g id="{i}" opacity="0"><path d="M{x},{y1}V{y2}M{x - 14},{y1}H{x + 14}M{x - 14},{y2}H{x + 14}'
                    f'M{x - 8},{y1 + 8}L{x + 8},{y1 - 8}M{x - 8},{y2 + 8}L{x + 8},{y2 - 8}" stroke="{color}" stroke-width="3" fill="none"/>'
                    f'<text x="{tx}" y="{(y1 + y2) / 2 + tam * 0.35:.1f}" fill="{color}" font-family="{FUENTE}" font-weight="800" font-size="{tam}" '
                    f'text-anchor="{"end" if izq else "start"}">{escape(t)}</text></g>')
        return self._add("cota", s)

    def llamada(self, x1, y1, x2, y2, t, color=AMAR, tam=28, ancla=None):
        ancla = ancla or ("start" if x2 >= x1 else "end")
        out = self.trazo(f"M{x1},{y1}L{x2},{y2}H{x2 + (30 if ancla == 'start' else -30)}", color=color, ancho=3)
        out += self.relleno(f'<circle cx="{x1}" cy="{y1}" r="7" fill="{color}"/>')
        out += self.texto(x2 + (40 if ancla == "start" else -40), y2 + tam * 0.35, t, tam=tam, color=color, ancla=ancla)
        return out


ANONIMO = False


def ficha(d, titulo, lineas, hoja="PROYECTO · PF-01"):
    """Cuadro de datos tipo pie de plano, bajo los subtítulos."""
    if ANONIMO:                                    # sin nombre del cliente: solo la clave de hoja
        pass
    y0, alto = Y_FICHA, 104 + 52 * len(lineas)
    s = d.grupo("ficha").relleno(f'<rect x="70" y="{y0}" width="940" height="{alto}" rx="18" fill="#071d40" stroke="{CYAN}" stroke-width="3"/>')
    s += d.texto(100, y0 + 56, titulo, tam=40, color=AMAR, ancla="start", peso=900)
    s += d.texto(980, y0 + 52, hoja, tam=24, color=CYAN, ancla="end", peso=700)
    s += d.trazo(f"M100,{y0 + 78}H980", color=CYAN, ancho=2)
    for k, ln in enumerate(lineas):
        s += d.texto(100, y0 + 124 + 52 * k, ln, tam=32, color=LINEA, ancla="start", peso=700)
    return s


def papel(P):
    lin = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920"/>' for x in range(0, 1081, 40))
    lin += "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}"/>' for y in range(0, 1921, 40))
    grueso = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920"/>' for x in range(0, 1081, 200))
    grueso += "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}"/>' for y in range(0, 1921, 200))
    return (f'<rect width="1080" height="1920" fill="{AZUL}"/><g stroke="#16407f" stroke-width="1">{lin}</g>'
            f'<g stroke="#1f5299" stroke-width="2">{grueso}</g>'
            f'<rect x="30" y="30" width="1020" height="1860" fill="none" stroke="#2b66b5" stroke-width="3"/>')


def _rayado(x, y, w, h, paso=18, color="#2b66b5"):
    lineas = []
    for k in range(-int(h), int(w), paso):
        x1, y1 = x + max(k, 0), y + max(-k, 0)
        x2, y2 = x + min(k + h, w), y + min(h, w - k)
        if x2 > x1:
            lineas.append(f"M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}")
    return f'<path d="{"".join(lineas)}" stroke="{color}" stroke-width="2" fill="none"/>'


# ----------------------------------------------------------------------------------------------------------
def alzado(d, cfg):
    """PF02 vista de fachada: frente 6.000 m (cotas del plano)."""
    k, x0, y0 = 140.0, 120.0, 1000.0               # 140 px por metro; y0 = nivel de banqueta
    X = lambda m: x0 + m * k
    Y = lambda m: y0 - m * k
    s = d.grupo("terreno").trazo(f"M60,{y0}H1020", color=LINEA, ancho=5)
    s += d.relleno(f'<g>{_rayado(40, Y(3.2), x0 - 40, 3.2 * k)}{_rayado(X(6.0), Y(3.2), 1040 - X(6.0), 3.2 * k)}</g>')
    s += d.texto(80, Y(3.35), "VECINO", tam=24, color=CYAN, ancla="start")
    s += d.texto(1000, Y(3.35), "VECINO", tam=24, color=CYAN, ancla="end")
    s += d.trazo(f"M{X(0)},{y0 + 10}V{Y(4.2)}", color=ROJO, ancho=3, guion="10 8")
    s += d.trazo(f"M{X(6.0)},{y0 + 10}V{Y(4.2)}", color=ROJO, ancho=3, guion="10 8")
    s += d.texto(540, y0 + 34, "BANQUETA · VÍA PÚBLICA — NO SE TOCA", tam=24, color=VERDE)
    # cochera: muro izquierdo, losa en volado y fondo
    s += d.grupo("losa").rect(X(0), Y(2.48), 0.15 * k, 2.48 * k)
    s += d.rect(X(0), Y(3.10), 3.45 * k, 0.60 * k)
    s += d.rect(X(0.85), Y(2.10), 0.95 * k, 2.10 * k, color=CYAN, ancho=3)          # ventana del fondo
    s += d.rect(X(1.90), Y(2.10), 0.85 * k, 2.10 * k, color=CYAN, ancho=3)          # puerta del fondo
    s += d.texto(X(1.72), Y(2.80) + 10, "LOSA NUEVA", tam=30, color=AMAR, fondo="#071d40")
    # columna forrada (1.20 m) con hiladas de 0.60
    s += d.grupo("columna").rect(X(2.85), Y(3.90), 1.20 * k, 3.90 * k, ancho=5)
    for h in range(1, 7):
        s += d.trazo(f"M{X(2.85)},{Y(h * 0.60)}h{1.20 * k}", color=CYAN, ancho=2)
    s += d.texto(X(3.45), Y(4.02), "PORCELANATO", tam=26, color=AMAR)
    # volumen derecho, celosía de duelas y pilastra
    s += d.grupo("celosia").rect(X(4.05), Y(3.40), 1.95 * k, 3.40 * k)
    for j in range(18):
        xd = X(4.10) + j * (1.75 * k / 18)
        s += d.trazo(f"M{xd + 2:.1f},{Y(2.40)}V{Y(0.12)}", color=LINEA, ancho=6)
    s += d.rect(X(5.85), Y(2.50), 0.15 * k, 2.50 * k)
    s += d.relleno(f'<path d="M{X(4.10)},{Y(0.12)}H{X(5.85)}" stroke="{VERDE}" stroke-width="10"/>')
    # cotas
    s += d.grupo("cotas").cota_h(X(0), X(6.0), Y(4.45), "6.00 m")
    s += d.cota_h(X(0.15), X(2.85), Y(-0.55), "2.70", arriba=False)
    s += d.cota_h(X(2.85), X(4.05), Y(-0.55), "1.20", arriba=False)
    s += d.cota_h(X(4.05), X(5.85), Y(-0.55), "1.825", arriba=False)
    s += d.cota_v(X(0) - 26, y0, Y(2.50), "2.50")
    s += d.cota_v(X(6.0) + 26, y0, Y(3.615), "3.615", izq=False)
    if cfg.get("extra") == "amplitud":
        fl = lambda x1, y1, x2, y2: (f"M{x1},{y1}L{x2},{y2}" + (f"M{x2 - 14},{y2 + 22}L{x2},{y2}L{x2 + 14},{y2 + 22}" if x1 == x2 else f"M{x2 - 22},{y2 - 14}L{x2},{y2}L{x2 - 22},{y2 + 14}"))
        s += d.grupo("verticales").trazo(fl(X(3.45), Y(0.4), X(3.45), Y(3.7)), color=AMAR, ancho=7)
        s += d.trazo(fl(X(5.0), Y(0.4), X(5.0), Y(3.2)), color=AMAR, ancho=7)
        s += d.texto(540, 440, "LÍNEAS VERTICALES = MÁS ALTURA", tam=30, color=AMAR, fondo="#071d40")
        s += d.grupo("horizontal").trazo(fl(X(0.1), Y(3.32), X(3.35), Y(3.32)), color=VERDE, ancho=7)
        s += d.texto(X(1.95), Y(3.32) - 22, "LOSA = SOMBRA", tam=26, color=VERDE, fondo="#071d40")
    s += ficha(d, cfg.get("titulo", "VISTA DE FACHADA"), cfg.get("lineas", [
        "Frente de 6.00 m entre colindancias", "Cochera libre 2.70 × 2.50 m", "Columna 1.20 m · celosía 1.825 m"]))
    return s


def columna(d, cfg):
    """Columna C-1 15×20 cm: 4 varillas #3, estribos #2 @ 20 cm (cuadro de columnas del plano)."""
    k, x0, y0 = 210.0, 150.0, 1000.0             # elevación 2.50 m
    w = 0.20 * k
    s = d.grupo("elevacion").trazo(f"M70,{y0}H460", ancho=5)
    s += d.rect(x0, y0 - 2.50 * k, w, 2.50 * k, ancho=5)
    for xv in (x0 + 8, x0 + w - 8):
        s += d.trazo(f"M{xv},{y0 + 40}V{y0 - 2.50 * k + 6}", color=ROJO, ancho=4)
    d.grupo("estribos")
    for j in range(13):
        yy = y0 - 0.05 * k - j * 0.20 * k
        if yy < y0 - 2.48 * k:
            break
        s += d.trazo(f"M{x0 + 4},{yy:.1f}h{w - 8}", color=AMAR, ancho=3)
    s += d.cota_v(x0 + w + 40, y0 - 0.25 * k, y0 - 0.45 * k, "@ 20 cm", izq=False)
    s += d.texto(x0 + w / 2, y0 - 2.50 * k - 22, "C-1", tam=34, color=AMAR, peso=900)
    # sección ampliada 15 × 20 cm
    sx, sy, e = 560.0, 430.0, 1500.0             # 1.5 px por mm
    bw, bh = 0.15 * e, 0.20 * e
    s += d.grupo("seccion").rect(sx, sy, bw * 1.6, bh * 1.6, ancho=6)
    W_, H_ = bw * 1.6, bh * 1.6
    r = 0.025 * e * 1.6
    s += d.trazo(f"M{sx + r},{sy + r}h{W_ - 2 * r}v{H_ - 2 * r}h{-(W_ - 2 * r)}Z l22,-22", color=AMAR, ancho=5)
    for cx, cy in ((sx + r + 14, sy + r + 14), (sx + W_ - r - 14, sy + r + 14), (sx + r + 14, sy + H_ - r - 14), (sx + W_ - r - 14, sy + H_ - r - 14)):
        s += d.relleno(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="13" fill="{ROJO}"/>')
    s += d.grupo("cotas").cota_h(sx, sx + W_, sy - 30, "15 cm")
    s += d.cota_v(sx - 30, sy, sy + H_, "20 cm")
    s += d.llamada(sx + W_ - r - 14, sy + H_ - r - 14, sx + W_ + 40, sy + H_ + 70, "4 VARILLAS #3", color=ROJO, ancla="end")
    s += d.llamada(sx + W_ - r, sy + H_ * 0.5, sx + W_ + 30, sy + H_ * 0.5 - 120, "ESTRIBO #2", ancla="end")
    s += ficha(d, cfg.get("titulo", "COLUMNA C-1"), cfg.get("lineas", [
        "Sección 15 × 20 cm", "Armado 4 varillas #3 · desplante 4#3", "Estribos #2 a cada 20 cm"]))
    return s


def porcelanato(d, cfg):
    """Forro de la columna: piezas de 60 × 120 cm en 6 hiladas, junta de 3 mm."""
    k, x0, y0 = 165.0, 190.0, 1010.0
    w, alto = 1.20 * k, 3.615 * k
    s = d.grupo("muro").rect(x0, y0 - alto, w, alto, ancho=5)
    s += d.trazo(f"M70,{y0}H520", ancho=5)
    d.grupo("piezas")
    for h in range(6):
        yy = y0 - (h + 1) * 0.60 * k
        s += d.relleno(f'<rect x="{x0 + 3}" y="{yy + 2:.1f}" width="{w - 6}" height="{0.60 * k - 4:.1f}" fill="url(#{d.P}pz)" stroke="{CYAN}" stroke-width="2"/>')
    s += d.grupo("cotas").cota_h(x0, x0 + w, y0 - alto - 26, "1.20 m")
    s += d.cota_v(x0 - 28, y0 - 0.60 * k, y0 - 1.20 * k, "0.60")
    s += d.cota_v(x0 + w + 28, y0, y0 - alto, "6 HILADAS", izq=False)
    # detalle de junta ampliado
    cx, cy = 790.0, 640.0
    s += d.grupo("junta").relleno(f'<circle cx="{cx}" cy="{cy}" r="190" fill="#071d40" stroke="{AMAR}" stroke-width="5"/>')
    s += d.trazo(f"M{x0 + w},{y0 - 1.20 * k}L{cx - 190 * 0.8},{cy + 190 * 0.6}", color=AMAR, ancho=3, guion="8 8")
    s += d.relleno(f'<rect x="{cx - 160}" y="{cy - 150}" width="140" height="300" fill="url(#{d.P}pz)"/>')
    s += d.relleno(f'<rect x="{cx + 20}" y="{cy - 150}" width="140" height="300" fill="url(#{d.P}pz)"/>')
    s += d.relleno(f'<rect x="{cx - 20}" y="{cy - 150}" width="40" height="300" fill="#111"/>')
    s += d.texto(cx, cy - 200, "JUNTA 3 mm", tam=32, color=AMAR, peso=900)
    s += d.texto(cx, cy + 236, "BOQUILLA SIN ARENA", tam=28, color=LINEA)
    s += ficha(d, cfg.get("titulo", "FORRO DE COLUMNA"), cfg.get("lineas", [
        "Porcelanato negro 60 × 120 cm", "Adhesivo para porcelanato", "Junta 3 mm con boquilla sin arena"]))
    return s


def celosia(d, cfg):
    """Celosía de duelas verticales 1.825 m con jardinera iluminada."""
    k, x0, y0 = 430.0, 150.0, 1000.0              # 1.825 m → 785 px
    W_ = 1.825 * k
    alto = 1.40 * k                                # tramo representado (corte superior)
    s = d.grupo("marco").trazo(f"M70,{y0}H1010", ancho=5)
    s += d.rect(x0, y0 - alto, W_, alto, color=CYAN, ancho=3, guion="10 8")
    d.grupo("duelas")
    n = 18
    for j in range(n):
        xd = x0 + 8 + j * (W_ - 16) / n
        s += d.relleno(f'<rect x="{xd:.1f}" y="{y0 - alto + 10:.1f}" width="{(W_ - 16) / n * 0.55:.1f}" height="{alto - 70:.1f}" fill="#c08457" stroke="{LINEA}" stroke-width="2"/>')
    s += d.grupo("jardinera").relleno(f'<rect x="{x0}" y="{y0 - 60}" width="{W_}" height="60" fill="#14532d" stroke="{VERDE}" stroke-width="3"/>')
    for j in range(4):
        lx = x0 + 100 + j * (W_ - 200) / 3
        s += d.relleno(f'<path d="M{lx:.1f},{y0 - 60}l-60,-200h120Z" fill="{AMAR}" fill-opacity="0.35"/>')
    s += d.grupo("cotas").cota_h(x0, x0 + W_, y0 - alto - 30, "1.825 m")
    s += d.cota_h(x0 + 8, x0 + 8 + 2 * (W_ - 16) / n, y0 + 90, "@ 10 cm", tam=24, color=AMAR, arriba=False)
    s += d.texto(640, y0 + 40, "JARDINERA CON LUZ", tam=26, color=VERDE)
    s += ficha(d, cfg.get("titulo", "CELOSÍA DE DUELAS"), cfg.get("lineas", [
        "Ancho 1.825 m entre columna y pilastra", "Privacidad sin cerrar el paso del aire", "Jardinera lineal con luz al pie"]))
    return s


def presupuesto(d, cfg):
    """Lista de materiales del proyecto (cantidades e importes del listado real)."""
    filas = cfg.get("filas", [])
    s = d.grupo("encabezado").texto(540, 430, cfg.get("titulo", "LISTADO DE MATERIALES"), tam=46, color=AMAR, peso=900)
    s += d.trazo("M90,460H990", color=CYAN, ancho=3)
    y = 530
    for k, (mat, cant, imp) in enumerate(filas):
        s += d.grupo(f"fila{k}").texto(100, y, mat, tam=32, ancla="start", peso=700)
        s += d.texto(700, y, cant, tam=32, color=CYAN, ancla="end", peso=800)
        s += d.texto(980, y, imp, tam=32, color=LINEA, ancla="end", peso=800)
        s += d.trazo(f"M100,{y + 22}H980", color="#2b66b5", ancho=2)
        y += 86
    s += d.grupo("total").relleno(f'<rect x="90" y="{y - 20}" width="900" height="110" rx="14" fill="{AMAR}"/>')
    s += d.texto(120, y + 54, "TOTAL MATERIALES", tam=36, color="#111827", ancla="start", peso=900)
    s += d.texto(960, y + 54, cfg.get("total", ""), tam=44, color="#111827", ancla="end", peso=900)
    s += d.texto(540, y + 150, cfg.get("nota", "Precios estimados · no incluye mano de obra"), tam=26, color=CYAN)
    return s


DIBUJOS = {"alzado": alzado, "columna": columna, "porcelanato": porcelanato, "celosia": celosia, "presupuesto": presupuesto}


# ==========================================================================================================
# Fachada SEQ-003 (medidas de tools/blender/fachada.py): frente 7.00 m, losa a 2.50 (+0.12), pretil 0.40,
# puerta 1.30–2.20 × 2.10, ventana 3.00–4.50 × 0.95–2.05, cochera 4.90–7.00, frente privado 2.60, banqueta 1.20.
FK, FX0, FY0 = 130.0, 85.0, 1010.0
FX = lambda m: FX0 + m * FK
FY = lambda m: FY0 - m * FK
PUERTA_F, VENTANA_F, LOSA_F, TOPE_F = (1.30, 2.20, 2.10), (3.00, 4.50, 0.95, 2.05), 2.62, 3.02


def _patrones(d):
    P = d.P
    d.defs.append(
        f'<pattern id="{P}lad" patternUnits="userSpaceOnUse" width="44" height="22"><rect width="44" height="22" fill="#b4532a"/>'
        f'<path d="M0,0.5H44M0,11.5H44M22,0V11M0,11V22M44,11V22" stroke="#6b2a12" stroke-width="2.5"/></pattern>'
        f'<pattern id="{P}mad" patternUnits="userSpaceOnUse" width="16" height="40"><rect width="16" height="40" fill="#9a6235"/>'
        f'<path d="M1,0V40" stroke="#5b3514" stroke-width="3"/><path d="M9,4V18" stroke="#b07a48" stroke-width="2"/></pattern>'
        f'<pattern id="{P}pie" patternUnits="userSpaceOnUse" width="64" height="44"><rect width="64" height="44" fill="#3f3f46"/>'
        f'<path d="M0,0L30,3L26,20L0,22ZM34,2L64,0L62,24L30,22ZM2,26L28,24L32,44L0,44ZM36,26L62,28L64,44L34,44Z" fill="#57575f" stroke="#1f1f23" stroke-width="2"/></pattern>'
        f'<pattern id="{P}pcl" patternUnits="userSpaceOnUse" width="64" height="44"><rect width="64" height="44" fill="#c9bfa8"/>'
        f'<path d="M0,0L30,3L26,20L0,22ZM34,2L64,0L62,24L30,22ZM2,26L28,24L32,44L0,44ZM36,26L62,28L64,44L34,44Z" fill="#ddd4bf" stroke="#9c927c" stroke-width="2"/></pattern>'
        f'<pattern id="{P}cel" patternUnits="userSpaceOnUse" width="28" height="28"><rect width="28" height="28" fill="#c0612b"/>'
        f'<rect x="6" y="6" width="16" height="16" rx="3" fill="#3a1a0a"/></pattern>'
        f'<pattern id="{P}tex" patternUnits="userSpaceOnUse" width="24" height="24"><rect width="24" height="24" fill="#f4f1ea"/>'
        f'<circle cx="5" cy="7" r="1.6" fill="#d9d3c4"/><circle cx="17" cy="16" r="1.4" fill="#d9d3c4"/></pattern>'
        f'<pattern id="{P}con" patternUnits="userSpaceOnUse" width="60" height="60"><rect width="60" height="60" fill="#9ca3af"/>'
        f'<circle cx="15" cy="15" r="2.2" fill="#6b7280"/><circle cx="45" cy="45" r="2.2" fill="#6b7280"/><path d="M0,30H60" stroke="#868c96" stroke-width="1.5"/></pattern>')


def _casa_lineas(d, banqueta=True):
    """Contexto (vecinos rayados, límites de propiedad, banqueta) y contorno de la casa, en trazo."""
    s = d.grupo("contexto").trazo(f"M50,{FY0}H1030", ancho=5)
    s += d.relleno(f'<g>{_rayado(36, FY(3.4), FX0 - 36, 3.4 * FK)}{_rayado(FX(7.0), FY(3.4), 1044 - FX(7.0), 3.4 * FK)}</g>')
    s += d.trazo(f"M{FX(0)},{FY0 + 10}V{FY(3.7)}", color=ROJO, ancho=3, guion="10 8")
    s += d.trazo(f"M{FX(7.0)},{FY0 + 10}V{FY(3.7)}", color=ROJO, ancho=3, guion="10 8")
    if banqueta:
        s += d.relleno(f'<path d="M50,{FY0 + 46}H1030" stroke="{VERDE}" stroke-width="3" stroke-dasharray="14 10"/>')
        s += d.texto(540, FY0 + 86, "BANQUETA · VÍA PÚBLICA — NO SE TOCA", tam=24, color=VERDE)
    s += d.grupo("casa").rect(FX(0), FY(TOPE_F), 7.0 * FK, TOPE_F * FK, ancho=5)
    s += d.trazo(f"M{FX(0)},{FY(LOSA_F)}H{FX(7.0)}", ancho=3)
    x0, x1, z1 = PUERTA_F
    s += d.rect(FX(x0), FY(z1), (x1 - x0) * FK, z1 * FK, color=CYAN, ancho=4)
    v0, v1, z0, zz = VENTANA_F
    s += d.rect(FX(v0), FY(zz), (v1 - v0) * FK, (zz - z0) * FK, color=CYAN, ancho=4)
    s += d.trazo(f"M{FX((v0 + v1) / 2)},{FY(zz)}V{FY(z0)}", color=CYAN, ancho=3)
    return s


ESTILOS = {
    "original": dict(titulo="ASÍ ESTÁ HOY", muro="#d9a3a0", pretil="#cf9592", puerta="#7a4a26", marco="#9ca3af", acento=None,
                     etiquetas=[(4.2, 1.6, 560, 600, "PROTECCIÓN VIEJA", "start"), (0.5, 0.7, 120, 545, "PINTURA CAÍDA", "start"),
                                (5.8, 2.75, 560, 480, "CABLES SUELTOS", "start")], proteccion=True, manchas=True),
    "minimalista": dict(titulo="1 · MINIMALISTA", muro="#f3f4f6", pretil="#374151", puerta="#5b3a22", marco="#111827", acento="mad",
                        etiquetas=[(0.6, 1.4, 120, 480, "UN SOLO ACENTO: LAMBRÍN", "start"), (5.5, 1.5, 580, 600, "BLANCO LISO", "start"),
                                   (3.5, 2.82, 580, 545, "PRETIL OSCURO", "start")], spots=True),
    "industrial": dict(titulo="2 · INDUSTRIAL", muro="url(#{P}con)", pretil="#1f2937", puerta="#1f2937", marco="#0a0a0a", acento="lad",
                       etiquetas=[(0.6, 1.4, 120, 480, "LADRILLO", "start"), (5.5, 1.5, 580, 545, "CONCRETO APARENTE", "start"),
                                  (3.75, 2.05, 580, 600, "ACERO NEGRO", "start")]),
    "mexicano": dict(titulo="3 · MEXICANO CONTEMPORÁNEO", muro="#d98b5f", pretil="#a1532c", puerta="#7c4a21", marco="#3a1a0a", acento="cel",
                     etiquetas=[(0.6, 1.6, 120, 480, "CELOSÍA DE BARRO", "start"), (5.5, 1.5, 580, 545, "COLORES TIERRA", "start"),
                                (6.2, 0.5, 580, 600, "PLANTAS DEL DESIERTO", "start")], agaves=True),
    "mediterraneo": dict(titulo="4 · MEDITERRÁNEO", muro="url(#{P}tex)", pretil="#e7e2d6", puerta="#b9875a", marco="#7c5a3a", acento="pcl_zoclo",
                         etiquetas=[(5.5, 1.6, 580, 480, "BLANCO CON TEXTURA", "start"), (0.6, 0.3, 120, 545, "PIEDRA CLARA", "start"),
                                    (6.2, 0.3, 580, 600, "MACETAS DE BARRO", "start")], macetas=True),
    "piedra": dict(titulo="5 · CONTEMPORÁNEO CON PIEDRA", muro="#d1d5db", pretil="#6b7280", puerta="#8a5a33", marco="#111827", acento="pie",
                   etiquetas=[(0.6, 1.4, 120, 480, "MURO DE PIEDRA OSCURA", "start"), (5.5, 1.5, 580, 545, "GRIS CLARO", "start"),
                              (1.75, 1.2, 580, 600, "PUERTA DE MADERA", "start")]),
}


def fachada(d, cfg):
    """Alzado de la casa SEQ-003 con los acabados de un estilo. Misma geometría en todos: solo cambian los acabados."""
    _patrones(d)
    P, e = d.P, ESTILOS[cfg.get("estilo", "original")]
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", e["titulo"]), tam=50, color=AMAR, peso=900)
    s += _casa_lineas(d)
    muro = e["muro"].replace("{P}", P)
    x0, x1, z1 = PUERTA_F
    v0, v1, z0, zz = VENTANA_F
    # acabados: muro, pretil, acento, puerta y ventana
    hueco = (f'M{FX(0)},{FY(LOSA_F)}H{FX(7)}V{FY0}H{FX(0)}Z M{FX(x0)},{FY(z1)}V{FY0}H{FX(x1)}V{FY(z1)}Z '
             f'M{FX(v0)},{FY(zz)}H{FX(v1)}V{FY(z0)}H{FX(v0)}Z')
    s += d.grupo("acabados").relleno(f'<path d="{hueco}" fill-rule="evenodd" fill="{muro}" stroke="{LINEA}" stroke-width="3"/>')
    s += d.relleno(f'<rect x="{FX(0)}" y="{FY(TOPE_F)}" width="{7 * FK}" height="{(TOPE_F - LOSA_F) * FK}" fill="{e["pretil"]}" stroke="{LINEA}" stroke-width="3"/>')
    ac = e.get("acento")
    if ac == "pcl_zoclo":
        s += d.relleno(f'<path d="M{FX(0)},{FY(0.6)}H{FX(x0)}V{FY0}H{FX(0)}Z M{FX(x1)},{FY(0.6)}H{FX(7)}V{FY0}H{FX(x1)}Z" fill="url(#{P}pcl)" stroke="{LINEA}" stroke-width="2"/>')
    elif ac:
        s += d.relleno(f'<rect x="{FX(0)}" y="{FY(LOSA_F)}" width="{1.20 * FK}" height="{LOSA_F * FK}" fill="url(#{P}{ac})" stroke="{LINEA}" stroke-width="2"/>')
    s += d.relleno(f'<rect x="{FX(x0)}" y="{FY(z1)}" width="{(x1 - x0) * FK}" height="{z1 * FK}" fill="{e["puerta"]}" stroke="{e["marco"]}" stroke-width="5"/>'
                   f'<rect x="{FX(x1) - 20}" y="{FY(1.3)}" width="5" height="{0.6 * FK}" fill="#e5e7eb"/>')
    s += d.relleno(f'<rect x="{FX(v0)}" y="{FY(zz)}" width="{(v1 - v0) * FK}" height="{(zz - z0) * FK}" fill="#1e3a5f" stroke="{e["marco"]}" stroke-width="7"/>'
                   f'<path d="M{FX((v0 + v1) / 2)},{FY(zz)}V{FY(z0)}" stroke="{e["marco"]}" stroke-width="5"/>'
                   f'<path d="M{FX(v0) + 14},{FY(zz) + 12}l40,40M{FX(v0) + 14},{FY(zz) + 44}l22,22" stroke="#7dd3fc" stroke-width="3" opacity="0.6"/>')
    # extras por estilo
    if e.get("proteccion"):
        barras = "".join(f"M{FX(v0) + 12 + j * 18:.1f},{FY(zz) - 6}V{FY(z0) + 6}" for j in range(int((v1 - v0) * FK / 18)))
        s += d.grupo("detalles").relleno(f'<path d="{barras}M{FX(v0) - 6},{FY(zz) - 6}H{FX(v1) + 6}V{FY(z0) + 6}H{FX(v0) - 6}Z" stroke="#4d7c5a" stroke-width="5" fill="none"/>')
    if e.get("manchas"):
        s += d.relleno(f'<path d="M{FX(0.3)},{FY(0.2)}q30,-50 70,-20t60,-10l20,40h-150Z M{FX(5.0)},{FY(2.3)}q40,-30 90,0t50,30l-40,20q-60,-10 -100,-50Z" fill="#a87470" opacity="0.8"/>')
        s += d.relleno(f'<path d="M{FX(5.2)},{FY(2.75)}C{FX(5.8)},{FY(2.3)} {FX(6.3)},{FY(2.9)} {FX(6.9)},{FY(2.55)}M{FX(5.5)},{FY(2.7)}C{FX(5.9)},{FY(2.1)} {FX(6.0)},{FY(2.4)} {FX(6.4)},{FY(1.9)}" stroke="#111" stroke-width="3" fill="none"/>')
    if e.get("spots"):
        d.grupo("luz")
        for xm in (0.6, 2.6, 5.0, 6.5):
            s += d.relleno(f'<path d="M{FX(xm)},{FY(2.25)}l-34,{1.6 * FK}h68Z" fill="{AMAR}" fill-opacity="0.28"/><circle cx="{FX(xm)}" cy="{FY(2.25)}" r="7" fill="{AMAR}"/>')
    if e.get("agaves"):
        d.grupo("plantas")
        for xm in (5.4, 6.0, 6.6):
            cx = FX(xm)
            s += d.relleno(f'<path d="M{cx},{FY0}l-38,-60l34,40l-2,-80l14,80l30,-60l-22,80Z" fill="#4d7c5a" stroke="#14532d" stroke-width="2"/>')
    if e.get("macetas"):
        d.grupo("plantas")
        for xm in (5.3, 6.0, 6.6):
            cx = FX(xm)
            s += d.relleno(f'<path d="M{cx - 30},{FY0 - 60}h60l-10,60h-40Z" fill="#c0612b" stroke="#6b2a12" stroke-width="2"/>'
                           f'<circle cx="{cx}" cy="{FY0 - 80}" r="34" fill="#4d7c5a"/>')
    # etiquetas
    d.grupo("etiquetas")
    for xm, zm, x2, y2, t, an in e["etiquetas"]:
        s += d.llamada(FX(xm), FY(zm), x2, y2, t, ancla=an, tam=26)
    s += ficha(d, cfg.get("ficha_titulo", "MISMA CASA · MISMOS VANOS"), cfg.get("lineas", [
        "Frente 7.00 m · altura 3.02 m", "Puerta 0.90 × 2.10 · ventana 1.50 × 1.10", "Solo cambian los acabados"]), hoja=cfg.get("hoja", "SEQ-003"))
    return s


def estructura(d, cfg):
    """Qué es estructura (no se toca sin profesional) y qué sí se puede cambiar."""
    _patrones(d)
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "LO QUE NO SE TOCA"), tam=50, color=AMAR, peso=900)
    s += _casa_lineas(d)
    x0, x1, z1 = PUERTA_F
    v0, v1, z0, zz = VENTANA_F
    hueco = (f'M{FX(0)},{FY(LOSA_F)}H{FX(7)}V{FY0}H{FX(0)}Z M{FX(x0)},{FY(z1)}V{FY0}H{FX(x1)}V{FY(z1)}Z '
             f'M{FX(v0)},{FY(zz)}H{FX(v1)}V{FY(z0)}H{FX(v0)}Z')
    s += d.grupo("muros").relleno(f'<path d="{hueco}" fill-rule="evenodd" fill="{ROJO}" fill-opacity="0.22" stroke="{ROJO}" stroke-width="4"/>')
    s += d.llamada(FX(5.8), FY(1.2), 580, 480, "MUROS DE CARGA", color=ROJO, tam=26)
    s += d.grupo("losa").relleno(f'<rect x="{FX(0)}" y="{FY(LOSA_F)}" width="{7 * FK}" height="{0.12 * FK}" fill="{ROJO}"/>')
    s += d.llamada(FX(1.0), FY(2.56), 120, 480, "LOSA", color=ROJO, tam=26, ancla="start")
    s += d.grupo("vanos").rect(FX(x0) - 8, FY(z1) - 8, (x1 - x0) * FK + 16, z1 * FK + 8, color=ROJO, ancho=4)
    s += d.rect(FX(v0) - 8, FY(zz) - 8, (v1 - v0) * FK + 16, (zz - z0) * FK + 16, color=ROJO, ancho=4)
    s += d.cota_h(FX(x0), FX(x1), FY(z1) - 22, "0.90", color=ROJO, tam=24)
    s += d.cota_h(FX(v0), FX(v1), FY(zz) - 22, "1.50", color=ROJO, tam=24)
    s += d.llamada(FX(3.75), FY(0.95) + 8, 580, 545, "VANOS: MISMO TAMAÑO", color=ROJO, tam=26)
    s += d.grupo("libre").texto(540, 600, "✓ PINTURA · RECUBRIMIENTO · PUERTA EN EL MISMO VANO", tam=26, color=VERDE)
    s += ficha(d, cfg.get("ficha_titulo", "ESTRUCTURA = NO SE TOCA"), cfg.get("lineas", [
        "Muros de carga, losa y tamaño de vanos", "Abrir o agrandar: solo con un profesional", "Acabados y elementos ligeros: sí"]), hoja="SEQ-003")
    return s


def ligeros(d, cfg):
    """Corte lateral: pergolado con columnas propias y jardinera desplantada en el piso; límite de propiedad."""
    _patrones(d)
    P = d.P
    k, xm, y0 = 150.0, 250.0, 1010.0               # xm = paño exterior del muro; hacia la derecha, la calle
    X = lambda m: xm + m * k
    Y = lambda m: y0 - m * k
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "ELEMENTOS LIGEROS"), tam=50, color=AMAR, peso=900)
    s += d.grupo("corte").trazo(f"M60,{y0}H1030", ancho=5)
    s += d.relleno(f'<rect x="{X(-0.15)}" y="{Y(2.50)}" width="{0.15 * k}" height="{2.50 * k}" fill="#071d40" stroke="{LINEA}" stroke-width="4"/>'
                   f'{_rayado(X(-0.15), Y(2.50), 0.15 * k, 2.50 * k, paso=12)}')
    s += d.relleno(f'<rect x="60" y="{Y(2.62)}" width="{X(0.0) - 60}" height="{0.12 * k}" fill="#071d40" stroke="{LINEA}" stroke-width="4"/>'
                   f'<rect x="{X(-0.15)}" y="{Y(3.02)}" width="{0.15 * k}" height="{0.40 * k}" fill="#071d40" stroke="{LINEA}" stroke-width="4"/>')
    s += d.texto(150, Y(2.62) - 16, "LOSA", tam=24, color=CYAN)
    s += d.texto(X(-0.15) - 10, Y(1.3), "MURO", tam=24, color=CYAN, ancla="end")
    s += d.trazo(f"M{X(2.60)},{y0 + 10}V{Y(3.3)}", color=ROJO, ancho=3, guion="10 8")
    s += d.texto(X(2.60) + 12, Y(3.42), "LÍMITE DE PROPIEDAD", tam=22, color=ROJO, ancla="start")
    s += d.relleno(f'<path d="M{X(2.60)},{y0 + 3}H1030" stroke="{VERDE}" stroke-width="8"/>')
    s += d.texto(X(3.2), y0 + 40, "BANQUETA", tam=22, color=VERDE)
    # pergolado: dos columnas propias con dado, vigas encima; separado del muro
    d.grupo("pergolado")
    for xc in (0.35, 2.25):
        s += d.rect(X(xc) - 8, Y(2.50), 16, 2.50 * k, color=LINEA, ancho=4)
        s += d.relleno(f'<rect x="{X(xc) - 26}" y="{y0 - 8}" width="52" height="40" fill="#071d40" stroke="{CYAN}" stroke-width="3"/>')
    s += d.rect(X(0.25), Y(2.62), 2.10 * k, 0.12 * k, color=AMAR, ancho=4)
    s += d.llamada(X(2.25), Y(1.6), 660, 560, "COLUMNAS PROPIAS", color=AMAR, tam=26)
    s += d.relleno(f'<path d="M{X(0.0) + 4},{Y(2.56)}H{X(0.25) - 4}" stroke="{ROJO}" stroke-width="4" stroke-dasharray="6 6"/>'
                   f'<path d="M{X(0.12) - 16},{Y(2.56) - 16}l32,32M{X(0.12) + 16},{Y(2.56) - 16}l-32,32" stroke="{ROJO}" stroke-width="6"/>')
    s += d.texto(150, 500, "✗ NO SE CUELGA DE LA LOSA", tam=26, color=ROJO, ancla="start")
    # jardinera de block desplantada sobre el piso y escalón
    s += d.grupo("jardinera").relleno(f'<rect x="{X(0.75)}" y="{Y(0.50)}" width="{0.60 * k}" height="{0.50 * k}" fill="url(#{P}con)" stroke="{LINEA}" stroke-width="3"/>'
                                      f'<path d="M{X(0.75)},{Y(0.25)}h{0.60 * k}" stroke="#4b5563" stroke-width="2"/><circle cx="{X(1.05)}" cy="{Y(0.66)}" r="26" fill="#4d7c5a"/>')
    s += d.relleno(f'<rect x="{X(0.02)}" y="{Y(0.16)}" width="{0.60 * k}" height="{0.16 * k}" fill="#4b5563" stroke="{LINEA}" stroke-width="2"/>')
    s += d.llamada(X(1.05), Y(0.35), 640, 615, "JARDINERA EN EL PISO", color=VERDE, tam=26)
    s += d.grupo("cotas").cota_v(X(2.25) + 40, y0, Y(2.50), "2.50", izq=False)
    s += d.cota_h(X(0), X(2.60), y0 + 90, "2.60 m DE FRENTE PRIVADO", tam=24, arriba=False)
    s += ficha(d, cfg.get("ficha_titulo", "PERGOLADO Y JARDINERA"), cfg.get("lineas", [
        "El pergolado se apoya en sus columnas", "La jardinera se desplanta en el piso", "Nada se carga al muro ni a la losa"]), hoja="SEQ-003")
    return s


def capas(d, cfg):
    """Corte del muro ampliado: preparación antes de pintar."""
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "PREPARA EL MURO"), tam=50, color=AMAR, peso=900)
    y0, y1 = 470.0, 1110.0
    s += d.grupo("block").relleno(f'<rect x="120" y="{y0}" width="260" height="{y1 - y0}" fill="#071d40" stroke="{LINEA}" stroke-width="4"/>{_rayado(120, y0, 260, y1 - y0, paso=22)}')
    s += d.texto(250, y1 - 30, "BLOCK 15", tam=26, color=CYAN, fondo="#071d40")
    s += d.grupo("aplanado").relleno(f'<path d="M380,{y0}h60v{y1 - y0}h-60Z" fill="#9ca3af" stroke="{LINEA}" stroke-width="3"/>'
                                      f'<path d="M440,560l-34,40l26,30l-30,44" stroke="#111" stroke-width="5" fill="none"/>')
    s += d.relleno(f'<path d="M440,760l46,-14l10,60l-50,18Z" fill="#d9a3a0" stroke="{ROJO}" stroke-width="3"/>')
    s += d.llamada(486, 780, 560, 520, "1 · RASPA LO FLOJO", color=ROJO, tam=28)
    s += d.grupo("resane").relleno(f'<path d="M440,560l-34,40l26,30l-30,44" stroke="{AMAR}" stroke-width="9" fill="none"/>')
    s += d.llamada(420, 610, 560, 600, "2 · RESANA GRIETAS", tam=28)
    s += d.texto(560, 680, "3 · DEJA SECAR", tam=28, color=CYAN, ancla="start")
    s += d.grupo("sellador").relleno(f'<rect x="440" y="{y0}" width="16" height="{y1 - y0}" fill="#7dd3fc"/>')
    s += d.llamada(452, 900, 560, 760, "4 · SELLADOR", color=CYAN, tam=28)
    s += d.grupo("pintura").relleno(f'<rect x="456" y="{y0}" width="16" height="{y1 - y0}" fill="#f3f4f6"/><rect x="472" y="{y0}" width="16" height="{y1 - y0}" fill="#e5e7eb"/>')
    s += d.llamada(480, 1000, 560, 840, "5 · PINTURA EN 2 MANOS", color=LINEA, tam=28)
    s += ficha(d, cfg.get("ficha_titulo", "ANTES DE PINTAR"), cfg.get("lineas", [
        "Pintura floja fuera · grietas resanadas", "Seco antes del sellador", "Pintar sobre lo dañado: se vuelve a caer"]), hoja="SEQ-003")
    return s


def instalaciones(d, cfg):
    """Rutas de poliducto y bajante antes de los acabados."""
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "INSTALACIONES PRIMERO"), tam=50, color=AMAR, peso=900)
    s += _casa_lineas(d)
    caja = (0.85, 1.20)
    s += d.grupo("caja").relleno(f'<rect x="{FX(caja[0]) - 20}" y="{FY(caja[1]) - 20}" width="40" height="40" fill="#071d40" stroke="{AMAR}" stroke-width="4"/>')
    s += d.llamada(FX(caja[0]), FY(caja[1]), 120, 545, "CAJA ELÉCTRICA", tam=26, ancla="start")
    ruta = f"M{FX(caja[0])},{FY(caja[1]) - 20}V{FY(2.35)}H{FX(6.5)}"
    for xm in (0.6, 2.6, 5.0, 6.5):
        ruta += f"M{FX(xm)},{FY(2.35)}V{FY(2.25)}"
    s += d.grupo("poliducto").trazo(ruta, color=AMAR, ancho=5)
    for xm in (0.6, 2.6, 5.0, 6.5):
        s += d.relleno(f'<path d="M{FX(xm)},{FY(2.25)}l-30,{1.2 * FK}h60Z" fill="{AMAR}" fill-opacity="0.25"/><circle cx="{FX(xm)}" cy="{FY(2.25)}" r="8" fill="{AMAR}"/>')
    s += d.llamada(FX(3.6), FY(2.35), 580, 480, "POLIDUCTO ANTES DE PINTAR", tam=26)
    s += d.grupo("bajante").trazo(f"M{FX(6.85)},{FY(LOSA_F)}V{FY0 - 6}h-30", color=CYAN, ancho=7)
    s += d.llamada(FX(6.85), FY(1.0), 580, 600, "BAJANTE DE LLUVIA", color=CYAN, tam=26)
    s += ficha(d, cfg.get("ficha_titulo", "ANTES DE LOS ACABADOS"), cfg.get("lineas", [
        "Poliducto y cajas antes de aplanar y pintar", "Bajante para el agua de la azotea", "Lo conecta un electricista"]), hoja="SEQ-003")
    return s


def paleta(d, cfg):
    """Regla de color minimalista: un claro de base, un oscuro y un solo acento."""
    _patrones(d)
    P = d.P
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "EL ERROR: TENER DE TODO"), tam=48, color=AMAR, peso=900)
    s += d.grupo("antes").relleno(''.join(f'<rect x="{150 + j * 270}" y="470" width="240" height="150" rx="14" fill="{c}" stroke="{LINEA}" stroke-width="3"/>'
                                          for j, c in enumerate(("#16a34a", "#f472b6", "#f59e0b"))))
    s += d.relleno(f'<path d="M140,460L930,630M930,460L140,630" stroke="{ROJO}" stroke-width="10"/>')
    s += d.texto(540, 670, "3 COLORES QUE NO COMBINAN", tam=28, color=ROJO)
    filas = [("#f3f4f6", "BASE: UN COLOR CLARO", "muros"), ("#374151", "OSCURO: PRETIL Y HERRERÍA", "orden"), (f"url(#{P}mad)", "ACENTO: UNA SOLA ZONA", "lambrín")]
    y = 740
    for k, (c, t, _) in enumerate(filas):
        s += d.grupo(f"regla{k}").relleno(f'<rect x="120" y="{y}" width="200" height="96" rx="12" fill="{c}" stroke="{LINEA}" stroke-width="3"/>')
        s += d.texto(350, y + 62, t, tam=32, color=LINEA, ancla="start", peso=800)
        y += 126
    s += ficha(d, cfg.get("ficha_titulo", "MINIMALISTA = MENOS"), cfg.get("lineas", [
        "Quita protección vieja y cables sueltos", "Un claro, un oscuro y un acento", "Repite los mismos en puerta y ventana"]), hoja="SEQ-003")
    return s


def sol(d, cfg):
    """Muro claro vs oscuro bajo el sol: el claro refleja más y se calienta menos (reflectancia solar)."""
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "¿CUÁL CALIENTA MENOS?"), tam=50, color=AMAR, peso=900)
    s += d.grupo("sol").relleno(f'<circle cx="540" cy="540" r="62" fill="{AMAR}"/>' + "".join(
        f'<path d="M{540 + 82 * c:.1f},{540 + 82 * sn:.1f}L{540 + 112 * c:.1f},{540 + 112 * sn:.1f}" stroke="{AMAR}" stroke-width="6"/>'
        for c, sn in ((1, 0), (-1, 0), (0, -1), (0.7, -0.7), (-0.7, -0.7), (0.7, 0.7), (-0.7, 0.7))))
    s += d.grupo("muros").relleno(f'<rect x="120" y="760" width="340" height="340" fill="#f3f4f6" stroke="{LINEA}" stroke-width="4"/>'
                                   f'<rect x="620" y="760" width="340" height="340" fill="#1f2937" stroke="{LINEA}" stroke-width="4"/>')
    s += d.texto(290, 1150, "CLARO", tam=32, color=LINEA, peso=900)
    s += d.texto(790, 1150, "OSCURO", tam=32, color=LINEA, peso=900)
    s += d.grupo("rayos").trazo("M500,600L320,760M320,760L200,640m0,0l6,30m-6,-30l30,4", color=AMAR, ancho=6)
    s += d.trazo("M580,600L760,760", color=AMAR, ancho=6)
    s += d.grupo("efecto").relleno(''.join(f'<path d="M{680 + j * 60},1060q14,-30 0,-60t0,-60t0,-60" stroke="{ROJO}" stroke-width="6" fill="none"/>' for j in range(4)))
    s += d.texto(290, 830, "REFLEJA MÁS", tam=30, color="#0b5b2a", peso=900)
    s += d.texto(790, 830, "SE CALIENTA MÁS", tam=30, color=ROJO, peso=900)
    s += ficha(d, cfg.get("ficha_titulo", "SOL DE MONTERREY"), cfg.get("lineas", [
        "Los colores claros reflejan más el sol", "El muro claro se calienta menos", "Elige un solo estilo y repítelo"]), hoja="SEQ-003")
    return s


DIBUJOS.update({"fachada": fachada, "estructura": estructura, "ligeros": ligeros, "capas": capas,
                "instalaciones": instalaciones, "paleta": paleta, "sol": sol})


def croquis_svg(P, cfg):
    """Devuelve (svg, grupos) — grupos: [(nombre, [(id, tipo), ...]), ...] en orden de trazo."""
    global ANONIMO
    ANONIMO = bool(cfg.get("anonimo"))
    d = Dibujo(P)
    cuerpo = DIBUJOS[cfg["dibujo"]](d, cfg)
    textura = cfg.get("textura", "porcelanato.png")
    defs = (f'<defs><pattern id="{P}pz" patternUnits="userSpaceOnUse" width="300" height="300">'
            f'<image href="assets/fondos/{textura}" width="300" height="300" preserveAspectRatio="xMidYMid slice"/></pattern>{"".join(d.defs)}</defs>')
    return defs + cuerpo, d.grupos


def croquis_js(P, grupos, t0, t1, citas):
    """Reparte los grupos entre t0 y t1 (o en el tiempo citado por grupo) y devuelve las líneas de GSAP y los sonidos."""
    js, sfx = [], []
    libres = [g for g, _ in grupos if g not in citas]
    paso = (t1 - t0) / max(1, len(libres))
    t_auto, k = {}, 0
    for g, _ in grupos:
        if g not in citas:
            t_auto[g] = t0 + k * paso; k += 1
    for g, elems in grupos:
        t = citas[g] if g in citas else t_auto[g]
        dt = min(0.09, 0.9 / max(1, len(elems)))
        sfx.append(("pencil-write" if any(tp == "trazo" for _, tp in elems) else "pop-2", 0.28, t))
        for j, (eid, tipo) in enumerate(elems):
            tt = t + j * dt
            if tipo == "trazo":
                js.append(f'tl.fromTo("#{eid}", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: 0.55, ease: "power2.inOut" }}, {tt:.3f});')
            elif tipo == "cota":
                js.append(f'tl.fromTo("#{eid}", {{ opacity: 0, scale: 0.85, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {tt:.3f});')
            else:
                js.append(f'tl.fromTo("#{eid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, {tt:.3f});')
    return js, sfx


# ==========================================================================================================
# Dibujos conceptuales (enseñan cómo se calcula o se hace; no son diseño firmado) con datos del caso real.
def _flecha(x1, y1, x2, y2, punta=18):
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    a1, a2 = ang + 2.6, ang - 2.6
    return (f"M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}M{x2 + punta * math.cos(a1):.1f},{y2 + punta * math.sin(a1):.1f}"
            f"L{x2:.1f},{y2:.1f}L{x2 + punta * math.cos(a2):.1f},{y2 + punta * math.sin(a2):.1f}")


def pendiente(d, cfg):
    """Corte: calle, banqueta (no se toca), límite de propiedad y rampa dentro del terreno. Escala vertical ×4.
    cfg: desnivel (m), longitud (m), etapa: corte < formula < ejemplo < quiebres."""
    H, L = cfg.get("desnivel", 0.15), cfg.get("longitud", 4.725)
    etapas = ["corte", "formula", "ejemplo", "quiebres"]
    hasta = etapas.index(cfg.get("etapa", "quiebres"))
    k, ve = 900 / (2.0 + 4.725), 4.0
    xg, xl = 60 + 0.8 * k, 60 + 2.0 * k                 # guarnición y límite de propiedad
    yc = 1060.0; yb = yc - 0.15 * k * ve; yt = yb - H * k * ve
    xr = xl + min(L, 4.725) * k
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "¿CUÁNTA PENDIENTE?"), tam=50, color=AMAR, peso=900)
    s += d.grupo("corte").trazo(f"M40,{yc}H{xg}V{yb}H{xl}", ancho=5)
    s += d.relleno(f'<rect x="{xg}" y="{yb}" width="{xl - xg}" height="{yc - yb}" fill="#64748b" stroke="{LINEA}" stroke-width="2"/>')
    s += d.texto(90, yc + 36, "CALLE", tam=22, color=CYAN, ancla="start")
    s += d.texto((xg + xl) / 2 + 40, yc + 70, "BANQUETA · NO SE TOCA", tam=20, color=VERDE)
    s += d.trazo(f"M{xl},{yc + 20}V{yt - 90}", color=ROJO, ancho=3, guion="10 8")
    s += d.texto(xl + 10, yt - 100, "LÍMITE DE PROPIEDAD", tam=20, color=ROJO, ancla="start")
    s += d.trazo(f"M{xl},{yb}L{xr},{yt}H1040", color=AMAR, ancho=6)
    s += d.relleno(f'<path d="M{xl},{yb}L{xr},{yt}H1040V{yc}H{xl}Z" fill="#3b2a1a" opacity="0.55"/>')
    s += d.cota_h(xl, xr, yb + 40, f"LONGITUD {L:.3f} m".replace(".000", ".00"), arriba=False, tam=24)
    s += d.trazo(f"M{xr},{yb}V{yt}", color=AMAR, ancho=2, guion="6 6")
    s += d.texto(xr - 12, yt - 24, f"DESNIVEL {H:.2f} m", tam=24, color=AMAR, ancla="end", fondo="#071d40")
    s += d.texto(540, 1130, "escala vertical exagerada", tam=20, color=CYAN, peso=600)
    if hasta >= 1:
        s += d.grupo("formula").relleno(f'<rect x="90" y="470" width="900" height="110" rx="16" fill="#071d40" stroke="{AMAR}" stroke-width="3"/>')
        s += d.texto(540, 515, "PENDIENTE % = DESNIVEL ÷ LONGITUD × 100", tam=32, color=AMAR, peso=900)
        s += d.texto(540, 560, "desnivel = pendiente × longitud", tam=26, color=LINEA, peso=700)
    if hasta >= 2:
        p = H / L * 100
        s += d.grupo("ejemplo").texto(540, 650, f"{H:.2f} ÷ {L:g} × 100 = {p:.1f} %".replace(".", ",", 0), tam=44, color=VERDE if p <= 8 else ROJO, peso=900, fondo="#071d40")
    if hasta >= 3:
        s += d.grupo("quiebres").relleno(f'<circle cx="{xl}" cy="{yb}" r="34" fill="none" stroke="{ROJO}" stroke-width="5"/>'
                                         f'<circle cx="{xr}" cy="{yt}" r="34" fill="none" stroke="{ROJO}" stroke-width="5"/>')
        s += d.texto(540, 730, "SUAVIZA LOS QUIEBRES DE ARRIBA Y DE ABAJO", tam=26, color=ROJO, peso=900)
    s += ficha(d, cfg.get("ficha_titulo", "CÁLCULO DE PENDIENTE"), cfg.get("lineas", [
        "Mide el desnivel y la longitud disponible", "Entre más corta la rampa, más empinada", "Pendiente máxima: la marca tu reglamento"]), hoja=cfg.get("hoja", "CONCEPTUAL"))
    return s


def desague(d, cfg):
    """Planta de la cochera del proyecto (2.70 × 4.725 m) con pendiente al frente, rejilla dentro del terreno y bajante."""
    k, x0, y0 = 128.0, 150.0, 470.0
    W_, D_ = 2.70 * k, 4.725 * k
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "AGUA FUERA DE LA COCHERA"), tam=46, color=AMAR, peso=900)
    s += d.grupo("planta").rect(x0, y0, W_, D_, ancho=5)
    s += d.relleno(f'<rect x="{x0 - 20}" y="{y0}" width="20" height="{D_}" fill="#071d40" stroke="{LINEA}" stroke-width="3"/>'
                   f'<rect x="{x0}" y="{y0 - 20}" width="{W_}" height="20" fill="#071d40" stroke="{LINEA}" stroke-width="3"/>')
    s += d.texto(x0 + W_ / 2, y0 + 40, "CASA", tam=24, color=CYAN)
    s += d.cota_h(x0, x0 + W_, y0 + D_ + 66, "2.70 m", arriba=False, tam=24)
    s += d.cota_v(x0 - 46, y0, y0 + D_, "4.725", tam=24)
    s += d.relleno(f'<path d="M40,{y0 + D_ + 6}H{x0 + W_ + 60}" stroke="{VERDE}" stroke-width="8"/>')
    s += d.texto(x0 + W_ / 2, y0 + D_ + 40, "BANQUETA", tam=20, color=VERDE)
    s += d.grupo("pendiente").trazo(_flecha(x0 + W_ * 0.3, y0 + 110, x0 + W_ * 0.3, y0 + D_ - 60), color=AMAR, ancho=6)
    s += d.trazo(_flecha(x0 + W_ * 0.7, y0 + 110, x0 + W_ * 0.7, y0 + D_ - 60), color=AMAR, ancho=6)
    s += d.texto(x0 + W_ / 2, y0 + D_ / 2, "BAJA 1–2 %", tam=30, color=AMAR, peso=900, fondo="#071d40")
    s += d.grupo("rejilla").relleno(f'<rect x="{x0 + 6}" y="{y0 + D_ - 40}" width="{W_ - 12}" height="26" fill="#111827" stroke="{CYAN}" stroke-width="3"/>'
                                    + "".join(f'<path d="M{x0 + 16 + j * 14},{y0 + D_ - 36}v18" stroke="{CYAN}" stroke-width="3"/>' for j in range(int((W_ - 30) / 14))))
    s += d.llamada(x0 + W_ - 30, y0 + D_ - 27, 620, 900, "REJILLA DENTRO DEL TERRENO", color=CYAN, tam=24)
    s += d.grupo("bajante").relleno(f'<circle cx="{x0 + 22}" cy="{y0 + 22}" r="16" fill="{CYAN}"/>')
    s += d.trazo(f"M{x0 + 22},{y0 + 40}V{y0 + D_ - 44}", color=CYAN, ancho=4, guion="12 8")
    s += d.llamada(x0 + 22, y0 + 22, 620, 520, "BAJANTE DE LA LOSA", color=CYAN, tam=24)
    s += d.texto(620, 560, "conectada, no suelta en el piso", tam=22, color=LINEA, ancla="start", peso=600)
    s += d.grupo("calculo").texto(620, 660, "2 % × 4.725 m", tam=34, color=AMAR, ancla="start", peso=900)
    s += d.texto(620, 712, "= 9.5 cm de desnivel", tam=34, color=VERDE, ancla="start", peso=900)
    s += d.grupo("salida").texto(620, 980, "SALIDA BAJO LA BANQUETA:", tam=24, color=ROJO, ancla="start", peso=900)
    s += d.texto(620, 1014, "CON PERMISO DEL MUNICIPIO", tam=24, color=ROJO, ancla="start", peso=900)
    s += ficha(d, cfg.get("ficha_titulo", "COCHERA · CONCEPTUAL"), cfg.get("lineas", [
        "Piso con pendiente lejos de la casa", "Rejilla al frente, dentro del terreno", "La banqueta es vía pública"]), hoja="PROYECTO · PF-01")
    return s


def cuarto(d, cfg):
    """Corte conceptual: cochera hoy y cuarto futuro arriba (punteado)."""
    k, y0 = 118.0, 1040.0
    xa, xb = 260.0, 260.0 + 2.70 * k
    Y = lambda m: y0 - m * k
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "¿CUARTO ARRIBA?"), tam=50, color=AMAR, peso=900)
    s += d.grupo("base").trazo(f"M60,{y0}H1020", ancho=5)
    for x in (xa, xb):
        s += d.rect(x - 10, Y(2.50), 20, 2.50 * k, ancho=4)
        s += d.relleno(f'<rect x="{x - 40}" y="{y0}" width="80" height="34" fill="#071d40" stroke="{LINEA}" stroke-width="3"/>')
    s += d.rect(xa - 30, Y(2.62), xb - xa + 60, 0.12 * k, ancho=4)
    s += d.texto((xa + xb) / 2, Y(1.2), "COCHERA", tam=28, color=CYAN)
    s += d.relleno(f'<path d="M{xa - 10},{Y(2.62)}V{Y(5.1)}M{xb + 10},{Y(2.62)}V{Y(5.1)}M{xa - 30},{Y(5.1)}H{xb + 30}" stroke="{CYAN}" stroke-width="4" stroke-dasharray="14 10" fill="none"/>')
    s += d.texto((xa + xb) / 2, Y(3.9), "CUARTO FUTURO", tam=28, color=CYAN)
    s += d.grupo("columnas").relleno(f'<rect x="{xa - 12}" y="{Y(2.5)}" width="24" height="{2.5 * k + 34}" fill="{AMAR}" opacity="0.5"/>'
                                     f'<rect x="{xb - 12}" y="{Y(2.5)}" width="24" height="{2.5 * k + 34}" fill="{AMAR}" opacity="0.5"/>')
    s += d.llamada(xb + 12, Y(1.0), 700, 600, "COLUMNAS Y ZAPATAS", tam=24)
    s += d.texto(740, 634, "para 2 niveles", tam=22, color=LINEA, ancla="start", peso=600)
    s += d.grupo("espera").relleno("".join(f'<path d="M{x + dx},{Y(2.62)}V{Y(3.2)}" stroke="{ROJO}" stroke-width="5"/>' for x in (xa, xb) for dx in (-6, 6)))
    s += d.llamada(xb + 6, Y(3.1), 700, 690, "VARILLAS DE ESPERA", color=ROJO, tam=24)
    s += d.grupo("losa").relleno(f'<rect x="{xa - 30}" y="{Y(2.62)}" width="{xb - xa + 60}" height="{0.12 * k}" fill="{VERDE}" opacity="0.7"/>')
    s += d.llamada(xa + 40, Y(2.56), 700, 760, "LOSA DE ENTREPISO", color=VERDE, tam=24)
    s += d.grupo("escalera").trazo("".join(f"M{80 + j * 28},{Y(0.0 + j * 0.24)}h28v{-0.24 * k}" for j in range(8)), color=CYAN, ancho=4)
    s += d.llamada(150, Y(1.0), 700, 830, "ESCALERA PREVISTA", color=CYAN, tam=24)
    s += ficha(d, cfg.get("ficha_titulo", "SOLUCIÓN CONCEPTUAL"), cfg.get("lineas", [
        "Se diseña desde hoy para el nivel futuro", "El cálculo lo firma un profesional", "Con licencia de construcción"]), hoja="CONCEPTUAL")
    return s


def excavacion(d, cfg):
    """Corte conceptual de la excavación para una zapata."""
    yg, x1, x2, yf = 640.0, 330.0, 750.0, 980.0
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "EXCAVACIÓN PARA ZAPATA"), tam=46, color=AMAR, peso=900)
    s += d.grupo("trazo").trazo(f"M60,{yg}H{x1}M{x2},{yg}H1020", ancho=5)
    for x in (250, 830):
        s += d.trazo(f"M{x},{yg + 10}V{yg - 90}", color=AMAR, ancho=6)
    s += d.trazo(f"M250,{yg - 70}H830", color=AMAR, ancho=2)
    s += d.relleno(f'<path d="M{x1},{yg - 4}H{x2}" stroke="#f8fafc" stroke-width="8" stroke-dasharray="4 10"/>')
    s += d.texto(540, yg - 90, "ESTACAS, HILOS Y CAL", tam=24, color=AMAR, fondo="#071d40")
    s += d.grupo("excavar").trazo(f"M{x1},{yg}V{yf}H{x2}V{yg}", color=LINEA, ancho=5)
    s += d.relleno(f'<g>{_rayado(60, yg, x1 - 60, yf + 60 - yg, color="#5b4630")}{_rayado(x2, yg, 1020 - x2, yf + 60 - yg, color="#5b4630")}</g>')
    s += d.cota_v(x1 - 36, yg, yf, "SEGÚN CÁLCULO", tam=22)
    s += d.grupo("fondo").relleno(f'<rect x="{x1}" y="{yf - 18}" width="{x2 - x1}" height="18" fill="#7c5a3a"/>{_rayado(x1, yf - 18, x2 - x1, 18, paso=10, color="#3b2a1a")}')
    s += d.llamada(x2 - 40, yf - 9, 800, 860, "FONDO LIMPIO Y COMPACTO", color=AMAR, tam=22, ancla="end")
    s += d.grupo("plantilla").relleno(f'<rect x="{x1}" y="{yf - 46}" width="{x2 - x1}" height="28" fill="#94a3b8" stroke="{LINEA}" stroke-width="2"/>')
    s += d.llamada(x1 + 60, yf - 32, 520, 780, "PLANTILLA DE CONCRETO POBRE", color=CYAN, tam=22)
    s += d.grupo("seguridad").texto(540, 1090, "PAREDES INESTABLES: SE ADEMAN · NADIE ENTRA SOLO", tam=24, color=ROJO, peso=900)
    s += ficha(d, cfg.get("ficha_titulo", "SOLUCIÓN CONCEPTUAL"), cfg.get("lineas", [
        "Profundidad y medida: según el cálculo", "Hasta suelo firme, fondo nivelado", "No es un diseño firmado"]), hoja="CONCEPTUAL")
    return s


def zapata(d, cfg):
    """Corte conceptual de una zapata aislada con columna."""
    yg, yz0, yz1 = 640.0, 880.0, 1000.0
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "ZAPATA AISLADA"), tam=50, color=AMAR, peso=900)
    s += d.grupo("terreno").trazo(f"M60,{yg}H1020", ancho=5)
    s += d.grupo("plantilla").relleno(f'<rect x="240" y="{yz1}" width="600" height="24" fill="#94a3b8" stroke="{LINEA}" stroke-width="2"/>')
    s += d.texto(860, yz1 + 20, "PLANTILLA", tam=22, color=CYAN, ancla="start")
    s += d.grupo("parrilla").trazo(f"M280,{yz1 - 26}H800", color=ROJO, ancho=5)
    s += d.relleno("".join(f'<circle cx="{300 + j * 50}" cy="{yz1 - 36}" r="7" fill="{ROJO}"/>' for j in range(11)))
    s += d.relleno("".join(f'<rect x="{330 + j * 150}" y="{yz1 - 22}" width="26" height="22" fill="{AMAR}"/>' for j in range(3)))
    s += d.llamada(780, yz1 - 30, 860, 830, "PARRILLA", color=ROJO, tam=22)
    s += d.llamada(357, yz1 - 10, 160, 830, "CALZAS", color=AMAR, tam=22, ancla="end")
    s += d.grupo("columna").rect(500, 520, 80, yz1 - 26 - 520, ancho=5)
    s += d.trazo(f"M512,530V{yz1 - 30}h-70M568,530V{yz1 - 30}h70", color=ROJO, ancho=4)
    s += d.llamada(580, 600, 760, 560, "COLUMNA ANCLADA", tam=22)
    s += d.texto(800, 592, "con escuadras, a plomo", tam=20, color=LINEA, ancla="start", peso=600)
    s += d.grupo("colado").relleno(f'<rect x="260" y="{yz0}" width="560" height="{yz1 - yz0}" fill="#9ca3af" opacity="0.55" stroke="{LINEA}" stroke-width="4"/>')
    s += d.texto(540, yz0 + 40, "CONCRETO VIBRADO", tam=24, color="#071d40", peso=900)
    s += d.grupo("relleno").relleno(f'<g>{_rayado(60, yg, 440, yz0 - yg, color="#5b4630")}{_rayado(640, yg, 380, yz0 - yg, color="#5b4630")}</g>')
    s += d.texto(250, 700, "RELLENO POR CAPAS", tam=22, color=AMAR, fondo="#071d40")
    s += d.grupo("curado").texto(540, 1090, "CURADO: CONCRETO HÚMEDO LOS PRIMEROS DÍAS", tam=24, color=VERDE, peso=900)
    s += ficha(d, cfg.get("ficha_titulo", "SOLUCIÓN CONCEPTUAL"), cfg.get("lineas", [
        "Medidas, armado y concreto: según cálculo", "Recubrimiento con calzas", "No es un diseño firmado"]), hoja="CONCEPTUAL")
    return s


def planta(d, cfg):
    """PF01 vista de planta (proyecto): frente 6.00 m, cochera 2.70 m, fondo 4.725 m; ubicación esquemática de zapatas."""
    k, x0, y0 = 120.0, 180.0, 480.0
    X = lambda m: x0 + m * k
    Y = lambda m: y0 + m * k
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "PLANTA · DÓNDE VAN"), tam=48, color=AMAR, peso=900)
    s += d.grupo("muros").relleno(f'<rect x="{X(0)}" y="{Y(0)}" width="{0.15 * k}" height="{4.725 * k}" fill="#071d40" stroke="{LINEA}" stroke-width="3"/>'
                                  f'<rect x="{X(5.85)}" y="{Y(2.8)}" width="{0.15 * k}" height="{1.925 * k}" fill="#071d40" stroke="{LINEA}" stroke-width="3"/>'
                                  f'<path d="M{X(0.15)},{Y(0)}H{X(2.85)}V{Y(2.0)}H{X(3.0)}V{Y(2.8)}H{X(6.0)}" stroke="{LINEA}" stroke-width="4" fill="none"/>')
    s += d.relleno(f'<rect x="{X(2.85)}" y="{Y(4.45)}" width="{1.176 * k}" height="{0.276 * k}" fill="#c084fc" stroke="{LINEA}" stroke-width="3"/>')
    s += d.relleno(''.join(f'<rect x="{X(4.05) + j * 12}" y="{Y(4.62)}" width="6" height="{0.1 * k}" fill="{LINEA}"/>' for j in range(int(1.8 * k / 12))))
    s += d.grupo("cochera").texto(X(1.5), Y(2.4), "COCHERA 2.70", tam=28, color=CYAN, peso=900)
    s += d.relleno(f'<path d="M40,{Y(4.725) + 8}H1040" stroke="{VERDE}" stroke-width="8"/>')
    s += d.texto(540, Y(4.725) + 44, "BANQUETA · NO SE TOCA", tam=22, color=VERDE)
    zs = ((0.15, 0.25, 0.75, 0.75), (0.15, 3.7, 0.75, 0.75), (2.75, 3.75, 1.4, 0.95), (4.9, 3.75, 0.95, 0.95), (2.35, 0.25, 0.75, 0.75)) if cfg.get("zapatas", True) else ()
    if zs: d.grupo("zapatas")
    for xm, ym, w, h in zs:
        s += d.relleno(f'<rect x="{X(xm)}" y="{Y(ym)}" width="{w * k}" height="{h * k}" fill="{ROJO}" fill-opacity="0.18" stroke="{ROJO}" stroke-width="4"/>'
                       f'<path d="M{X(xm)},{Y(ym)}L{X(xm + w)},{Y(ym + h)}" stroke="{ROJO}" stroke-width="2"/>')
    if zs:
        s += d.texto(780, 560, "ZAPATAS", tam=30, color=ROJO, peso=900, ancla="start")
        s += d.texto(780, 596, "bajo columnas y castillos", tam=22, color=LINEA, ancla="start", peso=600)
        s += d.texto(780, 630, "medidas: según cálculo", tam=22, color=LINEA, ancla="start", peso=600)
    s += d.grupo("cotas").cota_h(X(0), X(6.0), Y(0) - 24, "6.00 m", tam=24)
    s += d.cota_v(X(0) - 30, Y(0), Y(4.725), "4.725", tam=24)
    s += ficha(d, cfg.get("ficha_titulo", "VISTA DE PLANTA"), cfg.get("lineas", [
        "Frente 6.00 m · cochera libre 2.70 m", "Zapatas bajo columnas y castillos", "Diseño definitivo: según el terreno"]), hoja="PROYECTO · PF-01")
    return s


def ventana(d, cfg):
    """Fondo de la cochera del proyecto: ventana con marco geométrico y puerta de madera en el mismo vano."""
    _patrones(d)
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "PUERTA Y VENTANA"), tam=50, color=AMAR, peso=900)
    s += d.grupo("muro").rect(100, 520, 880, 560, ancho=5)
    s += d.relleno(f'<rect x="100" y="480" width="880" height="40" fill="#071d40" stroke="{LINEA}" stroke-width="3"/>')
    s += d.texto(540, 508, "LOSA DE LA COCHERA", tam=20, color=CYAN)
    vx, vy, vw, vh = 180, 620, 300, 300
    s += d.grupo("ventana").relleno(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="#1e3a5f" stroke="#0a0a0a" stroke-width="12"/>'
                                    + "".join(f'<rect x="{vx + i * 40}" y="{vy + i * 40}" width="{vw - i * 80}" height="{vh - i * 80}" fill="none" stroke="#111" stroke-width="7"/>' for i in (1, 2, 3))
                                    + f'<path d="M{vx},{vy}L{vx + 120},{vy + 120}M{vx + vw},{vy}L{vx + vw - 120},{vy + 120}M{vx},{vy + vh}L{vx + 120},{vy + vh - 120}M{vx + vw},{vy + vh}L{vx + vw - 120},{vy + vh - 120}" stroke="#111" stroke-width="6"/>')
    s += d.llamada(vx + vw / 2, vy, 140, 580, "MARCO NEGRO GEOMÉTRICO", tam=24, ancla="start")
    px, py, pw = 600, 660, 220
    s += d.grupo("puerta").relleno(f'<rect x="{px}" y="{py}" width="{pw}" height="{1080 - py}" fill="url(#{d.P}mad)" stroke="#0a0a0a" stroke-width="6"/>'
                                   f'<rect x="{px + pw - 30}" y="{py + 160}" width="6" height="140" fill="#e5e7eb"/>')
    s += d.llamada(px + pw / 2, py + 120, 880, 600, "PUERTA DE MADERA", tam=24, ancla="end")
    s += d.grupo("vano").relleno(f'<rect x="{vx - 14}" y="{vy - 14}" width="{vw + 28}" height="{vh + 28}" fill="none" stroke="{VERDE}" stroke-width="4" stroke-dasharray="12 8"/>'
                                 f'<rect x="{px - 14}" y="{py - 14}" width="{pw + 28}" height="{1080 - py + 14}" fill="none" stroke="{VERDE}" stroke-width="4" stroke-dasharray="12 8"/>')
    s += d.texto(540, 1120, "MISMO VANO · SIN TOCAR LA ESTRUCTURA", tam=26, color=VERDE, peso=900)
    s += ficha(d, cfg.get("ficha_titulo", "FONDO DE COCHERA"), cfg.get("lineas", [
        "Marco negro con diseño geométrico", "Puerta de madera: calidez frente al gris", "Mismo vano: no se agranda el hueco"]), hoja="PROYECTO · PF-02")
    return s


def encolado(d, cfg):
    """Corte: muro, adhesivo con llana dentada y pieza de porcelanato con doble encolado."""
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "CÓMO SE PEGA"), tam=50, color=AMAR, peso=900)
    s += d.grupo("muro").relleno(f'<rect x="140" y="480" width="240" height="620" fill="#071d40" stroke="{LINEA}" stroke-width="4"/>{_rayado(140, 480, 240, 620, paso=22)}')
    s += d.texto(260, 1080, "MURO FIRME Y A PLOMO", tam=20, color=CYAN, fondo="#071d40")
    s += d.relleno(f'<rect x="380" y="480" width="22" height="620" fill="#9ca3af"/>')
    s += d.grupo("adhesivo").relleno(''.join(f'<path d="M402,{y}l26,14l-26,14" fill="#e5e7eb"/>' for y in range(486, 1090, 28)))
    s += d.llamada(420, 560, 620, 520, "ADHESIVO EN EL MURO", tam=24)
    s += d.texto(660, 556, "llana dentada", tam=22, color=LINEA, ancla="start", peso=600)
    s += d.grupo("pieza").relleno(f'<rect x="440" y="480" width="14" height="620" fill="#e5e7eb"/><rect x="454" y="480" width="44" height="620" fill="url(#{d.P}pz)" stroke="{CYAN}" stroke-width="2"/>')
    s += d.llamada(460, 760, 620, 680, "Y EN LA PIEZA", tam=24)
    s += d.texto(660, 716, "doble encolado", tam=22, color=LINEA, ancla="start", peso=600)
    s += d.grupo("junta").relleno(f'<rect x="454" y="780" width="44" height="6" fill="#111"/>')
    s += d.llamada(498, 783, 620, 860, "JUNTA 3 mm", tam=24)
    s += d.texto(660, 896, "boquilla sin arena", tam=22, color=LINEA, ancla="start", peso=600)
    s += ficha(d, cfg.get("ficha_titulo", "PORCELANATO 60 × 120"), cfg.get("lineas", [
        "Adhesivo para porcelanato, no pegazulejo", "Pieza grande: muro y pieza", "Junta 3 mm con boquilla sin arena"]), hoja="PROYECTO · PF-02")
    return s


DIBUJOS.update({"pendiente": pendiente, "desague": desague, "cuarto": cuarto, "excavacion": excavacion, "zapata": zapata,
                "planta": planta, "ventana": ventana, "encolado": encolado})


def pluvial(d, cfg):
    """Corte lateral de la cochera (caso real): losa con pendiente a la coladera junto a la columna del frente, bajante oculta
    dentro de la columna forrada de porcelanato, registro, tubería bajo la banqueta y descarga a la calle. Sin rejilla."""
    k, x0, y0 = 160.0, 50.0, 1000.0                  # 160 px por metro; y0 = nivel de piso de cochera
    X = lambda m: x0 + m * k
    Y = lambda m: y0 - m * k
    xc0, xc1 = 4.45, 4.725                           # columna del frente (forrada), junto al límite de propiedad
    xb = (X(xc0) + X(xc1)) / 2
    xi = X(xc0) - 34                                 # borde derecho de las etiquetas de la izquierda
    s = d.grupo("titulo").texto(540, 410, cfg.get("titulo", "EL AGUA DE LA LOSA"), tam=48, color=AMAR, peso=900)
    # base: muro de la casa, piso, banqueta (no se toca) y calle
    s += d.grupo("corte").trazo(f"M{X(0)},{Y(2.6)}V{Y(0)}H{X(4.725)}", ancho=5)
    s += d.relleno(f'<path d="M{X(0)},{Y(0)}H{X(4.725)}V{Y(-0.30)}H{X(0)}Z" fill="#3b2a1a" opacity="0.5"/>')
    s += d.relleno(f'<rect x="{X(4.725)}" y="{Y(0.02)}" width="{0.95 * k}" height="{0.17 * k}" fill="#64748b" stroke="{LINEA}" stroke-width="2"/>'
                   f'<path d="M{X(5.675)},{Y(-0.15)}H1075" stroke="{LINEA}" stroke-width="5"/>')
    s += d.texto(X(0.25), Y(1.3), "CASA", tam=26, color=CYAN, ancla="start")
    s += d.texto(X(5.2), Y(0.02) - 14, "BANQUETA", tam=20, color=VERDE)
    s += d.texto(1050, Y(-0.15) - 12, "CALLE", tam=20, color=CYAN, ancla="end")
    s += d.trazo(f"M{X(4.725)},{Y(3.0)}V{Y(-0.45)}", color=ROJO, ancho=3, guion="10 8")
    s += d.texto(X(4.725) + 10, Y(2.9), "LÍMITE", tam=20, color=ROJO, ancla="start")
    # columna forrada de porcelanato y losa
    s += d.relleno(f'<rect x="{X(xc0)}" y="{Y(2.8)}" width="{(xc1 - xc0) * k}" height="{2.8 * k}" fill="url(#{d.P}pz)" stroke="{CYAN}" stroke-width="3"/>')
    s += d.relleno(f'<path d="M{X(0)},{Y(2.72)}L{X(xc0)},{Y(2.62)}V{Y(2.47)}L{X(0)},{Y(2.57)}Z" fill="#9ca3af" stroke="{LINEA}" stroke-width="3"/>')
    s += d.texto(X(0.25), Y(2.57) + 34, "LOSA DE LA COCHERA", tam=22, color=LINEA, ancla="start")
    s += d.grupo("pendiente").trazo(_flecha(X(0.3), Y(2.9), X(3.4), Y(2.84)), color=AMAR, ancho=6)
    s += d.texto(X(0.3), Y(2.9) - 22, "PENDIENTE HACIA LA COLUMNA", tam=24, color=AMAR, ancla="start", peso=900)
    s += d.grupo("coladera").relleno(f'<rect x="{X(xc0) - 30}" y="{Y(2.62) - 8}" width="30" height="10" fill="{CYAN}"/>')
    s += d.llamada(X(xc0) - 16, Y(2.62) - 2, xi, Y(2.15), "COLADERA EN LA LOSA", color=CYAN, tam=24, ancla="end")
    s += d.grupo("bajante").relleno(f'<path d="M{X(xc0) - 15},{Y(2.6)}Q{xb},{Y(2.6)} {xb},{Y(2.3)}V{Y(-0.065)}" fill="none" stroke="{CYAN}" stroke-width="9" stroke-dasharray="16 9"/>')
    s += d.llamada(xb, Y(1.5), xi, Y(1.6), "BAJANTE OCULTA EN LA COLUMNA", color=CYAN, tam=24, ancla="end")
    s += d.texto(xi - 40, Y(1.6) + 34, "antes de forrar con porcelanato", tam=20, color=LINEA, ancla="end", peso=600)
    s += d.grupo("registro").relleno(f'<rect x="{xb - 26}" y="{Y(0.08)}" width="52" height="34" fill="none" stroke="{AMAR}" stroke-width="5"/>')
    s += d.llamada(xb - 26, Y(0.0), xi, Y(0.75), "REGISTRO PARA LIMPIAR", color=AMAR, tam=24, ancla="end")
    s += d.grupo("descarga").relleno(f'<path d="M{xb},{Y(-0.065)}H{X(5.675) + 6}" fill="none" stroke="{CYAN}" stroke-width="9"/>')
    s += d.texto(1055, Y(-0.25) + 80, "TUBERÍA DENTRO DE LA BANQUETA", tam=20, color=CYAN, ancla="end")
    s += d.grupo("salida").relleno(f'<path d="M{X(5.675) + 6},{Y(-0.065)}q20,2 24,{0.085 * k:.0f}" stroke="{CYAN}" stroke-width="6" fill="none"/>'
                                   f'<circle cx="{X(5.675) + 30}" cy="{Y(-0.15) - 4}" r="7" fill="{CYAN}"/>')
    s += d.texto(1055, Y(-0.25) + 114, "SALE POR LA GUARNICIÓN A LA CALLE", tam=24, color=VERDE, ancla="end", peso=900)
    s += d.grupo("piso").trazo(_flecha(X(0.3), Y(0.12), X(3.3), Y(0.08)), color=AMAR, ancho=5)
    s += d.texto(X(0.3), Y(0.12) - 20, "PISO: 1–2 % HACIA LA CALLE", tam=22, color=AMAR, ancla="start", peso=900)
    s += d.grupo("calculo").texto(X(0.3), Y(0.95), cfg.get("calculo", "2 % × 4.725 m = 9.5 cm"), tam=34, color=VERDE, ancla="start", peso=900, fondo="#071d40")
    s += ficha(d, cfg.get("ficha_titulo", "DESAGÜE PLUVIAL"), cfg.get("lineas", [
        "Losa con pendiente a una coladera", "Bajante oculta dentro de la columna", "Descarga a la calle, sin rejilla en cochera"]), hoja="PROYECTO · PF-01")
    return s


DIBUJOS["pluvial"] = pluvial
