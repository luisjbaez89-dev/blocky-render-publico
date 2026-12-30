"""Piezas verticales (completo, partes, clips y shorts) a partir del video largo vertical ya renderizado y limpio.
Uso: python tools/vertical_piezas.py largos/<id> completo.mp4 <id de pieza> salida/ [musica.mp3]
Lee largos/<id>/piezas.json, largos/<id>/voz/capNN.json y, para los shorts, largos/<id>-shorts/{narracion.json,voz}."""
import importlib.util, json, os, re, subprocess, sys, unicodedata, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from largo_sonidos import son
d, base, pid, sal = sys.argv[1:5]; mus = sys.argv[5] if len(sys.argv) > 5 else ""; SR = 48000; os.makedirs(sal, exist_ok=True)
Z = {z["id"]: z for z in json.load(open(os.path.join(d, "piezas.json"), encoding="utf-8"))}; z = Z[pid]


def ff(*a): subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *a], check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).split()[0])
def voz(car, c): return json.load(open(os.path.join(car, "voz", f"cap{c:02d}.json"), encoding="utf-8"))


norm = lambda w: re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn" or c == "\u0303").replace("n\u0303", "ñ"))
sp = importlib.util.spec_from_file_location("direccion", os.path.join(d, "direccion.py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
N = len([f for f in os.listdir(os.path.join(d, "voz")) if re.fullmatch(r"cap\d+\.json", f)]) if z["tipo"] else 0
CAP = [voz(d, c) for c in range(N)]; INI, t = [], 0.0
for c, v in enumerate(CAP): INI.append(t); t += v["duracion"] + getattr(m, "COLA", {}).get(c, 0)
print(f"base {dur(base):.2f} s, capítulos {t:.2f} s"); assert abs(dur(base) - t) < 1
INI.append(t)


DEB = set("a al ante con de del desde el en entre es esa ese esta este fue ha hasta la las le les lo los me mi muy más ni no o para pero pon por porque que qué se si sin sobre su sus te tu tus un una unas unos y ya era había hay está como cuando donde esa esos estas cada dos tres".split())
def cortes(toks, tope=42):
    """Mejor manera de partir un párrafo en subtítulos: cierra con la frase, no deja palabras colgadas ni restos chiquitos."""
    n = len(toks); C = [0.0] + [1e9] * n; A = [0] * (n + 1)
    for j in range(1, n + 1):
        u = toks[j - 1]; fuerte = j == n or bool(re.search(r"[.?!:…][»\"”]?$", u)); coma = u.endswith((",", ";"))
        for i in range(j - 1, -1, -1):
            L = len(" ".join(toks[i:j]))
            if L > tope and i < j - 1: break
            c = 1.0 + ((30 - L) / 18) ** 2 * (.25 if fuerte else 1)
            if not fuerte: c += (.2 if coma else 1.2) + (3 if norm(u) in DEB_ and not coma else 0) + (2.5 if L < 12 else 0)
            if i and not re.search(r"[.?!:…,;][»\"”]?$", toks[i - 1]) and L < 12: c += 3      # resto chiquito de una frase
            c += 4 * sum(1 for k in toks[i:j - 1] if re.search(r"[.?!…][»\"”]?$", k)) + .8 * sum(1 for k in toks[i:j - 1] if k.endswith(":"))
            if C[i] + c < C[j]: C[j] = C[i] + c; A[j] = i
    r, j = [], n
    while j: r.append((A[j], j)); j = A[j]
    return r[::-1]


DEB_ = {norm(x) for x in DEB}
def frases(v):
    """Subtítulos: trozos del texto original con el tiempo real de cada palabra."""
    out = []
    for p in v["parrafos"]:
        toks = p["texto"].split(); w = [(norm(x), a, b) for q, a, b in p["palabras"] for x in q.split()]; w = [x for x in w if x[0]]
        real = [i for i, k in enumerate(toks) if norm(k)]
        def en(i):
            j = sum(1 for r in real if r < i)
            if len(real) != len(w): j = round(j * len(w) / max(1, len(real)))
            return w[min(j, len(w) - 1)]
        for a, b in cortes(toks): out.append([en(a)[1], en(b - 1)[2], " ".join(toks[a:b])])
    for x, y in zip(out, out[1:]): x[1] = min(y[0], x[1] + .45)
    out[-1][1] += .4
    return out


def dos(s):
    """Reparte en dos líneas parejas."""
    if len(s) <= 23: return s
    k = min((i for i, c in enumerate(s) if c == " "), key=lambda i: abs(i - len(s) / 2)); return s[:k] + r"\N" + s[k + 1:]


T = lambda s: f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
def ass(ev, f):
    open(f, "w", encoding="utf-8").write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat ExtraBold,90,&H00FFFFFF,&H00FFFFFF,&H00120B0B,&H00000000,0,0,0,0,100,100,0,0,1,6,0,5,60,60,0,1
Style: Gan,Montserrat Black,120,&H00FFFFFF,&H00FFFFFF,&H001C0D0B,&H00000000,0,0,0,0,100,100,0,0,1,13,0,5,40,40,0,1
Style: Fin,Montserrat ExtraBold,72,&H00FFFFFF,&H00FFFFFF,&H00221C0C,&H00221C0C,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "".join(f"Dialogue: 0,{T(max(0,a))},{T(b)},{e},,0,0,0,,{x}\n" for a, b, e, x in ev))


def talla(l, tope, ancho=960): return min(tope, int(ancho / (.49 * max(len(x) for x in l))))
AM = r"{\c&H3DC8FF&}"
def subs(fr): return [(a, b, "Sub", r"{\pos(540,1478)" + (r"\fs80" if max(map(len, dos(s).split(r"\N"))) > 25 else "") + "}" + dos(s)) for a, b, s in fr]
def gancho(l, a=0.0, b=3.2): f = talla(l, 205); return [(a, b, "Gan", rf"{{\pos(540,{265+k*int(f*.84)})\fs{f}\fad(0,250)}}" + (AM if k == len(l) - 1 else "") + x) for k, x in enumerate(l)]
def cierre(D, l, n=3.6):
    h = 70 + 88 * len(l); w = 1000 if len(l) > 1 else 820; q = 28                 # un solo recuadro redondeado detrás del texto
    caja = f"m {q} 0 l {w-q} 0 b {w} 0 {w} 0 {w} {q} l {w} {h-q} b {w} {h} {w} {h} {w-q} {h} l {q} {h} b 0 {h} 0 {h} 0 {h-q} l 0 {q} b 0 0 0 0 {q} 0"
    return [(D - n, D, "Fin", rf"{{\an7\pos({540-w//2},{330-h//2})\1c&H221C0C&\1a&H18&\bord0\fad(250,0)\p1}}{caja}"), (D - n, D, "Fin", r"{\pos(540,330)\fad(250,0)}" + r"\N".join(l))]
TIT = json.load(open(os.path.join(d, "piezas.json"), encoding="utf-8"))[0]["titulo"]      # la primera pieza es el completo
HIST = ["La historia completa:", TIT.upper()]


# ------------------------------------------------------------------ qué tramos y qué audio
tmp = "/tmp/pz"; os.makedirs(tmp, exist_ok=True); seg, ev, LEN = [], [], {}      # LEN: segundos de imagen original cuando una toma corta se muestra más lento
if z["tipo"] in ("completo", "parte"):
    a, b = z["tramos"][0][0], z["tramos"][1][0]; seg = [(INI[a], INI[b + 1])]
    for c in range(a, b + 1): ev += [(x + INI[c] - INI[a], y + INI[c] - INI[a], s) for x, y, s in frases(CAP[c])]
    D = seg[0][1] - seg[0][0]; ev = subs(ev)
    if z["tipo"] == "parte":
        ev += gancho([f"PARTE {z['id'][-1]}"], 0, 3)
        if z["sigue"]: ev += cierre(D, [f"Sigue en la PARTE {z['sigue']}"], 3.2)
elif z["tipo"] == "clip":
    o = 0.0
    for c, x, y in z["tramos"]:
        seg.append((INI[c] + x, INI[c] + y)); ev += [(max(p, x) - x + o, min(q, y) - x + o, s) for p, q, s in frases(CAP[c]) if q > x + .3 and p < y - .3]; o += y - x
    D = o; ev = subs(ev) + gancho(z["gancho"]) + cierre(D, HIST)
else:
    ds = d.rstrip("/") + "-shorts"; v = voz(ds, z["n"]); g = next(c for c in json.load(open(os.path.join(ds, "narracion.json"), encoding="utf-8"))["capitulos"] if c["n"] == z["n"]); P = v["parrafos"]
    q0 = P[0]["t0"] - .12; fin = P[-1]["fin"] + 1.1; D = fin - q0
    for i, (p, x) in enumerate(zip(P, g["parrafos"])):
        c, s = x["v"].split("@"); a = p["t0"] if i else q0; b = P[i + 1]["t0"] if i + 1 < len(P) else fin; seg.append((INI[int(c)] + float(s), INI[int(c)] + float(s) + b - a)); LEN[i] = x.get("estira", 1)
    ev = subs([(a - q0, b - q0, s) for a, b, s in frases(v)]) + gancho(z["gancho"]) + cierre(D, HIST)
ass(ev, f"{tmp}/s.ass")
print(pid, f"{D:.2f} s · {len(seg)} tramos")

# ------------------------------------------------------------------ audio
if z["tipo"] != "short":
    fc = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b-a-.08:.3f}:d=0.08[a{k}];" for k, (a, b) in enumerate(seg))
    fc = fc if len(seg) == 1 else f"[0:a]asplit={len(seg)}" + "".join(f"[e{k}]" for k in range(len(seg))) + ";" + "".join(f"[e{k}]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b-a-.08:.3f}:d=0.08[a{k}];" for k, (a, b) in enumerate(seg))
    ff("-i", base, "-filter_complex", fc + "".join(f"[a{k}]" for k in range(len(seg))) + f"concat=n={len(seg)}:v=0:a=1,loudnorm=I=-15.5:TP=-1.5:LRA=9[a]", "-map", "[a]", "-ar", str(SR), "-ac", "1", f"{tmp}/a.wav")
