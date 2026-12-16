"""Orquestador del pipeline de Blocky.

Uso: python produce.py <comando> <carpeta_episodio> [opciones]

Comandos (en orden):
  nuevo   <ep>          crea la carpeta, el proyecto HyperFrames y un episode.json de plantilla
  validar <ep>          revisa estructura Sueño → Problema → Proceso → Sueño cumplido (+ comercial)
  guion   <ep>          escribe GUION.md para revisión técnica (PUERTA 1: aprobar guion)
  voz     <ep>          genera audio y tiempos por escena
  build   <ep>          genera el proyecto HyperFrames
  check   <ep>          revisión automática de HyperFrames
  revisar <ep>          hoja de cuadros (mitad de cada escena) en renders/revision.jpg (PUERTA 2: aprobar)
  render  <ep>          MP4 final en renders/ (GPU si hay; auto)
  render-lotes <ep> [seg] [pausa] [cpu]  render por tramos cortos (def. 20 s) con pausa de enfriamiento (def. 60 s);
                        reanudable si la PC se cae; une los tramos al final. 'cpu' = sin GPU
  render-cpu <ep> [N]   versión B: MP4 solo con CPU (Chrome por software, sin GPU), N workers (def. 2), prioridad baja
  todo    <ep>          validar → guion → voz → build → check → revisar (se detiene antes del render)
"""
import json
import re
import os
import subprocess
import sys

PIPE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
HF = ["node", os.path.join(HOME, ".claude", "skills", "hyperframes", "scripts", "plugin-cli.mjs")]
ORDEN = ["sueno", "problema", "proceso", "sueno_cumplido", "comercial"]
NOMBRE = {"sueno": "SUEÑO", "problema": "PROBLEMA", "proceso": "PROCESO", "sueno_cumplido": "SUEÑO CUMPLIDO", "comercial": "CONEXIÓN COMERCIAL"}
BENIGNOS = {"timeline_track_too_dense", "rotation_pivot_drift", "audio_none"}

# ffmpeg / whisper instalados con winget/pip después de abrir la terminal
os.environ["PATH"] += os.pathsep + os.pathsep.join([
    os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Links"),
    os.path.join(os.environ.get("APPDATA", ""), "Python", "Python314", "Scripts"),
])
os.environ["PYTHONUTF8"] = "1"


def cargar(ep):
    return json.load(open(os.path.join(ep, "episode.json"), encoding="utf-8"))


def py(script, *args):
    subprocess.run([sys.executable, os.path.join(PIPE, script), *args], check=True)


def hf(ep, *args, capture=False):
    # Prioridad "por debajo de lo normal": Chrome/ffmpeg la heredan y la PC sigue respondiendo.
    flags = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)
    return subprocess.run([*HF, *args], cwd=os.path.join(ep, "proyecto"), check=not capture,
                          capture_output=capture, text=True, encoding="utf-8", errors="replace",
                          creationflags=flags)


