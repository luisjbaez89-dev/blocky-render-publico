"""Portada 16:9 (1280×720 útiles) del piloto largo 01: proyecto de un cuadro para `hyperframes snapshot`."""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import largo_set as S
prj = sys.argv[1]; os.makedirs(prj, exist_ok=True); raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BL = open(os.path.join(raiz, "pipeline", "lib", "block.js"), encoding="utf-8").read()
P, R, L, T = S.P, S.R, S.L, S.T
art = R(0, 0, 1920, 1080, "url(#muroF)") + R(0, 930, 1920, 150, "#a67c57") + R(0, 896, 1920, 38, "#f3ead8")
art += "".join(R(1010 + k * 14, 330 + k * 26, 800 - k * 28, 566 - k * 26, c, 'rx="46"') for k, c in enumerate(("#efe4cc", "#e6d8bb", "#f1e7d2")))
art += f'<g transform="translate(1410 690) scale(2.15)">{S.mancha()}{S.escamas()}</g>'
art += '<radialGradient id="vin" cx=".68" cy=".6" r=".75"><stop offset=".35" stop-color="#1a1510" stop-opacity="0"/><stop offset="1" stop-color="#1a1510" stop-opacity=".62"/></radialGradient>' + R(0, 0, 1920, 1080, "url(#vin)")
art += S.blocky("pt-", 640, 1030, .86)
def letra(x, y, s, size, c): return f'<text x="{x}" y="{y}" font-family="Montserrat, sans-serif" font-weight="900" font-size="{size}" fill="{c}" stroke="#17120d" stroke-width="{size*.13:.0f}" stroke-linejoin="round" paint-order="stroke">{s}</text>'
art += letra(90, 190, "PINTADA 3 VECES", 138, "#ffffff") + letra(90, 356, "Y VOLVIÓ", 168, "#ffc83d")
open(os.path.join(prj, "index.html"), "w", encoding="utf-8", newline="\n").write(f"""<!doctype html><html><head><meta charset="UTF-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0}}html,body{{width:1920px;height:1080px;overflow:hidden}}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="2" data-width="1920" data-height="1080">
<div id="a" class="clip" data-start="0" data-duration="2" data-track-index="1" data-layout-allow-overflow><svg viewBox="0 0 1920 1080" width="1920" height="1080">{S.DEFS}{art}</svg></div></div>
<script>{BL}
const tl=gsap.timeline({{paused:true}});BL.senalar(tl,"pt-",.15,{{dir:"derecha"}});tl.to("#pt-browL",{{y:2,rotation:-12,svgOrigin:"238 227",duration:.1}},.2);tl.to("#pt-browR",{{y:2,rotation:12,svgOrigin:"362 227",duration:.1}},.2);tl.to({{}},{{duration:1}},1);
window.__timelines={{main:tl}};</script></body></html>""")
for f in ("hyperframes.json", "package.json"): shutil.copy(os.path.join(raiz, "episodios", "ep040-comparar-materiales-c11", "proyecto", f), prj)