else:
    def lee(f, *fl):
        ff("-i", f, *fl, "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", f"{tmp}/x.wav")
        with wave.open(f"{tmp}/x.wav") as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    n = int(D * SR); V = lee(os.path.join(ds, "voz", f"cap{z['n']:02d}.wav"), "-af", f"atrim={q0:.3f}:{fin:.3f},asetpts=PTS-STARTPTS,loudnorm=I=-14.8:TP=-2:LRA=9"); Y = np.pad(V, (0, max(0, n - len(V))))[:n].copy()
    if mus and os.path.exists(mus):
        mu = lee(mus); mu = mu / np.sqrt(np.mean(mu ** 2)) * 10 ** (-35 / 20); mu = np.tile(mu, n // len(mu) + 1)[:n]; e = int(1.2 * SR); g_ = np.ones(n); g_[:e] = np.linspace(.3, 1, e); g_[-e:] = np.linspace(1, 0, e); Y += (mu * g_).astype(np.float32)
    else: print("sin música")
    for p, x in zip(P, g["parrafos"]):
        for nom, off in x.get("fx", []): s = son(nom) * .5; i = int((p["fin"] - q0 + off) * SR); Y[i:i + len(s)] += s[:max(0, n - i)]
    with wave.open(f"{tmp}/a.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(Y, -.84, .84) * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------ video
CUAD = [max(1, round(b * 30) - round(a * 30)) for a, b in seg]
if len(seg) == 1: ent = ["-ss", f"{seg[0][0]:.3f}", "-t", f"{D:.3f}", "-i", base]; pre = "[0:v]"; fc = ""
else:
    ent = []; fc = ""; ac = 0.0; hechos = 0
    for k, (a, b) in enumerate(seg):
        ac += b - a; c = round(ac * 30) - hechos; hechos += c                      # sin acumular redondeos
        ent += ["-ss", f"{a:.3f}", "-t", f"{b-a+.2:.3f}", "-i", base]; fc += f"[{k}:v]{f"setpts=(PTS-STARTPTS)*{LEN[k]}," if LEN.get(k, 1) != 1 else ""}fps=30,trim=end_frame={c},setpts=PTS-STARTPTS,setsar=1[v{k}];"
    fc += "".join(f"[v{k}]" for k in range(len(seg))) + f"concat=n={len(seg)}:v=1:a=0[vv];"; pre = "[vv]"
fc += f"{pre}ass={tmp}/s.ass" + (f",fade=t=out:st={D-.35:.3f}:d=0.35" if z["tipo"] in ("clip", "short") else "") + "[v]"
crf, tope = ("21", "3500k") if z["tipo"] == "completo" else ("20", "5000k")
ff(*ent, "-i", f"{tmp}/a.wav", "-filter_complex", fc, "-map", "[v]", "-map", f"{len(seg)}:a", "-c:v", "libx264", "-preset", "fast" if D > 200 else "medium", "-crf", crf, "-maxrate", tope, "-bufsize", "10000k", "-r", "30", "-g", "60", "-pix_fmt", "yuv420p",
   "-c:a", "aac", "-b:a", "160k", "-t", f"{D:.3f}", "-movflags", "+faststart", f"{sal}/{pid}.mp4")

# ------------------------------------------------------------------ portada 1080×1920
c, s = z["portada"].split("@"); l = z["gancho"]; f = talla(l, 290, 980)
pv = [(0, 5, "Gan", rf"{{\pos(540,{1220+k*int(f*.84)})\fs{f}}}" + (AM if k == len(l) - 1 else "") + x) for k, x in enumerate(l)] + [(0, 5, "Sub", r"{\pos(540," + str(1220 + int(f * .84 * len(l)) + 5) + r")\fs72}" + TIT)]
ass(pv, f"{tmp}/p.ass"); ff("-ss", f"{INI[int(c)]+float(s):.3f}", "-i", base, "-frames:v", "1", "-vf", f"setpts=PTS-STARTPTS,ass={tmp}/p.ass", "-q:v", "2", f"{sal}/{pid}.jpg")

# ------------------------------------------------------------------ revisión
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f"{sal}/{pid}.mp4", "-af", "ebur128=peak=true", "-vf", "scale=180:-1,blackdetect=d=1.5:pix_th=0.10,freezedetect=n=0.0004:d=8", "-f", "null", "-"], capture_output=True, text=True).stderr
print(pid, f"{dur(f'{sal}/{pid}.mp4'):.2f} s", os.path.getsize(f"{sal}/{pid}.mp4") // 1000000, "MB", " ".join(x.strip() for x in r.splitlines()[-16:] if re.search(r"I:|LRA:|Peak:", x)), "|", " ".join(re.findall(r"(?:black_start|freeze_start)[:=] ?[\d.]+", r)) or "sin negros ni congelados")
q = 12 if D > 200 else 3
os.makedirs(f"{sal}/hojas", exist_ok=True); ff("-i", f"{sal}/{pid}.mp4", "-vf", f"fps=1/{q},scale=216:-1,tile=10x{-(-int(D/q+1)//10)}", "-frames:v", "1", "-q:v", "4", f"{sal}/hojas/{pid}.jpg")