def nuevo(ep):
    os.makedirs(ep, exist_ok=True)
    if not os.path.exists(os.path.join(ep, "proyecto", "hyperframes.json")):
        subprocess.run([*HF, "init", "proyecto", "--skip-skills"], cwd=ep, check=True, capture_output=True)
    plantilla = os.path.join(ep, "episode.json")
    if not os.path.exists(plantilla):
        base = os.path.basename(os.path.normpath(ep))
        eid, _, slug = base.partition("-")
        json.dump({
            "id": eid, "slug": slug, "titulo": "", "tema": "", "duracion_min": 90,
            "voz": {"motor": "edge", "voz": "es-MX-JorgeNeural", "velocidad": "+5%"},
            "musica": {"pista": "comical", "volumen": 0.1},
            "proyecto_relacionado": None, "fuentes": [], "palabras_clave": [],
            "escenas": [{"id": f"s{i+1:02d}", "beat": b, "mundo": "casa", "titulo": "", "texto": "",
                         "block": {"x": 760, "y": 1040, "escala": 0.5}, "props": {}, "acciones": []}
                        for i, b in enumerate(["sueno", "problema", "proceso", "proceso", "sueno_cumplido"])],
        }, open(plantilla, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"OK  {ep}")


def validar(ep, duracion=None):
    e = cargar(ep)
    err, avisos = [], []
    beats = [s["beat"] for s in e["escenas"]]
    for b in beats:
        if b not in ORDEN:
            err.append(f"beat desconocido: {b}")
    idx = [ORDEN.index(b) for b in beats if b in ORDEN]
    if e.get("capitulos"):                      # video largo: el orden se valida dentro de cada capítulo
        grupos = {}
        for sc in e["escenas"]:
            if sc["beat"] in ORDEN:
                grupos.setdefault(sc.get("capitulo", 0), []).append(ORDEN.index(sc["beat"]))
        idx = sorted(idx) if all(g == sorted(g) for g in grupos.values()) else []
    if idx != sorted(idx) or (e.get("capitulos") and not idx):
        err.append("orden incorrecto: debe ser sueño → problema → proceso → sueño cumplido → comercial")
    for b in ORDEN[:4]:
        if b not in beats:
            err.append(f"falta el beat {NOMBRE[b]}")
    if beats.count("proceso") < 2:
        err.append("PROCESO necesita al menos 2 escenas (decisiones, opciones, errores, puntos críticos)")
    if "comercial" in beats and not e.get("proyecto_relacionado"):
        err.append("hay escena COMERCIAL pero no hay proyecto_relacionado")
    tit = re.sub(r"\s*\((Parte \d+|Guía completa)\)$", "", e.get("titulo", "").strip())   # serie: "¿…? (Parte N)"
    if not (tit.startswith("¿") and tit.endswith("?")):
        err.append(f"el título debe ser una pregunta (¿…?): «{tit}»")
    elif e["escenas"] and "¿" not in e["escenas"][0].get("texto", "")[:120]:
        avisos.append("s01 no abre con una pregunta: Blocky debería decir la pregunta del título al inicio")
    ids = [s["id"] for s in e["escenas"]]
    if len(set(ids)) != len(ids):
        err.append("ids de escena repetidos")
    for s in e["escenas"]:
        n = len(s.get("texto", "").split())
        if n == 0:
            err.append(f"{s['id']}: sin texto")
        elif n > 34:
            avisos.append(f"{s['id']}: {n} palabras (mejor ≤30 por escena; divídela)")
        if s.get("titulo") and len(s["titulo"].split()) > 6:
            avisos.append(f"{s['id']}: título de más de 6 palabras")
    palabras = sum(len(s.get("texto", "").split()) for s in e["escenas"])
    est = palabras / 2.9
    if est < e.get("duracion_min", 90):
        avisos.append(f"duración estimada {est:.0f}s < mínimo {e.get('duracion_min', 90)}s: agrega texto")
    if duracion is not None:
        if duracion < e.get("duracion_min", 90):
            err.append(f"duración real {duracion:.1f}s < mínimo {e.get('duracion_min', 90)}s")
        if "comercial" in beats:
            vz = os.path.join(ep, "voz")
            dc = sum(json.load(open(os.path.join(vz, s["id"] + ".json"), encoding="utf-8"))["duracion"]
                     for s in e["escenas"] if s["beat"] == "comercial")
            if dc > 0.15 * duracion:
                err.append(f"la conexión comercial dura {dc:.0f}s (>15% del video)")
    if not e.get("fuentes"):
        avisos.append("sin fuentes técnicas citadas")
    for a in avisos:
        print("  aviso:", a)
    for x in err:
        print("  ERROR:", x)
    print(f"{'OK' if not err else 'FALLA'}  {len(e['escenas'])} escenas, {palabras} palabras (~{est:.0f}s)")
    if err:
        sys.exit(1)


def guion(ep):
    e = cargar(ep)
    out = [f"# {e['id'].upper()}: {e['titulo']}", "", f"**Tema:** {e['tema']}  ", f"**Voz:** {e['voz']['voz']}  ",
           f"**Fuentes:** {'; '.join(e.get('fuentes', [])) or '(ninguna)'}", ""]
    if e.get("proyecto_relacionado"):
        out += [f"**Proyecto relacionado:** {e['proyecto_relacionado'].get('nombre', '')}", ""]
    out += ["Revisa cada dato técnico. Marca correcciones directamente en `episode.json` (campo `texto`).", ""]
    beat = None
    for s in e["escenas"]:
        if s["beat"] != beat:
            beat = s["beat"]
            out += [f"## {NOMBRE[beat]}", ""]
        t = f" · *{s['titulo']}*" if s.get("titulo") else ""
        out += [f"**{s['id']}** ({s.get('mundo','')}){t}", "", f"> {s['texto']}", ""]
    open(os.path.join(ep, "GUION.md"), "w", encoding="utf-8").write("\n".join(out))
    print(f"OK  {os.path.join(ep, 'GUION.md')}")


def check(ep):
    r = hf(ep, "check", "--json", capture=True)
    try:
        j = json.loads(r.stdout[r.stdout.index("{"):])
    except Exception:
        print(r.stdout[-2000:], r.stderr[-2000:])
        sys.exit(1)
    malos = 0
    for k in ("lint", "runtime", "layout", "contrast", "craft", "audio", "motion"):
        for f in (j.get(k) or {}).get("findings", []):
            if f["code"] in BENIGNOS:
                continue
            malos += f["severity"] == "error"
            print(f"  [{f['severity']}] {f['code']} t={f.get('time')} {f.get('selector','')}: {f['message'][:160]}")
    print(f"{'OK' if j.get('ok') else 'FALLA'}  check ({malos} errores)")
    if not j.get("ok"):
        sys.exit(1)


def revisar(ep):
    info = json.load(open(os.path.join(ep, "proyecto", "build-info.json"), encoding="utf-8"))
    idx = open(os.path.join(ep, "proyecto", "index.html"), encoding="utf-8").read()
    import re
    tiempos = []
    for s in info["escenas"]:
        m = re.search(rf'id="{s["id"]}"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"', idx)
        tiempos.append(round(float(m.group(1)) + float(m.group(2)) * 0.6, 2))
    out = os.path.join(ep, "renders", "revision")
    os.makedirs(out, exist_ok=True)
    hf(ep, "snapshot", "--at", ",".join(map(str, tiempos)), "--no-end", "-o", out, capture=True)
    print(f"OK  {os.path.join(out, 'contact-sheet.jpg')}  ({len(tiempos)} cuadros)")


def render(ep, cpu=False, workers="2"):
    """Renderiza a un archivo temporal, lo verifica con ffprobe y solo entonces reemplaza el MP4.
    cpu=True: versión B, sin GPU (Chrome por software/SwiftShader + codificación por CPU)."""
    e = cargar(ep)
    os.makedirs(os.path.join(ep, "renders"), exist_ok=True)
    out = os.path.join(ep, "renders", f"{e['id']}-{e['slug']}.mp4")
    tmp = out[:-4] + (".cpu-tmp.mp4" if cpu else ".tmp.mp4")
    if os.path.exists(tmp):
        os.remove(tmp)
    extra = ["--no-browser-gpu", "--workers", str(workers)] if cpu else []
    hf(ep, "render", "-o", tmp, "-q", "delivery", *extra)
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", tmp],
                       capture_output=True, text=True)
    try:
        dur = float(r.stdout.strip())
    except ValueError:
        sys.exit(f"ERROR  el render quedó corrupto ({tmp}); el MP4 anterior no se tocó.\n{r.stderr}")
    os.replace(tmp, out)
    print(f"OK  {out}  ({dur:.1f} s, {'CPU' if cpu else 'auto/GPU'})")


