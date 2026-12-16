#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_diciembre_q2.py — inyecta los visuales reales (imágenes/video) de la
segunda quincena de diciembre 2026 en diciembre-q2.html.

El 30/12 (reel "Perros reales, versión verano") todavía no tiene video
final: muestra la portada con una nota de estado.
"""

import re

SRC = "diciembre-q2.html"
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

def wrap_pending(poster_path, note, alt=""):
    return (
        f'<div class="reel-video-wrap">'
        f'<img src="{poster_path}" alt="{alt}" loading="lazy" '
        f'style="width:100%;height:100%;object-fit:cover;display:block;">'
        f'<div class="reel-note">🎬 {note}</div>'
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
    ("16/12", "reel",     lambda: wrap_reel(f"{VID}/fiestas_locales.mp4", f"{IMG}/dic2_16.jpg", "16 de diciembre")),
    ("18/12", "carrusel", lambda: wrap_carousel([f"{IMG}/dic2_18_1.jpg", f"{IMG}/dic2_18_2.jpg", f"{IMG}/dic2_18_3.jpg"])),
    ("20/12", "carrusel", lambda: wrap_carousel([f"{IMG}/dic2_20_1.jpg", f"{IMG}/dic2_20_2.jpg", f"{IMG}/dic2_20_3.jpg", f"{IMG}/dic2_20_4.jpg"])),
    ("23/12", "post",     lambda: wrap_img(f"{IMG}/dic2_23.jpg", "23 de diciembre")),
    ("24/12", "pending",  lambda: wrap_pending(f"{IMG}/dic2_24.jpg", "Video pendiente de grabación", "24 de diciembre")),
    ("29/12", "post",     lambda: wrap_img(f"{IMG}/dic2_29.jpg", "29 de diciembre")),
    ("30/12", "pending",  lambda: wrap_pending(f"{IMG}/dic2_30_poster.jpg", "Video pendiente de grabación", "30 de diciembre")),
    ("31/12", "post",     lambda: wrap_img(f"{IMG}/dic2_31.jpg", "31 de diciembre")),
]

LABELS = {"post": "Visual", "reel": "Reel", "carrusel": "Carrusel", "pending": "Reel — pendiente"}

for date, kind, visual_fn in PIECES:
    print(f"{date} — {kind}")
    html = replace_body(html, f"<!-- {date} -->",
        lambda cap, v=visual_fn, l=LABELS[kind]: build_body(v(), cap, left_label=l))

with open(SRC, "w", encoding="utf-8") as f:
    f.write(html)

print(f"\n✓ {SRC} actualizado")
