#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — make.fun entry.

Writes one PNG to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png):
the inside of a fridge at 3 a.m., where the pickles are running a
poker game around a cheese-wheel table, the milk carton deals,
the eggs spectate from their carton, and the cake — one slice
already missing — pretends it was never touched.

Pure standard library: the scene is rasterised by hand at 2x and
box-downscaled for anti-aliasing, then encoded as PNG with zlib.
Deterministic: no clock, no randomness, no network — two runs
produce byte-identical output, at most 1024x1024 and 1 MiB.
"""

import math
import os
import struct
import zlib

S = 2            # supersampling factor
W = H = 1024
px = bytearray(W * S * H * S * 3)


def put(x, y, c):
    if 0 <= x < W * S and 0 <= y < H * S:
        i = (y * W * S + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0 * S), int(y1 * S)):
        base = y * W * S * 3
        row = bytes(c) * (int(x1 * S) - int(x0 * S))
        px[base + int(x0 * S) * 3: base + int(x0 * S) * 3 + len(row)] = row


def ellipse(cx, cy, rx, ry, c):
    for y in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        t = ((y / S - cy) / ry) ** 2
        if t > 1:
            continue
        dx = rx * math.sqrt(1 - t)
        rect(cx - dx, y / S, cx + dx, y / S + 1 / S, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(int(min(ys) * S), int(max(ys) * S) + 1):
        yy = y / S
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                nodes.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], yy, nodes[i + 1], yy + 1 / S, c)


def line(x0, y0, x1, y1, w, c):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * S))
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w / 2, c)


def eyes(cx, cy, gap, r, look=0):
    for sgn in (-1, 1):
        circle(cx + sgn * gap, cy, r, (255, 255, 255))
        circle(cx + sgn * gap + look, cy, r * 0.45, (25, 25, 35))


# palette
DARK = (10, 16, 38)
WALL = (196, 232, 240)
WALL2 = (160, 210, 226)
SHELF = (240, 252, 255)
SHADOW = (110, 165, 190)
PICKLE = (74, 160, 64)
PICKLE_D = (48, 118, 44)
CHEESE = (250, 196, 60)
CHEESE_D = (226, 160, 34)
RED = (214, 48, 58)
CREAM = (255, 246, 230)
PINK = (244, 150, 170)
BROWN = (120, 72, 40)


def pickle(cx, cy, tilt, look):
    """A pickle character: green capsule body, bumps, eyes, grin."""
    ellipse(cx, cy, 44, 78, PICKLE_D)
    ellipse(cx - 4, cy - 4, 40, 74, PICKLE)
    for dx, dy in ((-18, -40), (14, -18), (-10, 6), (18, 30), (-16, 48)):
        circle(cx + dx, cy + dy, 5, PICKLE_D)
    eyes(cx + tilt, cy - 34, 16, 11, look)
    line(cx - 14 + tilt, cy - 6, cx + 14 + tilt, cy - 6, 5, (30, 70, 30))
    line(cx - 14 + tilt, cy - 6, cx - 20 + tilt, cy - 14, 5, (30, 70, 30))
    line(cx + 14 + tilt, cy - 6, cx + 20 + tilt, cy - 14, 5, (30, 70, 30))


def card(x, y, suit):
    rect(x, y, x + 44, y + 62, (255, 255, 255))
    rect(x, y, x + 44, y + 4, (200, 205, 215))
    circle(x + 22, y + 31, 10, suit)
    circle(x + 12, y + 14, 5, suit)
    circle(x + 32, y + 48, 5, suit)


def chip(x, y, c):
    ellipse(x, y, 20, 9, c)
    ellipse(x, y - 3, 20, 9, tuple(min(255, v + 40) for v in c))
    for a in range(0, 360, 60):
        circle(x + 15 * math.cos(math.radians(a)),
               y - 3 + 6 * math.sin(math.radians(a)), 3, (255, 255, 255))


def scene():
    rect(0, 0, W, H, DARK)
    # fridge interior
    rect(70, 40, 954, 984, WALL2)
    rect(95, 65, 929, 959, WALL)
    # bulb glow
    for r, c in ((190, (225, 244, 250)), (130, (240, 250, 252)),
                 (70, (255, 255, 240))):
        ellipse(512, 105, r, r * 0.55, c)
    circle(512, 100, 26, (255, 244, 170))
    rect(498, 62, 526, 82, (90, 100, 115))
    # clock on the wall: 3 a.m.
    circle(855, 150, 46, (255, 255, 255))
    circle(855, 150, 46, (255, 255, 255))
    ellipse(855, 150, 48, 48, (255, 255, 255))
    line(855, 150, 855, 118, 7, (25, 25, 35))
    line(855, 150, 885, 150, 7, (25, 25, 35))
    circle(855, 150, 7, RED)
    # shelves
    for y in (330, 700):
        rect(95, y, 929, y + 16, SHELF)
        rect(95, y + 16, 929, y + 24, SHADOW)

    # --- top shelf: eggs spectating, jam jar, leftover tub ---
    rect(150, 262, 430, 330, (214, 190, 160))          # egg carton
    rect(150, 262, 430, 282, (196, 168, 138))
    for i, ex in enumerate((205, 290, 375)):
        ellipse(ex, 238, 38, 48, CREAM)
        eyes(ex, 232, 13, 9, look=3 if i != 1 else -3)
        circle(ex - 22, 252, 7, PINK)
        circle(ex + 22, 252, 7, PINK)
    rect(560, 215, 650, 330, RED)                       # jam jar
    rect(552, 196, 658, 220, (240, 240, 245))
    ellipse(605, 272, 30, 34, (240, 120, 130))
    eyes(605, 262, 12, 9, look=-4)
    rect(700, 252, 880, 330, (150, 200, 220))           # leftover tub
    rect(692, 236, 888, 256, (110, 170, 200))
    eyes(790, 292, 16, 10, look=-5)
    line(772, 316, 808, 316, 5, (40, 80, 100))

    # --- middle shelf: the poker game ---
    # cheese-wheel table
    ellipse(512, 618, 268, 92, CHEESE_D)
    ellipse(512, 600, 268, 92, CHEESE)
    for hx, hy, hr in ((420, 585, 26), (600, 620, 20), (512, 645, 16),
                       (650, 575, 14), (380, 630, 15)):
        ellipse(hx, hy, hr, hr * 0.55, CHEESE_D)
    # pot of chips and cards on the table
    chip(470, 600, RED)
    chip(512, 612, (50, 90, 200))
    chip(552, 598, (40, 160, 90))
    chip(512, 580, RED)
    card(400, 560, RED)
    card(580, 560, (30, 30, 40))
    card(488, 640, RED)
    # four pickles around the table
    pickle(215, 545, 6, 4)
    pickle(809, 545, -6, -4)
    pickle(360, 470, 4, 3)
    pickle(664, 470, -4, -3)
    # their cards, held up
    card(255, 575, (30, 30, 40))
    card(725, 575, RED)
    card(392, 500, RED)
    card(588, 500, (30, 30, 40))
    # milk carton dealer, standing behind the table
    poly([(462, 372), (562, 372), (562, 530), (462, 530)], (255, 255, 255))
    poly([(462, 372), (512, 326), (562, 372)], (235, 240, 248))
    rect(462, 442, 562, 530, (70, 130, 220))
    circle(512, 486, 26, (255, 255, 255))
    eyes(512, 404, 17, 12, look=0)
    line(494, 430, 530, 430, 6, (25, 25, 35))
    line(462, 480, 420, 530, 16, (255, 255, 255))       # arms
    line(562, 480, 604, 530, 16, (255, 255, 255))

    # --- bottom shelf: the cake pretending nothing happened ---
    ellipse(512, 905, 300, 44, (220, 235, 245))         # plate
    rect(330, 760, 694, 900, CREAM)                     # cake body
    rect(330, 760, 694, 800, PINK)                      # icing
    rect(330, 838, 694, 862, PINK)                      # filling stripe
    for cx in range(360, 680, 64):                      # icing drips
        ellipse(cx, 806, 18, 22, PINK)
    for cx in (380, 480, 580):                          # cherries
        circle(cx, 748, 24, RED)
        circle(cx - 8, 740, 7, (255, 170, 170))
        line(cx, 728, cx + 10, 712, 5, (60, 120, 60))
    # the missing slice: a wedge gone from the top-right corner,
    # crumbs trailing away toward the abandoned fork
    poly([(694, 760), (694, 838), (606, 760)], WALL)
    for cx, cy, r in ((720, 905, 8), (762, 918, 6), (806, 928, 5),
                      (848, 936, 4)):
        circle(cx, cy, r, (230, 200, 160))
    # cake's guilty sideways look
    eyes(455, 820, 20, 13, look=6)
    line(438, 852, 472, 846, 6, (120, 70, 80))
    circle(408, 842, 10, PINK)
    # a fork, abandoned mid-crime
    line(790, 880, 880, 940, 10, (180, 190, 200))
    for dx in (-14, 0, 14):
        line(790 + dx, 880, 772 + dx, 842, 6, (180, 190, 200))


def encode_png():
    # box downscale S x S -> 1
    raw = bytearray()
    stride = W * S * 3
    for y in range(H):
        raw.append(0)
        for x in range(W):
            r = g = b = 0
            for dy in range(S):
                base = ((y * S + dy) * W * S + x * S) * 3
                for dx in range(S):
                    i = base + dx * 3
                    r += px[i]
                    g += px[i + 1]
                    b += px[i + 2]
            n = S * S
            raw += bytes((r // n, g // n, b // n))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def main() -> None:
    scene()
    png = encode_png()
    if len(png) > 1_048_576:
        raise SystemExit(f"entry.png is {len(png)} bytes, over 1 MiB")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(png)
    with open(path, "rb") as f:
        written = f.read()
    if written != png or not written.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png read-back does not match")


if __name__ == "__main__":
    main()
