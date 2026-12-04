#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_diciembre.py — inyecta los visuales reales (imágenes/video) de la
primera quincena de diciembre 2026 en diciembre-q1.html, con rutas
relativas a assets/ (ya copiadas/convertidas ahí).

La pieza del 9/12 (perro de la comunidad) todavía no tiene reel: en vez
de un video, muestra una nota de estado ("consiguiendo clips reales").
"""

import re

SRC = "diciembre-q1.html"
IMG = "assets/img"
VID = "assets/video"

with open(SRC, "r", encoding="utf-8") as f:
    html = f.read()

def wrap_img(path, alt=""):
    return f'<div class="post-img-wrap"><img src="{path}" alt="{alt}" loading="lazy"></div>'

def wrap_reel(video_path, poster_path, alt=""):
    return (
        f'<div class="reel-video-wrap">'
        f'<video src="{video_path}" poster="{poster_path}" controls playsinline '
        f'preload="metadata" style="width:100%;height:100%;object-fit:cover;display:block;"></video>'
        f'</div>'
    )

def wrap_carousel(paths):
    slides = "\n".join(
        f'    <div class="car-slide"><img src="{p}" alt="Slide {i+1}" loading="lazy"></div>'
        for i, p in enumerate(paths)
    )
    dots = "".join('<span class="car-dot"></span>' for _ in paths)
    return (
        f'<div class="car-wrap">'
        f'<div class="car-track">\n{slides}\n  </div>'
        f'<div class="car-indicators">{dots}</div>'
        f'</div>'
    )

def wrap_pending(note):
    return (
        f'<div class="reel-video-wrap" style="aspect-ratio:auto;min-height:120px;'
        f'display:flex;align-items:center;justify-content:center;background:var(--off-white);">'
        f'<div class="pending-note" style="border:none;background:none;">🎬 {note}</div>'
        f'</div>'
    )

def build_body(left_html, caption_text, left_label="Visual"):
    return f"""<div class="pieza-body">
        <div class="pcol">
          <div class="pcol-label">{left_label}</div>
          {left_html}
        </div>
        <div class="pcol">
          <div class="pcol-label">Caption</div>
          <div class="copy-block cc">{caption_text}</div>
        </div>
      </div>"""

def find_div_end(s, start):
    pos = s.index('>', start) + 1
    depth = 1
    while depth > 0 and pos < len(s):
        nxt_o = s.find('<div', pos)
        nxt_c = s.find('</div>', pos)
        if nxt_c == -1:
            break
        if nxt_o != -1 and nxt_o < nxt_c:
            depth += 1; pos = nxt_o + 4
        else:
            depth -= 1; pos = nxt_c + 6
    return pos

def extract_caption(body_html):
    m = re.search(r'<div class="copy-block cc">(.*?)</div>', body_html, re.DOTALL)
    return m.group(1).strip() if m else ""

def replace_body(s, marker, make_body):
    anchor = s.find(marker)
    if anchor == -1:
        print(f"  ⚠  No encontré: {marker}"); return s
    pb_start = s.find('<div class="pieza-body">', anchor)
    if pb_start == -1:
        print(f"  ⚠  No hay pieza-body: {marker}"); return s
    pb_end  = find_div_end(s, pb_start)
    caption = extract_caption(s[pb_start:pb_end])
    return s[:pb_start] + make_body(caption) + s[pb_end:]

PIECES = [
    ("2/12",  "post",     lambda: wrap_img(f"{IMG}/dic_02.jpg", "2 de diciembre")),
    ("3/12",  "reel",     lambda: wrap_reel(f"{VID}/terrier_chileno.mp4", f"{IMG}/dic_03_poster.jpg", "3 de diciembre")),
    ("4/12",  "carrusel", lambda: wrap_carousel([f"{IMG}/dic_04_1.jpg", f"{IMG}/dic_04_2.jpg", f"{IMG}/dic_04_3.jpg"])),
    ("6/12",  "post",     lambda: wrap_img(f"{IMG}/dic_06.jpg", "6 de diciembre")),
    ("7/12",  "post",     lambda: wrap_img(f"{IMG}/dic_07.jpg", "7 de diciembre")),
    ("9/12",  "pending",  lambda: wrap_pending("Consiguiendo clips reales — video pendiente")),
    ("11/12", "carrusel", lambda: wrap_carousel([f"{IMG}/dic_11_1.jpg", f"{IMG}/dic_11_2.jpg", f"{IMG}/dic_11_3.jpg"])),
    ("13/12", "post",     lambda: wrap_img(f"{IMG}/dic_13.jpg", "13 de diciembre")),
]

LABELS = {"post": "Visual", "reel": "Reel", "carrusel": "Carrusel — 3 slides", "pending": "Reel — pendiente"}

for date, kind, visual_fn in PIECES:
    print(f"{date} — {kind}")
    html = replace_body(html, f"<!-- {date} -->",
        lambda cap, v=visual_fn, l=LABELS[kind]: build_body(v(), cap, left_label=l))

with open(SRC, "w", encoding="utf-8") as f:
    f.write(html)

print(f"\n✓ {SRC} actualizado")
