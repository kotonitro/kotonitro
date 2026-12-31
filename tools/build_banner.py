#!/usr/bin/env python3
"""Genera assets/banner.svg: banner pixel-art animado del perfil de Kotonitro."""
import random
from pathlib import Path

from svgkit import PixelFont, sprite, pixel_circle, _fmt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "banner.svg"
W, H = 1280, 400

press = PixelFont("PressStart2P-Regular.ttf")
vt = PixelFont("VT323-Regular.ttf")


def runs_to_paths(pixels):
    """pixels: {(row, col): '#color'} -> paths fusionando runs horizontales."""
    by_color = {}
    rows = sorted({r for r, _ in pixels})
    for r in rows:
        cols = sorted(c for rr, c in pixels if rr == r)
        i = 0
        while i < len(cols):
            c0, color = cols[i], pixels[(r, cols[i])]
            j = i + 1
            while j < len(cols) and cols[j] == cols[j - 1] + 1 and pixels[(r, cols[j])] == color:
                j += 1
            w = cols[j - 1] - c0 + 1
            by_color.setdefault(color, []).append(f"M{c0} {r}h{w}v1h-{w}z")
            i = j
    return "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by_color.items())


def build_cauldron():
    pal = {'K': '#0c0920', 'D': '#2a2148', 'M': '#443579', 'H': '#6b57b8', 'W': '#b6a4ff',
           'G': '#a7f3d0', 'E': '#34d399', 'T': '#118a6e', 'C': '#67e8f9'}
    px = {}
    hw = [12, 12, 13, 14, 15, 16, 17, 17, 17, 17, 17, 17, 17, 16, 16, 15, 15, 14, 13, 12, 11, 10, 8]
    for r, w in enumerate(hw):
        left, right = 18 - w, 17 + w
        for c in range(left, right + 1):
            t = (c - left) / (right - left)
            if r == 0:
                col = 'K' if c in (left, right) else 'D'
            elif r == 1:
                if c in (left, right):
                    col = 'K'
                else:
                    i, n = c - left - 1, right - left - 1
                    col = 'G' if i % 4 == 1 else 'E'
                    if i in (3, 9, 15):
                        col = 'C'
                    if i >= n - 4:
                        col = 'T' if i % 2 == 0 else 'E'
            elif r == 2:
                col = 'K' if c in (left, right) else ('W' if t < 0.30 else ('H' if t < 0.72 else 'M'))
            elif r == 3:
                col = 'K' if c in (left, right) else ('H' if t < 0.25 else ('M' if t < 0.80 else 'D'))
            else:
                if c in (left, right) or r == 22:
                    col = 'K'
                else:
                    col = 'W' if t < 0.06 else ('H' if t < 0.20 else ('M' if t < 0.80 else 'D'))
                    if 4 <= r <= 5 and 0.06 <= t < 0.20:
                        col = 'W'
                    if r >= 18:
                        col = {'W': 'H', 'H': 'M', 'M': 'D', 'D': 'D'}.get(col, col)
            px[(r, c)] = pal[col]
    # patas
    for c0, c1 in ((10, 13), (16, 19), (22, 25)):
        for r in range(23, 27):
            for c in range(c0, c1 + 1):
                col = 'K' if (r == 26 or c in (c0, c1)) else ('M' if c == c0 + 1 and r < 25 else 'D')
                px[(r, c)] = pal[col]
    # emblema: diamante arcano
    emblem = {}
    dia = {9: (17, 18), 10: (16, 17, 18, 19), 11: (15, 16, 17, 18, 19, 20), 12: (16, 17, 18, 19), 13: (17, 18)}
    for r, cols in dia.items():
        for c in cols:
            core = (r, c) in ((11, 17), (11, 18))
            emblem[(r, c)] = '#ecfeff' if core else pal['C']
    body = f'<g shape-rendering="crispEdges">{runs_to_paths(px)}</g>'
    gem = f'<g filter="url(#emblemGlow)" shape-rendering="crispEdges">{runs_to_paths(emblem)}</g>'
    return body + gem


