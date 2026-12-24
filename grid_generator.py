"""Fingerprint tiles (red = above average, blue = below) and grids."""
from matplotlib import colormaps
from PIL import Image, ImageDraw
import numpy as np
from visual_analysis import Z, meta

COLOURS = {"POSITIVE": (34, 170, 80), "NEUTRAL": (140, 140, 140), "NEGATIVE": (150, 60, 200)}
CELL_W, CELL_H, COLS = 112, 118, 10

def fingerprint(i, scale=2):
    rgb = colormaps["RdBu_r"]((Z[i].reshape(49, 52) + 3) / 6, bytes=True)[..., :3]
    return Image.fromarray(rgb).resize((52 * scale, 49 * scale), Image.NEAREST)

def grid(ids, selected=None, highlight=()):
    rows = max(1, int(np.ceil(len(ids) / COLS)))
    img = Image.new("RGB", (COLS * CELL_W, rows * CELL_H), "white")
    d = ImageDraw.Draw(img)
    for n, i in enumerate(ids):
        x, y = (n % COLS) * CELL_W, (n // COLS) * CELL_H
        if i == selected or i in highlight:
            d.rectangle([x, y, x + CELL_W - 1, y + CELL_H - 1],
                        fill="black" if i == selected else "gold")
        d.rectangle([x + 2, y + 2, x + 109, y + 115], fill=COLOURS[meta.label[i]])
        img.paste(fingerprint(i), (x + 4, y + 4))
        d.text((x + 6, y + 104), meta.id[i], fill="white")
    return img
