"""Turntable preview of a TRELLIS GLB (fetched from the renders branch). Cycles CPU."""
import bpy, os, math, urllib.request
from mathutils import Vector
URL = os.environ.get("GLB_URL", "https://raw.githubusercontent.com/whyforia/whyforia-core/renders/models3d/maya_v1/sample_2026-12-10T182540.640.glb")
P = "/tmp/maya.glb"
if not os.path.exists(P): urllib.request.urlretrieve(URL, P)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=P)
objs = [o for o in sc.objects if o.type == "MESH"]
root = bpy.data.objects.new("root", None); sc.collection.objects.link(root)
for o in sc.objects:
    if o.parent is None and o is not root: o.parent = root
bpy.context.view_layer.update()
pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
h = mx.z - mn.z; s = 1.8 / h
root.scale = (s, s, s); ctr = (mn + mx) / 2
root.location = (-ctr.x * s, -ctr.y * s, -mn.z * s)
pivot = bpy.data.objects.new("pivot", None); sc.collection.objects.link(pivot)
root.parent = pivot
F = 120; sc.frame_start, sc.frame_end = 1, F
pivot.rotation_euler = (0, 0, 0); pivot.keyframe_insert("rotation_euler", frame=1)
pivot.rotation_euler = (0, 0, 2 * math.pi); pivot.keyframe_insert("rotation_euler", frame=F + 1)
for fc in pivot.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = "LINEAR"
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam)
cam.data.lens = 70; cam.location = (0, -5.2, 1.15); cam.rotation_euler = (math.radians(88), 0, 0); sc.camera = cam
def light(name, loc, e, size=2.5):
    L = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); L.data.energy = e; L.data.size = size
    L.location = loc; d = Vector((0, 0, 1.0)) - Vector(loc); L.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.collection.objects.link(L)
light("key", (-2.5, -3, 3), 450); light("fill", (3, -2.5, 1.5), 180); light("rim", (0.5, 3, 3), 350)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.93, 0.89, 0.82, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SB_SAMPLES", "32"))
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = int(os.environ.get("SB_RES", "100"))
sc.view_settings.view_transform = "Standard"
sc.render.filepath = os.environ.get("SB_OUT", "/tmp/sb/f_"); sc.render.image_settings.file_format = "PNG"
