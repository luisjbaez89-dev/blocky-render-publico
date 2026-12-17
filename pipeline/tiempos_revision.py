"""Imprime los instantes de revisión (0.4 s, 1.2 s y 82 % de cada escena) de un proyecto construido, separados por coma.
Uso: python tiempos_revision.py <ep>/proyecto/index.html   → para `hyperframes snapshot --at ...`"""
import re
import sys

h = open(sys.argv[1], encoding="utf-8").read()
st = [float(x) for x in re.findall(r'id="s\d+"[^>]*data-start="([0-9.]+)"', h)]
fin = float(re.findall(r'data-duration="([0-9.]+)"', h)[0])
st.append(max(fin, st[-1] + 6))
# + 0.4 s y 1.2 s: el gancho (los primeros segundos deciden si deslizan el video)
print(",".join(["0.4", "1.2"] + [f"{a + (b - a) * 0.82:.1f}" for a, b in zip(st, st[1:])]))
