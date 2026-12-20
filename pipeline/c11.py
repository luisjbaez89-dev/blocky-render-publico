"""Fórmula C1.1 «eventos»: validación del guion (lint anti-checklist) y del storyboard ANTES de renderizar.

Uso:  python c11.py <carpeta_episodio>            → con tiempos estimados (antes de la voz)
      python c11.py <carpeta_episodio> --voz      → con los tiempos reales de voz/sXX.json (después de la voz, antes del render)
Escribe <ep>/renders/c11-validacion.md y sale con código 1 si hay ERRORES (el workflow no gasta minutos de render en
un episodio que va a fallar). Reglas: kuxmal_pipeline.yml (episodio, composición, movimiento, texto).
"""
import json, os, re, sys, unicodedata
import numpy as np

CFG = {"duracion": (85, 92), "palabras": (225, 245), "escena": (2.5, 5.0), "evento_max": 5.0, "payoff_max": 25.0,
       "pasos_max": 3, "sujeto_ancho": 0.55, "sujeto_alto": 0.45, "sujeto_escenas": 0.70, "vacio_max": 0.25,
       "general_seguidos": 6.0, "general_usos": 3, "general_total": 18.0, "cerca_min": 0.60, "blocky_alto": (0.18, 0.35),
       "blocky_centro_max": 0.78, "accion_fisica": 0.80, "senalar_max": 2, "cambio_max": 3.0, "primitivas_min": 3,
       "asset_max": 3, "diagrama_max": 1, "caption": (0.72, 0.88), "banner_palabras": 4, "pausa_max": 0.35}
CAMPOS = ["tipo_plano", "estado_antes", "evento", "estado_despues", "presion", "blocky_accion", "camara", "asset_id", "overlay", "sfx",
          "payoff_parcial"]
PLANOS = {"detalle", "medio", "general", "planta", "foto_real"}
PRESIONES = {"lluvia", "viento", "meses", "obra_manana", "costo"}
CAMARAS = {"fijo", "zoom_in", "zoom_out", "paneo", "seguimiento", "corte_detalle"}
PRIMITIVAS = {"lluvia_y_escurrimiento", "viento_y_balanceo", "construccion_por_piezas", "prueba_de_empuje", "time_lapse",
              "caida_y_rotura", "rayos_x_recorrido", "antes_despues_mismo_encuadre"}
FISICAS = {"empujar", "sostener", "cargar", "pintar", "martillar", "raspar", "palear", "medir", "mojarse", "caerse", "colocar"}
PROHIBIDAS = ["soy blocky y hoy vemos", "que debes considerar", "es importante tener en cuenta", "sigueme para mas tips"]
LISTA_RE = re.compile(r"(?:^|[.!?¿¡]\s*)(uno|dos|tres|cuatro|cinco|primero|segundo|tercero|cuarto|paso \w+)\s*[:,]", re.I)
CONTEO_RE = re.compile(r"\b(\d+|dos|tres|cuatro|cinco|seis)\s+(partes|remates|capas|piezas|pasos|cosas|tips|reglas|errores)\b", re.I)
W, H = 1080, 1920
_AX = lambda m: 170 + 1000 / 7.5 * m
_AY = lambda h: 950 - 1000 / 7.5 * h
# contenido fijo de cada mundo (rectángulos del mundo: x0, y0, x1, y1): casa y terreno; la calle (más allá de la guarnición) no cuenta
MASAS = {"acceso2d": [(_AX(-3.2), _AY(3.45), _AX(0), _AY(0.15)), (-1200, _AY(0.15), _AX(6.4), 4000)],
         # fachada2d: la casa (6 × 3 m) y los muros de los vecinos; banqueta y calle cuentan como vacío
         "fachada2d": [(40, 500, 1040, 1000), (-500, 467, 40, 1000), (1040, 450, 1640, 1000)],
         # interior2d: el cuarto (losa a piso), las bardas del patio a los lados y el terreno bajo el firme
         "interior2d": [(23, 500, 1057, 1040), (-600, 517, 40, 1000), (1040, 517, 1640, 1000), (-1200, 1000, 2280, 4000)]}