# ---------------------------------------------------------------- sprites
CAR_PAL = {'K': '#0c0920', 'B': '#fbbf24', 'H': '#fde68a', 'D': '#d97706', 'W': '#a5f3fc',
           'w': '#22d3ee', 'L': '#fff7cc', 'R': '#fb7185', 'T': '#1a1430', 'G': '#d6c8ff'}
CAR_ROWS = [
    "........KKKKKKKKK.......",
    ".......KHHHHHHHHHK......",
    "......KBWWWWBWWWWBK.....",
    "......KBwwwwBwwwwBK.....",
    "KHHHHHHHHHHHHHHHHHHHHHHK",
    "KBBBBBBBBBBBBBBBBBBBBLLK",
    "KRBBBBBBBBBBBBBBBBBBBLLK",
    "KDDDKKKKDDDDDDDDKKKKDDDK",
    "...KTGGTK......KTGGTK...",
    "...KTTTTK......KTTTTK...",
]
assert all(len(r) == 24 for r in CAR_ROWS), [len(r) for r in CAR_ROWS]

FIRE_PAL = {'Y': '#fef08a', 'O': '#fb923c', 'R': '#f97316', 'D': '#c2410c'}
FIRE_ROWS = [
    "....Y....",
    "...YY....",
    "...YO....",
    "..YOOY...",
    "..YOOO...",
    ".YOOOOY..",
    ".YOOOOR..",
    "YOOOOOR..",
    "YROOORDR.",
    ".RRDRDR..",
]
assert all(len(r) == 9 for r in FIRE_ROWS)

CLOUD_PAL = {'K': '#130e2c', 'L': '#6a56bd', 'M': '#3d2e7c', 'D': '#261c54'}
CLOUD_ROWS = [
    "KKKKKK",
    "KLLLLLLKK",
    "KLLLLLLLLLKK",
    "KKLLLLLLLLLLLKKK",
    "KLLLLLLLLLLLLLLLLLK",
    "KMMMMMMMMMMMMMMMMMK",
    ".KKKKKKKKKKKKKKKKK.",
]


def sparkle(x, y, k, fill, cls="tw", style=""):
    d = "M-1 -3h2v2h2v2h-2v2h-2v-2h-2v-2h2z"
    st = f' style="{style}"' if style else ""
    return (f'<g transform="translate({_fmt(x)},{_fmt(y)}) scale({k})" class="{cls}"{st}>'
            f'<path d="{d}" fill="{fill}"/></g>')


# ---------------------------------------------------------------- fondo
def build_stars():
    rng = random.Random(2026)
    out = []
    colors = ["#ffffff", "#a5f3fc", "#c4b5fd", "#fde68a", "#ffffff", "#ffffff"]
    tries = 0
    while len(out) < 78 and tries < 600:
        tries += 1
        x, y = rng.randint(8, W - 10), rng.randint(8, 330)
        if 50 < x < 700 and 95 < y < 335 and rng.random() < 0.72:
            continue
        if 950 < x < 1250 and 20 < y < 200:
            continue
        s = rng.choice([2, 2, 2, 3, 3, 4])
        col = rng.choice(colors)
        op = round(rng.uniform(0.35, 0.95), 2)
        dur = round(rng.uniform(2.2, 5.5), 2)
        delay = round(rng.uniform(-6, 0), 2)
        cls = rng.choice(["tw", "tw", "tw2"])
        out.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" opacity="{op}" '
                   f'class="{cls}" style="animation-duration:{dur}s;animation-delay:{delay}s"/>')
    # luceros grandes (sparkles)
    spots = [(730, 58, 2.2, "#a5f3fc"), (905, 42, 1.6, "#fde68a"), (856, 186, 1.8, "#c4b5fd"),
             (1245, 58, 1.7, "#fde68a"), (640, 44, 1.5, "#ffffff"), (48, 330, 1.5, "#c4b5fd"),
             (742, 300, 1.4, "#a5f3fc")]
    for i, (x, y, k, col) in enumerate(spots):
        out.append(sparkle(x, y, k, col, "tw", f"animation-duration:{3 + i * 0.4:.1f}s;animation-delay:-{i * 0.7:.1f}s"))
    return "".join(out)


