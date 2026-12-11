"""Build and film the illustrative triangle stage with Blender 4.3 and its Bullet engine.

Run: blender -b -t 8 -P media/highlight/studio.py -- --out build/highlight/studio
"""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector


parser = argparse.ArgumentParser()
parser.add_argument("--out", type=Path, required=True)
parser.add_argument("--only", help="Comma-separated stage frames for a quick visual proof")
parser.add_argument("--width", type=int, default=960)
parser.add_argument("--samples", type=int, default=24)
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])
output = args.out.resolve()
output.mkdir(parents=True, exist_ok=True)
selected = set(map(int, args.only.split(","))) if args.only else None
scene = bpy.context.scene
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)


def color(hex_color):
    rgb = [int(hex_color[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb] + [1]


def material(name, hex_color, metal=0, rough=0.42, glow=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color(hex_color)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Roughness"].default_value = rough
    shader.inputs["Metallic"].default_value = metal
    if glow:
        shader.inputs["Emission Color"].default_value = mat.diffuse_color
        shader.inputs["Emission Strength"].default_value = glow
    return mat


ivory = material("Porcelain composite", "E4EBE9", 0.28, 0.29)
steel = material("Brushed aluminium", "8C9B9F", 0.77, 0.31)
dark = material("Charcoal joints", "202C34", 0.34, 0.33)
visor = material("Smoke glass", "10232D", 0.55, 0.19)
platform = material("Slate stage", "304253", 0.45, 0.35)
surface = material("Machined deck", "526575", 0.30, 0.49)
stone = material("Studio floor", "899CA8", 0.07, 0.59)
mark = material("Etched route", "AAB9C0", 0.24, 0.38)
mint = material("Sea-glass enamel", "36C6AB", 0.34, 0.28)
lilac = material("Violet enamel", "A890E0", 0.32, 0.29)
led_m = material("Mint lens", "7DF5DA", 0.08, 0.27, 0.7)
led_v = material("Iris lens", "D5B6FF", 0.08, 0.27, 0.7)
led_gold = material("Amber signal", "FFC572", 0.24, 0.31, 0.45)
jacket = material("Supervisor jacket", "C4714F", 0.02, 0.55)
shirt = material("Collar", "E4D9C6", 0.02, 0.65)
pants = material("Navy trousers", "24354B", 0.02, 0.6)
skin = material("Warm skin", "BC805E", 0.01, 0.57)
hair = material("Dark hair", "342B30", 0.02, 0.49)


def place(o, name, loc, mat=None, parent=None):
    o.name = name
    if parent:
        o.parent = parent
    o.location = loc
    if mat:
        o.data.materials.append(mat)
    return o


def node(name, loc, parent=None):
    obj = bpy.data.objects.new(name, None)
    scene.collection.objects.link(obj)
    return place(obj, name, loc, parent=parent)


def scale_mesh(obj, dims):
    obj.data.transform(Matrix.Diagonal((*dims, 1)))


def smooth(obj):
    for face in obj.data.polygons:
        face.use_smooth = True


def box(name, loc, dims, mat, parent=None, bevel=0.035):
    bpy.ops.mesh.primitive_cube_add(size=1)
    obj = place(bpy.context.object, name, loc, mat, parent)
    scale_mesh(obj, dims)
    if bevel:
        edge = obj.modifiers.new("Rounded edges", "BEVEL")
        edge.width, edge.segments = bevel, 3
        edge.harden_normals = True
        normal = obj.modifiers.new("Face normals", "WEIGHTED_NORMAL")
        normal.keep_sharp = True
    return obj


def ell(name, loc, radii, mat, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14)
    obj = place(bpy.context.object, name, loc, mat, parent)
    scale_mesh(obj, radii)
    smooth(obj)
    return obj


def cylinder(name, loc, r, depth, mat, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r, depth=depth)
    obj = place(bpy.context.object, name, loc, mat, parent)
    bevel = obj.modifiers.new("Turned edge", "BEVEL")
    bevel.width, bevel.segments = min(0.016, depth * 0.22), 2
    for p in obj.data.polygons:
        p.use_smooth = len(p.vertices) == 4
    obj.modifiers.new("Face normals", "WEIGHTED_NORMAL")
    return obj


def rod(name, start, end, r, mat, parent=None):
    a, b = Vector(start), Vector(end)
    obj = cylinder(name, (a + b) / 2, r, (b - a).length, mat, parent)
    obj.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    return obj


def ring(name, loc, radius, thickness, mat, parent=None):
    bpy.ops.mesh.primitive_torus_add(
        major_segments=64, minor_segments=8, major_radius=radius, minor_radius=thickness
    )
    obj = place(bpy.context.object, name, loc, mat, parent)
    smooth(obj)
    return obj


def rigid(obj, kind):
    bpy.context.view_layer.objects.active = obj
    bpy.ops.rigidbody.object_add()
    rb = obj.rigid_body
    rb.type = kind
    rb.collision_shape = "BOX" if kind == "PASSIVE" else "CYLINDER"
    rb.use_margin, rb.collision_margin = True, 0.002
    rb.friction, rb.restitution = 0.85, 0.12
    return rb


# The game has three vertices. The display model gives a single vertex room for two bodies.
A, B, C = (-1.67, 0.74), (1.67, 0.74), (0, -1.32)
box("Studio ground", (0, 0, -0.60), (200, 200, 0.55), stone, bevel=0)
box("Bench chassis", (-0.12, 0, -0.105), (6.6, 4.65, 0.42), platform, bevel=0.19)
box("Brushed top", (-0.12, 0, 0.113), (6.49, 4.56, 0.075), surface, bevel=0.10)
for i in range(13):
    box(
        "Chassis grille",
        (0.36 + i * 0.17, -2.302, -0.075),
        (0.082, 0.025, 0.078),
        dark,
        bevel=0.013,
    )
for (x1, y1), (x2, y2) in [(A, B), (B, C), (C, A)]:
    rod("One triangle edge", (x1, y1, 0.166), (x2, y2, 0.166), 0.037, mark)
for (x, y), rad, light in [(A, 0.61, led_m), (B, 0.61, led_v), (C, 0.82, led_gold)]:
    cylinder("Station body", (x, y, 0.185), rad, 0.09, dark)
    cylinder("Station surface", (x, y, 0.234), rad - 0.055, 0.028, platform)
    ring("Station perimeter", (x, y, 0.252), rad - 0.035, 0.018, light)
    ring("Station engraving", (x, y, 0.253), rad - 0.16, 0.008, mark)


def robot(tag, accent, light):
    root = node(tag, (0, 0, 0.255))
    box("Hip casting", (0, 0, 0.827), (0.45, 0.292, 0.22), dark, root, 0.077)
    ell("Lumbar joint", (0, 0, 0.982), (0.183, 0.137, 0.16), steel, root)
    for z in (0.94, 0.99, 1.04):
        ell("Flexible ridge", (0, -0.013, z), (0.185, 0.146, 0.034), dark, root)
    ell("Chest housing", (0, 0.003, 1.249), (0.304, 0.189, 0.29), ivory, root)
    box("Service pack", (0, 0.142, 1.25), (0.37, 0.14, 0.35), dark, root, 0.063)
    box("Breast plate", (0, -0.154, 1.267), (0.412, 0.085, 0.202), accent, root, 0.057)
    box("Charge indicator", (-0.078, -0.201, 1.287), (0.102, 0.010, 0.018), light, root, 0.008)
    box("Charge indicator", (0.051, -0.201, 1.287), (0.039, 0.010, 0.018), light, root, 0.007)
    rod("Neck", (0, 0, 1.445), (0, 0, 1.58), 0.089, steel, root)
    head = node("Articulated head", (0, -0.009, 1.695), root)
    ell("Helmet", (0, 0, 0), (0.222, 0.167, 0.195), ivory, head)
    box("Visor", (0, -0.137, 0.006), (0.36, 0.097, 0.14), visor, head, 0.059)
    for sign in (-1, 1):
        box(
            "Optical sensor",
            (sign * 0.095, -0.188, 0.013),
            (0.071, 0.012, 0.021),
            light,
            head,
            0.009,
        )
        rod("Temple bearing", (sign * 0.195, 0, 0), (sign * 0.238, 0, 0), 0.071, accent, head)
    box("Chin vent", (0, -0.134, -0.102), (0.103, 0.023, 0.021), dark, head, 0.007)
    arms, legs = [], []
    for s in (-1, 1):
        shoulder = node("Shoulder", (s * 0.286, 0.002, 1.363), root)
        ell("Shoulder bearing", (0, 0, 0), (0.104, 0.116, 0.107), dark, shoulder)
        ell("Shoulder cap", (s * 0.019, -0.005, 0.014), (0.112, 0.129, 0.104), accent, shoulder)
        rod("Upper arm piston", (0, 0, -0.035), (s * 0.039, 0, -0.266), 0.049, steel, shoulder)
        ell("Upper arm shell", (s * 0.028, -0.005, -0.142), (0.076, 0.079, 0.117), ivory, shoulder)
        elbow = node("Elbow", (s * 0.039, 0, -0.265), shoulder)
        ell("Elbow bearing", (0, 0, 0), (0.062, 0.066, 0.059), dark, elbow)
        ell("Forearm shell", (s * 0.019, -0.006, -0.113), (0.074, 0.079, 0.123), ivory, elbow)
        ell("Gripper palm", (s * 0.018, -0.003, -0.243), (0.055, 0.058, 0.068), dark, elbow)
        for k in (-1, 0, 1):
            box(
                "Finger",
                (s * 0.020 + k * 0.023, -0.010, -0.300),
                (0.018, 0.040, 0.060),
                steel,
                elbow,
                0.007,
            )
        hip = node("Hip", (s * 0.133, 0, 0.801), root)
        ell("Hip bearing", (0, 0, 0), (0.095, 0.092, 0.090), steel, hip)
        ell("Thigh armor", (s * 0.007, -0.009, -0.15), (0.104, 0.11, 0.163), ivory, hip)
        knee = node("Knee", (s * 0.007, 0, -0.304), hip)
        ell("Knee pivot", (0, 0, 0), (0.083, 0.090, 0.079), dark, knee)
        ell("Knee shield", (0, -0.076, 0.007), (0.076, 0.042, 0.071), accent, knee)
        rod("Shin actuator", (0, 0.016, -0.035), (0, 0.018, -0.298), 0.040, steel, knee)
        ell("Shin fairing", (0, -0.026, -0.148), (0.077, 0.078, 0.147), ivory, knee)
        ankle = node("Ankle", (0, 0, -0.329), knee)
        ell("Ankle bearing", (0, 0, 0.012), (0.06, 0.069, 0.061), dark, ankle)
        box("Sole", (0, -0.049, -0.129), (0.183, 0.309, 0.062), dark, ankle, 0.026)
        box("Foot shell", (0, -0.064, -0.086), (0.178, 0.274, 0.093), ivory, ankle, 0.037)
        arms.append((shoulder, elbow))
        legs.append((hip, knee, ankle))
    return root, head, arms, legs


robots = [robot("Mint humanoid", mint, led_m), robot("Violet humanoid", lilac, led_v)]
# A human sets the start conditions at a separate console. No command is sent during the move.
human = node("Supervisor", (-2.79, 1.11, 0.157))
human.rotation_euler.z = 0.30
for s in (-1, 1):
    rod("Trouser leg", (s * 0.106, 0.02, 0.77), (s * 0.123, 0.005, 0.14), 0.089, pants, human)
    box("Walking shoe", (s * 0.126, -0.074, 0.070), (0.178, 0.293, 0.123), hair, human, 0.045)
ell("Jacket body", (0, 0.005, 1.035), (0.221, 0.165, 0.369), jacket, human)
box("Jacket front", (0, -0.136, 1.04), (0.22, 0.047, 0.39), jacket, human, 0.038)
box("Jacket fastener", (0, -0.166, 1.047), (0.014, 0.009, 0.32), shirt, human, 0.005)
ell("Shirt collar", (0, -0.005, 1.349), (0.104, 0.108, 0.085), shirt, human)
rod("Neck", (0, -0.003, 1.34), (0, -0.003, 1.52), 0.068, skin, human)
ell("Head", (0, -0.01, 1.602), (0.145, 0.126, 0.184), skin, human)
ell("Hair cap", (0, 0.021, 1.694), (0.150, 0.132, 0.115), hair, human)
ell("Tied hair", (0, 0.125, 1.644), (0.113, 0.094, 0.093), hair, human)
ell("Nose", (0, -0.131, 1.592), (0.030, 0.036, 0.042), skin, human)
for s in (-1, 1):
    ell("Ear", (s * 0.138, -0.008, 1.602), (0.026, 0.034, 0.048), skin, human)
    ell("Eye", (s * 0.052, -0.122, 1.636), (0.014, 0.009, 0.010), hair, human)
    p0 = (s * 0.177, 0, 1.254)
    p1 = (s * 0.213, -0.061, 1.01)
    p2 = (s * 0.176, -0.272, 1.043)
    rod("Jacket upper sleeve", p0, p1, 0.083, jacket, human)
    rod("Jacket lower sleeve", p1, p2, 0.065, jacket, human)
    ell("Hand", (s * 0.165, -0.29, 1.055), (0.048, 0.084, 0.044), skin, human)
# The amber start token falls under Bullet gravity onto a fixed desk. Its motion is decorative.
console = (-2.66, 0.53)
box("Console foot", (*console, 0.29), (0.46, 0.35, 0.22), dark, bevel=0.05)
rod("Console column", (*console, 0.37), (*console, 1.025), 0.081, steel)
desk = box("Fixed control desk", (*console, 1.042), (0.75, 0.49, 0.103), dark, bevel=0.05)
rigid(desk, "PASSIVE")
box(
    "Console display",
    (console[0] + 0.109, console[1] - 0.02, 1.104),
    (0.36, 0.32, 0.022),
    visor,
    bevel=0.026,
)
for k in range(3):
    box(
        "Console trace",
        (console[0] + 0.087, console[1] + 0.045 - k * 0.052, 1.12),
        (0.215 - k * 0.038, 0.015, 0.006),
        led_m,
        bevel=0.002,
    )
puck = cylinder(
    "Bullet start token", (console[0] - 0.205, console[1], 1.546), 0.087, 0.077, led_gold
)
rb = rigid(puck, "ACTIVE")
rb.mass = 0.045
rb.linear_damping = 0.36
rb.angular_damping = 0.73
scene.rigidbody_world.substeps_per_frame = 8
scene.rigidbody_world.solver_iterations = 12


def light(name, pos, energy, size, tint):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    data.color = color(tint)[:3]
    ob = bpy.data.objects.new(name, data)
    scene.collection.objects.link(ob)
    ob.location = pos
    ob.rotation_euler = (Vector((-0.20, 0, 0.55)) - ob.location).to_track_quat("-Z", "Y").to_euler()


light("Softbox", (-4.3, -4.8, 8), 850, 6, "FFF2DB")
light("Broad fill", (3.8, -1.8, 5.6), 720, 5, "DAE8FF")
light("Rim card", (1.2, 4.7, 6.1), 980, 4.5, "C2DFFF")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.38, 0.45, 0.51, 1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.48
cam_data = bpy.data.cameras.new("Studio camera")
cam = bpy.data.objects.new("Studio camera", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
cam.data.type = "ORTHO"
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = args.samples
scene.cycles.use_denoising = False
scene.cycles.max_bounces = 3
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 2
scene.render.use_persistent_data = True
scene.render.image_settings.file_format = "JPEG"
scene.render.image_settings.quality = 95
scene.render.resolution_x = args.width
scene.render.resolution_y = round(args.width * 0.75)
scene.render.resolution_percentage = 100
scene.render.fps = 12
scene.frame_start = 1
scene.frame_end = 97
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"


def smoothstep(value):
    v = min(1, max(0, value))
    return v * v * (3 - 2 * v)


def pose(t):
    progress = smoothstep((t - 2.0) / 4.3)
    motion = math.sin(math.pi * progress) ** 0.7
    for i, (root, head, arms, legs) in enumerate(robots):
        x, y = (A, B)[i]
        dest = (-0.29, 0.29)[i]
        direction = (1, -1)[i]
        walk = progress * math.tau * 3 + i * math.pi
        root.location = (
            x + (dest - x) * progress,
            y + (C[1] - y) * progress,
            0.267 + 0.045 * motion * abs(math.sin(walk)),
        )
        root.rotation_euler.z = direction * (0.075 + 0.45 * math.sin(math.pi * progress))
        head.rotation_euler.z = direction * (0.12 + 0.17 * math.sin(t * 1.6))
        for j, ((shoulder, elbow), (hip, knee, ankle)) in enumerate(zip(arms, legs)):
            side = (-1, 1)[j]
            swing = side * math.sin(walk) * motion
            shoulder.rotation_euler = (0.10 - 0.40 * swing, -side * 0.09, 0)
            elbow.rotation_euler.x = -0.30 - 0.09 * swing
            hip.rotation_euler.x = 0.43 * swing
            knee.rotation_euler.x = -0.32 * max(0, swing)
            ankle.rotation_euler.x = -hip.rotation_euler.x - knee.rotation_euler.x
    orbit = smoothstep((t - 0.5) / 6)
    az = math.radians(13 - 20 * orbit)
    elev = math.radians(23 + 8 * orbit)
    center = Vector((-0.28, -0.04, 0.59))
    cam.location = center + Vector(
        (
            10 * math.sin(az) * math.cos(elev),
            -10 * math.cos(az) * math.cos(elev),
            10 * math.sin(elev),
        )
    )
    cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.ortho_scale = 7.28 - 0.37 * orbit


receipt = {}
for f in range(1, 98):
    scene.frame_set(f)
    pose((f - 1) / 12)
    bpy.context.view_layer.update()
    if f in (1, 12, 97):
        co = puck.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world.translation
        receipt[str(f)] = [round(v, 5) for v in co]
    if selected and f not in selected:
        continue
    scene.render.filepath = str(output / f"stage-{f:03}.jpg")
    bpy.ops.render.render(write_still=True)
(output / "stage.json").write_text(
    json.dumps(
        {
            "fps": 12,
            "frames": 97,
            "width": args.width,
            "height": scene.render.resolution_y,
            "token_positions": receipt,
            "engine": "Blender Cycles CPU; Bullet rigid-body start cue",
        },
        indent=2,
    )
    + "\n"
)
