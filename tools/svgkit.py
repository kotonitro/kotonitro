"""Utilidades para generar SVG con fuente pixel convertida a paths y sprites ASCII.

Sin dependencias externas de SVG: los glifos se convierten a <path> con fontTools,
asi el SVG se ve igual en GitHub (que sirve las imagenes via camo) sin cargar fuentes.
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"


def _fmt(v: float) -> str:
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class PixelFont:
    def __init__(self, filename: str):
        self.tt = TTFont(FONTS / filename)
        self.glyphs = self.tt.getGlyphSet()
        self.cmap = self.tt.getBestCmap()
        self.hmtx = self.tt["hmtx"]
        self.upm = self.tt["head"].unitsPerEm

    def measure(self, text: str, size: float, tracking: float = 0.0) -> float:
        scale = size / self.upm
        total = 0.0
        for ch in text:
            gname = self.cmap.get(ord(ch))
            if gname is None:
                raise ValueError(f"glifo inexistente: {ch!r}")
            total += self.hmtx[gname][0] * scale + tracking
        return total - tracking if text else 0.0

    def text(self, text: str, size: float, x: float, y: float, tracking: float = 0.0,
             anchor: str = "start"):
        """Devuelve (path_d, ancho_total). y es la linea base."""
        scale = size / self.upm
        glyphs = []
        cur = 0.0
        for ch in text:
            gname = self.cmap.get(ord(ch))
            if gname is None:
                raise ValueError(f"glifo inexistente: {ch!r}")
            adv = self.hmtx[gname][0] * scale
            glyphs.append((ch, gname, cur))
            cur += adv + tracking
        total = cur - tracking if text else 0.0
        if anchor == "middle":
            x -= total / 2
        elif anchor == "end":
            x -= total
        pen = SVGPathPen(self.glyphs, ntos=_fmt)
        for ch, gname, gx in glyphs:
            if ch == " ":
                continue
            self.glyphs[gname].draw(TransformPen(pen, Transform(scale, 0, 0, -scale, x + gx, y)))
        return pen.getCommands(), total


def sprite(rows, palette, x, y, scale, cls=None, center=True, extra=""):
    """Convierte un mapa ASCII de pixeles en <g> con paths (un path por color)."""
    maxlen = max(len(r) for r in rows)
    runs = {}
    for ry, row in enumerate(rows):
        off = (maxlen - len(row)) // 2 if center else 0
        cx = 0
        while cx < len(row):
            ch = row[cx]
            if ch in ". ":
                cx += 1
                continue
            j = cx
            while j < len(row) and row[j] == ch:
                j += 1
            runs.setdefault(palette[ch], []).append(
                f"M{off + cx} {ry}h{j - cx}v1h-{j - cx}z"
            )
            cx = j
    body = "".join(f'<path fill="{color}" d="{"".join(d)}"/>' for color, d in runs.items())
    klass = f' class="{cls}"' if cls else ""
    return (f'<g transform="translate({x},{y}) scale({scale})"{klass}{extra} '
            f'shape-rendering="crispEdges">{body}</g>')


def pixel_circle(cx, cy, r, cols, rows, cell=1.0, ox=0.0, oy=0.0):
    """Devuelve lista de rects (x, y, w, h) que aproximan un circulo en pixel art."""
    rects = []
    for ry in range(rows):
        py = (ry + 0.5) * cell
        dy = py - cy
        if abs(dy) >= r:
            continue
        span = (r * r - dy * dy) ** 0.5
        x0 = max(0, int(round(cx - span)))
        x1 = min(cols, int(round(cx + span)))
        if x1 > x0:
            rects.append((ox + x0 * cell, oy + ry * cell, (x1 - x0) * cell, cell))
    return rects


def pan(rects, fill, extra=""):
    return "".join(
        f'<rect x="{_fmt(x)}" y="{_fmt(y)}" width="{_fmt(w)}" height="{_fmt(h)}" fill="{fill}"{extra}/>'
        for x, y, w, h in rects
    )
