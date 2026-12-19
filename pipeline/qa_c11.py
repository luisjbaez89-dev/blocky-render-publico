"""QA automático post-render de la Fórmula C1.1 (puerta antes de publicar). Corre en el runner, nunca en el PC del usuario.

Uso: python qa_c11.py <carpeta_episodio> <video.mp4>
Muestra el MP4 a 2 fps (ffmpeg → numpy) y reporta, con marcas de tiempo:
 1 duración 85–92 s · 2 tramos estáticos > 4 s · 3 cambio visual al menos cada 5 s · 4 mismo encuadre > 5 s seguidos o > 3 reapariciones
 5 hoja de contacto (1 cuadro cada 3 s) y «misma fachada con otra etiqueta» > 1/3 · 6 primer y último cuadro: mismo encuadre, otro estado
 7 cielo vacío por escena · 8 audio: silencios > 0.5 s fuera de golpes, pausas de voz, sonoridad.
Escribe renders/qa-c11.md y renders/contacto-qa.jpg; sale con 1 si FALLA (no se publica: regresa a guion/storyboard).
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

FPS, SW, SH = 2, 108, 192
T_ESTATICO, T_CAMBIO, HASH_IGUAL = 1.2, 7.0, 8          # diferencias medias (0–255) y distancia de Hamming de dHash (64 bits)


def ffprobe_dur(mp4):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4]).decode())


def cuadros(mp4, fps, w, h):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)


def dhash(rgb):
    g = Image.fromarray(rgb.astype(np.uint8)).convert("L").resize((9, 8))
    a = np.asarray(g, np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()


def tramos(flags, dt):
    """Tramos consecutivos de True → [(inicio_s, fin_s)]."""
    out, ini = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and ini is None:
            ini = i
        elif not f and ini is not None:
            out.append((ini * dt, i * dt)); ini = None
    return out


def main():
    epdir, mp4 = sys.argv[1], sys.argv[2]
    info = json.load(open(os.path.join(epdir, "proyecto", "build-info.json"), encoding="utf-8"))
    F, A = [], []                                              # fallas y avisos
    dur = ffprobe_dur(mp4)
    if not 85 <= dur <= 92:
        F.append(f"1 · duración {dur:.1f} s fuera de 85–92 s")
    fr = cuadros(mp4, FPS, SW, SH)
    gris = fr.mean(axis=3)
    dif = np.abs(np.diff(gris, axis=0)).mean(axis=(1, 2))      # entre muestras consecutivas (0.5 s)
    # 2 · tramos estáticos (> 4 s casi idénticos)
    for a, b in tramos(dif < T_ESTATICO, 1 / FPS):
        if b - a > 4.0:
            F.append(f"2 · tramo estático {a:.1f}–{b:.1f} s ({b - a:.1f} s)")
    # 3 · cambio visual al menos cada 5 s (diferencia contra 1 s antes)
    d1 = np.abs(gris[2:] - gris[:-2]).mean(axis=(1, 2))
    cambio = d1 >= T_CAMBIO
    for a, b in tramos(~cambio, 1 / FPS):
        if b - a > 5.0:
            F.append(f"3 · sin cambio visual grande {a:.1f}–{b + 1:.1f} s ({b - a:.1f} s)")
    # 4 · repetición de encuadre (hash perceptual por segundo)
    seg = fr[::FPS]
    hs = [dhash(x) for x in seg]
    igual = [int((hs[i] != hs[i + 1]).sum()) <= HASH_IGUAL for i in range(len(hs) - 1)]
    for a, b in tramos(igual, 1.0):
        if b - a + 1 > 5:
            F.append(f"4 · mismo encuadre {a:.0f}–{b + 1:.0f} s ({b - a + 1:.0f} s seguidos)")
    grupos = []                                                # reapariciones: tramos separados del mismo encuadre
    for i, h in enumerate(hs):
        for g in grupos:
            if int((g["h"] != h).sum()) <= HASH_IGUAL:
                if i - g["ult"] > 1:
                    g["tramos"] += 1
                g["ult"] = i; break
        else:
            grupos.append({"h": h, "ini": i, "ult": i, "tramos": 1})
    for g in grupos:
        if g["tramos"] > 4 and not (g["ini"] <= 1):            # el primer encuadre puede volver en el cierre (bucle)
            F.append(f"4 · el encuadre de {g['ini']} s reaparece {g['tramos'] - 1} veces (máx 3)")
    # 5 · hoja de contacto: 1 cuadro cada 3 s
    full = cuadros(mp4, 1 / 3, 216, 384)
    cols = 8; rows = -(-len(full) // cols)
    hoja = Image.new("RGB", (216 * cols, 404 * rows), "white"); dr = ImageDraw.Draw(hoja)
    for k, x in enumerate(full):
        hoja.paste(Image.fromarray(x.astype(np.uint8)), ((k % cols) * 216, (k // cols) * 404))
        dr.text(((k % cols) * 216 + 6, (k // cols) * 404 + 386), f"{k * 3:>3d} s", fill="black")
    os.makedirs(os.path.join(epdir, "renders"), exist_ok=True)
    hoja.save(os.path.join(epdir, "renders", "contacto-qa.jpg"), quality=82)
    hh = [dhash(x) for x in full]
    gemelos = sum(1 for i, h in enumerate(hh) if any(j != i and int((h != g).sum()) <= 6 for j, g in enumerate(hh)))
    if len(hh) and gemelos / len(hh) > 1 / 3:
        F.append(f"5 · {gemelos}/{len(hh)} cuadros de la hoja son el mismo encuadre con otra etiqueta (máx 1/3)")
    # 6 · bucle: primer y último cuadro con el mismo encuadre y otro estado
    # el gancho abre con un golpe de cámara (~0.4 s): el encuadre de apertura se mide al asentarse (≤ 0.5 s, calibración 2026-12-18)
    p1 = fr[-1]
    p0 = min(fr[:int(0.5 * FPS) + 1], key=lambda x: int((dhash(x) != dhash(p1)).sum()))
    dh = int((dhash(p0) != dhash(p1)).sum()); dm = float(np.abs(p0 - p1).mean())
    if dh > 20:
        F.append(f"6 · primer y último cuadro no comparten encuadre (dHash {dh})")
    if dm < 3.0:
        F.append(f"6 · primer y último cuadro sin cambio de estado (dif {dm:.1f})")
    # 7 · cielo/calle vacío: píxeles de cielo por escena (prom.)
    r, g_, b = fr[..., 0], fr[..., 1], fr[..., 2]
    cielo = ((b > r + 35) & (b >= g_ - 5) & (b > 150) & (g_ > 140)).mean(axis=(1, 2))   # g > 140: el azul profundo (puertas) no es cielo
    for e in info["escenas"]:
        a, z = int(e["t0"] * FPS), int((e["t0"] + e["dur"]) * FPS)
        if z > a and cielo[a:z].mean() > 0.25:
            F.append(f"7 · {e['id']} ({e['t0']:.1f} s): cielo sin información {cielo[a:z].mean():.0%} (máx 25 %)")
    # 8 · audio
    golpes = [e["t0"] for e in info["escenas"] if e.get("golpe") or e["beat"] == "error"]
    sil = subprocess.run(["ffmpeg", "-v", "info", "-i", mp4, "-af", "silencedetect=noise=-40dB:d=0.5", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", sil)]
    fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", sil)]
    for a, z in zip(ini, fin + [dur]):
        if not any(abs(a - gt) < 1.5 for gt in golpes) and z - a > 0.5 and a < dur - 1.5:
            A.append(f"8 · silencio {a:.1f}–{z:.1f} s fuera de golpe marcado")
    pal = info.get("palabras") or []
    for w0, w1 in zip(pal, pal[1:]):
        gap = w1["s"] - w0["e"]
        if gap > 0.6 and not any(abs(w1["s"] - gt) < 1.0 for gt in golpes):
            A.append(f"8 · pausa de voz {gap:.2f} s en {w0['e']:.1f} s")
    lou = subprocess.run(["ffmpeg", "-v", "info", "-i", mp4, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    li = re.findall(r"I:\s+(-?[\d.]+) LUFS", lou); lra = re.findall(r"LRA:\s+([\d.]+) LU", lou)
    sono = f"{li[-1]} LUFS integrados, LRA {lra[-1]} LU" if li and lra else "sin medir"
    if lra and float(lra[-1]) > 12:
        A.append(f"8 · nivel de voz poco consistente (LRA {lra[-1]} LU)")
    # métricas internas de dinamismo
    ev = sum(1 for e in info["escenas"] if e.get("sb"))
    pp = sum(1 for e in info["escenas"] if (e.get("sb") or {}).get("payoff_parcial"))
    quieto = float((dif < T_ESTATICO).sum()) / FPS
    dic = "PASA" if not F else "FALLA"
    md = [f"# QA post-render C1.1 — {os.path.basename(mp4)}", "", f"**Dictamen: {dic}** · {len(F)} fallas · {len(A)} avisos", "",
          f"- Duración: {dur:.1f} s · eventos/min: {ev / dur * 60:.1f} · payoffs parciales: {pp} · segundos sin cambio de estado (muestras quietas): {quieto:.1f} s",
          f"- Sonoridad: {sono}", f"- Primer/último cuadro: dHash {dh}, diferencia {dm:.1f}", "", "## Fallas"] + [f"- {x}" for x in F] + \
         ["", "## Avisos"] + [f"- {x}" for x in A] + ["", "Hoja de contacto: `contacto-qa.jpg` (1 cuadro cada 3 s).",
                                                       "Un episodio que falla no se arregla con más zooms: regresa a guion/storyboard."]
    open(os.path.join(epdir, "renders", "qa-c11.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print("\n".join(md))
    sys.exit(1 if F else 0)


if __name__ == "__main__":
    main()
