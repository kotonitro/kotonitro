#!/usr/bin/env python3
"""Genera assets/card.svg: tarjeta estilo terminal con datos de perfil."""
from pathlib import Path

from svgkit import PathFont, _fmt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "card.svg"
W, H = 680, 392
X0 = 32
SIZE = 18

jb_reg = PathFont("JetBrainsMono-Regular.ttf")
jb_med = PathFont("JetBrainsMono-Medium.ttf")
jb_bold = PathFont("JetBrainsMono-Bold.ttf")

PROMPT = "#38BDF8"
CMD = "#E2E8F0"
OUT_TXT = "#94A3B8"
VALUE = "#CBD5E1"
STRONG = "#F1F5F9"
SEP = "#475569"
MUTED = "#64748B"


def glyphs(font, s, x, y, fill, size=SIZE, tracking=0.0, anchor="start"):
    d, w = font.text(s, size, x, y, tracking=tracking, anchor=anchor)
    return f'<path d="{d}" fill="{fill}"/>', w


def segments(parts, font_default, y, pieces):
    """pieces: lista de (texto, color, font_opcional). Devuelve (paths, ancho)."""
    x = 0.0
    out = []
    for piece in pieces:
        s, color = piece[0], piece[1]
        font = piece[2] if len(piece) > 2 else font_default
        p, w = glyphs(font, s, X0 + x, y, color)
        out.append(p)
        x += w
    return "".join(out), x


def command(y, cmd):
    x = 0.0
    p, w = glyphs(jb_bold, "$", X0, y, PROMPT)
    parts = [p]
    x += w
    p, w = glyphs(jb_med, " " + cmd, X0 + x, y, CMD)
    parts.append(p)
    return "".join(parts)


def main():
    parts = []

    # fondo
    parts.append(f'<rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="16" fill="url(#cardBg)" stroke="#1E293B" stroke-width="1.5"/>')
    parts.append(
        '<g clip-path="url(#cardClip)">'
        '<ellipse cx="110" cy="70" rx="300" ry="170" fill="url(#cardGlow)"/>'
        f'<rect x="0" y="0" width="{W}" height="45" fill="#101B30"/>'
        f'<line x1="0" y1="45" x2="{W}" y2="45" stroke="#1E293B" stroke-width="1"/>'
        '</g>'
    )
    # puntos de ventana
    for cx, col in ((26, "#F87171"), (44, "#FBBF24"), (62, "#34D399")):
        parts.append(f'<circle cx="{cx}" cy="23" r="5" fill="{col}" opacity="0.8"/>')
    # título de ventana
    p, _ = glyphs(jb_med, "kotonitro@github: ~", W / 2, 27.5, MUTED, size=13.5, anchor="middle")
    parts.append(p)

    # línea 1: whoami
    parts.append(command(84, "whoami"))
    out, width = segments(None, jb_reg, 116, [
        ("Matías Muñoz", STRONG, jb_bold),
        (" · ", SEP),
        ("Desarrollador de software", OUT_TXT),
        (" · ", SEP),
        ("Egresado UBB", VALUE),
    ])
    parts.append(out)

    # línea 2: stack
    parts.append(command(154, "cat stack.txt"))
    out, _ = segments(None, jb_reg, 186, [
        ("Python", VALUE), (" · ", SEP), ("Go", VALUE), (" · ", SEP),
        ("TypeScript", VALUE), (" · ", SEP), ("Svelte", VALUE), (" · ", SEP),
        ("PostgreSQL", VALUE),
    ])
    parts.append(out)

    # línea 3: sistemas y redes
    parts.append(command(224, "cat skills.txt"))
    out, _ = segments(None, jb_reg, 256, [
        ("Linux", VALUE), (" · ", SEP), ("Redes", VALUE), (" · ", SEP),
        ("Docker", VALUE), (" · ", SEP), ("Bash", VALUE), (" · ", SEP),
        ("Git", VALUE),
    ])
    parts.append(out)

    # línea 4: enfoque
    parts.append(command(294, "cat focus.txt"))
    out, _ = segments(None, jb_reg, 326, [
        ("Backend", VALUE), (" · ", SEP), ("Automatización", VALUE),
        (" · ", SEP), ("Visión por computadora", VALUE),
    ])
    parts.append(out)

    # prompt final con cursor
    p, w = glyphs(jb_bold, "$", X0, 368, PROMPT)
    parts.append(p)
    parts.append(f'<rect class="cursor" x="{_fmt(X0 + w + 8)}" y="352" width="10" height="20" rx="2" fill="{PROMPT}"/>')

    defs = '''<defs>
  <linearGradient id="cardBg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0D1626"/>
    <stop offset="1" stop-color="#090F1C"/>
  </linearGradient>
  <radialGradient id="cardGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#38BDF8" stop-opacity="0.09"/>
    <stop offset="1" stop-color="#38BDF8" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="cardClip"><rect x="0.75" y="0.75" width="678.5" height="390.5" rx="15.25"/></clipPath>
</defs>
<style>
  .cursor { animation: blink 1.15s steps(1, end) infinite; }
  @keyframes blink { 0%, 55% { opacity: 1; } 56%, 100% { opacity: 0; } }
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
</style>'''

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-labelledby="cardTitle cardDesc">\n'
        '<title id="cardTitle">Terminal de Kotonitro</title>\n'
        '<desc id="cardDesc">Ventana de terminal con: whoami → Matías Muñoz · Desarrollador de software · Egresado UBB; '
        'cat stack.txt → Python · Go · TypeScript · Svelte · PostgreSQL; '
        'cat skills.txt → Linux · Redes · Docker · Bash · Git; '
        'cat focus.txt → Backend · Automatización · Visión por computadora.</desc>\n'
        f'{defs}\n' + "\n".join(parts) + "\n</svg>\n"
    )
    OUT.write_text(svg, encoding="utf-8")
    print(f"OK {OUT} ({len(svg.encode('utf-8'))} bytes) longest_line={X0 + width:.0f}px of {W}")


if __name__ == "__main__":
    main()