def _cortes(ep, seg):
    """Puntos de corte cada ~seg segundos, en el silencio entre dos voces, alineados a cuadro (30 fps)."""
    import re
    idx = open(os.path.join(ep, "proyecto", "index.html"), encoding="utf-8").read()
    voces = [(float(a), float(a) + float(d)) for a, d in
             re.findall(r'<audio id="v-s\d+"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"', idx)]
    dur = json.load(open(os.path.join(ep, "proyecto", "build-info.json"), encoding="utf-8"))["duracion"]
    huecos = [(voces[i][1] + voces[i + 1][0]) / 2 for i in range(len(voces) - 1)]
    cortes, ultimo = [0.0], 0.0
    for h in huecos:
        if h - ultimo >= seg:
            c = round(h * 30) / 30
            cortes.append(c); ultimo = c
    if dur - cortes[-1] < seg / 3 and len(cortes) > 1:
        cortes.pop()
    return cortes + [dur]


def render_lotes(ep, seg=20.0, pausa=60, cpu=False):
    import time
    e = cargar(ep)
    out = os.path.join(ep, "renders", f"{e['id']}-{e['slug']}.mp4")
    tdir = os.path.join(ep, "renders", "tramos")
    os.makedirs(tdir, exist_ok=True)
    cortes = _cortes(ep, seg)
    extra = ["--no-browser-gpu", "--workers", "2"] if cpu else ["--workers", "2"]
    partes = []
    for i in range(len(cortes) - 1):
        a, b = cortes[i], cortes[i + 1]
        parte = os.path.join(tdir, f"t{i:02d}_{a:.2f}-{b:.2f}.mp4")
        partes.append(parte)
        if _dur(parte):
            print(f"   tramo {i + 1}/{len(cortes) - 1} ya existe, se salta"); continue
        if i and pausa:
            print(f"   enfriando {pausa} s…"); time.sleep(pausa)
        print(f"   tramo {i + 1}/{len(cortes) - 1}: {a:.2f}–{b:.2f} s", flush=True)
        tmp = parte[:-4] + ".tmp.mp4"
        hf(ep, "render", "-o", tmp, "-q", "delivery", "--start", f"{a:.3f}", "--end", f"{b:.3f}", "--quiet", *extra)
        if not _dur(tmp):
            sys.exit(f"ERROR  tramo {i + 1} corrupto; vuelve a correr el mismo comando para reanudar.")
        os.replace(tmp, parte)
    lista = os.path.join(tdir, "lista.txt")
    with open(lista, "w", encoding="utf-8") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in partes)
    tmp = out[:-4] + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp], check=True)
    d = _dur(tmp)
    if not d:
        sys.exit("ERROR  la unión falló; los tramos siguen en renders/tramos.")
    os.replace(tmp, out)
    print(f"OK  {out}  ({d:.1f} s, {len(partes)} tramos)")


