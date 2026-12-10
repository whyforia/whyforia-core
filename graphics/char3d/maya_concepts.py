"""Maya, 4 concept variants for a 3D model (front view, A-pose, plain background, soft volume shading).
These are drawn from code (free) and can be fed to an image-to-3D model later. Output: concepts/*.png + sheet."""
import cairo, math, os

OUT = os.path.join(os.path.dirname(__file__), "concepts")
os.makedirs(OUT, exist_ok=True)
INK = (0.106, 0.102, 0.18)


def hx(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


SKIN, SKIN_D, SKIN_L = hx("B07A55"), hx("8A5A3C"), hx("D3A07C")
HAIR, HAIR_D, HAIR_L = hx("7A4528"), hx("55301B"), hx("A0603A")
TOP, TOP_D, TOP_L = hx("F4A52D"), hx("C97E12"), hx("FFCF73")
PANTS, PANTS_D, PANTS_L = hx("4B3F72"), hx("332A52"), hx("6E62A0")
SHOE = hx("2A2540")


def shade(ctx, x0, y0, x1, y1, base, dark, light):
    """Soft 'lit from upper left' fill: radial highlight towards the light, darker away from it."""
    g = cairo.RadialGradient(x0 + (x1 - x0) * 0.32, y0 + (y1 - y0) * 0.28, 0, x0 + (x1 - x0) * 0.5, y0 + (y1 - y0) * 0.5,
                             max(x1 - x0, y1 - y0) * 0.75)
    g.add_color_stop_rgb(0.0, *light); g.add_color_stop_rgb(0.45, *base); g.add_color_stop_rgb(1.0, *dark)
    ctx.set_source(g)


def blob(ctx, cx, cy, rx, ry, cols, lw=6, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(rx, ry)
    ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    shade(ctx, cx - rx, cy - ry, cx + rx, cy + ry, *cols); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()


def rr(ctx, x, y, w, h, r, cols, lw=6):
    r = min(r, w / 2, h / 2)
    ctx.new_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    shade(ctx, x, y, x + w, y + h, *cols); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()


def limb(ctx, x0, y0, x1, y1, w, cols, lw=6):
    """Capsule from (x0,y0) to (x1,y1)."""
    ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(ang)
    ctx.new_path(); ctx.arc(0, 0, w / 2, math.pi / 2, 1.5 * math.pi); ctx.arc(L, 0, w / 2, -math.pi / 2, math.pi / 2); ctx.close_path()
    ctx.restore()
    shade(ctx, min(x0, x1) - w, min(y0, y1) - w, max(x0, x1) + w, max(y0, y1) + w, *cols)
    ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()


def face(ctx, cx, cy, s, eye=1.0):
    for sx in (-1, 1):
        ctx.save(); ctx.translate(cx + sx * 34 * s, cy); ctx.scale(15 * s * eye, 21 * s * eye)
        ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4 * s); ctx.stroke()
        ctx.new_path(); ctx.arc(cx + sx * 34 * s + 2 * s, cy + 3 * s, 8 * s * eye, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.new_path(); ctx.arc(cx + sx * 34 * s - 1 * s, cy - 2 * s, 3 * s * eye, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.new_path(); ctx.move_to(cx + sx * 20 * s, cy - 32 * s); ctx.curve_to(cx + sx * 30 * s, cy - 38 * s, cx + sx * 42 * s, cy - 38 * s, cx + sx * 50 * s, cy - 31 * s)
        ctx.set_source_rgb(*HAIR_D); ctx.set_line_width(6 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.move_to(cx - 20 * s, cy + 38 * s); ctx.curve_to(cx - 8 * s, cy + 52 * s, cx + 8 * s, cy + 52 * s, cx + 20 * s, cy + 38 * s)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5 * s); ctx.stroke()
    for sx in (-1, 1):
        ctx.new_path(); ctx.arc(cx + sx * 52 * s, cy + 28 * s, 10 * s, 0, 2 * math.pi); ctx.set_source_rgba(0.95, 0.45, 0.4, 0.35); ctx.fill()


def hair_front(ctx, cx, cy, R, s):
    # cap over the top + side bangs; ponytail peeking out to her left (viewer's right)
    blob(ctx, cx + R * 0.95, cy + R * 0.25, R * 0.32, R * 0.62, (HAIR, HAIR_D, HAIR_L), 6 * s, rot=-0.35)
    ctx.new_path(); ctx.arc(cx, cy, R * 1.04, math.pi * 1.02, math.pi * 1.98)
    ctx.curve_to(cx + R * 0.95, cy - R * 0.05, cx + R * 0.55, cy - R * 0.45, cx + R * 0.05, cy - R * 0.42)
    ctx.curve_to(cx - R * 0.45, cy - R * 0.40, cx - R * 0.95, cy - R * 0.1, cx - R * 1.03, cy + R * 0.02)
    ctx.close_path(); shade(ctx, cx - R, cy - R, cx + R, cy, HAIR, HAIR_D, HAIR_L); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6 * s); ctx.stroke()


def variant(name, title, head_r, head_y, body, legs, arm_w, hand_r, foot, s=1.0, eye=1.0):
    W = H = 1024
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    ctx.set_source_rgb(0.93, 0.93, 0.95); ctx.paint()
    ctx.new_path(); ctx.save(); ctx.translate(512, 960); ctx.scale(260, 30); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.10); ctx.fill()
    bx, by, bw, bh, br = body
    lx, ly, lw_, lh = legs
    # legs + shoes
    for sx in (-1, 1):
        rr(ctx, 512 + sx * lx - lw_ / 2, ly, lw_, lh, lw_ / 2, (PANTS, PANTS_D, PANTS_L), 6 * s)
        blob(ctx, 512 + sx * (lx + 6), ly + lh + foot[1] * 0.25, foot[0], foot[1], (SHOE, (0.08, 0.07, 0.12), (0.35, 0.33, 0.5)), 6 * s)
    # arms in A-pose (about 35 degrees from the body: easier to rig)
    for sx in (-1, 1):
        x0, y0 = 512 + sx * (bw / 2 - arm_w * 0.4), by + arm_w * 0.7
        L = bh * 0.78; a = math.radians(35)
        x1, y1 = x0 + sx * L * math.sin(a), y0 + L * math.cos(a)
        limb(ctx, x0, y0, x1, y1, arm_w, (TOP, TOP_D, TOP_L), 6 * s)
        blob(ctx, x1 + sx * 2, y1 + hand_r * 0.3, hand_r, hand_r, (SKIN, SKIN_D, SKIN_L), 6 * s)
    rr(ctx, 512 - bw / 2, by, bw, bh, br, (TOP, TOP_D, TOP_L), 6 * s)
    # neck + head
    rr(ctx, 512 - 18 * s, by - 24 * s, 36 * s, 34 * s, 10 * s, (SKIN, SKIN_D, SKIN_L), 5 * s)
    blob(ctx, 512, head_y, head_r, head_r * 1.02, (SKIN, SKIN_D, SKIN_L), 6 * s)
    hair_front(ctx, 512, head_y, head_r, s)
    face(ctx, 512, head_y + head_r * 0.18, head_r / 140 * s * 1.15, eye)
    ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(40)
    ctx.set_source_rgb(*INK); ctx.move_to(40, 70); ctx.show_text(title)
    surf.write_to_png(os.path.join(OUT, f"maya_{name}.png"))
    return surf


V = [
    ("A_bean", "A  Bean (Kurzgesagt-like)", 150, 330, (512 - 0, 470, 230, 300, 110), (55, 760, 70, 150), 60, 34, (52, 28)),
    ("B_toy", "B  Vinyl toy (big head)", 210, 300, (0, 520, 260, 250, 90), (60, 760, 84, 140), 66, 40, (60, 32)),
    ("C_classic", "C  Our 2D look, in volume", 120, 250, (0, 380, 190, 330, 60), (45, 700, 56, 210), 44, 28, (46, 24)),
    ("D_clay", "D  Soft clay (taller)", 105, 215, (0, 330, 210, 330, 80), (52, 650, 64, 250), 50, 30, (50, 26)),
]
surfs = [variant(n, t, hr, hy, b, l, aw, hrr, ft) for n, t, hr, hy, b, l, aw, hrr, ft in V]
sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 2048, 2048); c = cairo.Context(sheet)
for i, s_ in enumerate(surfs):
    c.save(); c.translate((i % 2) * 1024, (i // 2) * 1024); c.set_source_surface(s_); c.paint(); c.restore()
sheet.write_to_png(os.path.join(OUT, "maya_concepts_sheet.png"))
print("ok")
