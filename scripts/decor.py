#!/usr/bin/env python3
import argparse, math, os


def svg(path, w, h, body):
    with open(path, "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>')


def dots(path, color, cell=26, n=30):
    out = []
    for y in range(n):
        for x in range(n):
            px, py = (x + (y % 2) / 2) * cell + cell / 2, y * cell * .87 + cell / 2
            r = cell * .56 * max(0, 1 - math.hypot(px, py) / (n * cell * .86)) ** .8
            if r > 1.1:
                out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r:.1f}"/>')
    svg(path, n * cell, n * cell, f'<g fill="{color}">{"".join(out)}</g>')


def rays(path, color, n=22):
    out = []
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + .5) / n
        out.append(f"M0 0L{1500 * math.cos(a):.0f} {1500 * math.sin(a):.0f}L{1500 * math.cos(b):.0f} {1500 * math.sin(b):.0f}Z")
    svg(path, 2000, 2000, f'<path transform="translate(1000 1000)" fill="{color}" d="{"".join(out)}"/>')


def burst(path, color, n=18, inner=.8):
    pts = []
    for i in range(2 * n):
        r, a = 240 if i % 2 == 0 else 240 * inner, math.pi * i / n
        pts.append(f"{250 + r * math.cos(a):.1f},{250 + r * math.sin(a):.1f}")
    svg(path, 500, 500, f'<polygon fill="{color}" points="{" ".join(pts)}"/>')


SHAPES = {"dots": dots, "rays": rays, "burst": burst}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("items", nargs="+", metavar="shape:name:#hex")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for item in a.items:
        shape, name, color = item.split(":")
        SHAPES[shape](os.path.join(a.out, f"{shape}-{name}.svg"), color)