SPW_EST, COLA_VOZ = 1 / 3.05, 0.22            # habla real del canal a +6 % (≈ 3.05 palabras/s) y cola de voz recortada


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def palabras(txt):
    return [w.strip("¿?¡!.,:;…\"«»") for w in txt.split() if w.strip("¿?¡!.,:;…\"«»")]


def t_marca(m, pal, dur):
    """Igual que build.resolver_t: 'palabra:X#n+d', 't:1.2', 'fin'."""
    if not m or m == "fin":
        return dur
    if m.startswith("t:"):
        return float(m[2:])
    mm = re.match(r"palabra:([^#+\-]+)(?:#(\d+))?([+\-][\d.]+)?$", m)
    if not mm:
        return 0.0
    w, n, d = mm.group(1), int(mm.group(2) or 1), float(mm.group(3) or 0)
    hits = [p for p in pal if norm(p["w"].strip("¿?¡!.,:;…")) == norm(w)]
    return (hits[n - 1]["s"] if len(hits) >= n else 0.0) + d


def tiempos(ep, epdir, con_voz):
    c = ep["c11"]; lead, cola, cola_f = c.get("lead", 0.08), c.get("cola", 0.05), c.get("cola_final", 1.2)
    t0, out = 0.0, []
    for i, s in enumerate(ep["escenas"]):
        if con_voz:
            v = json.load(open(os.path.join(epdir, "voz", f"{s['id']}.json"), encoding="utf-8"))
            pal = v["palabras"]; dv = min(v["duracion"], pal[-1]["e"] + COLA_VOZ)
        else:
            ws = palabras(s["texto"]); pal = [{"w": w, "s": k * SPW_EST, "e": (k + 1) * SPW_EST - 0.04} for k, w in enumerate(ws)]
            dv = len(ws) * SPW_EST + COLA_VOZ
        ultima = i == len(ep["escenas"]) - 1
        d = lead + dv + (cola_f if ultima else cola) + s.get("pausa", 0)
        out.append({"t0": t0, "dur": d, "pal": [dict(p, s=p["s"] + lead, e=p["e"] + lead) for p in pal], "voz": dv})
        t0 += d
    return out, t0


def pantalla(v, cy0, x, y):
    return 540 + v[2] * (x - v[0]), cy0 + v[2] * (y - v[1])


def composicion(s):
    """Sujeto (% ancho/alto), vacío (cielo arriba del sujeto + franja muerta bajo los subtítulos), Blocky (alto y centro)."""
    sb, p = s["sb"], s.get("props", {})
    r = {}
    if s.get("mundo") == "foto":
        r["sujeto_w"], r["sujeto_h"] = sb.get("sujeto_pct", [0.8, 0.6])
        r["vacio"] = sb.get("vacio_pct", 0.1)
    else:
        v, cy0 = p.get("vista", [540, 640, 1]), p.get("centro_y", 640)
        x0, y0, x1, y1 = sb["sujeto"]
        (a, b), (c, d) = pantalla(v, cy0, x0, y0), pantalla(v, cy0, x1, y1)
        a, c = max(0, min(a, c)), min(W, max(a, c)); b, d = max(0, min(b, d)), min(H, max(b, d))
        r["sujeto_w"], r["sujeto_h"] = max(0, c - a) / W, max(0, d - b) / H
        # vacío: fracción del cuadro que no cubre ningún contenido (masas del mundo + sujeto + Blocky), en una rejilla de 54×96
        masas = [sb["sujeto"]] + sb.get("masas", []) + MASAS.get(s.get("mundo"), [])
        ys, xs = np.mgrid[0:96, 0:54]
        px, py = (xs + 0.5) * W / 54, (ys + 0.5) * H / 96
        wxg, wyg = v[0] + (px - 540) / v[2], v[1] + (py - cy0) / v[2]          # punto del mundo bajo cada celda
        cub = np.zeros_like(px, dtype=bool)
        for (m0, n0, m1, n1) in masas:
            cub |= (wxg >= min(m0, m1)) & (wxg <= max(m0, m1)) & (wyg >= min(n0, n1)) & (wyg <= max(n0, n1))
        bkp = s.get("block") or {}
        if bkp.get("ancla"):
            e_ = bkp.get("alto_pct", 24) / 100 * H / 440
            bx, by = pantalla(v, cy0, *bkp["ancla"])
            cub |= (px >= bx - 170 * e_) & (px <= bx + 170 * e_) & (py >= by - 440 * e_) & (py <= by)
        r["vacio"] = float(1 - cub.mean())
    bk = s.get("block") or {}
    if bk:
        e = bk.get("escala", 0.8)
        if bk.get("ancla"):
            e = bk.get("alto_pct", 24) / 100 * H / 440
            if s.get("mundo") == "foto":
                fx, fy = bk["ancla"]
            else:
                fx, fy = pantalla(p.get("vista", [540, 640, 1]), p.get("centro_y", 640), *bk["ancla"])
        else:
            fx, fy = bk["x"], bk["y"]
        r["blocky_alto"] = 440 * e / H
        r["blocky_centro"] = (fy - 220 * e) / H
        r["blocky_x"] = fx / W
    return r


