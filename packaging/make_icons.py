"""Erzeugt die App-Symbole (iPad/iPhone-Home-Bildschirm, Favicon) aus einer
Vektor-ähnlichen Zeichnung. Aufruf:  python3 packaging/make_icons.py
Benötigt Pillow. Ausgabe: static/icons/*.png + favicon.ico"""
import colorsys
import math
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "static", "icons")
os.makedirs(OUT, exist_ok=True)

S = 1024  # Zeichnen in hoher Auflösung, danach verkleinern (glatte Kanten)


def rainbow(t):
    r, g, b = colorsys.hls_to_rgb(t, 0.58, 0.62)
    return (int(r * 255), int(g * 255), int(b * 255))


def draw_icon(size, safe=1.0):
    """safe < 1 verkleinert das Motiv (Maskable-Icon mit Sicherheitszone)."""
    img = Image.new("RGB", (S, S), (15, 20, 32))  # #0f1420, vollflächig, ohne Transparenz
    d = ImageDraw.Draw(img)
    # dezenter Verlauf: heller Kreis hinter dem Motiv
    glow = Image.new("RGB", (S, S), (15, 20, 32))
    gd = ImageDraw.Draw(glow)
    for i in range(60):
        rr = int(S * 0.62 * (1 - i / 60))
        c = (15 + i // 4, 20 + i // 3, 32 + i // 2)
        gd.ellipse([S / 2 - rr, S / 2 - rr, S / 2 + rr, S / 2 + rr], fill=c)
    img = glow
    d = ImageDraw.Draw(img)

    cx = cy = S / 2
    k = safe
    n = 6
    r1, r2 = S * 0.20 * k, S * 0.38 * k
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        col = rainbow(i / n * 0.92)
        x1, y1 = cx + math.cos(a) * r1, cy + math.sin(a) * r1
        # Hauptast (dicker) zum Zwischenknoten
        d.line([cx, cy, x1, y1], fill=col, width=int(S * 0.034 * k))
        # zwei Unteräste, gefächert
        for da in (-0.42, 0.42):
            x2, y2 = cx + math.cos(a + da * 0.9) * r2, cy + math.sin(a + da * 0.9) * r2
            d.line([x1, y1, x2, y2], fill=col, width=int(S * 0.018 * k))
            rr = S * 0.030 * k
            d.ellipse([x2 - rr, y2 - rr, x2 + rr, y2 + rr], fill=col)
        rr = S * 0.050 * k
        d.ellipse([x1 - rr, y1 - rr, x1 + rr, y1 + rr], fill=col)
    # Wurzelknoten (Broker) in Türkis mit hellem Ring
    rr = S * 0.105 * k
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(79, 209, 197), outline=(217, 255, 251), width=int(S * 0.012 * k))
    # Marker (amber), wandert auf einem Ast zum Broker
    a = -math.pi / 2 + 2 * math.pi / n
    mx, my = cx + math.cos(a) * r1 * 1.55, cy + math.sin(a) * r1 * 1.55
    rr = S * 0.028 * k
    d.ellipse([mx - rr * 1.9, my - rr * 1.9, mx + rr * 1.9, my + rr * 1.9], fill=(70, 55, 30))
    d.ellipse([mx - rr, my - rr, mx + rr, my + rr], fill=(246, 173, 85))
    return img.resize((size, size), Image.LANCZOS)


for name, size, safe in [
    ("apple-touch-icon.png", 180, 1.0),       # iPhone/iPad Standard
    ("apple-touch-icon-167.png", 167, 1.0),   # iPad Pro
    ("apple-touch-icon-152.png", 152, 1.0),   # iPad
    ("apple-touch-icon-120.png", 120, 1.0),   # iPhone
    ("icon-192.png", 192, 1.0),
    ("icon-512.png", 512, 1.0),
    ("icon-maskable-512.png", 512, 0.78),
    ("favicon-32.png", 32, 1.0),
]:
    draw_icon(size, safe).save(os.path.join(OUT, name), optimize=True)

draw_icon(48, 1.0).save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
print("Symbole erzeugt in", os.path.abspath(OUT))
