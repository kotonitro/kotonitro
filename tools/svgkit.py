"""Utilidades para generar SVG con tipografía convertida a paths.

Sin dependencias externas de SVG: los glifos se convierten a <path> con
fontTools, así el SVG se ve igual en GitHub (que sirve las imágenes vía camo)
sin cargar fuentes externas.
"""
from pathlib import Path

from fontTools.misc.transform import Transform
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"


def _fmt(v: float) -> str:
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class PathFont:
    """Fuente TTF que dibuja texto como paths SVG."""

    def __init__(self, filename: str):
        self.tt = TTFont(FONTS / filename)
        self.glyphs = self.tt.getGlyphSet()
        self.cmap = self.tt.getBestCmap()
        self.hmtx = self.tt["hmtx"]
        self.upm = self.tt["head"].unitsPerEm

    def _glyph(self, ch: str) -> str:
        gname = self.cmap.get(ord(ch))
        if gname is None:
            raise ValueError(f"glifo inexistente: {ch!r}")
        return gname

    def measure(self, text: str, size: float, tracking: float = 0.0) -> float:
        scale = size / self.upm
        total = 0.0
        for ch in text:
            total += self.hmtx[self._glyph(ch)][0] * scale + tracking
        return total - tracking if text else 0.0

    def text(self, text: str, size: float, x: float, y: float, tracking: float = 0.0,
             anchor: str = "start"):
        """Devuelve (path_d, ancho_total). y es la línea base."""
        scale = size / self.upm
        glyphs = []
        cur = 0.0
        for ch in text:
            gname = self._glyph(ch)
            glyphs.append((ch, gname, cur))
            cur += self.hmtx[gname][0] * scale + tracking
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
