"""Etapa de voz: genera el audio de cada escena y sus tiempos.

Uso: python voz.py <carpeta_episodio> [--solo s03,s04] [--forzar]

Por escena escribe en <ep>/voz/:
  <id>.mp3   audio (edge-tts es-MX; si falla, Kokoro local)
  <id>.json  {duracion, palabras:[{w,s,e}], boca:[[t,nivel],...]}
Las palabras son las del guion (no las de Whisper); Whisper solo aporta los tiempos.
Se regenera solo lo que cambió (hash del texto + voz), salvo --forzar.
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata

import numpy as np

HOME = os.path.expanduser("~")
EDGE = os.environ.get("EDGE_TTS") or os.path.join(HOME, ".venvs", "kokoro", "Scripts", "edge-tts.exe")
if not os.path.exists(EDGE):
    EDGE = shutil.which("edge-tts") or EDGE
HF_CLI = os.path.join(HOME, ".claude", "skills", "hyperframes", "scripts", "plugin-cli.mjs")
FPS = 30


NUM = {"0": "cero", "1": "uno", "2": "dos", "3": "tres", "4": "cuatro", "5": "cinco", "6": "seis", "7": "siete",
       "8": "ocho", "9": "nueve", "10": "diez", "15": "quince", "20": "veinte", "30": "treinta", "100": "cien"}


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = re.sub(r"[^a-z0-9ñ]", "", w)
    return NUM.get(w, w)


def tts_edge(texto, voz, velocidad, out, tono="+0Hz"):
    subprocess.run([EDGE, "--voice", voz, f"--rate={velocidad}", f"--pitch={tono}", "--text", texto,
                    "--write-media", out], check=True, capture_output=True)


def _pct(v):
    return int(str(v).replace("%", "").replace("+", "") or 0)


def frases(texto):
    """Divide en frases por puntuación final (. ! ? …), conservando los signos."""
    return [f.strip() for f in re.findall(r"[^.!?…]+[.!?…]+[»”\"]?|[^.!?…]+$", texto) if f.strip()]


def prosodia(frase, vel, tono):
    """Ritmo y tono por frase: exclamaciones arriba, preguntas suben, explicaciones un poco más calmadas."""
    v, t = _pct(vel), int(str(tono).replace("Hz", "").replace("+", "") or 0)
    if "!" in frase:
        dv, dt = (+10, +12) if len(frase.split()) <= 6 else (+6, +8)
    elif "?" in frase:
        dv, dt = +6, +10
    elif frase.endswith("…") or frase.endswith("..."):
        dv, dt = +0, +2
    else:
        dv, dt = +3, +3
    return f"{v + dv:+d}%", f"{t + dt:+d}Hz"


def tts_dinamica(texto, voz, vel, tono, out):
    """Una llamada a edge-tts por frase con su propio ritmo/tono; se recortan silencios y se une con pausas cortas."""
    tmp = out[:-4] + "_partes"
    os.makedirs(tmp, exist_ok=True)
    fr = frases(texto)
    for i, f in enumerate(fr):
        r, p = prosodia(f, vel, tono)
        crudo, limpio = os.path.join(tmp, f"{i}_c.mp3"), os.path.join(tmp, f"{i}.wav")
        tts_edge(f, voz, r, crudo, p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af",
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                        "-ar", "24000", "-ac", "1", limpio], check=True)
    sil = os.path.join(tmp, "sil.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.2",
                    sil], check=True)
    partes = []
    for i, f in enumerate(fr):
        partes.append(os.path.join(tmp, f"{i}.wav"))
        if i < len(fr) - 1:
            pausa = 0.12 if f[-1] in "!?" else 0.2
            psil = os.path.join(tmp, f"sil{i}.wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sil, "-t", str(pausa), psil], check=True)
            partes.append(psil)
    txt = os.path.join(tmp, "lista.txt")
    lineas = ["file '" + os.path.abspath(x).replace("\\", "/") + "'" for x in partes]
    open(txt, "w", encoding="utf-8").write("\n".join(lineas) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", txt, "-c:a", "libmp3lame",
                    "-b:a", "96k", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True)


def tts_kokoro(texto, out):
    wav = out[:-4] + ".wav"
    env = dict(os.environ, HYPERFRAMES_PYTHON=os.path.join(HOME, ".venvs", "kokoro", "Scripts", "python.exe"))
    subprocess.run(["node", HF_CLI, "tts", texto, "-v", "em_alex", "-l", "es", "-o", wav],
                   check=True, capture_output=True, env=env, shell=False)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, out], check=True)
    os.remove(wav)


def duracion(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def boca(path):
    sr = 16000
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0
    hop = sr // FPS
    n = int(np.ceil(len(x) / hop))
    db = np.array([20 * np.log10(np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12)) for i in range(n)])
    voz = db[db > -45]
    ref = np.percentile(voz, 90) if len(voz) else -20
    lv = np.zeros(n, dtype=int)
    lv[db > ref - 22] = 1
    lv[db > ref - 12] = 2
    lv[db > ref - 5] = 3
    for i in range(1, n - 1):
        if lv[i] != lv[i - 1] and lv[i] != lv[i + 1] and lv[i - 1] == lv[i + 1]:
            lv[i] = lv[i - 1]
    cambios, prev = [], None
    for i, v in enumerate(lv.tolist()):
        if v != prev:
            cambios.append([round(i / FPS, 3), v])
            prev = v
    return cambios


_modelo = None


def tiempos(path, texto):
    """Palabras del guion con tiempos de Whisper, alineadas por secuencia."""
    global _modelo
    import whisper
    if _modelo is None:
        _modelo = whisper.load_model("small")
    guion = texto.split()
    a = [norm(w) for w in guion]
    mejor = None
    # el prompt ayuda con la ortografía pero a veces hace alucinar a Whisper: se prueban ambos
    for prompt in (None, texto):
        r = _modelo.transcribe(path, language="es", word_timestamps=True, initial_prompt=prompt)
        wh_ = [w for seg in r["segments"] for w in seg.get("words", [])]
        b_ = [norm(w["word"]) for w in wh_]
        sm_ = difflib.SequenceMatcher(a=a, b=b_, autojunk=False)
        if mejor is None or sm_.ratio() > mejor[0]:
            mejor = (sm_.ratio(), wh_, sm_)
        if sm_.ratio() > 0.9:
            break
    _, wh, sm = mejor
    t = [None] * len(guion)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                t[i1 + k] = (wh[j1 + k]["start"], wh[j1 + k]["end"])
        elif tag == "replace" and j2 > j1:
            s, e = wh[j1]["start"], wh[j2 - 1]["end"]
            n = i2 - i1
            for k in range(n):
                t[i1 + k] = (s + (e - s) * k / n, s + (e - s) * (k + 1) / n)
    # rellena huecos interpolando entre vecinos conocidos
    dur = duracion(path)
    for i in range(len(t)):
        if t[i] is None:
            prev_e = next((t[j][1] for j in range(i - 1, -1, -1) if t[j]), 0.0)
            nxt = next(((j, t[j][0]) for j in range(i + 1, len(t)) if t[j]), (len(t), dur))
            n = nxt[0] - i + 1
            paso = (nxt[1] - prev_e) / n
            t[i] = (prev_e + paso * 0, prev_e + paso)
    faltantes = sum(1 for tag, i1, i2, _, _ in sm.get_opcodes() if tag != "equal" for _ in range(i2 - i1))
    return [{"w": w, "s": round(s, 3), "e": round(e, 3)} for w, (s, e) in zip(guion, t)], faltantes


def reparar(pal):
    """Palabras que Whisper dejó sin duración (p. ej. '¡Soy Blocky!' pegado a la siguiente): se reparte el
    intervalo de la siguiente palabra con duración entre todas, para que ningún subtítulo quede sin cierre."""
    pal = [dict(w) for w in pal]
    i = 0
    while i < len(pal):
        if pal[i]["e"] - pal[i]["s"] >= 0.03:
            i += 1
            continue
        j = i
        while j < len(pal) and pal[j]["e"] - pal[j]["s"] < 0.03:
            j += 1
        a, b = (i, j) if j < len(pal) else (max(i - 1, 0), j - 1)   # al final: se reparte con la anterior
        s0, e0 = pal[a]["s"], pal[b]["e"]
        if e0 - s0 < 0.03 * (b - a + 1):
            e0 = s0 + 0.12 * (b - a + 1)
        n = b - a + 1
        for k in range(n):
            pal[a + k]["s"], pal[a + k]["e"] = round(s0 + (e0 - s0) * k / n, 3), round(s0 + (e0 - s0) * (k + 1) / n, 3)
        i = b + 1
    return pal


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep")
    ap.add_argument("--solo", default="")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    ep = json.load(open(os.path.join(a.ep, "episode.json"), encoding="utf-8"))
    vcfg = ep.get("voz", {})
    voz, vel = vcfg.get("voz", "es-MX-JorgeNeural"), vcfg.get("velocidad", "+5%")
    tono, estilo = vcfg.get("tono", "+0Hz"), vcfg.get("estilo", "plana")
    out = os.path.join(a.ep, "voz")
    os.makedirs(out, exist_ok=True)
    solo = set(filter(None, a.solo.split(",")))
    total = 0.0
    for esc in ep["escenas"]:
        sid, texto = esc["id"], esc["texto"].strip()
        mp3, js = os.path.join(out, f"{sid}.mp3"), os.path.join(out, f"{sid}.json")
        h = hashlib.sha1((f"{voz}|{vel}|{texto}" if estilo == "plana" else f"{voz}|{vel}|{tono}|{estilo}|{texto}").encode()).hexdigest()[:12]
        if os.path.exists(js) and not a.forzar and (not solo or sid not in solo):
            try:
                prev = json.load(open(js, encoding="utf-8"))
            except (ValueError, OSError):      # caché a medio escribir: se regenera
                prev = {}
            if prev.get("hash") == h:
                arreglo = reparar(prev["palabras"])
                if arreglo != prev["palabras"]:
                    prev["palabras"] = arreglo
                    json.dump(prev, open(js, "w", encoding="utf-8"), ensure_ascii=False)
                    print(f"{sid}  tiempos reparados")
                total += prev["duracion"]
                print(f"{sid}  sin cambios  {prev['duracion']:.2f}s")
                continue
        motor = "edge"
        try:
            if estilo == "dinamica":
                tts_dinamica(texto, voz, vel, tono, mp3)
            else:
                tts_edge(texto, voz, vel, mp3, tono)
        except Exception as e:  # servicio en línea caído: respaldo local
            print(f"{sid}  edge-tts falló ({e.__class__.__name__}); uso Kokoro local", file=sys.stderr)
            tts_kokoro(texto, mp3)
            motor = "kokoro"
        d = duracion(mp3)
        palabras, faltan = tiempos(mp3, texto)
        palabras = reparar(palabras)
        json.dump({"hash": h, "motor": motor, "duracion": round(d, 3), "palabras": palabras, "boca": boca(mp3)},
                  open(js, "w", encoding="utf-8"), ensure_ascii=False)
        total += d
        aviso = f"  ({faltan} palabras interpoladas)" if faltan else ""
        print(f"{sid}  {motor}  {d:.2f}s  {len(palabras)} palabras{aviso}")
    print(f"TOTAL voz: {total:.1f}s")


if __name__ == "__main__":
    main()
