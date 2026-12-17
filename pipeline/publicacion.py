"""Publicación por plataforma (V-17, V-18, V-19): título, descripción, hashtags y comentario fijado distintos para
YouTube Shorts, TikTok y Facebook Reels, más la etiqueta de IA. Lo escribe build.py en renders/publicacion.md."""
import os

def _tags(ep, n):
    base = ep["publicacion"].get("hashtags", [])
    extra = ["#" + k.lower().replace(" ", "") for k in ep.get("palabras_clave", []) if len(k) > 3]
    out = []
    for t in base + extra:
        if t not in out:
            out.append(t)
    return " ".join(out[:n])

def escribir(ep, epdir, total):
    p = ep["publicacion"]
    kw = ", ".join(ep.get("palabras_clave", []))
    ia = p.get("ia", "")
    lines = [f"# Publicación · {ep['id']} · {ep['titulo']}", "",
             f"Formato viral: **{ep.get('formato_viral', '—')}** · duración {total:.0f} s · emoción: {ep.get('emocion', '—')}", ""]
    if ia:
        lines += [f"**Etiqueta de IA:** activar «contenido generado con IA» (TikTok) / «contenido alterado o sintético» (YouTube) — {ia}", ""]
    plat = {
        "YouTube Shorts": (p.get("titulo_yt") or p["titulo"], 5, "Usa la descripción para las palabras de búsqueda."),
        "TikTok": (p.get("titulo_tt") or p["titulo"], 6, "Texto corto; el gancho ya va en pantalla."),
        "Facebook Reels": (p.get("titulo_fb") or p["titulo"], 4, "Tono de conversación; invita a compartir con familia."),
    }
    for nombre, (tit, ntags, nota) in plat.items():
        lines += [f"## {nombre}", f"- **Título:** {tit}",
                  f"- **Descripción:** {p.get('descripcion', '')} Palabras clave: {kw}.",
                  f"- **Hashtags:** {_tags(ep, ntags)}",
                  f"- **Comentario fijado:** {p.get('comentario_fijado', '')}",
                  f"- *{nota}*", ""]
    var = ep.get("ganchos_variantes") or ([f"A: {ep['escenas'][0]['texto']}"] +
                                          [f"{'BCDEFGH'[k]}: {g['texto']}" for k, g in enumerate(ep.get("ganchos", []))])
    if len(var) > 1:
        lines += ["## Prueba A/B de gancho", *[f"- {v}" for v in var],
                  "Publicar una variante por cuenta o en días distintos; registrar en `REPORTS/viral/metricas.csv`.", ""]
    d = os.path.join(epdir, "renders"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "publicacion.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
