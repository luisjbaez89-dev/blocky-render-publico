"""Convierte un logo negro sobre blanco en marca de agua blanca con fondo transparente.

Uso: python marca_agua.py <logo.png> <salida.png> [--ancho 520]
"""
import argparse

from PIL import Image, ImageChops, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("logo")
ap.add_argument("out")
ap.add_argument("--ancho", type=int, default=520)
a = ap.parse_args()

src = Image.open(a.logo).convert("RGBA")
# alfa = qué tan oscuro es el píxel (negro opaco, blanco transparente), respetando la transparencia original
gris = src.convert("L")
alfa = ImageChops.multiply(ImageChops.invert(gris), src.getchannel("A"))
bbox = alfa.point(lambda v: 255 if v > 20 else 0).getbbox()
alfa = alfa.crop(bbox)
h = round(alfa.height * a.ancho / alfa.width)
alfa = alfa.resize((a.ancho, h), Image.LANCZOS)

pad = 16
W, H = a.ancho + 2 * pad, h + 2 * pad
mask = Image.new("L", (W, H), 0)
mask.paste(alfa, (pad, pad))
# contorno oscuro suave para que se lea sobre fondos claros
sombra_a = mask.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.55))
out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
out.paste(Image.new("RGBA", (W, H), (15, 23, 42, 255)), (0, 0), sombra_a)
out.paste(Image.new("RGBA", (W, H), (255, 255, 255, 255)), (0, 0), mask)
out.save(a.out)
print(f"OK {a.out} {W}x{H}")
