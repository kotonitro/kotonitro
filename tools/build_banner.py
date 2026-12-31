#!/usr/bin/env python3
"""Genera assets/banner.svg: banner sobrio de cielo nocturno y montañas.

La tipografía se convierte a paths (Space Grotesk + JetBrains Mono) para que
los acentos se vean bien en cualquier navegador y en GitHub.
"""
import random
from pathlib import Path

from svgkit import PathFont, _fmt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "banner.svg"
W, H = 1280, 380

sg_bold = PathFont("SpaceGrotesk-Bold.ttf")
sg_semi = PathFont("SpaceGrotesk-SemiBold.ttf")
sg_med = PathFont("SpaceGrotesk-Medium.ttf")
jb_bold = PathFont("JetBrainsMono-Bold.ttf")
jb_med = PathFont("JetBrainsMono-Medium.ttf")
jb_reg = PathFont("JetBrainsMono-Regular.ttf")


def text(font, s, size, x, y, fill, tracking=0.0, anchor="start", extra=""):
    d, w = font.text(s, size, x, y, tracking=tracking, anchor=anchor)
    return f'<path d="{d}" fill="{fill}"{extra}/>', w


def stars_layer():
    rng = random.Random(20261230)
    out = []
    made = 0
    tries = 0
    while made < 88 and tries < 600:
        tries += 1
        x = rng.uniform(22, W - 22)
        y = rng.uniform(14, 302)
        # mantener limpia la zona de texto
        if x < 760 and 86 < y < 300 and rng.random() < 0.92:
            continue
        r = rng.choice([0.65, 0.8, 0.95, 1.1, 1.25, 1.5, 1.7])
        if x < 760 and y > 86 and rng.random() < 0.6:
            r = min(r, 0.9)
        op = rng.uniform(0.3, 0.85)
        cls = rng.choice(["tw1", "tw2", "tw3"])
        delay = -rng.uniform(0.2, 6.0)
        col = rng.choice(["#E2E8F0", "#E2E8F0", "#DBEAFE", "#BAE6FD"])
        out.append(
            f'<circle cx="{_fmt(x)}" cy="{_fmt(y)}" r="{_fmt(r)}" fill="{col}" '
            f'opacity="{op:.2f}" class="{cls}" style="animation-delay:{delay:.1f}s"/>'
        )
        made += 1
    return "".join(out)


def constellation():
    nodes = {
        "a": (842, 78), "b": (920, 46), "c": (996, 86), "d": (1048, 40),
        "e": (1170, 112), "f": (1218, 66), "g": (1242, 160),
        "h": (958, 142), "i": (1040, 172),
    }
    edges = [
        ("a", "b"), ("b", "c"), ("c", "d"), ("d", "f"), ("f", "e"),
        ("e", "g"), ("c", "h"), ("h", "i"), ("i", "e"),
    ]
    out = []
    for p, q in edges:
        x1, y1 = nodes[p]
        x2, y2 = nodes[q]
        out.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#7DD3FC" '
            f'stroke-opacity="0.17" stroke-width="1.1"/>'
        )
    for name, (x, y) in nodes.items():
        big = name in {"b", "e", "d"}
        r = 2.7 if big else 2.0
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#BAE6FD" opacity="0.9"/>')
        out.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="none" stroke="#7DD3FC" stroke-opacity="0.18" stroke-width="1"/>')
    return "".join(out)


