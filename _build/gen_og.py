# -*- coding: utf-8 -*-
"""OG image 1200x630 από την πραγματική φωτογραφία του ιατρού."""
from PIL import Image, ImageDraw, ImageFont
import pathlib, sys

BASE = pathlib.Path("/Users/apostolospollalis/Library/CloudStorage/GoogleDrive-apostolos@clinicbrain.gr/"
                    "Shared drives/BRAIN GROUP/CLINICBRAIN/CLIENTS FORM/"
                    "2026-08-13 · ΚΑΡΔΙΟΛΟΓΙΚΟ ΙΑΤΡΕΙΟ ΑΛΕΞΟΥΔΗ ΑΠΟΣΤΟΛΟΥ  · Καρδιολόγος")
SRC = BASE / "website/assets/img/iatros-alexoudis.jpg"
OUT = pathlib.Path(sys.argv[1])

W, H, PW = 1200, 630, 500
INK, BLUE = (12, 44, 72), (18, 82, 130)
RED, SOFT, MIST, DIM = (217, 43, 63), (124, 195, 239), (219, 233, 246), (150, 180, 208)

F = "/System/Library/Fonts/Supplemental/"
f_eyebrow = ImageFont.truetype(F + "Arial Bold.ttf", 21)
f_name    = ImageFont.truetype(F + "Arial Bold.ttf", 56)
f_body    = ImageFont.truetype(F + "Arial.ttf", 25)
f_foot    = ImageFont.truetype(F + "Arial Bold.ttf", 24)

def bgcol(x):
    t = x / W
    return tuple(int(INK[i] + (BLUE[i] - INK[i]) * t) for i in range(3))

bg = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(bg)
for x in range(W):
    d.line([(x, 0), (x, H)], fill=bgcol(x))

# φωτογραφία ιατρού (κάδρο στον δεξιό — τον ιατρό — της αρχικής λήψης)
bg.paste(Image.open(SRC).convert("RGB").crop((404, 20, 960, 720)).resize((PW, H), Image.LANCZOS), (0, 0))

# ήπιο σβήσιμο της δεξιάς άκρης ώστε να δένει με το φόντο
fade = 70
for i in range(fade):
    x, a, b = PW - fade + i, i / fade, bgcol(PW - fade + i)
    for y in range(H):
        p = bg.getpixel((x, y))
        bg.putpixel((x, y), tuple(int(p[k] * (1 - a) + b[k] * a) for k in range(3)))

d = ImageDraw.Draw(bg)
d.rectangle([PW - 4, 0, PW - 1, H], fill=RED)
d.rectangle([0, H - 8, W, H], fill=RED)

def tracked(xy, text, font, fill, track=0.0):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track

X = PW + 62
tracked((X, 96), "ΚΑΡΔΙΟΛΟΓΟΣ · ΟΡΕΣΤΙΑΔΑ ΕΒΡΟΥ", f_eyebrow, SOFT, track=2.2)
d.text((X, 150), "Δρ. Απόστολος", font=f_name, fill=(255, 255, 255))
d.text((X, 214), "Αλεξούδης",     font=f_name, fill=(255, 255, 255))
d.rectangle([X, 304, X + 92, 309], fill=RED)
for i, ln in enumerate(["Υπερηχοκαρδιογράφημα (triplex), Holter",
                        "ρυθμού & πίεσης, δοκιμασία κοπώσεως,",
                        "κατ' οίκον επισκέψεις."]):
    d.text((X, 342 + i * 38), ln, font=f_body, fill=MIST)
d.text((X, 490), "kardiologos-orestiada.gr", font=f_foot, fill=SOFT)
d.text((X, 526), "Βασ. Κωνσταντίνου 12 · 2552022998", font=f_foot, fill=DIM)

OUT.parent.mkdir(parents=True, exist_ok=True)
bg.save(OUT, "JPEG", quality=88, optimize=True, progressive=True)
print(OUT.name, bg.size, OUT.stat().st_size, "bytes")