def build_moon():
    cell = 5
    n = 20
    cx, cy = n / 2, n / 2
    cut_x, cut_y = 14.2, 6.4
    px = {}
    for gy in range(n):
        for gx in range(n):
            x, y = gx + 0.5, gy + 0.5
            in_outer = (x - cx) ** 2 + (y - cy) ** 2 <= 9.1 ** 2
            in_cut = (x - cut_x) ** 2 + (y - cut_y) ** 2 <= 7.7 ** 2
            if in_outer and not in_cut:
                px[(gy, gx)] = "#fde68a"
    crater = {(10, 4): "#f4c84f", (11, 4): "#f4c84f", (11, 5): "#f4c84f", (13, 5): "#f4c84f",
              (14, 5): "#f4c84f", (14, 6): "#f4c84f", (15, 7): "#f4c84f", (8, 6): "#f4c84f", (9, 6): "#f4c84f"}
    for k, c in crater.items():
        if k in px:
            px[k] = c
    body = runs_to_paths(px)
    mx, my = 1066, 30
    return (f'<g transform="translate({mx},{my})">'
            f'<circle cx="50" cy="54" r="108" fill="url(#moonGlow)" class="pulseSoft"/>'
            f'<g transform="scale({cell})" shape-rendering="crispEdges" filter="url(#moonEdge)">{body}</g>'
            f'<rect x="72" y="16" width="3" height="3" fill="#fde68a" opacity=".85" class="tw"/>'
            f'<rect x="84" y="38" width="3" height="3" fill="#a5f3fc" opacity=".7" class="tw2"/>'
            f'<rect x="64" y="5" width="2" height="2" fill="#ffffff" opacity=".7"/>'
            f'</g>')


def build_clouds():
    out = []
    c1 = sprite(CLOUD_ROWS, CLOUD_PAL, 0, 0, 4, center=True)
    out.append(f'<g transform="translate(996,58)" opacity="0.96"><g class="drift1">{c1}</g></g>')
    c2 = sprite(CLOUD_ROWS, CLOUD_PAL, 0, 0, 6, center=True)
    out.append(f'<g transform="translate(1096,112)"><g class="drift2">{c2}</g></g>')
    c3 = sprite(CLOUD_ROWS, CLOUD_PAL, 0, 0, 2.6, center=True)
    out.append(f'<g transform="translate(398,44)" opacity="0.5"><g class="drift1">{c3}</g></g>')
    # rayo
    bolt_pts = "1204,150 1188,150 1197,166 1184,166 1204,194 1198,173 1211,173 1203,161 1216,161"
    out.append(f'<polygon class="bolt" points="{bolt_pts}" fill="#fef08a" filter="url(#boltGlow)" shape-rendering="crispEdges"/>')
    return "".join(out)


def build_hills():
    far = ("M0 372V340h64v-12h58v8h96v-14h76v10h120v-8h92v6h104v16h96v-10h112v-12h96v8h110v-6h86v-14h64v10h122v-8h74v8h94v16"
           "v20H0z")
    near = ("M0 372v-14h120v6h100v-10h110v8h96v-6h120v8h104v-6h120v-8h112v10h106v-8h112v-6h100v-12h110v10h80v-8h100v14"
            "v20H0z")
    return (f'<path d="{far}" fill="#1a1238"/><path d="{near}" fill="#110c27"/>')