def main():
    parts = []

    # --- fondo y atmósfera ---
    parts.append(f'<rect width="{W}" height="{H}" fill="url(#bgGrad)"/>')
    parts.append('<g class="aur1"><ellipse cx="960" cy="10" rx="440" ry="210" fill="url(#glowCyan)"/></g>')
    parts.append('<g class="aur2"><ellipse cx="290" cy="392" rx="440" ry="230" fill="url(#glowIndigo)"/></g>')
    parts.append('<g class="aur1"><ellipse cx="1170" cy="350" rx="310" ry="160" fill="url(#glowTeal)"/></g>')

    # --- estrellas y constelación ---
    parts.append(stars_layer())
    parts.append(constellation())

    # --- estrellas fugaces ---
    parts.append(
        '<g transform="translate(806,52)"><g class="shoot">'
        '<line x1="0" y1="0" x2="-72" y2="-27" stroke="url(#shootGrad)" stroke-width="1.6" stroke-linecap="round"/>'
        '<circle cx="0" cy="0" r="1.8" fill="#E0F2FE"/>'
        '</g></g>'
    )
    parts.append(
        '<g transform="translate(680,118)"><g class="shoot shoot2">'
        '<line x1="0" y1="0" x2="-48" y2="-18" stroke="url(#shootGrad)" stroke-width="1.3" stroke-linecap="round"/>'
        '<circle cx="0" cy="0" r="1.4" fill="#E0F2FE"/>'
        '</g></g>'
    )

    # --- nubes finas ---
    parts.append('<g class="cloudA">'
                 '<ellipse cx="950" cy="150" rx="138" ry="8" fill="url(#cloudGrad)"/>'
                 '<ellipse cx="1002" cy="140" rx="72" ry="5" fill="url(#cloudGrad)" opacity="0.65"/>'
                 '</g>')
    parts.append('<g class="cloudB">'
                 '<ellipse cx="1172" cy="206" rx="104" ry="6" fill="url(#cloudGrad)" opacity="0.8"/>'
                 '</g>')

    # --- luna ---
    parts.append('<g class="halo"><circle cx="1088" cy="96" r="104" fill="url(#halo)"/></g>')
    parts.append('<circle cx="1088" cy="96" r="34" fill="url(#moonGrad)" mask="url(#moonMask)"/>')

    # --- montañas ---
    far = "M560 380 L640 332 L690 344 L760 286 L812 310 L880 252 L934 285 L988 236 L1046 280 L1108 262 L1160 292 L1214 268 L1280 300 L1280 380 Z"
    far_ridge = "M560 380 L640 332 L690 344 L760 286 L812 310 L880 252 L934 285 L988 236 L1046 280 L1108 262 L1160 292 L1214 268 L1280 300"
    parts.append(f'<path d="{far}" fill="url(#farMount)"/>')
    parts.append('<path d="M988 236 L1005 253 L997 251 L989 258 L980 250 L971 254 Z" fill="#E2E8F0" opacity="0.26"/>')
    parts.append('<path d="M880 252 L892 263 L886 261 L880 265 L874 261 L868 265 Z" fill="#E2E8F0" opacity="0.2"/>')
    parts.append(f'<path d="{far_ridge}" fill="none" stroke="#7DD3FC" stroke-opacity="0.22" stroke-width="1.3" stroke-linejoin="round"/>')

    front = "M560 380 L660 352 L730 362 L800 326 L858 350 L928 308 L984 338 L1048 298 L1104 330 L1176 304 L1236 328 L1280 316 L1280 380 Z"
    front_ridge = "M560 380 L660 352 L730 362 L800 326 L858 350 L928 308 L984 338 L1048 298 L1104 330 L1176 304 L1236 328 L1280 316"
    parts.append(f'<path d="{front}" fill="url(#frontMount)"/>')
    parts.append(f'<path d="{front_ridge}" fill="none" stroke="#38BDF8" stroke-opacity="0.2" stroke-width="1.2" stroke-linejoin="round"/>')

    # --- bloque de texto ---
    x0 = 74
    parts.append(f'<rect x="{x0}" y="96" width="44" height="3" rx="1.5" fill="#38BDF8"/>')

    title, tw = text(sg_bold, "KOTONITRO", 98, x0, 180, "url(#titleGrad)", tracking=2.0)
    parts.append(f'<g opacity="0.55" transform="translate(0,5)">{title.replace("url(#titleGrad)", "#020617")}</g>')
    parts.append(title)

    name_s = "Matías Muñoz"
    name, name_w = text(sg_semi, name_s, 28, x0, 228, "#F1F5F9", tracking=0.2)
    rest, rest_w = text(sg_med, " · Desarrollador de software", 28, x0 + name_w, 228, "#94A3B8", tracking=0.2)
    parts.append(name)
    parts.append(rest)

    ty = 268
    prompt, pw = text(jb_bold, "$", 17, x0, ty, "#38BDF8")
    stack, sw = text(jb_med, "python · go · typescript · svelte · postgresql", 17, x0 + pw + 10, ty, "#94A3B8", tracking=0.3)
    parts.append(prompt)
    parts.append(stack)
    cx = x0 + pw + 10 + sw + 7
    parts.append(f'<rect class="cursor" x="{_fmt(cx)}" y="{ty - 15}" width="9" height="19" rx="1.5" fill="#38BDF8"/>')

    foot, _ = text(jb_reg, "github.com/kotonitro · Concepción, Chile", 13, x0, 340, "#64748B", tracking=0.4)
    parts.append(foot)

    # --- esquinas ---
    parts.append('<path d="M22 48 V22 H48" fill="none" stroke="#38BDF8" stroke-width="1.6" stroke-opacity="0.55"/>')
    parts.append('<path d="M1258 332 V358 H1232" fill="none" stroke="#38BDF8" stroke-width="1.6" stroke-opacity="0.55"/>')
    parts.append('<path d="M1258 48 V22 H1232" fill="none" stroke="#64748B" stroke-width="1.4" stroke-opacity="0.5"/>')
    parts.append('<path d="M22 332 V358 H48" fill="none" stroke="#64748B" stroke-width="1.4" stroke-opacity="0.5"/>')

    defs = '''<defs>
  <linearGradient id="bgGrad" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#050912"/>
    <stop offset="0.55" stop-color="#081226"/>
    <stop offset="1" stop-color="#0C1B36"/>
  </linearGradient>
  <radialGradient id="glowCyan" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#38BDF8" stop-opacity="0.2"/>
    <stop offset="1" stop-color="#38BDF8" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowIndigo" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#6366F1" stop-opacity="0.16"/>
    <stop offset="1" stop-color="#6366F1" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowTeal" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#2DD4BF" stop-opacity="0.11"/>
    <stop offset="1" stop-color="#2DD4BF" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="titleGrad" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFFFFF"/>
    <stop offset="0.55" stop-color="#E0F2FE"/>
    <stop offset="1" stop-color="#7DD3FC"/>
  </linearGradient>
  <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#FDE68A" stop-opacity="0.26"/>
    <stop offset="0.4" stop-color="#FDE68A" stop-opacity="0.1"/>
    <stop offset="1" stop-color="#FDE68A" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="moonGrad" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFFEF7"/>
    <stop offset="1" stop-color="#FDE68A"/>
  </linearGradient>
  <mask id="moonMask">
    <circle cx="1088" cy="96" r="34" fill="#FFFFFF"/>
    <circle cx="1074" cy="87" r="32" fill="#000000"/>
  </mask>
  <linearGradient id="farMount" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#14294A"/>
    <stop offset="1" stop-color="#0A1730"/>
  </linearGradient>
  <linearGradient id="frontMount" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0C1C36"/>
    <stop offset="1" stop-color="#060B17"/>
  </linearGradient>
  <linearGradient id="shootGrad" x1="1" y1="1" x2="0" y2="0">
    <stop offset="0" stop-color="#E0F2FE" stop-opacity="1"/>
    <stop offset="0.4" stop-color="#7DD3FC" stop-opacity="0.55"/>
    <stop offset="1" stop-color="#38BDF8" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="cloudGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#93C5FD" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#93C5FD" stop-opacity="0.16"/>
    <stop offset="1" stop-color="#93C5FD" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
  .tw1 { animation: tw1 3.4s ease-in-out infinite; }
  .tw2 { animation: tw2 4.6s ease-in-out infinite; }
  .tw3 { animation: tw3 5.8s ease-in-out infinite; }
  @keyframes tw1 { 0%, 100% { opacity: .95; } 50% { opacity: .25; } }
  @keyframes tw2 { 0%, 100% { opacity: .25; } 50% { opacity: .85; } }
  @keyframes tw3 { 0%, 100% { opacity: .6; } 50% { opacity: .1; } }
  .aur1 { animation: aur1 9s ease-in-out infinite; }
  .aur2 { animation: aur2 11s ease-in-out infinite; }
  @keyframes aur1 { 0%, 100% { opacity: .75; } 50% { opacity: 1; } }
  @keyframes aur2 { 0%, 100% { opacity: 1; } 50% { opacity: .65; } }
  .halo { animation: halo 7s ease-in-out infinite; }
  @keyframes halo { 0%, 100% { opacity: .75; } 50% { opacity: 1; } }
  .cloudA { animation: cloudA 26s ease-in-out infinite alternate; }
  @keyframes cloudA { from { transform: translateX(-12px); } to { transform: translateX(12px); } }
  .cloudB { animation: cloudB 34s ease-in-out infinite alternate; }
  @keyframes cloudB { from { transform: translateX(10px); } to { transform: translateX(-10px); } }
  .shoot { opacity: 0; animation: shoot 16s linear infinite; }
  @keyframes shoot {
    0% { transform: translate(0, 0); opacity: 0; }
    1% { opacity: 1; }
    5% { transform: translate(178px, 67px); opacity: 0; }
    100% { transform: translate(178px, 67px); opacity: 0; }
  }
  .shoot2 { animation-delay: -9s; }
  @keyframes shoot2 {
    0% { transform: translate(0, 0); opacity: 0; }
    1% { opacity: .9; }
    4.5% { transform: translate(118px, 44px); opacity: 0; }
    100% { transform: translate(118px, 44px); opacity: 0; }
  }
  .shoot.shoot2 { animation-name: shoot2; animation-duration: 21s; }
  .cursor { animation: blink 1.15s steps(1, end) infinite; }
  @keyframes blink { 0%, 55% { opacity: 1; } 56%, 100% { opacity: 0; } }
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
</style>'''

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-labelledby="bannerTitle bannerDesc">\n'
        f'<title id="bannerTitle">Kotonitro — Matías Muñoz, Desarrollador de software</title>\n'
        f'<desc id="bannerDesc">Banner con un cielo nocturno, una luna creciente, constelaciones y montañas. '
        f'Texto: KOTONITRO, Matías Muñoz · Desarrollador de software; python · go · typescript · svelte · postgresql; github.com/kotonitro · Chile.</desc>\n'
        f'{defs}\n' + "\n".join(parts) + "\n</svg>\n"
    )
    OUT.write_text(svg, encoding="utf-8")
    print(f"OK {OUT} ({len(svg.encode('utf-8'))} bytes) title_w={tw:.0f} name_end={x0 + name_w + rest_w:.0f}")


if __name__ == "__main__":
    main()
