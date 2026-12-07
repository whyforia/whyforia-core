"""2D physics props for puppet scenes (pymunk, MIT). Falling coins/blocks that pile up and bounce
off the puppet. Deterministic: same seed -> same pile."""
import math, random
import pymunk


class PropWorld:
    def __init__(self, ground=930.0, left=-40.0, right=1960.0, gravity=2200.0, seed=7):
        self.space = pymunk.Space()
        self.space.gravity = (0, gravity)
        self.space.iterations = 20
        sb = self.space.static_body
        for a, b in (((left, ground), (right, ground)), ((left, ground), (left, -2000)), ((right, ground), (right, -2000))):
            seg = pymunk.Segment(sb, a, b, 6)
            seg.friction, seg.elasticity = 0.9, 0.35
            self.space.add(seg)
        self.coins = []
        self.rng = random.Random(seed)
        self.kin = {}

    def add_coin(self, x, y, r=26, vx=0.0, vy=0.0, spin=0.0):
        body = pymunk.Body(1.0, pymunk.moment_for_circle(1.0, 0, r))
        body.position, body.velocity, body.angular_velocity = (x, y), (vx, vy), spin
        shape = pymunk.Circle(body, r)
        shape.friction, shape.elasticity = 0.75, 0.42
        self.space.add(body, shape)
        self.coins.append((body, r))
        return body

    def rain(self, n, x0, x1, y=-60.0):
        for _ in range(n):
            self.add_coin(self.rng.uniform(x0, x1), y - self.rng.uniform(0, 40),
                          vx=self.rng.uniform(-60, 60), spin=self.rng.uniform(-8, 8))

    def collider(self, name, x, y, r, dt):
        """kinematic circle that follows the puppet (head, body) so props bounce off it"""
        if name not in self.kin:
            body = pymunk.Body(body_type=pymunk.Body.KINEMATIC)
            body.position = (x, y)
            shape = pymunk.Circle(body, r)
            shape.friction, shape.elasticity = 0.6, 0.5
            self.space.add(body, shape)
            self.kin[name] = body
        body = self.kin[name]
        ox, oy = body.position
        body.velocity = ((x - ox) / dt, (y - oy) / dt)

    def step(self, dt, sub=4):
        for _ in range(sub):
            self.space.step(dt / sub)


def draw_coin(ctx, x, y, r, angle, squash_x=1.0, a=1.0):
    gold, deep, line = (0.98, 0.74, 0.18), (0.88, 0.56, 0.08), (0.07, 0.07, 0.08)
    ctx.save(); ctx.translate(x, y); ctx.rotate(angle); ctx.scale(max(0.06, squash_x), 1)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.set_source_rgba(*gold, a); ctx.fill_preserve()
    ctx.set_source_rgba(*line, a); ctx.set_line_width(4.5); ctx.stroke()
    ctx.arc(0, 0, r * 0.68, 0, 2 * math.pi); ctx.set_source_rgba(*deep, a); ctx.set_line_width(3.5); ctx.stroke()
    ctx.move_to(-r * 0.18, -r * 0.38); ctx.line_to(-r * 0.18, r * 0.38)
    ctx.move_to(r * 0.12, -r * 0.38); ctx.line_to(r * 0.12, r * 0.38)
    ctx.set_line_width(3.2); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(-r * 0.35, -r * 0.4, r * 0.14, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75 * a); ctx.fill()
    ctx.restore()
