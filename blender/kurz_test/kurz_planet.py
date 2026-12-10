"""Kurzgesagt-style 3D test (10 s, 1080p, Blender 4.2 Cycles on CPU, free).
A flat-shaded ringed planet with a soft rim glow, an orbiting moon and a small satellite, on a deep blue
star field, with a slow camera push-in. The cel look is built from emission shaders (normal . light ->
constant colour ramp), so there is no render noise and 8-16 samples are enough.
Env: SB_SAMPLES, SB_RES (percent of 1920x1080), SB_OUT (frame path prefix)."""
import bpy, math, os, random
from mathutils import Vector

FPS, SECONDS = 30, 10
LIGHT = Vector((-0.55, 0.35, 0.75)).normalized()   # direction the "sun" comes from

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


# ---------------------------------------------------------------- world: deep blue gradient (screen space)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
nt = w.node_tree; nt.nodes.clear()
wo = nt.nodes.new("ShaderNodeOutputWorld"); bg = nt.nodes.new("ShaderNodeBackground")
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
rp = nt.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].color = hexc("#141A3C"); rp.color_ramp.elements[1].color = hexc("#2B2F72")
nt.links.new(tc.outputs["Window"], sep.inputs[0]); nt.links.new(sep.outputs["Y"], rp.inputs["Fac"])
nt.links.new(rp.outputs["Color"], bg.inputs["Color"]); nt.links.new(bg.outputs[0], wo.inputs[0])

# ---------------------------------------------------------------- stars (three depths -> parallax on push-in)
random.seed(7)
star_mats = [flat_mat("star_w", "#FFFFFF", 1.2), flat_mat("star_y", "#FFE7A3", 1.2), flat_mat("star_b", "#A9C8FF", 1.2)]
for i in range(260):
    depth = random.choice((-30, -45, -70))
    x = random.uniform(-1.1, 1.1) * abs(depth) * 0.9
    z = random.uniform(-0.65, 0.65) * abs(depth) * 0.9
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.05, 0.13) * abs(depth) / 30,
                                          location=(x, depth, z))
    s = bpy.context.object; s.data.materials.append(random.choice(star_mats))
    # twinkle: tiny scale pulses at random phases
    ph = random.uniform(0, 60)
    for f in (1, 61, 121, 181, 241, 300):
        k = 0.7 + 0.3 * math.sin((f + ph) * 0.15)
        s.scale = (k, k, k); s.keyframe_insert("scale", frame=f)

# ---------------------------------------------------------------- planet (orange gas giant with belts)
planet_mat = toon_mat("planet", [(0.0, "#5A2A4E"), (0.42, "#A9445A"), (0.52, "#E8744F"), (0.70, "#F6A55A"), (0.86, "#FFD48A")],
                      band=True, band_col=hexc("#D9B8C8"), band_scale=1.4)
planet = sphere("Planet", 2.2, (0, 0, 0), planet_mat)
planet.rotation_euler = (math.radians(12), 0, 0)
planet.keyframe_insert("rotation_euler", frame=1)
planet.rotation_euler[2] = math.radians(40)
planet.keyframe_insert("rotation_euler", frame=300)

glow = sphere("Atmosphere", 2.42, (0, 0, 0), glow_mat("atmo", "#FFB27A", 2.2, 1.6), seg=64)

# rings: two thin flat bands of different colours, tilted ~16 deg towards the camera (seen almost edge-on)
TILT = (math.radians(-16), math.radians(-12), 0)
for i, (rad, w, c) in enumerate(((3.25, 0.30, ("#9A5A8A", "#E59BBE", "#FFD9E6")), (3.95, 0.22, ("#6A5AA6", "#B6A6F0", "#ECE6FF")))):
    m = toon_mat(f"ring{i}", [(0.0, c[0]), (0.40, c[1]), (0.62, c[2])])
    bpy.ops.mesh.primitive_torus_add(major_radius=rad, minor_radius=w, major_segments=160, minor_segments=16,
                                     location=(0, 0, 0))
    r = bpy.context.object; r.name = f"Ring{i}"; r.scale = (1, 1, 0.05)
    r.rotation_euler = TILT
    r.data.materials.append(m)
    bpy.ops.object.shade_smooth()

# ---------------------------------------------------------------- moon on an orbit (empty parent rotates)
bpy.ops.object.empty_add(location=(0, 0, 0)); orbit = bpy.context.object; orbit.name = "Orbit"
orbit.rotation_euler = (math.radians(-24), math.radians(-12), 0)
moon = sphere("Moon", 0.38, (5.0, 0, 0), toon_mat("moon", [(0.0, "#2E3A6E"), (0.45, "#6C7FC4"), (0.62, "#B8C6F0"), (0.85, "#EEF2FF")]), seg=48)
moon.parent = orbit
orbit.keyframe_insert("rotation_euler", frame=1)
orbit.rotation_euler[2] = math.radians(-115)
orbit.keyframe_insert("rotation_euler", frame=300)

# ---------------------------------------------------------------- tiny satellite crossing the foreground
sat_body = toon_mat("sat", [(0.0, "#3B3F63"), (0.5, "#C9CED9"), (0.8, "#FFFFFF")])
panel = toon_mat("panel", [(0.0, "#1C2A63"), (0.5, "#3A86FF"), (0.8, "#8EC5FF")])
bpy.ops.object.empty_add(location=(0, 0, 0)); sat = bpy.context.object; sat.name = "Satellite"
bpy.ops.mesh.primitive_cube_add(size=0.5); b = bpy.context.object; b.data.materials.append(sat_body); b.parent = sat
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cube_add(size=1); p = bpy.context.object
    p.scale = (0.75, 0.02, 0.28); p.location = (sx * 0.68, 0, 0); p.data.materials.append(panel); p.parent = sat
sat.location = (-7.0, 6.0, -1.7); sat.keyframe_insert("location", frame=1)
sat.location = (7.0, 6.0, -1.1); sat.keyframe_insert("location", frame=300)
sat.rotation_euler = (0.3, 0.2, 0); sat.keyframe_insert("rotation_euler", frame=1)
sat.rotation_euler = (0.3, 0.2, 3.0); sat.keyframe_insert("rotation_euler", frame=300)

# ---------------------------------------------------------------- camera: slow push-in with a gentle drift
bpy.ops.object.camera_add(location=(1.2, 13.5, 1.4)); cam = bpy.context.object
cam.data.lens = 38
sc.camera = cam
tgt = bpy.data.objects.new("Target", None); sc.collection.objects.link(tgt); tgt.location = (0.6, 0, 0.1)
con = cam.constraints.new("TRACK_TO"); con.target = tgt; con.track_axis = "TRACK_NEGATIVE_Z"; con.up_axis = "UP_Y"
cam.keyframe_insert("location", frame=1)
cam.location = (-0.4, 10.4, 0.8)
cam.keyframe_insert("location", frame=300)

# smooth everything (ease in/out on all keyframes)
for ob in bpy.data.objects:
    if ob.animation_data and ob.animation_data.action:
        for fc in ob.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER" if ob in (cam, sat) else "LINEAR"
