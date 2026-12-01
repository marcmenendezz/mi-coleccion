# Recorta cada portada a un marco común 3:4 (600x800).
# Parámetros por juego: margen a quitar (fracciones top,right,bottom,left) y posición del recorte (fx, fy en 0..1).
import json, sys, os
from PIL import Image, ImageDraw
repo = sys.argv[1]; sheet_out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(repo, "tools", "_hoja.jpg")
R = 3/4
P = json.load(open(os.path.join(repo, "tools", "crop.json"), encoding="utf-8"))
d = json.load(open(os.path.join(repo, "games.json"), encoding="utf-8"))
os.makedirs(os.path.join(repo, "covers", "c"), exist_ok=True)
thumbs = []
for g in d:
    im = Image.open(os.path.join(repo, "covers", g["cover"])).convert("RGB")
    w, h = im.size
    p = P.get(g["id"], P.get("_" + g["platform"], {}))
    t, r, b, l = p.get("trim", [0, 0, 0, 0])
    box = [l * w, t * h, w - r * w, h - b * h]
    bw, bh = box[2] - box[0], box[3] - box[1]
    fx, fy = p.get("fx", .5), p.get("fy", .5)
    if bw / bh > R:   # demasiado ancha: recortar a lo ancho
        nw = bh * R; x0 = box[0] + (bw - nw) * fx; box = [x0, box[1], x0 + nw, box[3]]
    else:             # demasiado alta: recortar a lo alto
        nh = bw / R; y0 = box[1] + (bh - nh) * fy; box = [box[0], y0, box[2], y0 + nh]
    out = im.crop(tuple(round(v) for v in box)).resize((600, 800), Image.LANCZOS)
    out.save(os.path.join(repo, "covers", "c", g["id"] + ".jpg"), quality=86)
    g["thumb"] = "c/" + g["id"] + ".jpg"
    thumbs.append((g["id"], out))
open(os.path.join(repo, "games.json"), "w", encoding="utf-8").write("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in d) + "\n]\n")
cols = 8; tw, th = 150, 200
S = Image.new("RGB", (cols * (tw + 8) + 8, ((len(thumbs) + cols - 1) // cols) * (th + 24) + 8), (18, 18, 18)); D = ImageDraw.Draw(S)
for i, (gid, im) in enumerate(thumbs):
    x = 8 + (i % cols) * (tw + 8); y = 8 + (i // cols) * (th + 24)
    S.paste(im.resize((tw, th)), (x, y + 14)); D.text((x, y), gid[:24], fill=(230, 230, 230))
S.save(sheet_out, quality=88)
