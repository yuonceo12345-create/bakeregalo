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

def limpiar(src, escala=3, umbral=135):
    g = Image.open(src).convert("L")
    g = g.resize((g.width*escala, g.height*escala), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))
    return Image.fromarray(np.where(np.array(g) < umbral, 0, 255).astype("uint8"))

def vector(img):
    b = io.BytesIO(); img.convert("RGB").save(b, "PNG")
    cfg = vtracer.Config.bw(); cfg.filter_speckle = 12; cfg.corner_threshold = 70; cfg.path_precision = 2
    return vtracer.convert_bytes(b.getvalue(), cfg)

def trazos(d):
    """Lee un path SVG (M L H V C S Z, absoluto o relativo) y da ops con puntos absolutos."""
    x = y = sx = sy = 0; ult = None; ops = []
    for cmd, a in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
        n = list(map(float, re.findall(r"-?(?:\d+\.?\d*|\.\d+)", a))); C = cmd.upper(); rel = cmd != C
        if C == "Z": ops.append(("Z", [])); x, y = sx, sy; ult = None; continue
        k = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4}[C]   # otro comando = error visible
        assert n and len(n) % k == 0, (cmd, len(n))
        for i in range(0, len(n), k):
            v = n[i:i+k]; bx, by = (x, y) if rel else (0, 0)
            if C == "H": p = [(v[0]+bx, y)]
            elif C == "V": p = [(x, v[0]+by)]
            else: p = [(v[j]+bx, v[j+1]+by) for j in range(0, k, 2)]
            if C == "S": p.insert(0, (2*x-ult[0], 2*y-ult[1]) if ult else (x, y))
            op = "C" if C in "CS" else ("M" if C == "M" and i == 0 else "L")
            ops.append((op, p)); ult = p[1] if op == "C" else None; x, y = p[-1]
            if op == "M": sx, sy = x, y
    return ops

def dibujar(c, svg, w, h, x0, y0, bw, bh, min_lado=45):
    s = min(bw/w, bh/h); ox = x0+(bw-w*s)/2; oy = y0+(bh-h*s)/2; total = 0
    for tag in re.findall(r"<path[^>]*>", svg):
        assert not re.search(r'fill="#[Ff]{3,6}"', tag), "trazo blanco inesperado"
        d = re.search(r' d="([^"]+)"', tag).group(1); t = re.search(r"translate\(([^)]+)\)", tag)
        tx, ty = map(float, re.split("[ ,]+", t.group(1))) if t else (0, 0)
        ops = trazos(d); xs = [q[0] for _, p in ops for q in p]; ys = [q[1] for _, p in ops for q in p]
        if max(max(xs)-min(xs), max(ys)-min(ys)) < min_lado: continue      # puntitos sueltos
        p = c.beginPath(); f = lambda q: (ox+(q[0]+tx)*s, oy+(h-q[1]-ty)*s)
        for op, pts in ops:
            pts = [f(q) for q in pts]
            if op == "M": p.moveTo(*pts[0])
            elif op == "L": p.lineTo(*pts[0])
            elif op == "C": p.curveTo(*pts[0], *pts[1], *pts[2])
            else: p.close()
        c.setFillGray(0); c.drawPath(p, stroke=0, fill=1, fillMode=0); total += 1
    assert total, "sin trazos"

def pagina(c, k, src):
    a = ANIMALES[k]; img = limpiar(src)
    dibujar(c, vector(img), img.width, img.height, IN, TXT, W-IN-OUT, H-TXT-0.4*72)
    cx = IN+(W-IN-OUT)/2; c.setFillGray(0)
    c.setFont("F", 30); c.drawCentredString(cx, 0.88*72, a["es"])
    c.setFont("F", 20); c.drawCentredString(cx, 0.5*72, a["en"])
    c.showPage()

if __name__ == "__main__":            # pagina.py salida.pdf clave=imagen.png ...
    pdfmetrics.registerFont(TTFont("F", FONT))
    c = canvas.Canvas(sys.argv[1], pagesize=(W, H), initialFontName="F")
    for kv in sys.argv[2:]: pagina(c, *kv.split("=", 1))
    c.save()