def validar(epdir, con_voz=False):
    ep = json.load(open(os.path.join(epdir, "episode.json"), encoding="utf-8"))
    E, Wn, filas = [], [], []
    err = lambda m: E.append(m)
    av = lambda m: Wn.append(m)
    esc = ep["escenas"]
    if not ep.get("c11"):
        err("el episodio no declara c11 (Fórmula C1.1)")
        return E, Wn, filas, 0
    # ------------------------------------------------ 1-2. guion: lint anti-checklist
    texto = " ".join(s["texto"] for s in esc)
    n_pal = len(palabras(texto))
    if not CFG["palabras"][0] <= n_pal <= CFG["palabras"][1]:
        err(f"voz de {n_pal} palabras (debe ser {CFG['palabras'][0]}–{CFG['palabras'][1]})")
    if len(LISTA_RE.findall(texto)) >= 2:
        err(f"estructura de lista como esqueleto: {LISTA_RE.findall(texto)}")
    for m in CONTEO_RE.finditer(texto):
        err(f"conteo de lista en la voz: «{m.group(0)}»")
    nt = norm(texto)
    for f in PROHIBIDAS:
        if f in nt:
            err(f"frase prohibida: «{f}»")
    pub = ep.get("publicacion", {})
    for k in ("titulo", "titulo_tt", "titulo_fb"):
        if pub.get(k, ep.get("titulo", "")).strip().startswith("¿Cómo"):
            err(f"{k} empieza con «¿Cómo…?»")
    f11 = ep["c11"]
    if len(f11.get("pasos", [])) > CFG["pasos_max"]:
        err(f"{len(f11['pasos'])} pasos de solución (máx {CFG['pasos_max']}; el resto va a comentario fijado o parte 2)")
    if not f11.get("regla") or isinstance(f11.get("regla"), list):
        err("debe haber exactamente 1 regla central (c11.regla)")
    if not f11.get("numero") or isinstance(f11.get("numero"), list):
        err("debe haber exactamente 1 número principal (c11.numero; +1 secundario en c11.numero_secundario)")
    if f11.get("presion") not in PRESIONES:
        err(f"presión/reloj no declarada o inválida: {f11.get('presion')} (opciones: {sorted(PRESIONES)})")
    prim = set(f11.get("primitivas", []))
    if len(prim & PRIMITIVAS) < CFG["primitivas_min"] or prim - PRIMITIVAS:
        err(f"primitivas de animación: {sorted(prim)} (mín {CFG['primitivas_min']} de la biblioteca)")
    # ------------------------------------------------ 3. storyboard por escena
    T, total = tiempos(ep, epdir, con_voz)
    if not CFG["duracion"][0] <= total <= CFG["duracion"][1]:
        (err if con_voz else av)(f"duración {'real' if con_voz else 'estimada'} {total:.1f} s (debe ser {CFG['duracion'][0]}–{CFG['duracion'][1]})")
    eventos, payoffs, usados, assets, cerca, gen_seq, gen_usos, gen_total = [], [], set(), {}, 0.0, 0.0, 0, 0.0
    fisicas = sen = sujeto_ok = 0
    prev = None
    for i, (s, t) in enumerate(zip(esc, T)):
        sid = s["id"]; sb = s.get("sb") or {}
        falta = [c for c in CAMPOS if c not in sb] + ([] if ("sujeto" in sb or s.get("mundo") == "foto") else ["sujeto"])
        if falta:
            err(f"{sid}: faltan campos de evento {falta}")
            continue
        if sb["estado_antes"].strip().lower() == sb["estado_despues"].strip().lower():
            err(f"{sid}: estado_antes == estado_despues (solo cambia la etiqueta: no es escena válida)")
        if not CFG["escena"][0] <= t["dur"] <= CFG["escena"][1] + (1.3 if i == len(esc) - 1 else 0):
            (err if con_voz else av)(f"{sid}: dura {t['dur']:.2f} s (2.5–5.0)")
        if sb["tipo_plano"] not in PLANOS:
            err(f"{sid}: tipo_plano inválido {sb['tipo_plano']}")
        if sb["presion"] not in PRESIONES:
            err(f"{sid}: presión inválida {sb['presion']}")
        if sb["camara"] not in CAMARAS:
            err(f"{sid}: cámara inválida {sb['camara']}")
        usados.add(sb.get("primitiva"))
        # momento del evento: primera animación de estado (o el corte, si es foto / payoff)
        p = s.get("props", {})
        marcas = [t_marca(a["en"], t["pal"], t["dur"]) for a in p.get("anim", [])]
        if s.get("mundo") == "foto":
            marcas.append(0.0)
        if p.get("destello"):
            marcas.append(t_marca(p["destello"].get("en", "t:0.7"), t["pal"], t["dur"]))
        if not marcas:
            err(f"{sid}: ningún cambio de estado animado (props.anim vacío): el evento no ocurre en pantalla")
        else:
            eventos.extend(t["t0"] + x for x in marcas if x < t["dur"])
        if i == 0 and (not marcas or min(marcas) > 0.3):
            err(f"{sid}: el primer cuadro no muestra el daño ocurriendo (primer evento a {min(marcas) if marcas else '—'} s)")
        if sb["payoff_parcial"]:
            payoffs.append(t["t0"] + t["dur"] * 0.6)
        # cambio visual cada ≤ 3 s dentro de la escena
        cambios = sorted({0.0, t["dur"]} | set(marcas)
                         | {t_marca(c["en"], t["pal"], t["dur"]) for c in p.get("camara", [])}
                         | {t_marca(x.get("en", "t:0.2"), t["pal"], t["dur"]) for x in p.get("etiquetas", [])}
                         | {t_marca(a.get("en", "t:0"), t["pal"], t["dur"]) for a in s.get("acciones", []) if a["hacer"] in FISICAS | {"palomita", "tache", "cta", "detalle"}})
        hueco = max(b - a for a, b in zip(cambios, cambios[1:]))
        if hueco > CFG["cambio_max"] + 0.01:
            (err if con_voz else av)(f"{sid}: {hueco:.1f} s sin cambio visual (máx {CFG['cambio_max']})")
        # composición
        r = composicion(s)
        if r["sujeto_w"] >= CFG["sujeto_ancho"] or r["sujeto_h"] >= CFG["sujeto_alto"]:
            sujeto_ok += 1
        if r["vacio"] > CFG["vacio_max"] + 0.005:
            err(f"{sid}: cielo/calle sin información {r['vacio']:.0%} (máx 25 %)")
        if sb["tipo_plano"] == "general":
            gen_usos += 1; gen_total += t["dur"]; gen_seq = (gen_seq if prev == "general" else 0) + t["dur"]
            if gen_seq > CFG["general_seguidos"]:
                err(f"{sid}: plano general {gen_seq:.1f} s seguidos (máx 6)")
        else:
            cerca += t["dur"]
        prev = sb["tipo_plano"]
        if "blocky_alto" in r:
            lo, hi = CFG["blocky_alto"]
            if not lo - 0.005 <= r["blocky_alto"] <= hi + 0.005:
                err(f"{sid}: Blocky mide {r['blocky_alto']:.0%} del alto (18–35 %)")
            if r["blocky_centro"] > CFG["blocky_centro_max"]:
                err(f"{sid}: Blocky en franja de presentador (centro a {r['blocky_centro']:.0%} del alto)")
            if not 0.05 <= r["blocky_x"] <= 0.95:
                err(f"{sid}: Blocky fuera de cuadro (x {r['blocky_x']:.0%})")
        acc = [a["hacer"] for a in s.get("acciones", [])]
        if sb["blocky_accion"] in FISICAS and sb["blocky_accion"] in acc:
            fisicas += 1
        elif sb["blocky_accion"] in FISICAS:
            err(f"{sid}: blocky_accion «{sb['blocky_accion']}» declarada pero no está en las acciones")
        sen += acc.count("senalar")
        # assets
        a_id = sb["asset_id"]
        assets[a_id] = assets.get(a_id, 0) + 1
        if i and esc[i - 1].get("sb", {}).get("asset_id") == a_id and esc[i - 1].get("props", {}).get("vista") == p.get("vista"):
            err(f"{sid}: mismo asset ({a_id}) y mismo encuadre que la escena anterior")
        # texto
        for x in p.get("etiquetas", []):
            if len(x["texto"].split()) > CFG["banner_palabras"] and x.get("y", 330) < 700:
                err(f"{sid}: banner «{x['texto']}» de más de {CFG['banner_palabras']} palabras")
        # audio: evento con sonido
        if not sb["sfx"]:
            err(f"{sid}: cambio de estado sin SFX")
        filas.append(f"| {sid} | {t['t0']:5.1f}–{t['t0'] + t['dur']:5.1f} | {t['dur']:.2f} | {sb['tipo_plano']} | {sb['evento']} | {sb['estado_antes']} → {sb['estado_despues']} "
                     f"| {sb['blocky_accion']} | {r.get('blocky_alto', 0):.0%} / {r.get('blocky_centro', 0):.0%} | {r['sujeto_w']:.0%}×{r['sujeto_h']:.0%} | {r['vacio']:.0%} "
                     f"| {sb['camara']} | {a_id} | {sb['overlay']} | {sb['sfx']} | {'✔' if sb['payoff_parcial'] else ''} |")
    n = len(esc)
    if eventos:
        eventos.sort()
        g = [b - a for a, b in zip([0.0] + eventos, eventos + [total])]
        if max(g) > CFG["evento_max"] + 0.01:
            i = g.index(max(g)); t0 = ([0.0] + eventos)[i]
            donde = next((s_["id"] for s_, t_ in zip(esc, T) if t_["t0"] <= t0 < t_["t0"] + t_["dur"]), "?")
            (err if con_voz else av)(f"hay {max(g):.1f} s sin evento irreversible desde {t0:.1f} s ({donde}) (máx {CFG['evento_max']})")
    gp = [b - a for a, b in zip([0.0] + payoffs, payoffs + [total])]
    if max(gp) > CFG["payoff_max"]:
        err(f"hay {max(gp):.1f} s sin payoff parcial (máx {CFG['payoff_max']})")
    if gen_usos > CFG["general_usos"] or gen_total > CFG["general_total"]:
        err(f"plano general: {gen_usos} usos, {gen_total:.1f} s (máx 3 usos, 18 s)")
    if total and cerca / total < CFG["cerca_min"]:
        err(f"detalle/medio/planta/foto = {cerca / total:.0%} de la duración (mín 60 %)")
    if n and sujeto_ok / n < CFG["sujeto_escenas"]:
        err(f"sujeto grande solo en {sujeto_ok}/{n} escenas (mín 70 %)")
    if n and fisicas / n < CFG["accion_fisica"]:
        err(f"Blocky con acción física en {fisicas}/{n} escenas (mín 80 %)")
    if sen > CFG["senalar_max"]:
        err(f"«señalar» {sen} veces (máx {CFG['senalar_max']})")
    faltan = prim - usados
    if faltan:
        err(f"primitivas declaradas sin escena: {sorted(faltan)}")
    for a_id, k in assets.items():
        lim = CFG["diagrama_max"] if a_id.startswith("diag_") else CFG["asset_max"]
        if k > lim:
            err(f"asset {a_id} en {k} escenas (máx {lim})")
    st = ep.get("subs_top", 1066)
    if not (CFG["caption"][0] * H <= st and st + 170 <= CFG["caption"][1] * H):
        err(f"subtítulos fuera de la zona segura ({st}–{st + 170} px; banda {CFG['caption'][0] * H:.0f}–{CFG['caption'][1] * H:.0f})")
    # bloque de 20 s borrable: sin payoff parcial ni cambio de presión
    for k in range(n):
        a = T[k]["t0"]
        ven = [j for j in range(k, n) if T[j]["t0"] < a + 20]
        if T[ven[-1]]["t0"] + T[ven[-1]]["dur"] - a >= 20 and not any(esc[j]["sb"].get("payoff_parcial") for j in ven) \
                and len({esc[j]["sb"].get("beat_presion", esc[j]["beat"]) for j in ven}) < 2:
            av(f"bloque {a:.0f}–{a + 20:.0f} s se podría borrar sin perder tensión: reescribir")
            break
    # pausas reales entre frases (solo con voz)
    if con_voz:
        for i, t in enumerate(T[:-1]):
            gap = (T[i + 1]["t0"] + T[i + 1]["pal"][0]["s"]) - (t["t0"] + t["pal"][-1]["e"])
            if gap > CFG["pausa_max"] + 0.25 and not esc[i + 1].get("golpe"):
                av(f"pausa de {gap:.2f} s antes de {esc[i + 1]['id']} (máx {CFG['pausa_max']} salvo golpe)")
    return E, Wn, filas, total


