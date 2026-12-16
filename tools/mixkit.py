"""Descarga, en el runner, el audio de Mixkit que falta (su licencia permite usarlo pero no redistribuirlo en este repo)."""
import json, os, sys, urllib.request
base = sys.argv[1]
for k in ("music", "sfx"):
    man = json.load(open(os.path.join(base, k, "manifest.json"), encoding="utf-8"))
    for n, v in man.items():
        f = os.path.join(base, k, v["file"])
        if os.path.exists(f) or "Mixkit" not in v.get("licence", ""):
            continue
        url = v.get("url") or (f"https://assets.mixkit.co/active_storage/sfx/{v['mixkit_id']}/{v['mixkit_id']}.wav" if v.get("mixkit_id") else None)
        if not url:
            continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "blocky-render"})
            data = urllib.request.urlopen(req, timeout=60).read()
            if url.endswith(".mp3") and f.endswith(".wav"):
                open(f + ".mp3", "wb").write(data); os.system(f'ffmpeg -loglevel error -y -i "{f}.mp3" "{f}"'); os.remove(f + ".mp3")
            else:
                open(f, "wb").write(data)
        except Exception as e:
            print("no se pudo descargar", n, e)
print("mixkit listo")
