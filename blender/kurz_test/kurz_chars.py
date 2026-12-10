"""Kurzgesagt-style 3D CHARACTERS test (10 s, 1080p, Blender 4.2 Cycles on CPU, free).
Dan and Maya as simple 3D puppets (same size), standing on a small round world, blinking, waving and talking;
the camera orbits slowly so the 3D reads. The cel look is built from emission shaders (normal . light ->
constant colour ramp), so there is no render noise and 8-16 samples are enough.
Env: SB_SAMPLES, SB_RES (percent of 1920x1080), SB_OUT (frame path prefix)."""
import bpy, math, os, random
from mathutils import Vector

FPS, SECONDS = 30, 10
LIGHT = Vector((-0.35, 0.8, 0.5)).normalized()   # direction the "sun" comes from

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, FPS * SECONDS
sc.render.fps = FPS
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(os.environ.get("SB_SAMPLES", "12"))
sc.cycles.use_denoising = False
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
sc.render.resolution_percentage = int(os.environ.get("SB_RES", "100"))
sc.render.filepath = os.environ.get("SB_OUT", "/tmp/sb/f_")
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Standard"     # flat colours stay exactly as picked
sc.render.film_transparent = False


def hexc(h, a=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    return (*lin, a)


def toon_mat(name, stops, band=None, band_col=None, band_scale=6.0):
    """Emission material: colour = ramp(normal . LIGHT), constant steps like a Kurzgesagt planet.
    stops: list of (position, hex). band: optional wave stripes multiplied in (lighter/darker belts)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = LIGHT
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = stops[0][0], hexc(stops[0][1])
    els[1].position, els[1].color = stops[1][0], hexc(stops[1][1])
    for p, c in stops[2:]:
        e = els.new(p); e.color = hexc(c)
    nt.links.new(geo.outputs["Normal"], dot.inputs[0])
    # map dot (-1..1) to 0..1
    mp = nt.nodes.new("ShaderNodeMapRange")
    mp.inputs["From Min"].default_value, mp.inputs["From Max"].default_value = -1.0, 1.0
    nt.links.new(dot.outputs["Value"], mp.inputs["Value"])
    nt.links.new(mp.outputs["Result"], ramp.inputs["Fac"])
    col = ramp.outputs["Color"]
    if band:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        wave = nt.nodes.new("ShaderNodeTexWave")
        wave.wave_type = "BANDS"; wave.bands_direction = "Z"
        wave.inputs["Scale"].default_value = band_scale
        wave.inputs["Distortion"].default_value = 0.3
        wave.inputs["Detail"].default_value = 1.0
        nt.links.new(tc.outputs["Object"], wave.inputs["Vector"])
        r2 = nt.nodes.new("ShaderNodeValToRGB"); r2.color_ramp.interpolation = "CONSTANT"
        r2.color_ramp.elements[0].position = 0.0; r2.color_ramp.elements[0].color = (1, 1, 1, 1)
        r2.color_ramp.elements[1].position = 0.62; r2.color_ramp.elements[1].color = band_col
        nt.links.new(wave.outputs["Fac"], r2.inputs["Fac"])
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 1.0
        nt.links.new(col, mix.inputs[6]); nt.links.new(r2.outputs["Color"], mix.inputs[7])
        col = mix.outputs[2]
    nt.links.new(col, em.inputs["Color"])
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def glow_mat(name, hexcol, power=3.0, strength=1.4):
    """Rim glow: emission x (1 - facing)^power, added over transparency."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.5
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = power
    nt.links.new(lw.outputs["Facing"], pw.inputs[0])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = hexc(hexcol)
    em.inputs["Strength"].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(pw.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    return m


def flat_mat(name, hexcol, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = hexc(hexcol); em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def sphere(name, r, loc, mat, seg=96):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
    o = bpy.context.object; o.name = name
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    return o




# ---------------------------------------------------------------- world: dusk sky gradient
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
nt = w.node_tree; nt.nodes.clear()
wo = nt.nodes.new("ShaderNodeOutputWorld"); bg = nt.nodes.new("ShaderNodeBackground")
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
rp = nt.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].color = hexc("#F6B38A"); rp.color_ramp.elements[1].color = hexc("#3B3F8C")
e = rp.color_ramp.elements.new(0.45); e.color = hexc("#9C6FB5")
nt.links.new(tc.outputs["Window"], sep.inputs[0]); nt.links.new(sep.outputs["Y"], rp.inputs["Fac"])
nt.links.new(rp.outputs["Color"], bg.inputs["Color"]); nt.links.new(bg.outputs[0], wo.inputs[0])

random.seed(3)
star = flat_mat("star", "#FFF3D6", 1.2)
for i in range(120):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.04, 0.1),
                                          location=(random.uniform(-26, 26), random.uniform(-32, -22), random.uniform(4, 16)))
    bpy.context.object.data.materials.append(star)

