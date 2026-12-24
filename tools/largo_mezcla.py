"""Une el video mudo con la voz, un ambiente de cuarto muy bajo y música solo al abrir.
Uso: python tools/largo_mezcla.py largos/<id> 0,1 mudo.mp4 musica.mp3 salida.mp4"""
import json, os, subprocess, sys
d, caps, mudo, mus, out = sys.argv[1], [int(x) for x in sys.argv[2].split(",")], *sys.argv[3:6]
v = [os.path.join(d, "voz", f"cap{c:02d}.wav") for c in caps]
D = [json.load(open(x[:-3] + "json", encoding="utf-8"))["duracion"] for x in v]
T = sum(D); fin = D[0] if caps[0] == 0 else 8.0
ent = sum((["-i", x] for x in [mudo, *v]), []); n = len(v)
con = os.path.exists(mus)
fc = "".join(f"[{i+1}:a]" for i in range(n)) + f"concat=n={n}:v=0:a=1,aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000,asplit=2[voz][llave];"
fc += f"anoisesrc=color=brown:sample_rate=48000:amplitude=0.035:duration={T:.2f}:seed=7,highpass=f=60,lowpass=f=700[amb];"
mez, k = "[voz][amb]", 2
if con:
    ent += ["-i", mus]
    fc += f"[{n+1}:a]atrim=0:{fin:.2f},aresample=48000,loudnorm=I=-33:TP=-6,aresample=48000,afade=t=in:d=2.5,afade=t=out:st={max(1, fin-7):.2f}:d=7[mu];[mu][llave]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=900[mus];"
    mez += "[mus]"; k = 3
else:
    fc += "[llave]anullsink;"; print("sin música:", mus)
fc += f"{mez}amix=inputs={k}:duration=first:normalize=0,alimiter=limit=0.84:level=disabled[a]"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *ent, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                "-maxrate", "6000k", "-bufsize", "12000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-t", f"{T:.3f}", "-movflags", "+faststart", out], check=True)
print("OK", out, f"{T:.1f} s")
