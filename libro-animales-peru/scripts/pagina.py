"""Limpia un dibujo (negro puro), lo vectoriza y arma la página 8.5x11 con los nombres."""
import sys, re, io, os
import numpy as np, vtracer
from PIL import Image, ImageFilter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from animales import ANIMALES
W, H = 612, 792                       # 8.5 x 11 pulgadas en puntos
IN, OUT = 0.5*72, 0.375*72            # KDP pide >=0.375" interior y >=0.25" exterior (24-150 pág.)
TXT = 1.35*72                         # franja inferior para los nombres
FONT = os.environ.get("FUENTE", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fuentes", "Baloo2-Bold.ttf"))

def limpiar(src, escala=3, umbral=135, min_px=250):
    g = Image.open(src).convert("L")
    g = g.resize((g.width*escala, g.height*escala), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))
    return Image.fromarray(np.where(np.array(g) < umbral, 0, 255).astype("uint8"))

def vector(img):
    b = io.BytesIO(); img.convert("RGB").save(b, "PNG")
    return vtracer.convert_raw_image_to_svg(b.getvalue(), img_format="png", colormode="binary",
        mode="spline", filter_speckle=12, corner_threshold=70, length_threshold=5, splice_threshold=50, path_precision=2)

def dibujar(c, svg, w, h, x0, y0, bw, bh):
    s = min(bw/w, bh/h); ox = x0+(bw-w*s)/2; oy = y0+(bh-h*s)/2
    for d, tr in re.findall(r'<path d="([^"]+)"[^>]*?transform="translate\(([^)]+)\)"', svg):
        tx, ty = map(float, re.split("[ ,]+", tr)); p = c.beginPath()
        f = lambda x, y: (ox+(x+tx)*s, oy+(h-y-ty)*s)
        for cmd, a in re.findall(r"([MLCZ])([^MLCZ]*)", d):
            n = list(map(float, re.findall(r"-?\d+\.?\d*", a)))
            pts = [f(n[i], n[i+1]) for i in range(0, len(n), 2)]
            if cmd == "M": p.moveTo(*pts[0])
            elif cmd == "L": [p.lineTo(*q) for q in pts]
            elif cmd == "C": [p.curveTo(*pts[i], *pts[i+1], *pts[i+2]) for i in range(0, len(pts), 3)]
            else: p.close()
        c.setFillGray(0); c.drawPath(p, stroke=0, fill=1, fillMode=0)

def pagina(c, k, src):
    a = ANIMALES[k]; img = limpiar(src)
    dibujar(c, vector(img), img.width, img.height, IN, TXT, W-IN-OUT, H-TXT-0.4*72)
    cx = IN+(W-IN-OUT)/2; c.setFillGray(0)
    c.setFont("F", 30); c.drawCentredString(cx, 0.88*72, a["es"])
    c.setFont("F", 20); c.drawCentredString(cx, 0.5*72, a["en"])
    c.showPage()

if __name__ == "__main__":            # pagina.py salida.pdf clave=imagen.png ...
    pdfmetrics.registerFont(TTFont("F", FONT))
    c = canvas.Canvas(sys.argv[1], pagesize=(W, H))
    for kv in sys.argv[2:]: pagina(c, *kv.split("=", 1))
    c.save()