# a small round world to stand on (ground curves away = "tiny planet" look)
ground = sphere("World", 30, (0, 0, -30), toon_mat("ground", [(0.0, "#2F5E4E"), (0.45, "#3E8E6A"), (0.6, "#6CC48A"), (0.8, "#A6E6A0")]), seg=128)
for i in range(14):                       # little round trees on the horizon
    a = random.uniform(-0.5, 0.5); d = random.uniform(-18, -8)
    x, y = 30 * math.sin(a) * 0.5, d
    z = math.sqrt(max(0.0, 30 ** 2 - x ** 2 - y ** 2)) - 30
    t = sphere(f"Tree{i}", random.uniform(0.5, 0.9), (x, y, z + 0.9), toon_mat(f"tree{i}", [(0.0, "#1E4D3F"), (0.5, "#2F8F6A"), (0.7, "#5DC48C")]), seg=24)
# the ringed planet hanging in the sky (callback to the previous test)
sky_planet = sphere("SkyPlanet", 3.0, (-9, -40, 11), toon_mat("sp", [(0.0, "#7A3A6A"), (0.5, "#E8744F"), (0.7, "#FFC98A")]), seg=48)


def mesh_obj(op, name, mat, **kw):
    op(**kw); o = bpy.context.object; o.name = name
    if mat: o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    return o


def puppet(name, x, skin, shirt, pants, hair, pony=False, facing_x=1):
    """Round, friendly 3D puppet: pill body, big head, oval eyes, mouth, stubby arms on shoulder pivots."""
    root = bpy.data.objects.new(name, None); sc.collection.objects.link(root); root.location = (x, 0, 0)
    m_skin = toon_mat(name + "_skin", [(0.0, skin[0]), (0.32, skin[1]), (0.7, skin[2])])
    m_shirt = toon_mat(name + "_shirt", [(0.0, shirt[0]), (0.32, shirt[1]), (0.7, shirt[2])])
    m_pants = toon_mat(name + "_pants", [(0.0, pants[0]), (0.32, pants[1]), (0.7, pants[2])])
    m_hair = toon_mat(name + "_hair", [(0.0, hair[0]), (0.32, hair[1]), (0.7, hair[2])])
    white, black = flat_mat(name + "_w", "#FFFFFF"), flat_mat(name + "_k", "#1B1A2E")
    parts = {}
    # legs
    for s in (-1, 1):
        l = mesh_obj(bpy.ops.mesh.primitive_cylinder_add, f"{name}_leg{s}", m_pants, radius=0.13, depth=0.7, location=(s * 0.17, 0, 0.35))
        l.parent = root
        f = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_foot{s}", black, radius=0.16, location=(s * 0.17, 0.08, 0.05))
        f.scale = (1, 1.4, 0.55); f.parent = root
    # body (pill)
    b = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_body", m_shirt, radius=0.5, location=(0, 0, 1.12), segments=48, ring_count=24)
    b.scale = (0.82, 0.62, 1.0); b.parent = root
    # head on a neck pivot (turns / nods)
    neck = bpy.data.objects.new(f"{name}_neck", None); sc.collection.objects.link(neck); neck.parent = root; neck.location = (0, 0, 1.6)
    h = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_head", m_skin, radius=0.46, location=(0, 0, 0.42), segments=48, ring_count=24)
    h.parent = neck
    eyes = []
    for s in (-1, 1):
        ew = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_eye{s}", white, radius=0.1, location=(s * 0.16, 0.39, 0.5), segments=24, ring_count=12)
        ew.scale = (0.85, 0.5, 1.15); ew.parent = neck
        pu = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_pupil{s}", black, radius=0.05, location=(s * 0.16, 0.44, 0.48), segments=16, ring_count=8)
        pu.parent = neck
        eyes += [ew, pu]
    mouth = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_mouth", black, radius=0.09, location=(0, 0.42, 0.24), segments=24, ring_count=12)
    mouth.scale = (1.3, 0.35, 0.35); mouth.parent = neck
    # hair: a cap over the top/back of the head, plus a ponytail for Maya (hair visible, nothing on her head)
    cap = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_hair", m_hair, radius=0.49, location=(0, -0.09, 0.58), segments=64, ring_count=32)
    cap.scale = (1.0, 0.96, 0.72); cap.parent = neck
    if pony:
        pt = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_pony", m_hair, radius=0.22, location=(0.18, -0.52, 0.45), segments=32, ring_count=16)
        pt.scale = (0.8, 0.9, 2.0); pt.rotation_euler = (math.radians(-25), 0, 0); pt.parent = neck
        parts["pony"] = pt
    # arms on shoulder pivots
    arms = {}
    for s in (-1, 1):
        sh = bpy.data.objects.new(f"{name}_shoulder{s}", None); sc.collection.objects.link(sh)
        sh.parent = root; sh.location = (s * 0.42, 0, 1.38)
        a = mesh_obj(bpy.ops.mesh.primitive_cylinder_add, f"{name}_arm{s}", m_shirt, radius=0.1, depth=0.55, location=(0, 0, -0.27))
        a.parent = sh
        hand = mesh_obj(bpy.ops.mesh.primitive_uv_sphere_add, f"{name}_hand{s}", m_skin, radius=0.11, location=(0, 0, -0.58), segments=16, ring_count=8)
        hand.parent = sh
        sh.rotation_euler = (0, -s * math.radians(12), 0)
        arms[s] = sh
    parts.update(root=root, neck=neck, eyes=eyes, mouth=mouth, arms=arms, body=b)
    return parts


