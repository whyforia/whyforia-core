"""Reusable 2D cartoon puppet (Python + Cairo). Whyforia / explainer channels.

A character is a JSON file (colors + proportions, see characters/). Animation is a list of
keyframes [(t, {param: value})]; numeric params are eased between keys, string params
(mouth shape) switch at their key. On top of that run procedural layers: walk cycle (driven
by how far x moved), blink, breathing, waving.

Coordinates: pose['x'] is the character's ground point in screen pixels, pose['ground'] the
floor line; everything else is in 'character units' (head radius 118 at scale 1).

Params (all optional, defaults in DEFAULT):
  x, ground, y (jump offset, negative = up), scale, lean (deg), squash (1 = normal),
  head_tilt (deg), lh/rh (hand offset from shoulder, tuple), lbend/rbend (sleeve bend),
  lf/rf (foot offset), look (pupil direction, -1..1 tuple), brow (-1 worried .. +1 cross),
  brow_up, eye_open, mouth ('smile','o','flat','frown','grimace'), mouth_open, walk, wave,
  shrug (0..1, lifts shoulders), face (-1 left .. 1 right, shifts features a little).
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))

DEFAULT = dict(x=960.0, ground=930.0, y=0.0, scale=1.0, lean=0.0, squash=1.0, head_tilt=0.0,
               lh=(-38.0, 150.0), rh=(38.0, 150.0), lbend=-18.0, rbend=18.0,
               lf=(0.0, 0.0), rf=(0.0, 0.0), look=(0.0, 0.0), brow=0.0, brow_up=0.0,
               eye_open=1.0, mouth="smile", mouth_open=0.25, walk=0.0, wave=0.0, shrug=0.0, face=0.0)


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    if isinstance(a, (tuple, list)):
        return tuple(x + (y - x) * u for x, y in zip(a, b))
    return a + (b - a) * u


class Track:
    """keys: [(t, {param: value, ...}), ...] -> pose(t)"""

    def __init__(self, keys, base=None):
        self.base = dict(DEFAULT, **(base or {}))
        self.per = {}
        for t, d in sorted(keys, key=lambda k: k[0]):
            for k, v in d.items():
                self.per.setdefault(k, []).append((t, v))

    def at(self, t):
        p = dict(self.base)
        for k, ks in self.per.items():
            if t <= ks[0][0]:
                p[k] = ks[0][1]
                continue
            if t >= ks[-1][0]:
                p[k] = ks[-1][1]
                continue
            for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
                if t0 <= t < t1:
                    if isinstance(v0, str) or isinstance(v1, str):
                        p[k] = v0
                    else:
                        p[k] = lerp(v0, v1, ease((t - t0) / (t1 - t0)))
                    break
        return p


class Puppet:
    def __init__(self, name="round_orange", seed=1):
        spec = json.load(open(os.path.join(HERE, "characters", name + ".json")))
        self.c = {k: hexrgb(v) for k, v in spec["colors"].items()}
        self.d = spec["dims"]
        self.seed = seed

    # ---- procedural layers -------------------------------------------------
    def blink(self, t):
        period = 2.9 + (self.seed % 3) * 0.3
        ph = (t + 0.7 * self.seed) % period
        return 0.08 if ph < 0.13 else 1.0

    def resolve(self, p, t):
        """apply walk / wave / breath / blink to a keyed pose; returns a new dict"""
        p = dict(p)
        w = p["walk"]
        if w > 0:
            ph = p["x"] / 95.0 * math.pi
            s = math.sin(ph)
            p["lf"] = (p["lf"][0] + s * 30 * w, p["lf"][1] - max(0, s) * 24 * w)
            p["rf"] = (p["rf"][0] - s * 30 * w, p["rf"][1] - max(0, -s) * 24 * w)
            p["y"] = p["y"] - abs(math.cos(ph)) * 10 * w
            p["lh"] = (p["lh"][0] - s * 26 * w, p["lh"][1])
            p["rh"] = (p["rh"][0] + s * 26 * w, p["rh"][1])
        if p["wave"] > 0:
            p["rh"] = (p["rh"][0] + math.sin(t * 15) * 34 * p["wave"], p["rh"][1])
        p["breath"] = 1 + 0.012 * math.sin(t * 2.4 + self.seed)
        p["eye_open"] = p["eye_open"] * self.blink(t)
        return p

    # ---- geometry helpers --------------------------------------------------
    def world(self, p, ux, uy):
        """character units (hip origin, y up negative) -> screen, ignoring lean (for colliders)"""
        s = p["scale"]
        hip_y = -(self.d["leg_len"] + 10)
        return p["x"] + ux * s, p["ground"] + p["y"] + (uy + hip_y) * s * p["squash"]

    def head_world(self, p):
        return self.world(p, 0, self.d["head_y"] - p["shrug"] * 12)

    # ---- drawing ------------------------------------------------------------
    def _stroke2(self, ctx, path_fn, w, col):
        lw = self.d["line_w"]
        ctx.set_line_cap(1); ctx.set_line_join(1)
        path_fn(); ctx.set_source_rgb(*self.c["line"]); ctx.set_line_width(w + 2 * lw); ctx.stroke()
        path_fn(); ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()

    def draw(self, ctx, p, t):
        p = self.resolve(p, t)
        d, c = self.d, self.c
        s = p["scale"]
        hip_y = -(d["leg_len"] + 10)
        # shadow
        lift = max(0.0, -p["y"]) / 200
        ctx.save()
        ctx.translate(p["x"], p["ground"] + 6)
        ctx.scale(150 * s * (1 - 0.4 * lift), 18 * s * (1 - 0.4 * lift))
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.set_source_rgba(0, 0, 0, 0.13 * (1 - 0.5 * lift)); ctx.fill()
        ctx.restore()

        ctx.save()
        ctx.translate(p["x"], p["ground"] + p["y"])
        ctx.scale(s * (1 + (1 - p["squash"]) * 0.6), s * p["squash"])
        ctx.translate(0, hip_y)          # origin at hip centre
        # legs + shoes
        for side, f in ((-1, p["lf"]), (1, p["rf"])):
            hx = side * d["hip_dx"]
            ax, ay = hx + f[0], d["leg_len"] + f[1]

            def leg():
                ctx.move_to(hx, -6)
                ctx.curve_to(hx, ay * 0.4, ax, ay * 0.6, ax, ay)
            ctx.set_line_cap(1)
            leg(); ctx.set_source_rgb(*c["limb"]); ctx.set_line_width(d["leg_w"]); ctx.stroke()
            ctx.save(); ctx.translate(ax + side * 14, ay + 10); ctx.scale(d["shoe_rx"], d["shoe_ry"])
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*c["limb"]); ctx.fill()

        # upper body (leans around the hip)
        ctx.rotate(math.radians(p["lean"]))
        b = p["breath"]
        sh = p["shrug"] * 14
        ctx.save(); ctx.scale(1, b)
        ctx.move_to(-92, -200 - sh)
        ctx.curve_to(-128, -150, -130, -40, -122, -6)
        ctx.curve_to(-112, 30, 112, 30, 122, -6)
        ctx.curve_to(130, -40, 128, -150, 92, -200 - sh)
        ctx.curve_to(60, -222 - sh, -60, -222 - sh, -92, -200 - sh)
        ctx.close_path(); ctx.restore()
        ctx.set_source_rgb(*c["jumper"]); ctx.fill_preserve()
        ctx.set_source_rgb(*c["line"]); ctx.set_line_width(d["line_w"]); ctx.stroke()
        # hem lines (the jumper's ribbing hint)
        for sx in (-1, 1):
            ctx.move_to(sx * 70, -150); ctx.curve_to(sx * 66, -120, sx * 68, -90, sx * 74, -70)
            ctx.set_line_width(3.5); ctx.stroke()

        # sleeves
        hands = []
        for side, hkey, bkey in ((-1, "lh", "lbend"), (1, "rh", "rbend")):
            sx, sy = side * d["shoulder_dx"], d["shoulder_y"] - sh
            hx, hy = sx + p[hkey][0], sy + p[hkey][1]
            mx, my = (sx + hx) / 2, (sy + hy) / 2
            L = math.hypot(hx - sx, hy - sy) or 1
            nx, ny = -(hy - sy) / L, (hx - sx) / L
            cx, cy = mx + nx * p[bkey], my + ny * p[bkey]

            def sleeve(sx=sx, sy=sy, cx=cx, cy=cy, hx=hx, hy=hy):
                ctx.move_to(sx, sy); ctx.curve_to(cx, cy, cx, cy, hx, hy)
            self._stroke2(ctx, sleeve, d["sleeve_w"], c["jumper"])
            hands.append((side, hx, hy, hx - cx, hy - cy))

        # head (tilts around the neck)
        ctx.save()
        ctx.translate(0, -200 - sh)
        ctx.rotate(math.radians(p["head_tilt"]))
        ctx.translate(0, 200)
        self._head(ctx, p)
        ctx.restore()

        # mittens on top of everything
        for side, hx, hy, dx, dy in hands:
            a = math.atan2(dy, dx)
            ctx.save(); ctx.translate(hx, hy); ctx.rotate(a)
            ctx.arc(8, 0, d["hand_r"], 0, 2 * math.pi)
            ctx.set_source_rgb(*c["limb"]); ctx.fill()
            ctx.arc(14, -side * 26, 12, 0, 2 * math.pi); ctx.fill()   # thumb
            ctx.restore()
        ctx.restore()

    def _head(self, ctx, p):
        d, c = self.d, self.c
        fx = p["face"] * 14
        ctx.arc(0, d["head_y"], d["head_r"], 0, 2 * math.pi)
        ctx.set_source_rgb(*c["skin"]); ctx.fill_preserve()
        ctx.set_source_rgb(*c["line"]); ctx.set_line_width(d["line_w"]); ctx.stroke()
        eo = max(0.05, p["eye_open"])
        for side in (-1, 1):
            ex, ey = side * d["eye_dx"] + fx, d["eye_y"]
            rx, ry = d["eye_rx"], d["eye_ry"] * min(eo, 1.35)
            rx = rx * (1 + max(0, eo - 1) * 0.6)
            if eo < 0.3:
                ctx.move_to(ex - rx, ey); ctx.curve_to(ex - rx / 2, ey + 12, ex + rx / 2, ey + 12, ex + rx, ey)
                ctx.set_source_rgb(*c["line"]); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
            else:
                ctx.save(); ctx.translate(ex, ey); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
                ctx.set_source_rgb(*c["eye"]); ctx.fill_preserve()
                ctx.set_source_rgb(*c["line"]); ctx.set_line_width(5); ctx.stroke()
                lx, ly = p["look"]
                px, py = ex + lx * (rx - 19), ey + ly * (ry - 21)
                ctx.arc(px, py, d["pupil_r"], 0, 2 * math.pi); ctx.set_source_rgb(*c["pupil"]); ctx.fill()
            # brow: inner end follows 'brow' (+ cross, - worried)
            by = d["brow_y"] - p["brow_up"] * 20 - max(0, eo - 1) * 25
            inner, outer = by + p["brow"] * 16, by - p["brow"] * 6
            x_in, x_out = ex - side * 26, ex + side * 30
            ctx.move_to(x_out, outer); ctx.curve_to(ex + side * 5, by - 12, ex - side * 8, by - 10, x_in, inner)
            ctx.set_source_rgb(*c["line"]); ctx.set_line_width(13); ctx.set_line_cap(1); ctx.stroke()
        self._mouth(ctx, p, fx)

    def _mouth(self, ctx, p, fx):
        d, c = self.d, self.c
        m, o = p["mouth"], max(0.0, min(1.2, p["mouth_open"]))
        mx, my = fx, d["mouth_y"]
        ctx.set_line_cap(1); ctx.set_line_join(1)
        line = lambda: (ctx.set_source_rgb(*c["line"]), ctx.set_line_width(5.5), ctx.stroke())
        if m == "smile" and o > 0.08:
            w, h = 58, 18 + 62 * o
            ctx.move_to(mx - w, my - 10); ctx.line_to(mx + w, my - 10)
            ctx.curve_to(mx + w, my - 10 + h * 1.2, mx - w, my - 10 + h * 1.2, mx - w, my - 10)
            ctx.close_path(); ctx.set_source_rgb(*c["mouth"]); ctx.fill_preserve(); ctx.save(); ctx.clip_preserve()
            ctx.new_path(); ctx.save(); ctx.translate(mx + 4, my - 10 + h * 0.85); ctx.scale(36, 16 + 10 * o)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*c["tongue"]); ctx.fill()
            ctx.restore()
            ctx.move_to(mx - w, my - 10); ctx.line_to(mx + w, my - 10)
            ctx.curve_to(mx + w, my - 10 + h * 1.2, mx - w, my - 10 + h * 1.2, mx - w, my - 10); ctx.close_path(); line()
        elif m == "smile":
            ctx.move_to(mx - 40, my - 6); ctx.curve_to(mx - 15, my + 18, mx + 15, my + 18, mx + 40, my - 6); line()
        elif m == "o":
            ctx.save(); ctx.translate(mx, my + 4); ctx.scale(20 + 14 * o, 14 + 34 * o); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*c["mouth"]); ctx.fill_preserve(); line()
        elif m == "grimace":
            w, h = 56, 16 + 26 * o
            ctx.rectangle(mx - w, my - h / 2, 2 * w, h)
            ctx.set_source_rgb(*c["teeth"]); ctx.fill_preserve(); line()
            ctx.move_to(mx - w, my); ctx.line_to(mx + w, my); line()
            for k in (-2, -1, 0, 1, 2):
                ctx.move_to(mx + k * 22, my - h / 2); ctx.line_to(mx + k * 22, my + h / 2)
            ctx.set_source_rgb(*c["line"]); ctx.set_line_width(3); ctx.stroke()
        elif m == "frown":
            ctx.move_to(mx - 34, my + 10); ctx.curve_to(mx - 12, my - 8, mx + 12, my - 8, mx + 34, my + 10); line()
        else:  # flat
            ctx.move_to(mx - 30, my + 2); ctx.line_to(mx + 30, my + 2); line()
