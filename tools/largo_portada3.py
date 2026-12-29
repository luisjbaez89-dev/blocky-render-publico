"""Portada 16:9 de «Un mal viejo»: de noche, Nico con la oreja pegada a la cara de la pared y las rayas que alguien midió."""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import largo_set as S, largo_set3 as S3, largo_set4 as S4
prj = sys.argv[1]; os.makedirs(prj, exist_ok=True); raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = S.R
art = R(0, 0, 1920, 1080, "url(#muroF)") + R(0, 960, 1920, 120, "#a67c57") + R(0, 926, 1920, 38, "#f3ead8")
art += f'<g transform="translate(1390 652) scale(2.6)">{S.mancha()}{S.escamas()}{S3.cara()}</g>'
art += "".join(f'<g transform="translate(1390 926) scale({e}) translate(-1016 -846)">{S.L(S4.MONTE, "#2f2b2b", round(9/e, 2))}</g>' for e in (2.9, 3.5, 4.2))
art += '<radialGradient id="pvLuz" gradientUnits="userSpaceOnUse" cx="1390" cy="640" r="1050"><stop offset="0" stop-color="#0d1026" stop-opacity="0"/><stop offset=".44" stop-color="#0d1026" stop-opacity=".05"/><stop offset=".68" stop-color="#0d1026" stop-opacity=".7"/><stop offset="1" stop-color="#0d1026" stop-opacity=".94"/></radialGradient>' + R(0, 0, 1920, 1080, "url(#pvLuz)")
art += S3.nino("pn", 850, 1300, 3.1, **S3.NICO)
def letra(x, y, s, size, c): return f'<text x="{x}" y="{y}" font-family="Montserrat, sans-serif" font-weight="900" font-size="{size}" fill="{c}" stroke="#0b0d1c" stroke-width="{size*.13:.0f}" stroke-linejoin="round" paint-order="stroke">{s}</text>'
art += letra(70, 180, "SIGUE AHÍ", 150, "#ffffff") + letra(70, 340, "ADENTRO", 165, "#ffc83d")
open(os.path.join(prj, "index.html"), "w", encoding="utf-8", newline="\n").write(f"""<!doctype html><html><head><meta charset="UTF-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0}}html,body{{width:1920px;height:1080px;overflow:hidden}}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="2" data-width="1920" data-height="1080">
<div id="a" class="clip" data-start="0" data-duration="2" data-track-index="1" data-layout-allow-overflow><svg viewBox="0 0 1920 1080" width="1920" height="1080">{S.DEFS}{art}</svg></div></div>
<script>
const tl=gsap.timeline({{paused:true}});tl.set("#pn-boca",{{scaleY:-.7,transformOrigin:"50% 50%"}},.1);tl.set("#pn-cabeza",{{rotation:15,svgOrigin:"0 -246"}},.1);tl.set("#pn-bd",{{rotation:-88,svgOrigin:"44 -218"}},.1);tl.to({{}},{{duration:1}},1);
window.__timelines={{main:tl}};</script></body></html>""")
for f in ("hyperframes.json", "package.json"): shutil.copy(os.path.join(raiz, "episodios", "ep040-comparar-materiales-c11", "proyecto", f), prj)
