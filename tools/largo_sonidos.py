"""Sonidos cortos hechos a mano para los videos largos y sus piezas verticales."""
import numpy as np
SR = 48000


def son(n):
    r = np.random.default_rng(3)
    t = np.arange(int(SR * .5)) / SR; s = lambda f, k: np.sin(2 * np.pi * f * t) * np.exp(-t * k); ru = r.normal(size=t.size)
    if n == "seco": x = .7 * s(2350, 130) + .4 * s(3900, 190) + .25 * ru * np.exp(-t * 420)
    elif n == "hueco": x = .9 * s(215, 17) + .5 * s(355, 24) + .25 * s(1500, 110) + .15 * ru * np.exp(-t * 300)
    elif n == "gota": f = 780 + 900 * np.clip(t / .05, 0, 1); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 34) * np.clip(t / .004, 0, 1)
    elif n == "tic":                                                           # gota dentro del muro, con un eco corto
        f = 1150 + 500 * np.clip(t / .03, 0, 1); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 55) * np.clip(t / .002, 0, 1) + .35 * s(2600, 160)
        for q, v in ((.085, .32), (.17, .16), (.26, .08)): x = x + v * np.pad(x, (int(q * SR), 0))[:t.size]
    elif n == "clic": x = .6 * s(1700, 170) + .5 * s(620, 90) + .3 * ru * np.exp(-t * 500)
    else: x = .8 * s(140, 26) + .3 * ru * np.exp(-t * 90)                     # golpe apagado de martillo
    return (x / np.abs(x).max()).astype(np.float32)
