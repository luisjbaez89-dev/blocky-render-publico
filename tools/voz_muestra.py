"""Muestra corta para comparar voces (corre en la nube). Uso: python tools/voz_muestra.py <voz> salida/"""
import asyncio, os, subprocess, sys, time
v, sal = sys.argv[1:3]; os.makedirs(sal, exist_ok=True); T = "/tmp/m.wav"
TXT = ("Nico se quedó muy quieto. Detrás de la pintura había sonado algo. Muy bajito. ¿Oyeron?, preguntó. Nadie más había oído nada. "
       "Las casas viejas truenan, le dijo Lupita. Pero esa noche, Nico ya no quiso dormir en la sala. Y lo que todavía no sabían, era que aquella mancha llevaba años ahí. Desde mucho antes que ellos.")
B = "Native Mexican Spanish speaker with a natural central-northern Mexican accent. Male. Speaks like a real person telling a true story to his family at night: natural breathing, varied rhythm, small pauses before important words, soft endings. Not an announcer, not an advertisement. Clean, dry, close studio recording without background noise. "
D = {"q-calido": (11, B + "Around 45 years old, warm chest voice, medium-low pitch, calm and affectionate, relaxed pace."),
     "q-cercano": (23, B + "Around 35 years old, friendly conversational voice, medium pitch, curious and slightly playful, moderate pace."),
     "q-misterio": (37, B + "Around 50 years old, deep and slightly husky voice, intimate and mysterious, slow pace, almost whispering in the tense moments.")}
E = {"e-jorge": ("es-MX-JorgeNeural", "-4%"), "e-andrew": ("en-US-AndrewMultilingualNeural", "-4%"), "e-brian": ("en-US-BrianMultilingualNeural", "-4%")}
# Jorge dirigido: (texto, ritmo %, tono Hz, volumen dB, pausa después en s)
EMO = [("Nico se quedó muy quieto.", -10, -4, -1, .55), ("Detrás de la pintura había sonado algo.", -14, -7, -2.5, .5), ("Muy bajito.", -22, -10, -5, .95),
       ("¿Oyeron?", 4, 14, 1, .3), ("preguntó.", -4, 0, -1, .5), ("Nadie más había oído nada.", -8, -4, -.5, .6),
       ("Las casas viejas truenan,", 6, 7, .5, .08), ("le dijo Lupita.", 0, 0, -1, .75), ("Pero esa noche, Nico ya no quiso dormir en la sala.", -9, -3, -1, .7),
       ("Y lo que todavía no sabían, era que aquella mancha llevaba años ahí.", -12, -6, -1.5, .8), ("Desde mucho antes que ellos.", -20, -11, -3, .4)]
# menos filo metálico (7-10 kHz), algo de cuerpo y un aire de cuarto muy corto
CAL = "equalizer=f=8200:t=o:w=1:g=-5,equalizer=f=3600:t=o:w=1:g=-1.5,equalizer=f=190:t=o:w=1.2:g=1.5,aecho=0.9:0.9:17|29:0.07|0.045,"
if v == "e-jorge-emocion":
    import edge_tts
    async def todo():
        for i, (t, r, h, g, q) in enumerate(EMO): await edge_tts.Communicate(t, "es-MX-JorgeNeural", rate=f"{r:+d}%", pitch=f"{h:+d}Hz").save(f"/tmp/e{i}.mp3")
    asyncio.run(todo()); ent, fc = [], ""
    for i, (t, r, h, g, q) in enumerate(EMO):
        ent += ["-i", f"/tmp/e{i}.mp3"]; rec = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.03"
        fc += f"[{i}:a]aresample=48000,{rec},areverse,{rec},areverse,volume={g}dB,afade=t=in:d=0.015,apad=pad_dur={q}[a{i}];"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", fc + "".join(f"[a{i}]" for i in range(len(EMO))) + f"concat=n={len(EMO)}:v=0:a=1[a]", "-map", "[a]", T], check=True)
elif v in D:
    import torch, soundfile as sf
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); torch.manual_seed(D[v][0]); t = time.time()
    m = Qwen3TTSModel.from_pretrained("modelo", device_map="cpu", dtype=torch.float32); print("carga", round(time.time() - t), "s", flush=True); t = time.time()
    w, sr = m.generate_voice_design(text=TXT, language="Spanish", instruct=D[v][1], max_new_tokens=700); sf.write(T, w[0], sr)
    print(v, "genera", round(time.time() - t), "s para", round(len(w[0]) / sr, 1), "s de voz a", sr, "Hz", flush=True)
else:
    import edge_tts
    asyncio.run(edge_tts.Communicate(TXT, E[v][0], rate=E[v][1]).save("/tmp/m.mp3")); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m.mp3", T], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", T, "-af", "highpass=f=60," + (CAL if "emocion" in v else "") + "loudnorm=I=-17:TP=-2:LRA=" + ("16" if "emocion" in v else "11"), "-ar", "48000", "-b:a", "192k", f"{sal}/{v}.mp3"], check=True)
import numpy as np
x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f"{sal}/{v}.mp3", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]), np.int16).astype(np.float32) / 32768      # sin pasar por PyAV
from faster_whisper import WhisperModel
s, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(x, language="es"); print(v, "SE ENTIENDE:", " ".join(x.text.strip() for x in s))