def build_road():
    parts = ['<rect x="0" y="374" width="1280" height="26" fill="#080614"/>',
             '<rect x="0" y="374" width="1280" height="3" fill="#2a1f57"/>']
    for x in range(-10, W, 58):
        parts.append(f'<rect x="{x}" y="388" width="24" height="3" fill="#fbbf24" opacity="0.45"/>')
    return "".join(parts)


def build_car():
    car = sprite(CAR_ROWS, CAR_PAL, 0, 0, 2.5, center=False)
    return (f'<g class="car"><g transform="translate(0,371)">'
            f'<ellipse cx="10" cy="18" rx="26" ry="14" fill="url(#headlightGlow)"/>'
            f'{car}'
            f'<rect x="-16" y="16" width="5" height="5" fill="#c4b5fd" opacity="0.5" class="puff"/>'
            f'<rect x="-25" y="11" width="4" height="4" fill="#c4b5fd" opacity="0.3" class="puff" style="animation-delay:-.3s"/>'
            f'</g></g>')


def build_cauldron_scene():
    out = []
    cx = 1044
    out.append(f'<ellipse cx="{cx}" cy="240" rx="140" ry="118" fill="url(#greenGlow)" class="glowPulse"/>')
    # resplandor del fuego
    out.append(f'<ellipse cx="{cx}" cy="348" rx="120" ry="20" fill="url(#fireGlow)" class="pulse"/>')
    # llamas (detras de la olla); fy = linea de base de la llama
    flame_paths = sprite(FIRE_ROWS, FIRE_PAL, 0, 0, 1, center=True)
    for fx, fy, sc, dur, delay in ((975, 348, 2.4, ".44s", "-.1s"), (1000, 352, 2.0, ".40s", "-.28s"),
                                   (1044, 350, 3.0, ".36s", "-.2s"), (1078, 352, 2.2, ".42s", "-.06s"),
                                   (1098, 348, 2.6, ".48s", "-.32s")):
        out.append(f'<g transform="translate({fx},{fy})"><g class="flame" style="animation-duration:{dur};animation-delay:{delay}">'
                   f'<g transform="translate({_fmt(-4.5 * sc)},{_fmt(-10 * sc)}) scale({sc})">{flame_paths}</g></g></g>')
    # chispas del fuego
    for ex, ey, s, delay, dur, col in ((978, 316, 3, "-.4s", "2.4s", "#fbbf24"), (1092, 314, 4, "-1.3s", "2.9s", "#fb923c"),
                                       (1030, 304, 3, "-2.0s", "2.2s", "#fde047"), (1058, 300, 3, "-.9s", "3.1s", "#fb923c"),
                                       (1020, 322, 3, "-1.7s", "2.6s", "#fde047")):
        out.append(f'<g transform="translate({ex},{ey})"><rect class="ember" x="0" y="0" width="{s}" height="{s}" fill="{col}" '
                   f'style="animation-duration:{dur};animation-delay:{delay}"/></g>')
    # olla
    out.append(f'<g transform="translate(936,186) scale(6)">{build_cauldron()}</g>')
    # burbujas
    bubbles = [(996, 189, 9, "#a7f3d0", "3.8s", "-.4s"), (1014, 189, 7, "#34d399", "3.1s", "-2.2s"),
               (1034, 189, 12, "#6ee7b7", "4.4s", "-1.1s"), (1056, 189, 8, "#67e8f9", "3.4s", "-2.9s"),
               (1074, 189, 10, "#a7f3d0", "4.0s", "-1.8s"), (1090, 189, 7, "#34d399", "3.0s", "-.8s"),
               (1044, 189, 6, "#a5f3fc", "2.7s", "-2.0s"), (1024, 189, 6, "#6ee7b7", "3.6s", "-3.2s"),
               (1062, 189, 5, "#34d399", "3.3s", "-.2s")]
    for bx, by, s, col, dur, delay in bubbles:
        out.append(f'<g transform="translate({bx},{by})"><g class="bubble" style="animation-duration:{dur};animation-delay:{delay}">'
                   f'<rect x="0" y="0" width="{s}" height="{s}" rx="2" fill="{col}" opacity=".92"/>'
                   f'<rect x="1" y="1" width="{max(2, s // 3)}" height="{max(2, s // 3)}" rx="1" fill="#ffffff" opacity=".75"/>'
                   f'</g></g>')
    # runas flotantes
    for text, size, rx, ry, col, delay, dur in (("+XP", 23, 940, 168, "#fde047", "-1.6s", "4.8s"),
                                                ("+1", 21, 1110, 164, "#67e8f9", "-3.2s", "4.1s")):
        d, _ = vt.text(text, size, 0, 0)
        out.append(f'<g transform="translate({rx},{ry})"><g class="rune" style="animation-delay:{delay};animation-duration:{dur}">'
                   f'<path d="{d}" fill="{col}"/></g></g>')
    # destellos sobre la olla
    for sx, sy, k, col, delay, dur in ((962, 178, 1.4, "#a7f3d0", "-1s", "3.8s"), (1124, 176, 1.6, "#fde68a", "-2.4s", "4.2s"),
                                       (996, 160, 1.1, "#67e8f9", "-.4s", "3.2s"), (1092, 186, 1.2, "#a7f3d0", "-3s", "4.6s")):
        out.append(f'<g transform="translate({sx},{sy})"><g class="rise" style="animation-delay:{delay};animation-duration:{dur}">'
                   f'<path d="M-1 -3h2v2h2v2h-2v2h-2v-2h-2v-2h2z" fill="{col}" transform="scale({k})"/></g></g>')
    return "".join(out)


