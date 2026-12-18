"""Genera imágenes de ejemplo (casas) con Cloudflare Workers AI, FLUX.2 [klein] 4B, a partir de ejemplos/<lote>.json.
Cada entrada: {"id", "prompt", "semilla"} o, para un ANTES coherente, {"id", "editar": "<id base>", "prompt", "semilla"}
(edita la imagen base: misma casa, mismo encuadre). Sale en ASSETS/escenarios/EJEMPLOS/<id>.png + generaciones.jsonl.
Uso: python tools/ejemplos_ia.py <lote> [--forzar]      Requiere CLOUDFLARE_ACCOUNT_ID y CLOUDFLARE_API_TOKEN (secretos)."""
import base64, io, json, os, re, sys, time
import requests
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELO = "@cf/black-forest-labs/flux-2-klein-4b"
lote, forzar = sys.argv[1], "--forzar" in sys.argv
M = json.load(open(os.path.join(RAIZ, "ejemplos", f"{lote}.json"), encoding="utf-8"))
SAL = os.path.join(RAIZ, "ASSETS", "escenarios", "EJEMPLOS")
os.makedirs(SAL, exist_ok=True)
CUENTA = (os.environ.get("CLOUDFLARE_ACCOUNT_ID") or "").strip()
TOKEN = (os.environ.get("CLOUDFLARE_API_TOKEN") or "").strip()
if not CUENTA or not TOKEN:
    sys.exit("Faltan los secretos CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_API_TOKEN en este repositorio")
_hex = re.findall(r"[0-9a-fA-F]{32}", CUENTA)
if len(CUENTA) != 32 and len(_hex) == 1:
    CUENTA = _hex[0]
URL = f"https://api.cloudflare.com/client/v4/accounts/{CUENTA}/ai/run/{MODELO}"


def ref(im):
    im = im.copy(); im.thumbnail((511, 511), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()


def llamar(prompt, w, h, semilla, refs=()):
    campos = {"prompt": (None, prompt), "width": (None, str(w)), "height": (None, str(h)), "seed": (None, str(semilla))}
    campos.update({f"input_image_{i}": (f"ref{i}.png", r, "image/png") for i, r in enumerate(refs)})
    for intento in range(3):
        r = requests.post(URL, headers={"Authorization": f"Bearer {TOKEN}"}, files=campos, timeout=180)
        try:
            j = r.json()
        except ValueError:
            j = {}
        if r.status_code == 200 and j.get("success") and j.get("result", {}).get("image"):
            return Image.open(io.BytesIO(base64.b64decode(j["result"]["image"]))).convert("RGB")
        msg = f"HTTP {r.status_code}: {json.dumps(j.get('errors') or r.text[:300], ensure_ascii=False)}"
        if r.status_code in (429, 500, 502, 503, 504) and intento < 2:
            print("  reintento:", msg, flush=True); time.sleep(10 * (intento + 1)); continue
        sys.exit("Cloudflare rechazó la generación — " + msg)


comun = M.get("comun", "")
for e in M["imagenes"]:
    out = os.path.join(SAL, f"{e['id']}.png")
    if os.path.exists(out) and not forzar:
        print("ya existe", e["id"]); continue
    w, hh = e.get("ancho", 1024), e.get("alto", 1024)
    t = time.time()
    if e.get("editar"):
        base = Image.open(os.path.join(SAL, f"{e['editar']}.png")).convert("RGB")
        p = ("Edit image 0. Keep exactly the same house, camera position, framing, perspective, size of walls, door and window openings, "
             f"neighbors and sidewalk. Change only this: {e['prompt']} Photorealistic, no text, no people.")
        im = llamar(p, w, hh, e["semilla"], [ref(base)])
    elif e.get("solo"):                                   # detalle: sin la descripción común de la casa
        p = f"{e['prompt']} Photorealistic photograph, sharp, natural light. No people, no text, no letters, no logos, no watermark."
        im = llamar(p, w, hh, e["semilla"])
    else:
        p = f"{e['prompt']} {comun}"
        im = llamar(p, w, hh, e["semilla"])
    im.save(out)
    with open(os.path.join(SAL, "generaciones.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"id": e["id"], "modelo": MODELO, "semilla": e["semilla"], "prompt": p, "base": e.get("editar"),
                            "ancho": w, "alto": hh, "segundos": round(time.time() - t, 1), "fecha": time.strftime("%Y-%m-%d %H:%M:%S")},
                           ensure_ascii=False) + "\n")
    print("ok", e["id"], f"{time.time() - t:.0f} s", flush=True)

# hoja de contacto para revisar
th = []
for e in M["imagenes"]:
    i = Image.open(os.path.join(SAL, f"{e['id']}.png")).convert("RGB"); i.thumbnail((512, 512)); th.append(i)
hoja = Image.new("RGB", (3 * 512, ((len(th) + 2) // 3) * 512), "white")
for k, i in enumerate(th):
    hoja.paste(i, ((k % 3) * 512, (k // 3) * 512))
hoja.save(os.path.join(SAL, f"contacto_{lote}.jpg"), quality=85)
