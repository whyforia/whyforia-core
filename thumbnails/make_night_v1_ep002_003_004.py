"""Night thumbnails for the "WORD | An Animated Short Film" titles proposed on 25 Dec 2026 for ep. 002, 003, 004.
Research (25 Dec, YouTube): the format winners (DISCIPLINE 7.8M "DAY 1.", LUST VS LOVE 2.9M "1,000 OR 1?",
DOPAMINE 709k "DOPAMINE.", 1 MINUTE 1.5M no text) = night, one light source on a big simple face, one story
object, at most 1-3 white words in a thick black outline that add tension instead of repeating the title.
  ep002 "THREE METRES"      Dan and Maya in the café at night, three metres apart, each glancing at the other.  "JUST SAY HI."
  ep003 "112 APPLICATIONS"  Zoe at 11:43 PM, crying in front of the laptop full of rejections.                    "NOBODY READ IT."
  ep004 "NOT YET"           Maya alone in the doorway of the empty nursery, the cot in the moonlight.          "WHEN?"
"""
import os, sys, math, random
sys.path.insert(0, "/home/claude/whyforia-ep007/thumbnails")
import make_ep007_v3_night as N
import cairo
import people08 as P
from face08 import INK, hx, fs, stroke
from engine import text

W, H = N.W, N.H
TAU = 2 * math.pi
WARM = (1.0, 0.78, 0.45)
COOL = (0.55, 0.8, 1.0)
RED = hx("FF2E4D")


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    return s, cairo.Context(s)


def window_city(c, x, y, w, h, seed=3):
    N.rrect(c, x, y, w, h, 10); fs(c, hx("1B2350"), 8)
    c.save(); N.rrect(c, x, y, w, h, 10); c.clip()
    r = random.Random(seed)
    bx = x + 10
    while bx < x + w:
        bw, bh = r.randint(60, 110), r.randint(int(h * 0.3), int(h * 0.8))
        c.new_path(); c.rectangle(bx, y + h - bh, bw, bh); c.set_source_rgb(*hx("0B1030")); c.fill()
        for wy in range(int(y + h - bh + 18), int(y + h - 10), 34):
            for wx in range(int(bx + 10), int(bx + bw - 14), 26):
                if r.random() < 0.55:
                    c.new_path(); c.rectangle(wx, wy, 11, 14); c.set_source_rgba(*hx("FFD27A"), 0.55); c.fill()
        bx += bw + r.randint(6, 20)
    c.restore()
    N.rrect(c, x, y, w, h, 10); stroke(c, 8)


def pendant(c, x, y, r=60):
    c.new_path(); c.move_to(x, 0); c.line_to(x, y - r * 0.6); stroke(c, 5)
    N.light_pool(c, x, y + 160, 420, col=WARM, a=0.30)
    c.new_path(); c.move_to(x - r, y + r * 0.4); c.curve_to(x - r, y - r * 0.8, x + r, y - r * 0.8, x + r, y + r * 0.4)
    c.close_path(); fs(c, hx("2D3B2E"), 6)
    c.new_path(); c.arc(x, y + r * 0.42, r * 0.4, 0, math.pi); c.set_source_rgb(*hx("FFE7A8")); c.fill()


