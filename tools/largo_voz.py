"""Voz de un video largo (corre en la nube). Un audio por capítulo + tiempos por palabra (los da edge-tts, sin Whisper).
Con SOLO="0 1 8" graba solo esos capítulos y conserva los demás que ya estén en voz/. Aplica largos/<id>/cortes.json (voz_ajustes.py).
Uso: python tools/largo_voz.py largos/<id>   ->  largos/<id>/voz/capNN.wav, capNN.json, completa.mp3, subtitulos.srt, capitulos.txt"""
import asyncio, json, os, re, subprocess, sys
import edge_tts

d = sys.argv[1]
N = json.load(open(os.path.join(d, "narracion.json"), encoding="utf-8"))
V = os.path.join(d, "voz"); T = os.path.join(V, "tmp"); os.makedirs(T, exist_ok=True)
SR = 48000


def ff(*a):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *a], check=True)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


async def decir(txt, out, vel=None):
    for intento in range(5):
        try:
            c = edge_tts.Communicate(txt, N["voz"], rate=vel or N["velocidad"], boundary="WordBoundary")
            pal = []
            with open(out, "wb") as f:
                async for x in c.stream():
                    if x["type"] == "audio":
                        f.write(x["data"])
                    elif x["type"] == "WordBoundary":
                        pal.append([x["text"], round(x["offset"] / 1e7, 3), round((x["offset"] + x["duration"]) / 1e7, 3)])
            if pal:
                return pal
        except Exception as e:
            print("reintento", intento, e)
        await asyncio.sleep(3 + 4 * intento)
    raise SystemExit("sin voz: " + txt[:60])


def srt_t(s):
    ms = int(round(s * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"


async def main():
    solo = os.environ.get("SOLO", "").split()
    for c in N["capitulos"]:
        if solo and str(c["n"]) not in solo: continue
        t, lista, info = 0.8 if c["n"] == 0 else 1.2, [], []
        P = [x if isinstance(x, dict) else {"t": x, "pausa": None} for x in c["parrafos"]]
        sem = asyncio.Semaphore(5)
        async def uno(i, x):
            async with sem: return await decir(x["t"], os.path.join(T, f"{c['n']:02d}-{i:02d}.mp3"), x.get("vel"))
        voces = await asyncio.gather(*[uno(i, x) for i, x in enumerate(P)])      # párrafos en paralelo, de cinco en cinco
        for i, x in enumerate(P):
            p = x["t"]
            f = os.path.join(T, f"{c['n']:02d}-{i:02d}.mp3"); w = f[:-3] + "wav"
            pal = voces[i]; q0 = max(0.0, pal[0][1] - .06) if x.get('vel') else 0.0      # sin el silencio inicial de cada archivo
            pal = [[a, b - q0, e - q0] for a, b, e in pal]
            fin = pal[-1][2] + (0.10 if q0 else 0.18)                         # sin el silencio que edge deja al final
            pausa = x["pausa"] if x["pausa"] is not None else N["pausa"] + (0.5 if p.rstrip().endswith("?") and len(p) < 120 else 0)
            ff("-i", f, "-af", f"atrim={q0:.3f}:{q0+fin:.3f},asetpts=PTS-STARTPTS,apad=pad_dur={pausa:.3f}", "-ar", str(SR), "-ac", "1", w)
            info.append({"i": i, "t0": round(t, 3), "fin": round(t + fin, 3), "texto": p, "palabras": [[a, round(t + b, 3), round(t + e, 3)] for a, b, e in pal]})
            lista.append(w); t += dur(w)
        lst = os.path.join(T, f"{c['n']:02d}.txt")
        open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in lista))
        out = os.path.join(V, f"cap{c['n']:02d}.wav"); ini = 0.8 if c["n"] == 0 else 1.2
        ff("-f", "concat", "-safe", "0", "-i", lst, "-af", f"adelay={int(ini*1000)}:all=1,apad=pad_dur=0.8", "-ar", str(SR), "-ac", "1", out)
        D = dur(out)
        json.dump({"n": c["n"], "titulo": c["titulo"], "duracion": round(D, 3), "parrafos": info},
                  open(os.path.join(V, f"cap{c['n']:02d}.json"), "w", encoding="utf-8"), ensure_ascii=False)
        print(f"cap {c['n']:02d}  {D:6.1f} s  {c['titulo']}", flush=True)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "voz_ajustes.py"), d], check=True)
    t_abs, caps, srt, piezas = 0.0, [], [], []
    for c in N["capitulos"]:
        out = os.path.join(V, f"cap{c['n']:02d}.wav"); J = json.load(open(out[:-3] + "json", encoding="utf-8"))
        for y in J["parrafos"]:
            p, t = y["texto"], y["t0"]; fin = y["fin"] - t; pal = [[a, b - t, e - t] for a, b, e in y["palabras"]]
            # subtítulos: por trozos del texto original (con puntuación), repartidos por número de letras
            toks, grupos, g = p.split(), [], []
            for k in toks:
                g.append(k)
                if len(" ".join(g)) > 62 or (re.search(r"[.?!:]$", k) and len(" ".join(g)) > 18):
                    grupos.append(" ".join(g)); g = []
            if g: grupos.append(" ".join(g))
            tot, ac = sum(len(x) for x in grupos), 0
            letras = sum(len(a) for a, *_ in pal)
            def en(fr):
                obj, s = fr * letras, 0
                for a, b, e in pal:
                    s += len(a)
                    if s > obj: return b
                return pal[-1][2]
            for x in grupos:
                a, ac = en(ac / tot), ac + len(x)
                srt.append((t_abs + t + a, t_abs + t + (en(ac / tot) if ac < tot else fin), x))
        caps.append((t_abs, c["titulo"])); piezas.append(out); t_abs += J["duracion"]
    lst = os.path.join(T, "todo.txt"); open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in piezas))
    ff("-f", "concat", "-safe", "0", "-i", lst, "-af", "loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", "44100", "-b:a", "128k", os.path.join(V, "completa.mp3"))
    open(os.path.join(V, "subtitulos.srt"), "w", encoding="utf-8").write("".join(f"{i+1}\n{srt_t(a)} --> {srt_t(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(srt)))
    open(os.path.join(V, "capitulos.txt"), "w", encoding="utf-8").write("".join(f"{int(a)//60:02d}:{int(a)%60:02d} {x}\n" for a, x in caps))
    print(f"TOTAL {t_abs/60:.1f} min")

asyncio.run(main())
