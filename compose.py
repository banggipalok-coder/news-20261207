#!/usr/bin/env python3
"""Compose entry.png: painted 3x3 collage (art/base.png) + crisp caption bars.
Labels are typeset, never AI-rendered, so no gibberish text can appear."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import textwrap, os

ROOT = os.path.dirname(os.path.abspath(__file__))
S = 2048
img = Image.open(os.path.join(ROOT, "art", "base.png")).convert("RGB").resize((S, S), Image.LANCZOS)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
CREAM = (246, 238, 220); GOLD = (232, 184, 92); NAVY = (10, 16, 32)

# panel bounds as fractions (measured on the generated grid)
cols = [(0.016, 0.331), (0.343, 0.656), (0.668, 0.984)]
rows = [(0.016, 0.331), (0.343, 0.656), (0.668, 0.984)]

stories = {  # (row, col): (kicker, headline)
    (0, 0): ("RIYADH · SAUDI ARABIA", "Houthi drone hits Faisaliah Tower"),
    (0, 1): ("STRAIT OF HORMUZ", "US F-16 downed by friendly fire"),
    (0, 2): ("ISRAEL · GAZA", "Eisenkot forms govt; Hamas chief killed"),
    (1, 0): ("ZAPORIZHZHIA · UKRAINE", "Strikes by nuclear plant kill 5"),
    (1, 2): ("DEEP SPACE · CHINA", "Tianwen-2 grabs asteroid sample"),
    (2, 0): ("PAPUA · INDONESIA", "Unrest leaves 62 dead"),
    (2, 1): ("ARKANSAS · USA", "Tornado tears through farm town"),
    (2, 2): ("MANCHESTER CITY", "Ruling lands on 114 breaches"),
}

overlay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(overlay)

def fit(text, path, size, max_w):
    while size > 20:
        f = ImageFont.truetype(path, size)
        if d.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return ImageFont.truetype(path, size)

for (r, c), (kicker, head) in stories.items():
    x0, x1 = int(cols[c][0] * S), int(cols[c][1] * S)
    y1 = int(rows[r][1] * S)
    bar_h = 176
    # gradient-ish bar: solid translucent navy + gold rule on top
    d.rectangle([x0 + 6, y1 - bar_h, x1 - 6, y1 - 6], fill=NAVY + (218,))
    d.rectangle([x0 + 6, y1 - bar_h, x1 - 6, y1 - bar_h + 5], fill=GOLD + (255,))
    pad = 26
    kf = fit(kicker, BOLD, 34, x1 - x0 - 2 * pad)
    d.text((x0 + pad, y1 - bar_h + 16), kicker, font=kf, fill=GOLD + (255,))
    # headline wrapped to <=2 lines, auto-fit
    for size in (54, 50, 46, 42, 38):
        hf = ImageFont.truetype(BOLD, size)
        words, lines, cur = head.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=hf) <= x1 - x0 - 2 * pad:
                cur = t
            else:
                lines.append(cur); cur = w
        lines.append(cur)
        if len(lines) <= 2:
            break
    assert len(lines) <= 2, (kicker, lines)
    ty = y1 - bar_h + 60
    for ln in lines[:2]:
        d.text((x0 + pad, ty), ln, font=hf, fill=CREAM + (255,))
        ty += size + 6

# centre masthead over the globe
cx0, cx1 = int(cols[1][0] * S), int(cols[1][1] * S)
cy0, cy1 = int(rows[1][0] * S), int(rows[1][1] * S)
cx = (cx0 + cx1) // 2
band_y0, band_y1 = cy0 + 400, cy1 - 40
d.rectangle([cx0 + 6, band_y0, cx1 - 6, band_y1], fill=NAVY + (205,))
d.rectangle([cx0 + 6, band_y0, cx1 - 6, band_y0 + 5], fill=GOLD + (255,))
def centred(text, y, font, fill):
    w = d.textlength(text, font=font)
    d.text((cx - w / 2, y), text, font=font, fill=fill)
centred("M O N D A Y", band_y0 + 18, ImageFont.truetype(BOLD, 38), GOLD + (255,))
centred("7 DEC 2026", band_y0 + 62, fit("7 DEC 2026", SERIF, 118, cx1 - cx0 - 60), CREAM + (255,))
centred("THE WORLD IN ONE DAY", band_y0 + 196, fit("THE WORLD IN ONE DAY", BOLD, 44, cx1 - cx0 - 60), GOLD + (255,))

out = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
out.save(os.path.join(ROOT, "entry.png"), optimize=True)
out.resize((320, 320), Image.LANCZOS).save(os.path.join(ROOT, "art", "thumb-320.png"))
print("entry.png", out.size)
