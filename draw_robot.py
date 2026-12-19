"""Friendly robot baking bread, drawn in code with PIL.

Scene: a smiling round robot in a chef hat and apron, holding a tray
with a golden loaf, in a warm kitchen with a window and hanging lamp.
"""
import math

from PIL import Image, ImageDraw

W = H = 1024
SS = 2  # supersample factor for smooth edges


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(draw, top, bottom, y0=0, y1=H * SS):
    for y in range(y0, y1):
        t = (y - y0) / max(1, (y1 - y0))
        draw.line([(0, y), (W * SS, y)], fill=lerp(top, bottom, t))


def ellipse(draw, box, **kw):
    draw.ellipse([c * SS for c in box], **kw)


def rounded(draw, box, radius, **kw):
    draw.rounded_rectangle([c * SS for c in box], radius=radius * SS, **kw)


def line(draw, pts, fill, width):
    draw.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=width * SS, joint="curve")


def polygon(draw, pts, **kw):
    draw.polygon([(x * SS, y * SS) for x, y in pts], **kw)


def draw_kitchen(draw):
    vertical_gradient(draw, (255, 226, 178), (255, 199, 140), 0, 760 * SS)
    vertical_gradient(draw, (196, 132, 84), (160, 100, 60), 760 * SS, H * SS)
    for i in range(6):
        y = 790 + i * 42
        line(draw, [(0, y), (W, y - 18)], (140, 88, 52), 3)
    rounded(draw, (90, 90, 390, 420), 24, fill=(255, 250, 238), outline=(150, 96, 58), width=10 * SS)
    rounded(draw, (112, 112, 368, 398), 16, fill=(168, 220, 245))
    ellipse(draw, (140, 140, 230, 230), fill=(255, 214, 90))
    for cx, cy, s in [(270, 180, 1.0), (200, 300, 0.8), (320, 320, 0.7)]:
        ellipse(draw, (cx - 55 * s, cy - 22 * s, cx + 55 * s, cy + 22 * s), fill=(255, 255, 255))
        ellipse(draw, (cx - 30 * s, cy - 38 * s, cx + 30 * s, cy + 10 * s), fill=(255, 255, 255))
    line(draw, [(240, 112), (240, 398)], (255, 250, 238), 12)
    line(draw, [(112, 255), (368, 255)], (255, 250, 238), 12)
    polygon(draw, [(112, 398), (200, 320), (300, 398)], fill=(140, 205, 140))
    polygon(draw, [(240, 398), (320, 335), (368, 398)], fill=(110, 190, 120))
    rounded(draw, (650, 210, 950, 232), 8, fill=(150, 96, 58))
    jar_colors = [(232, 120, 90), (120, 190, 160), (240, 190, 90), (170, 150, 220)]
    for i, color in enumerate(jar_colors):
        x = 680 + i * 68
        rounded(draw, (x, 150, x + 48, 212), 10, fill=color, outline=(120, 76, 44), width=3 * SS)
        rounded(draw, (x + 4, 138, x + 44, 154), 6, fill=(120, 76, 44))
    line(draw, [(800, 0), (800, 90)], (90, 60, 40), 6)
    polygon(draw, [(730, 160), (870, 160), (830, 88), (770, 88)], fill=(232, 96, 76))
    ellipse(draw, (772, 150, 828, 196), fill=(255, 226, 140))
    flag_colors = [(232, 120, 90), (255, 205, 90), (120, 200, 170), (140, 180, 240), (240, 160, 200)]
    pts = []
    for i in range(21):
        x = 430 + i * 28
        y = 70 + 34 * math.sin(i / 20 * math.pi)
        pts.append((x, y))
    line(draw, pts, (150, 96, 58), 4)
    for i in range(9):
        x = 470 + i * 56
        y = 70 + 34 * math.sin((x - 430) / 560 * math.pi)
        polygon(draw, [(x, y), (x + 40, y + 4), (x + 20, y + 52)], fill=flag_colors[i % len(flag_colors)])


