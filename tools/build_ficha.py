#!/usr/bin/env python3
"""Genera assets/ficha.svg: ventana RPG de estado de personaje."""
from pathlib import Path

from svgkit import PixelFont, _fmt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "ficha.svg"
W, H = 660, 272

press = PixelFont("PressStart2P-Regular.ttf")
vt = PixelFont("VT323-Regular.ttf")


def ptext(font, text, size, x, y, fill, tracking=0.0, anchor="start", extra=""):
    d, w = font.text(text, size, x, y, tracking=tracking, anchor=anchor)
    return f'<path d="{d}" fill="{fill}"{extra}/>', w


def bar(x, y, filled, total, color, empty="#241a4e", cw=8, ch=11, gap=1):
    out = []
    for i in range(total):
        fc = color if i < filled else empty
        out.append(f'<rect x="{x + i * (cw + gap)}" y="{y}" width="{cw}" height="{ch}" rx="1" fill="{fc}"/>')
    return "".join(out)


def main():
    parts = []
    # fondo y marcos
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="14" fill="#0d0820"/>')
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="14" fill="url(#cardBg)"/>')
    parts.append(f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="13" fill="none" stroke="#7c5cff" stroke-width="3"/>')
    parts.append(f'<rect x="8" y="8" width="{W - 16}" height="{H - 16}" rx="9" fill="none" stroke="#3a2a78" stroke-width="2"/>')
    # estrellitas decorativas
    for x, y, s, c, cls in ((600, 26, 2.5, "#fde68a", "tw"), (628, 44, 2, "#a5f3fc", "tw2"),
                            (24, 250, 2, "#c4b5fd", "tw2"), (636, 244, 2, "#fbcfe8", "tw")):
        parts.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}" class="{cls}"/>')
    # esquinas pixel
    for cx, cy, sx, sy, col in ((10, 10, 1, 1, "#fcd34d"), (W - 10, 10, -1, 1, "#34d399"),
                                (10, H - 10, 1, -1, "#34d399"), (W - 10, H - 10, -1, -1, "#fcd34d")):
        parts.append(f'<path d="M{cx} {cy + sy * 16}V{cy}h{sx * 16}" fill="none" stroke="{col}" stroke-width="3" '
                     f'shape-rendering="crispEdges"/>')
    # header
    p, _ = ptext(press, "FICHA DE AVENTURERO", 13, 28, 40, "#fcd34d", tracking=1)
    parts.append(p)
    p, _ = ptext(press, "Nv. 5", 13, W - 28, 40, "#34d399", tracking=1, anchor="end")
    parts.append(p)
    parts.append(f'<rect x="28" y="52" width="{W - 56}" height="2" fill="#4c3a8a"/>')
    parts.append('<rect x="314" y="48" width="10" height="10" transform="rotate(45 319 53)" fill="#fcd34d"/>')

    # columna izquierda: identidad
    p, _ = ptext(press, "KOTONITRO", 29, 28, 96, "url(#goldGrad)")
    parts.append(p)
    p, _ = ptext(vt, "Matías Muñoz", 27, 28, 125, "#c4b5fd")
    parts.append(p)

    rows = [("CLASE", "Alquimista del Código", "#a7f3d0"),
            ("GUILDA", "Universidad del Bío-Bío", "#e9dcff"),
            ("MISIÓN", "Convertir café en commits", "#fbcfe8"),
            ("ORIGEN", "Chile · desde 2021", "#c7d2fe")]
    y = 156
    for label, value, col in rows:
        p, _ = ptext(press, label, 9, 28, y, "#67e8f9")
        parts.append(p)
        p, _ = ptext(vt, value, 27, 110, y + 3, col)
        parts.append(p)
        y += 30

    # divisor vertical punteado
    for yy in range(66, 252, 8):
        parts.append(f'<rect x="390" y="{yy}" width="3" height="5" fill="#3a2a78"/>')

    # columna derecha: stats
    p, _ = ptext(press, "STATS", 11, 412, 78, "#fb923c", tracking=2)
    parts.append(p)
    stats = [("PYTHON", 8, "#34d399"), ("GO", 6, "#22d3ee"), ("JS / TS", 7, "#fbbf24"),
             ("SVELTE", 6, "#fb923c"), ("C", 4, "#a78bfa")]
    y = 98
    for label, val, col in stats:
        p, _ = ptext(press, label, 9, 412, y + 10, "#d9ccff")
        parts.append(p)
        parts.append(bar(520, y, val, 10, col))
        y += 30

    # linea inferior
    p, _ = ptext(press, "HP", 9, 412, 250, "#fb7185")
    parts.append(p)
    for i in range(10):
        col = "#fb7185" if i < 8 else "#3a2350"
        parts.append(f'<rect x="{440 + i * 13}" y="241" width="10" height="10" rx="1" fill="{col}"/>')

    bg = f'''<defs>
  <linearGradient id="cardBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#171033"/><stop offset="0.55" stop-color="#0f0a22"/><stop offset="1" stop-color="#140c2c"/>
  </linearGradient>
  <linearGradient id="goldGrad" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff3c4"/><stop offset="0.55" stop-color="#fcd34d"/><stop offset="1" stop-color="#f59e0b"/>
  </linearGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity=".5"/></pattern>
</defs>
<style>.tw{{animation:tw 3s ease-in-out infinite}}.tw2{{animation:tw2 3.6s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.95}}50%{{opacity:.2}}}}@keyframes tw2{{0%,100%{{opacity:.2}}50%{{opacity:.9}}}}</style>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="fichaTitle">
<title id="fichaTitle">Ficha de personaje de Kotonitro: Alquimista del Código, Nv. 5, UBB Chile. Stats: Python 8, Go 6, JS/TS 7, Svelte 6, C 4.</title>
{bg}
{''.join(parts)}
<rect x="0" y="0" width="{W}" height="{H}" rx="14" fill="url(#scan)" opacity="0.08"/>
</svg>'''
    OUT.write_text(svg, encoding="utf-8")
    print(f"OK {OUT} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