def build_shooting_star():
    return ('<g transform="translate(852,24)"><g class="shoot" shape-rendering="crispEdges">'
            '<rect x="13" y="-6" width="2" height="2" fill="#fde68a" opacity=".25"/>'
            '<rect x="9" y="-4" width="3" height="3" fill="#fde68a" opacity=".4"/>'
            '<rect x="5" y="-2" width="3" height="3" fill="#fef9c3" opacity=".65"/>'
            '<rect x="0" y="0" width="4" height="4" fill="#ffffff"/>'
            '</g></g>')


def build_text():
    out = []
    # titulo
    d_title, w_title = press.text("KOTONITRO", 70, 62, 170, tracking=0)
    out.append(f'<path d="{d_title}" fill="url(#titleGrad)" filter="url(#titleGlow)"/>')
    # subtitulo
    d_sub, _ = press.text("ALQUIMISTA DEL CÓDIGO", 15, 66, 214, tracking=1.6)
    out.append(f'<path d="{d_sub}" fill="#67e8f9"/>')
    # linea terminal
    prompt, w_prompt = vt.text("> ", 34, 64, 258)
    out.append(f'<path d="{prompt}" fill="#34d399"/>')
    line, w_line = vt.text("forjando pociones en Python, Go y Svelte", 34, 64 + w_prompt, 258)
    out.append(f'<path d="{line}" fill="#c7b8f5"/>')
    out.append(f'<rect class="blink" x="{_fmt(64 + w_prompt + w_line + 4)}" y="236" width="13" height="24" fill="#34d399"/>')
    # chips
    chips = [("PYTHON", "#34d399", "#a7f3d0"), ("GO", "#22d3ee", "#a5f3fc"),
             ("SVELTE", "#fb923c", "#fdba74"), ("TYPESCRIPT", "#818cf8", "#c7d2fe"),
             ("CAFÉ", "#f472b6", "#fbcfe8")]
    x, y, h, gap, pad = 66, 292, 27, 10, 11
    for label, stroke, fill in chips:
        tw = press.measure(label, 11, tracking=1)
        w = tw + pad * 2
        out.append(f'<rect x="{_fmt(x)}" y="{y}" width="{_fmt(w)}" height="{h}" rx="4" fill="{stroke}" fill-opacity="0.10" '
                   f'stroke="{stroke}" stroke-opacity="0.75" stroke-width="1.5"/>')
        d, _ = press.text(label, 11, x + pad, y + 18, tracking=1)
        out.append(f'<path d="{d}" fill="{fill}"/>')
        x += w + gap
    return "".join(out)