def headphones(c, x, y, s):
    """Over-ear headphones on a bust drawn with N.bust(x, y, s)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(0, -10, 128, math.pi * 1.05, math.pi * 1.95); stroke(c, 18)
    c.new_path(); c.arc(0, -10, 128, math.pi * 1.05, math.pi * 1.95); stroke(c, 9, hx("E8E8F0"))
    for sx in (-1, 1):
        N.rrect(c, sx * 116 - 20, -20, 40, 74, 18); fs(c, hx("E8E8F0"), 6)
    c.restore()


def hand_shape(c, x, y, k, skin, flip=1):
    """A hand seen from the back, fingers pointing up, the thumb towards the body centre."""
    c.save(); c.translate(x, y); c.scale(k * flip, k)
    for i, (dx, h) in enumerate(((-30, 62), (-10, 72), (10, 70), (30, 58))):
        N.rrect(c, dx - 10, -h, 20, h + 10, 10); fs(c, skin, 4)
    N.rrect(c, -42, -14, 84, 70, 26); fs(c, skin, 5)
    c.save(); c.translate(44, 20); c.rotate(-0.7); N.rrect(c, -10, -46, 20, 52, 10); fs(c, skin, 4); c.restore()
    c.restore()


def tbust(c, key, x, y, sc, tilt=0.0, **kw):
    c.save(); c.translate(x, y); c.rotate(tilt); N.bust(c, key, 0, 0, sc, **kw); c.restore()


# ---------------------------------------------------------------------------------------------------- ep002
def ep002():
    s, c = surface()
    N.night(c, "172042", "080A18")
    window_city(c, 90, 90, 1740, 560, seed=11)
    # rain streaks on the glass
    r = random.Random(4)
    c.save(); N.rrect(c, 90, 90, 1740, 560, 10); c.clip()
    for _ in range(90):
        x0, y0 = r.uniform(90, 1830), r.uniform(90, 650)
        c.new_path(); c.move_to(x0, y0); c.line_to(x0 - 6, y0 + r.uniform(18, 40)); stroke(c, 2, hx("9DB4FF"), 0.35)
    c.restore()
    c.new_path(); c.move_to(960, 90); c.line_to(960, 650); stroke(c, 10)      # window bar between them
    # Dan (left) glances right at her, Maya (right, headphones) glances left at him
    tbust(c, "dan24", 460, 600, 2.05, tilt=0.09, mood="worried", look=(1.6, 0.1))
    N.GLOW = (1.0, 0.85, 0.6)
    tbust(c, "maya24", 1460, 600, 2.05, tilt=-0.09, mood="smile", look=(-1.6, 0.1))
    N.GLOW = COOL
    c.save(); c.translate(1460, 600); c.rotate(-0.09); headphones(c, 0, 0, 2.05); c.restore()
    N.rrect(c, 230, 860, 460, 240, 14); fs(c, hx("2A2E3E"), 8)                 # his laptop lid, back to us
    N.light_pool(c, 460, 800, 340, col=COOL, a=0.35)
    c.new_path(); c.arc(460, 960, 30, 0, TAU); fs(c, hx("FFD23F"), 5)          # the band sticker (d11)
    N.ink_text(c, "JUST SAY HI.", 960, 250, 250, (1, 1, 1), ink=14, align="center")
    return s


# ---------------------------------------------------------------------------------------------------- ep003
def inbox(c, x, y, w, h):
    N.light_pool(c, x + w / 2, y + h / 2, 700, col=COOL, a=0.35)
    N.rrect(c, x - 26, y - 26, w + 52, h + 52, 26); fs(c, hx("1C1F2B"), 8)
    N.rrect(c, x, y, w, h, 8); fs(c, hx("F4F6FB"), 5)
    c.new_path(); c.rectangle(x, y, w, 70); c.set_source_rgb(*hx("3A86FF")); c.fill()
    text(c, "INBOX", x + 30, y + 50, (1, 1, 1), align="left", face="Bebas Neue", size=54, bold=False)
    text(c, "11:43 PM", x + w - 30, y + 50, (1, 1, 1), align="right", face="Bebas Neue", size=54, bold=False)
    rows = 5
    rh = (h - 70) / rows
    for i in range(rows):
        ry = y + 70 + i * rh
        c.new_path(); c.move_to(x, ry + rh); c.line_to(x + w, ry + rh); stroke(c, 2, INK, 0.25)
        N.rrect(c, x + 24, ry + 22, rh - 44, rh - 44, 10); fs(c, hx("C9CEDB"), 3)
        N.rrect(c, x + rh, ry + 30, w * 0.36, 18, 9); c.set_source_rgb(*hx("8A90A3")); c.fill()
        N.rrect(c, x + rh, ry + 62, w * 0.5, 14, 7); c.set_source_rgb(*hx("C9CEDB")); c.fill()
        c.save(); c.translate(x + w - 150, ry + rh / 2); c.rotate(-0.12)
        N.rrect(c, -110, -32, 220, 64, 10); stroke(c, 7, RED)
        text(c, "REJECTED", 0, 20, RED, align="center", face="Bebas Neue", size=52, bold=False)
        c.restore()


def ep003():
    s, c = surface()
    N.night(c, "141A3A", "07091A")
    window_city(c, 80, 140, 520, 380, seed=5)
    c.new_path(); c.move_to(340, 140); c.line_to(340, 520); stroke(c, 8)
    N.light_pool(c, 760, 560, 620, col=COOL, a=0.4)
    N.bust(c, "maya24", 600, 600, 2.35, mood="sad", look=(1.3, 0.4), tired=True)
    # tears
    for sx, dy in ((-1, 0), (1, 18)):
        x0 = 600 + sx * 41 * 2.35
        c.new_path(); c.move_to(x0, 640 + dy); c.curve_to(x0 - 8, 690 + dy, x0 + 8, 720 + dy, x0, 760 + dy)
        stroke(c, 10, hx("9FD8FF"), 0.95)
        c.new_path(); c.arc(x0, 766 + dy, 13, 0, TAU); c.set_source_rgba(*hx("9FD8FF"), 0.95); c.fill()
    # desk + the laptop facing us on the right with the rejections
    c.new_path(); c.rectangle(0, 960, W, 120); fs(c, hx("4A3426"), 8)
    inbox(c, 1180, 330, 640, 540)
    N.rrect(c, 1400, 880, 160, 70, 6); fs(c, hx("1C1F2B"), 6)                     # hinge / stand down to the base
    c.new_path(); c.move_to(1060, 945); c.line_to(1900, 945); c.line_to(1940, 1000); c.line_to(1020, 1000); c.close_path()
    fs(c, hx("2A2E3E"), 7)                                                        # laptop base on the desk
    # a cold mug
    N.rrect(c, 220, 860, 110, 110, 14); fs(c, hx("FF6B6B"), 7)
    c.new_path(); c.arc(340, 910, 26, -math.pi / 2, math.pi / 2); stroke(c, 8, hx("FF6B6B"))
    N.ink_text(c, "NOBODY READ IT.", 960, 225, 225, (1, 1, 1), ink=14, align="center")
    return s


# ---------------------------------------------------------------------------------------------------- ep004
def cot(c, x, y, k=1.0):
    col = hx("E9E2D0")
    c.save(); c.translate(x, y); c.scale(k, k)
    N.rrect(c, -330, -40, 660, 230, 14); fs(c, hx("C9D6F2"), 7)                    # mattress + sheet
    for sx in (-1, 1):
        N.rrect(c, sx * 350 - 22, -260, 44, 520, 12); fs(c, col, 7)                  # corner posts
    N.rrect(c, -350, -260, 700, 40, 12); fs(c, col, 7)                              # top rail
    N.rrect(c, -350, 150, 700, 44, 12); fs(c, col, 7)                               # bottom rail
    for i in range(9):
        bx = -280 + i * 70
        N.rrect(c, bx - 9, -222, 18, 374, 8); fs(c, col, 5)                         # bars
    c.restore()


def mobile(c, x, y):
    c.new_path(); c.move_to(x, 0); c.line_to(x, y); stroke(c, 4, INK, 0.9)
    c.new_path(); c.move_to(x - 170, y); c.line_to(x + 170, y); stroke(c, 6)
    for dx, l, shape in ((-170, 90, "star"), (0, 140, "moon"), (170, 70, "star")):
        cx, cy = x + dx, y + l
        c.new_path(); c.move_to(cx, y); c.line_to(cx, cy - 30); stroke(c, 3, INK, 0.9)
        if shape == "star":
            c.new_path()
            for k in range(10):
                a = k * math.pi / 5 - math.pi / 2
                rr = 34 if k % 2 == 0 else 15
                c.line_to(cx + rr * math.cos(a), cy + rr * math.sin(a))
            c.close_path(); fs(c, hx("FFD23F"), 5)
        else:
            c.new_path(); c.arc(cx, cy, 36, 0, TAU); c.new_sub_path(); c.arc(cx + 18, cy - 10, 30, 0, TAU)
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fs(c, hx("FFE7A8"), 5); c.set_fill_rule(cairo.FILL_RULE_WINDING)


def ep004():
    s, c = surface()
    N.night(c, "121733", "05070F")
    # moonlit window behind the cot
    N.rrect(c, 1180, 110, 520, 420, 10); fs(c, hx("24306A"), 8)
    c.new_path(); c.arc(1560, 220, 60, 0, TAU); c.set_source_rgb(*hx("FFF3C4")); c.fill()
    N.light_pool(c, 1560, 220, 260, col=(1, 0.95, 0.75), a=0.35)
    for xx in (1440,):
        c.new_path(); c.move_to(xx, 110); c.line_to(xx, 530); stroke(c, 8)
    c.new_path(); c.move_to(1180, 320); c.line_to(1700, 320); stroke(c, 8)
    N.rrect(c, 1180, 110, 520, 420, 10); stroke(c, 8)
    # moonlight shaft onto the cot
    c.new_path(); c.move_to(1180, 530); c.line_to(1700, 530); c.line_to(1840, 1080); c.line_to(1040, 1080); c.close_path()
    c.set_source_rgba(1, 0.95, 0.8, 0.07); c.fill()
    c.new_path(); c.rectangle(0, 900, W, 180); c.set_source_rgb(*hx("2B2238")); c.fill()          # floor
    # the open doorway on the left, warm hallway light behind Dan and Maya
    g = cairo.LinearGradient(80, 0, 760, 0)
    g.add_color_stop_rgb(0, *hx("F7C778")); g.add_color_stop_rgb(1, *hx("C98A45"))
    c.new_path(); c.rectangle(80, 300, 680, 780); c.set_source(g); c.fill()
    N.light_pool(c, 420, 700, 760, col=WARM, a=0.30)
    c.new_path(); c.rectangle(80, 300, 680, 780); stroke(c, 12, hx("3B2C22"))
    N.GLOW = (1.0, 0.85, 0.6)                                                    # warm hallway light on her face
    tbust(c, "maya24", 430, 640, 2.25, tilt=0.07, mood="sad", look=(1.6, 0.45))      # h7b: she opens the door again
    cot(c, 1380, 760, 0.95)
    mobile(c, 1380, 330)
    N.GLOW = COOL
    N.ink_text(c, "WHEN?", 450, 260, 290, (1, 1, 1), ink=14, align="center")
    return s


if __name__ == "__main__":
    out = "/home/claude/whyforia-core/thumbnails/night_v1"
    os.makedirs(out, exist_ok=True)
    for name, fn in (("ep002_three_metres", ep002), ("ep003_112_applications", ep003), ("ep004_not_yet", ep004)):
        p = f"{out}/{name}.png"
        fn().write_to_png(p)
        print(p)