DAN = puppet("Dan", -0.85, ("#B58466", "#F1C9A5", "#FFE3C9"), ("#1F6E62", "#2BA393", "#6FD8C6"),
             ("#1E2440", "#3A4270", "#5A64A0"), ("#2A1A12", "#4A2E1E", "#6E4630"))
MAYA = puppet("Maya", 0.85, ("#6E4630", "#B07A55", "#D9A27C"), ("#B5661A", "#F4A52D", "#FFD27A"),
              ("#2A2450", "#4B3F72", "#6E62A0"), ("#3E200F", "#7A4528", "#A8643C"), pony=True)


def key(obj, path, frame, value, idx=None):
    if idx is None:
        setattr(obj, path, value); obj.keyframe_insert(path, frame=frame)
    else:
        getattr(obj, path)[idx] = value; obj.keyframe_insert(path, index=idx, frame=frame)


for P, ph in ((DAN, 0), (MAYA, 9)):
    # breathing bob
    for f in range(1, 301, 15):
        k = 1.0 + 0.025 * math.sin((f + ph) / 15 * math.pi)
        key(P["body"], "scale", f, k * 1.0, 2)
    # blinks
    for bf in (40 + ph, 150 + ph, 245 + ph):
        for ob in P["eyes"]:
            z0 = ob.scale[2]
            key(ob, "scale", bf - 2, z0, 2); key(ob, "scale", bf, z0 * 0.08, 2); key(ob, "scale", bf + 3, z0, 2)

for P, ph in ((DAN, 0), (MAYA, 20)):
    for f in range(1, 301, 30):
        key(P["root"], "rotation_euler", f, math.radians(3 * math.sin((f + ph) / 30 * math.pi)), 1)

# heads turn towards each other, then to camera
for P, s in ((DAN, 1), (MAYA, -1)):
    key(P["neck"], "rotation_euler", 1, 0.0, 2)
    key(P["neck"], "rotation_euler", 45, s * math.radians(28), 2)
    key(P["neck"], "rotation_euler", 200, s * math.radians(28), 2)
    key(P["neck"], "rotation_euler", 235, 0.0, 2)

# Dan waves (right arm up, wrist waggle), Maya talks (mouth open/close) and nods
arm = DAN["arms"][-1]
key(arm, "rotation_euler", 1, math.radians(12), 1)
key(arm, "rotation_euler", 20, math.radians(150), 1)
for i, f in enumerate(range(24, 100, 8)):
    key(arm, "rotation_euler", f, math.radians(150 + (18 if i % 2 else -18)), 1)
key(arm, "rotation_euler", 110, math.radians(12), 1)
m = MAYA["mouth"]
for i, f in enumerate(range(110, 200, 5)):
    key(m, "scale", f, 0.35 + (0.6 if i % 2 else 0.0), 2)
key(m, "scale", 205, 0.35, 2)
for i, f in enumerate(range(110, 200, 18)):
    key(MAYA["neck"], "rotation_euler", f, math.radians(6 if i % 2 else -2), 0)
if "pony" in MAYA:
    for i, f in enumerate(range(1, 301, 12)):
        key(MAYA["pony"], "rotation_euler", f, math.radians(-25 + (6 if i % 2 else -6)), 1)
# both wave at the end
for P in (DAN, MAYA):
    a = P["arms"][1 if P is MAYA else -1]
    sg = 1 if P is DAN else -1          # outward = -s * angle (s = -1 for Dan's arm, +1 for Maya's)
    key(a, "rotation_euler", 235, math.radians(12 * sg), 1)
    key(a, "rotation_euler", 255, math.radians(150 * sg), 1)
    for i, f in enumerate(range(260, 301, 8)):
        v = 150 + (18 if i % 2 else -18)
        key(a, "rotation_euler", f, math.radians(v * sg), 1)
    key(P["mouth"], "scale", 240, 0.35, 2); key(P["mouth"], "scale", 250, 0.9, 2)

# ---------------------------------------------------------------- camera: slow orbit around the pair
bpy.ops.object.empty_add(location=(0, 0, 1.2)); pivot = bpy.context.object
bpy.ops.object.camera_add(location=(0, 6.2, 1.9)); cam = bpy.context.object
cam.data.lens = 40; cam.parent = pivot; sc.camera = cam
tgt = bpy.data.objects.new("Target", None); sc.collection.objects.link(tgt); tgt.location = (0, 0, 1.25)
con = cam.constraints.new("TRACK_TO"); con.target = tgt; con.track_axis = "TRACK_NEGATIVE_Z"; con.up_axis = "UP_Y"
key(pivot, "rotation_euler", 1, math.radians(-22), 2)
key(pivot, "rotation_euler", 300, math.radians(22), 2)
