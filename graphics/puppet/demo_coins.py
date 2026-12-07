"""10 s puppet + physics test: walks in, waves, points at a spinning coin, coins rain, he panics,
hides, peeks, shrugs. Usage: python3 demo_coins.py out.mp4 [--stills 1.0 3.0 ...]"""
import math, subprocess, sys
import cairo
from puppet import Puppet, Track
from physics import PropWorld, draw_coin

W, H, FPS, DUR = 1920, 1080, 30, 10.0
GROUND = 930.0
BG, FLOOR, LINE = (1.0, 0.953, 0.863), (0.95, 0.886, 0.76), (0.07, 0.07, 0.08)

K = [
    (0.0, dict(x=-220.0, walk=1.0, mouth="smile", mouth_open=0.3, look=(0.6, 0.0), face=0.3)),
    (2.3, dict(x=720.0, walk=1.0)),
    (2.6, dict(walk=0.0, look=(0.0, 0.1), face=0.0, mouth_open=0.3)),
    (2.75, dict(rh=(38.0, 150.0), wave=0.0)),
    (3.05, dict(rh=(95.0, -250.0), rbend=-30.0, wave=1.0, mouth_open=0.85, brow_up=0.6)),
    (3.75, dict(rh=(95.0, -250.0), wave=1.0, mouth_open=0.85, brow_up=0.6, look=(0.0, 0.1))),
    (4.05, dict(rh=(215.0, -110.0), rbend=-8.0, wave=0.0, look=(1.0, -0.45), face=0.4,
                mouth="smile", mouth_open=0.25, brow_up=0.2, head_tilt=-4.0, lean=4.0)),
    (5.0, dict(rh=(215.0, -110.0), brow=-0.3, mouth="o", mouth_open=0.25, look=(1.0, -0.5))),
    (5.45, dict(eye_open=1.0, brow_up=0.2, y=0.0, squash=1.0, lh=(-38.0, 150.0))),
    (5.65, dict(eye_open=1.35, brow_up=1.0, brow=-0.6, mouth="o", mouth_open=1.0, y=0.0, squash=0.86,
                lh=(-110.0, -150.0), rh=(110.0, -150.0), lbend=25.0, rbend=-25.0, look=(0.4, -0.9), lean=0.0, head_tilt=0.0)),
    (5.95, dict(y=-120.0, squash=1.08)),
    (6.25, dict(y=0.0, squash=0.92, x=720.0, walk=0.0)),
    (6.35, dict(squash=1.0, mouth="grimace", mouth_open=0.6, brow=-0.9, look=(-1.0, 0.0), face=-0.5,
                lh=(-60.0, 120.0), rh=(60.0, 120.0), walk=1.4, lean=-6.0)),
    (7.25, dict(x=330.0, walk=1.4)),
    (7.45, dict(walk=0.0, lean=0.0, y=40.0, squash=0.8, eye_open=0.15, mouth="flat", brow=-1.0,
                lh=(60.0, -262.0), rh=(-60.0, -262.0), lbend=-30.0, rbend=30.0)),
    (8.55, dict(y=40.0, squash=0.8, eye_open=0.15, lh=(60.0, -262.0), rh=(-60.0, -262.0), lbend=-30.0, rbend=30.0,
                mouth="flat", brow=-1.0, look=(-1.0, 0.0), face=-0.5)),
    (8.85, dict(y=0.0, squash=1.0, eye_open=1.0, look=(1.0, 0.3), face=0.4, brow=0.0, brow_up=0.5,
                mouth="o", mouth_open=0.3, lh=(-60.0, 140.0), rh=(60.0, 140.0), lbend=-18.0, rbend=18.0)),
    (9.3, dict(look=(0.0, 0.1), face=0.0, shrug=1.0, head_tilt=8.0, brow_up=0.9, brow=-0.3,
               lh=(-150.0, -10.0), rh=(150.0, -10.0), lbend=-35.0, rbend=35.0, mouth="smile", mouth_open=0.45)),
    (10.0, dict(shrug=1.0)),
]

track = Track(K, base=dict(ground=GROUND))
pup = Puppet("round_orange", seed=1)
world = PropWorld(ground=GROUND, seed=11)
COIN0 = (1330.0, 430.0)
coin0_body = None


def background(ctx):
    ctx.set_source_rgb(*BG); ctx.paint()
    ctx.rectangle(0, GROUND, W, H - GROUND); ctx.set_source_rgb(*FLOOR); ctx.fill()
    ctx.move_to(0, GROUND); ctx.line_to(W, GROUND); ctx.set_source_rgb(*LINE); ctx.set_line_width(6); ctx.stroke()


def frame(ctx, t):
    background(ctx)
    p = track.at(t)
    # spinning coin, floating before the rain
    if 2.9 <= t < 5.45:
        a = min(1.0, (t - 2.9) / 0.3)
        bob = math.sin(t * 3) * 10
        draw_coin(ctx, COIN0[0], COIN0[1] + bob, 64 * a, 0, squash_x=abs(math.cos(t * 6)), a=a)
    for body, r in world.coins:
        x, y = body.position
        draw_coin(ctx, x, y, r if body is not coin0_body else 64, body.angle)
    pup.draw(ctx, p, t)


def simulate_until(t, state={"t": 0.0, "spawned": 0}):
    global coin0_body
    dt = 1.0 / FPS
    while state["t"] + 1e-9 < t:
        tt = state["t"]
        if tt >= 5.45 and coin0_body is None:
            coin0_body = world.add_coin(COIN0[0], COIN0[1] + math.sin(5.45 * 3) * 10, r=64, spin=3.0)
        if 5.5 <= tt < 7.3 and state["spawned"] < 70:
            n = 4 if tt < 6.6 else 2
            world.rain(n, 880, 1780)
            state["spawned"] += n
        p = pup.resolve(track.at(tt + dt), tt + dt)
        hx, hy = pup.head_world(p)
        bx, by = pup.world(p, 0, -100)
        world.collider("head", hx, hy, pup.d["head_r"] * p["scale"], dt)
        world.collider("body", bx, by, 112 * p["scale"], dt)
        world.step(dt)
        for name, (x, y) in (("head", (hx, hy)), ("body", (bx, by))):
            world.kin[name].position = (x, y)
        state["t"] = tt + dt


def main():
    out = sys.argv[1]
    stills = [float(v) for v in sys.argv[sys.argv.index("--stills") + 1:]] if "--stills" in sys.argv else None
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    if stills:
        for t in sorted(stills):
            simulate_until(t)
            frame(ctx, t)
            surf.write_to_png(f"{out}_{t:05.2f}.png")
        return
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                           "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        t = i / FPS
        simulate_until(t)
        frame(ctx, t)
        surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print("wrote", out)


if __name__ == "__main__":
    main()