def _dur(path):
    if not os.path.exists(path):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    cmd, ep = sys.argv[1], os.path.abspath(sys.argv[2])
    if cmd == "nuevo":
        nuevo(ep)
    elif cmd == "validar":
        validar(ep)
    elif cmd == "guion":
        guion(ep)
    elif cmd == "voz":
        py("voz.py", ep, *sys.argv[3:])
    elif cmd == "build":
        py("build.py", ep)
    elif cmd == "portada":
        py("portada.py", ep)
    elif cmd == "check":
        check(ep)
    elif cmd == "revisar":
        revisar(ep)
    elif cmd == "render":
        render(ep)
    elif cmd == "render-lotes":
        a = sys.argv[3:]
        render_lotes(ep, float(a[0]) if a else 20.0, int(a[1]) if len(a) > 1 else 60, "cpu" in a)
    elif cmd == "render-cpu":
        render(ep, cpu=True, workers=sys.argv[3] if len(sys.argv) > 3 else "2")
    elif cmd == "todo":
        validar(ep); guion(ep); py("voz.py", ep); py("build.py", ep)
        dur = json.load(open(os.path.join(ep, "proyecto", "build-info.json"), encoding="utf-8"))["duracion"]
        validar(ep, dur); check(ep); revisar(ep)
        print("\nListo para revisión. Si todo se ve bien: produce.py render", ep)
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