def draw_robot(draw):
    cx = 512
    metal = (196, 214, 226)
    metal_dark = (140, 165, 185)
    accent = (64, 160, 200)
    ellipse(draw, (cx - 230, 930, cx + 230, 985), fill=(150, 92, 54))
    rounded(draw, (cx - 120, 830, cx - 40, 930), 30, fill=metal_dark)
    rounded(draw, (cx + 40, 830, cx + 120, 930), 30, fill=metal_dark)
    rounded(draw, (cx - 150, 918, cx - 20, 962), 20, fill=accent)
    rounded(draw, (cx + 20, 918, cx + 150, 962), 20, fill=accent)
    rounded(draw, (cx - 185, 540, cx + 185, 860), 90, fill=metal, outline=metal_dark, width=6 * SS)
    polygon(draw, [(cx - 130, 600), (cx + 130, 600), (cx + 160, 845), (cx - 160, 845)], fill=(255, 250, 242))
    line(draw, [(cx - 130, 600), (cx - 80, 545)], (232, 96, 76), 12)
    line(draw, [(cx + 130, 600), (cx + 80, 545)], (232, 96, 76), 12)
    rounded(draw, (cx - 70, 730, cx + 70, 810), 16, outline=(232, 150, 130), width=5 * SS)
    hx, hy = cx, 665
    ellipse(draw, (hx - 34, hy - 26, hx, hy + 8), fill=(232, 96, 110))
    ellipse(draw, (hx, hy - 26, hx + 34, hy + 8), fill=(232, 96, 110))
    polygon(draw, [(hx - 32, hy - 2), (hx + 32, hy - 2), (hx, hy + 40)], fill=(232, 96, 110))
    rounded(draw, (cx - 45, 505, cx + 45, 555), 14, fill=metal_dark)
    ellipse(draw, (cx - 215, 400, cx - 160, 455), fill=accent)
    ellipse(draw, (cx + 160, 400, cx + 215, 455), fill=accent)
    rounded(draw, (cx - 175, 300, cx + 175, 530), 95, fill=metal, outline=metal_dark, width=6 * SS)
    rounded(draw, (cx - 140, 345, cx + 140, 495), 70, fill=(38, 54, 72))
    for ex in (cx - 72, cx + 72):
        draw.arc([(ex - 34) * SS, 390 * SS, (ex + 34) * SS, 448 * SS], start=200, end=340,
                 fill=(120, 230, 255), width=11 * SS)
    draw.arc([(cx - 48) * SS, 420 * SS, (cx + 48) * SS, 492 * SS], start=25, end=155,
             fill=(120, 230, 255), width=11 * SS)
    ellipse(draw, (cx - 128, 442, cx - 88, 468), fill=(255, 150, 160))
    ellipse(draw, (cx + 88, 442, cx + 128, 468), fill=(255, 150, 160))
    rounded(draw, (cx - 120, 268, cx + 120, 330), 26, fill=(255, 255, 255), outline=(215, 220, 228), width=4 * SS)
    ellipse(draw, (cx - 150, 180, cx - 20, 290), fill=(255, 255, 255), outline=(215, 220, 228), width=4 * SS)
    ellipse(draw, (cx + 20, 180, cx + 150, 290), fill=(255, 255, 255), outline=(215, 220, 228), width=4 * SS)
    ellipse(draw, (cx - 85, 140, cx + 85, 285), fill=(255, 255, 255), outline=(215, 220, 228), width=4 * SS)
    line(draw, [(cx - 175, 620), (cx - 265, 720), (cx - 215, 775)], metal_dark, 52)
    line(draw, [(cx + 175, 620), (cx + 265, 720), (cx + 215, 775)], metal_dark, 52)
    ellipse(draw, (cx - 258, 735, cx - 178, 815), fill=(232, 120, 90))
    ellipse(draw, (cx + 178, 735, cx + 258, 815), fill=(232, 120, 90))
    for mx in (cx - 218, cx + 218):
        for i in range(3):
            line(draw, [(mx - 26, 758 + i * 16), (mx + 26, 758 + i * 16)], (255, 205, 170), 5)


def draw_bread(draw):
    cx = 512
    rounded(draw, (cx - 235, 768, cx + 235, 800), 14, fill=(120, 130, 145), outline=(90, 100, 115), width=4 * SS)
    rounded(draw, (cx - 215, 758, cx + 215, 776), 9, fill=(170, 180, 195))
    ellipse(draw, (cx - 165, 640, cx + 165, 785), fill=(222, 158, 82))
    ellipse(draw, (cx - 165, 640, cx + 165, 770), fill=(238, 180, 102))
    ellipse(draw, (cx - 120, 652, cx + 60, 715), fill=(250, 205, 135))
    for dx in (-95, -32, 32, 95):
        x = cx + dx
        y = 672 + abs(dx) // 6
        line(draw, [(x - 26, y + 16), (x + 26, y - 12)], (196, 124, 58), 13)
        line(draw, [(x - 22, y + 12), (x + 22, y - 10)], (255, 232, 190), 7)
    for dx, phase in [(-80, 0.0), (0, 1.4), (80, 2.8)]:
        pts = []
        for i in range(25):
            t = i / 24
            x = cx + dx + 20 * math.sin(phase + t * 5.2)
            y = 625 - t * 105
            pts.append((x, y))
        line(draw, pts, (255, 252, 246), 11)
    for sx, sy, s in [(cx - 215, 640, 16), (cx + 220, 615, 20), (cx + 185, 705, 13), (cx - 195, 720, 12)]:
        polygon(draw, [(sx, sy - s), (sx + s * 0.32, sy - s * 0.32), (sx + s, sy),
                       (sx + s * 0.32, sy + s * 0.32), (sx, sy + s),
                       (sx - s * 0.32, sy + s * 0.32), (sx - s, sy),
                       (sx - s * 0.32, sy - s * 0.32)], fill=(255, 214, 90))


def render():
    img = Image.new("RGB", (W * SS, H * SS), (255, 226, 178))
    draw = ImageDraw.Draw(img)
    draw_kitchen(draw)
    draw_robot(draw)
    draw_bread(draw)
    return img.resize((W, H), Image.LANCZOS)
