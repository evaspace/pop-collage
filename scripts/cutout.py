#!/usr/bin/env python3
import argparse, math, os


def screen(g, cell):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    w, h = g.size
    big = Image.new("L", (w * 2, h * 2), 255)
    d = ImageDraw.Draw(big)
    a = np.asarray(g.filter(ImageFilter.GaussianBlur(cell / 3)), float) / 255
    c = math.cos(math.pi / 4)
    n = int(math.hypot(w, h) / cell) + 2
    for i in range(-n, n):
        for j in range(-n, n):
            x, y = (i - j) * c * cell + w / 2, (i + j) * c * cell + h / 2
            if 0 <= x < w and 0 <= y < h:
                r = cell * 1.44 * math.sqrt(1 - a[int(y), int(x)])
                if r > 1:
                    d.ellipse((2 * x - r, 2 * y - r, 2 * x + r, 2 * y + r), fill=0)
    return big.resize((w, h), Image.LANCZOS)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src")
    p.add_argument("out")
    p.add_argument("--crop", type=int, nargs=4, metavar=("L", "T", "R", "B"))
    p.add_argument("--trim", type=int, nargs=4, metavar=("L", "T", "R", "B"))
    p.add_argument("--width", type=int, default=1000)
    p.add_argument("--cell", type=int, default=7)
    p.add_argument("--mix", type=float, default=.55)
    p.add_argument("--ink", default="#0E1311")
    p.add_argument("--paper", default="#F6EEDF")
    p.add_argument("--edge", type=int, default=24)
    p.add_argument("--models", default=os.path.expanduser("~/.cache/rembg"))
    a = p.parse_args()
    os.environ["U2NET_HOME"] = a.models
    from PIL import Image, ImageChops, ImageFilter, ImageOps
    from rembg import new_session, remove
    src = ImageOps.exif_transpose(Image.open(a.src)).convert("L")
    if a.crop:
        src = src.crop(a.crop)
    src = ImageOps.autocontrast(src, cutoff=1).convert("RGB")
    im = remove(src, session=new_session("isnet-general-use"), post_process_mask=True)
    if a.trim:
        im = im.crop(a.trim)
    mask = im.split()[3].filter(ImageFilter.GaussianBlur(1)).point(lambda v: 255 if v > 110 else 0)
    mask = ImageChops.multiply(mask, mask.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(13)))
    if not mask.getbbox():
        raise SystemExit("no figure found: try another crop or photograph")
    gray = im.convert("L").point(lambda v: 255 * (v / 255) ** .75)
    s = a.width / (im.width + 2 * a.edge)
    size, pad = (round(im.width * s), round(im.height * s)), round(a.edge * s)
    w, h = size[0] + 2 * pad, size[1] + pad
    m = Image.new("L", (w, h), 0)
    m.paste(mask.resize(size, Image.LANCZOS), (pad, pad))
    g = Image.new("L", (w, h), 255)
    g.paste(gray.resize(size, Image.LANCZOS), (pad, pad))
    g = Image.blend(g, screen(g, a.cell), a.mix)
    edge = m.filter(ImageFilter.MaxFilter(2 * (pad // 2) + 1)).filter(ImageFilter.GaussianBlur(2))
    edge = edge.point(lambda v: max(0, min(255, (v - 100) * 6)))
    out = Image.new("RGBA", (w, h), a.paper)
    out.putalpha(edge)
    ph = ImageOps.colorize(g, a.ink, a.paper).convert("RGBA")
    ph.putalpha(m.filter(ImageFilter.GaussianBlur(.6)))
    out.alpha_composite(ph)
    out = out.crop(out.getbbox())
    out.save(a.out, quality=80)
    print(a.out, *out.size)


if __name__ == "__main__":
    main()