def main():
    title_d, _ = press.text("KOTONITRO", 70, 62, 170, tracking=0)
    css = """
    .tw{animation:tw 3s ease-in-out infinite}
    .tw2{animation:tw2 3.4s ease-in-out infinite}
    .drift1{animation:drift1 11s ease-in-out infinite}
    .drift2{animation:drift2 14s ease-in-out infinite}
    .pulseSoft{animation:pulseSoft 5s ease-in-out infinite}
    .pulse{animation:pulse 1.6s ease-in-out infinite}
    .glowPulse{animation:glowPulse 3.2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
    .flame{animation:flick .42s steps(2,end) infinite alternate;transform-box:fill-box;transform-origin:50% 100%}
    .bubble{animation:bubble 3.5s linear infinite}
    .ember{animation:ember 2.5s ease-out infinite}
    .rise{animation:rise 4s ease-out infinite}
    .rune{animation:rise 4.5s ease-out infinite}
    .blink{animation:blink 1.05s steps(1,end) infinite}
    .car{animation:drive 34s linear infinite;animation-delay:-13s}
    .puff{animation:puff .9s ease-out infinite}
    .bolt{animation:bolt 8s linear infinite;animation-delay:-3s}
    .shoot{animation:shoot 12s linear infinite;animation-delay:-5s}
    @keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
    @keyframes tw2{0%,100%{opacity:.2}50%{opacity:.95}}
    @keyframes drift1{0%,100%{transform:translateX(-9px)}50%{transform:translateX(9px)}}
    @keyframes drift2{0%,100%{transform:translateX(10px)}50%{transform:translateX(-10px)}}
    @keyframes pulseSoft{0%,100%{opacity:.5}50%{opacity:.85}}
    @keyframes pulse{0%,100%{opacity:.55}50%{opacity:1}}
    @keyframes glowPulse{0%,100%{transform:scale(.94);opacity:.55}50%{transform:scale(1.06);opacity:.9}}
    @keyframes flick{0%{transform:scaleY(.82) scaleX(1.04)}100%{transform:scaleY(1.14) scaleX(.95)}}
    @keyframes bubble{0%{transform:translateY(0);opacity:0}12%{opacity:.95}100%{transform:translateY(-74px);opacity:0}}
    @keyframes ember{0%{transform:translateY(0);opacity:0}20%{opacity:1}100%{transform:translateY(-34px) translateX(6px);opacity:0}}
    @keyframes rise{0%{transform:translateY(10px);opacity:0}25%{opacity:.95}100%{transform:translateY(-46px);opacity:0}}
    @keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
    @keyframes drive{0%{transform:translateX(-90px)}100%{transform:translateX(1360px)}}
    @keyframes puff{0%{transform:translate(0,0);opacity:.6}100%{transform:translate(-14px,-6px);opacity:0}}
    @keyframes bolt{0%,82%,100%{opacity:0}83%{opacity:1}84.2%{opacity:.05}85.5%{opacity:.95}87%{opacity:0}}
    @keyframes shoot{0%,70%{transform:translate(0,0);opacity:0}71%{opacity:1}78%{transform:translate(-180px,68px);opacity:0}100%{transform:translate(-180px,68px);opacity:0}}
    """
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="bannerTitle bannerDesc">
<title id="bannerTitle">Kotonitro — Alquimista del Código</title>
<desc id="bannerDesc">Banner pixel art: un caldero burbujeante, la luna, nubes de tormenta con un rayito, un autito y el texto KOTONITRO.</desc>
<defs>
  <linearGradient id="bgSky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#060511"/><stop offset="0.42" stop-color="#110b29"/>
    <stop offset="0.78" stop-color="#1b1140"/><stop offset="1" stop-color="#0b0819"/>
  </linearGradient>
  <radialGradient id="nebulaViolet" cx="0.28" cy="0.42" r="0.55">
    <stop offset="0" stop-color="#7c5cff" stop-opacity="0.30"/><stop offset="1" stop-color="#7c5cff" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebulaGreen" cx="0.80" cy="0.60" r="0.40">
    <stop offset="0" stop-color="#34d399" stop-opacity="0.24"/><stop offset="1" stop-color="#34d399" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="moonGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#fde68a" stop-opacity="0.42"/><stop offset="0.45" stop-color="#fbbf24" stop-opacity="0.14"/>
    <stop offset="1" stop-color="#fbbf24" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="greenGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#34d399" stop-opacity="0.36"/><stop offset="0.55" stop-color="#22d3ee" stop-opacity="0.12"/>
    <stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="fireGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#fb923c" stop-opacity="0.5"/><stop offset="1" stop-color="#fb923c" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="headlightGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#fef9c3" stop-opacity="0.35"/><stop offset="1" stop-color="#fef9c3" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vignette" cx="0.5" cy="0.5" r="0.72">
    <stop offset="0.62" stop-color="#030209" stop-opacity="0"/><stop offset="1" stop-color="#030209" stop-opacity="0.6"/>
  </radialGradient>
  <linearGradient id="titleGrad" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff8d9"/><stop offset="0.48" stop-color="#fcd34d"/><stop offset="1" stop-color="#f59e0b"/>
  </linearGradient>
  <pattern id="scanlines" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="2" fill="#000000" opacity="0.5"/>
  </pattern>
  <filter id="titleGlow" x="-15%" y="-45%" width="130%" height="210%" color-interpolation-filters="sRGB">
    <feGaussianBlur in="SourceGraphic" stdDeviation="7" result="blur"/>
    <feColorMatrix in="blur" type="matrix" values="0 0 0 0 0.62  0 0 0 0 0.36  0 0 0 0 1  0 0 0 1.1 0" result="glow"/>
    <feOffset in="SourceGraphic" dx="5" dy="6" result="off"/>
    <feColorMatrix in="off" type="matrix" values="0 0 0 0 0.13  0 0 0 0 0.07  0 0 0 0 0.30  0 0 0 1 0" result="shadow"/>
    <feMerge><feMergeNode in="glow"/><feMergeNode in="shadow"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="emblemGlow" x="-100%" y="-100%" width="300%" height="300%" color-interpolation-filters="sRGB">
    <feGaussianBlur stdDeviation="1.1" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="moonEdge" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
    <feDropShadow dx="0" dy="0" stdDeviation="0.35" flood-color="#fde68a" flood-opacity="0.8"/>
  </filter>
  <filter id="boltGlow" x="-120%" y="-40%" width="340%" height="180%" color-interpolation-filters="sRGB">
    <feGaussianBlur stdDeviation="3.2" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="frame"><rect width="{W}" height="{H}"/></clipPath>
</defs>
<style>{css}</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#bgSky)"/>
  <rect width="{W}" height="{H}" fill="url(#nebulaViolet)"/>
  <rect width="{W}" height="{H}" fill="url(#nebulaGreen)"/>
  <g id="stars">{build_stars()}{build_shooting_star()}</g>
  {build_moon()}
  {build_clouds()}
  {build_hills()}
  {build_cauldron_scene()}
  {build_road()}
  {build_car()}
  <g id="texto">{build_text()}</g>
  <rect width="{W}" height="{H}" fill="url(#scanlines)" opacity="0.10"/>
  <rect width="{W}" height="{H}" fill="url(#vignette)"/>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="none" stroke="#7c5cff" stroke-opacity="0.35" stroke-width="2"/>
</g>
</svg>'''
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8")
    print(f"OK {OUT} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