def main():
    epdir = sys.argv[1]; con_voz = "--voz" in sys.argv
    E, Wn, filas, total = validar(epdir, con_voz)
    ep = json.load(open(os.path.join(epdir, "episode.json"), encoding="utf-8"))
    dic = "PASA" if not E else "NO PASA"
    md = [f"# Validación C1.1 ({'tiempos reales de voz' if con_voz else 'tiempos estimados'}) — {ep['id']}", "",
          f"**Dictamen: {dic}** · {len(E)} errores · {len(Wn)} avisos · duración {total:.1f} s", ""]
    md += ["## Errores"] + [f"- {x}" for x in E] + ["", "## Avisos"] + [f"- {x}" for x in Wn] + ["",
           "## Storyboard", "| escena | t (s) | dur | plano | evento | antes → después | Blocky | alto/centro | sujeto | vacío | cámara | asset | overlay | sfx | payoff |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"] + filas
    os.makedirs(os.path.join(epdir, "renders"), exist_ok=True)
    open(os.path.join(epdir, "renders", f"c11-validacion{'-voz' if con_voz else ''}.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(f"C1.1 {ep['id']}: {dic} · {len(E)} errores · {len(Wn)} avisos · {total:.1f} s")
    for x in E:
        print("  ERROR", x)
    for x in Wn:
        print("  aviso", x)
    sys.exit(1 if E else 0)


if __name__ == "__main__":
    main()
