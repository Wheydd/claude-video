# torre_fis.py: FÍSICA calculada uma vez (Bullet, dentro do Blender): a roda cai, rola e arrebenta os caixotes. Saída ../palco/torre_fis.bin: cabeçalho JSON + int16 [corpo][quadro][x,y,z,qx,qy,qz,qw].
import bpy, json, math, numpy as np
from mathutils import Matrix, Quaternion, Vector, Euler
N = 210; OUT = __file__.rsplit("/", 2)[0] + "/palco/"; R0 = np.random.default_rng(4); bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.fps = 30; s.frame_start = 0; s.frame_end = N
bpy.ops.rigidbody.world_add(); w = s.rigidbody_world; w.point_cache.frame_start = 0; w.point_cache.frame_end = N; w.substeps_per_frame = 20; w.solver_iterations = 30
# mundo do motor (x, y cima, z câmera) -> Blender (x, -z, y)
B = lambda p: Vector((p[0], -p[2], p[1]))
def corpo(nome, p, d, tipo="ACTIVE", m=1., forma="BOX", rot=(0, 0, 0), quica=.15, atr=.6, dorme=1):
    if forma == "BOX": bpy.ops.mesh.primitive_cube_add(size=1, location=B(p), rotation=rot); o = bpy.context.object; o.scale = (d[0], d[2], d[1])
    else: bpy.ops.mesh.primitive_cylinder_add(radius=d[0], depth=d[1], vertices=32, location=B(p), rotation=rot); o = bpy.context.object
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.name = nome; bpy.ops.rigidbody.object_add(type=tipo); r = o.rigid_body; r.mass = m; r.collision_shape = "BOX" if forma == "BOX" else "CYLINDER" if forma == "CYL" else "CONVEX_HULL"; r.restitution = quica; r.friction = atr; r.use_margin = True; r.collision_margin = .002; r.linear_damping = .05; r.angular_damping = .12
    if tipo == "ACTIVE" and dorme: r.use_deactivation = True; r.use_start_deactivated = True
    return o
for p, d in [((0, -.5, 0), (30, 1, 20)), ((8.4, 3, 0), (2, 8, 20)), ((-8.4, 3, 0), (2, 8, 20)), ((0, 3, -5), (30, 8, 2))]: corpo("fixo", p, d, "PASSIVE")
# roda: cai do eixo (18), bate (32), rola para a direita; depois de 141 a física assume
RD = 1.04; GZ = .36
def traj(f):
    if f < 18: return -5.2, 2.35, 0.
    if f < 32: t = (f - 18) / 14; return -5.2 + .10 * t, 2.35 - (2.35 - RD) * t * t, -.25 * t
    y = RD; q = f - 32
    if q < 10: y += .16 * math.sin(math.pi * q / 10)
    elif q < 15: y += .035 * math.sin(math.pi * (q - 10) / 5)
    a = .1235; d = 0.; 
    for k in range(int(q * 4)): d += a / 4 * min(1, max(0, (k / 4 - 4) / 24)) ** 1.1
    return -5.10 + d, y, -.25 - d / RD
G = corpo("roda", (*traj(0)[:2], GZ), (RD, .24), m=60, forma="CYL", rot=(math.pi / 2, 0, 0), quica=.25, atr=.5, dorme=0); G.rotation_mode = "QUATERNION"; base = Quaternion((1, 0, 0), math.pi / 2); G.rigid_body.angular_damping = .25; G.rigid_body.use_deactivation = False; SOLTA = 139
for f in range(0, SOLTA + 1): x, y, a = traj(f); G.location = B((x, y, GZ)); G.rotation_quaternion = Quaternion((0, 1, 0), -a) @ base; G.keyframe_insert("location", frame=f); G.keyframe_insert("rotation_quaternion", frame=f)
G.rigid_body.kinematic = True; G.rigid_body.keyframe_insert("kinematic", frame=SOLTA - 1); G.rigid_body.kinematic = False; G.rigid_body.keyframe_insert("kinematic", frame=SOLTA)
P = []  # (nome, tipo, dims)
def caixote(k, x, y, z, L=.66, H=.58, giro=0.):
    e = .028; n = 4; M = Matrix.Rotation(giro, 3, "Z")
    def pl(c, d, t):
        q = M @ Vector((c[0], -c[2], 0)); nome = f"c{len(P)}"; corpo(nome, (x + q[0], y + c[1], z - q[1]), d, m=.5 * d[0] * d[1] * d[2] / .004 + .1, rot=(0, 0, giro), quica=.2, atr=.55); P.append((nome, t, d))
    for sx in (-1, 1):
        for sz in (-1, 1): pl((sx * (L / 2 - .03), H / 2, sz * (L / 2 - .03)), (.05, H - .004, .05), "poste")
    h = (H - .006) / n
    for i in range(n):
        yy = .003 + h * (i + .5)
        for sz in (-1, 1): pl((0, yy, sz * (L / 2 + .012)), (L + .06, h - .012, e), "tabua")
        for sx in (-1, 1): pl((sx * (L / 2 + .012), yy, 0), (e, h - .012, L - .012), "tabua")
    for i in range(4): pl((0, H + .016, (i - 1.5) * L / 4), (L + .05, e, L / 4 - .012), "tabua")
def miudo(x, y, z, n, L=.5, H=.5):
    for i in range(n): r = R0.uniform(.035, .085); nome = f"c{len(P)}"; corpo(nome, (x + R0.uniform(-.5, .5) * (L - .2), y + .05 + H * (i + .5) / n * .9, z + R0.uniform(-.5, .5) * (L - .2)), (r, .022), m=.25, forma="CYL", rot=(R0.uniform(-.2, .2), 0, 0), quica=.45, atr=.35); P.append((nome, "rodinha", (r, .022, r)))
caixote(0, -1.55, 0, .14, giro=.06); miudo(-1.55, 0, .14, 16); caixote(1, -1.50, .615, .18, .54, .46, giro=-.16); miudo(-1.50, .62, .18, 12, .42, .36)
caixote(2, 1.15, 0, .12, .74, .66, giro=-.05); miudo(1.15, 0, .12, 20, .56, .56)
caixote(3, 5.75, 0, .22, .74, .66, giro=.1); miudo(5.75, 0, .22, 14, .56, .5); caixote(4, 6.25, .0, 1.10, .6, .54, giro=.3); caixote(5, 5.9, .70, .24, .56, .48, giro=-.2); miudo(5.9, .71, .24, 12, .42, .36)
NM = ["roda"] + [p[0] for p in P]; Q = np.zeros((len(NM), N, 7), "f4"); dg = bpy.context.evaluated_depsgraph_get(); C = Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0)))
for f in range(N):
    s.frame_set(f); dg.update()
    for i, k in enumerate(NM):
        m = s.objects[k].evaluated_get(dg).matrix_world; p = C @ m.translation; r = C @ m.to_3x3().normalized() @ (Matrix.Identity(3) if k == "roda" or P[i - 1][1] == "rodinha" else C.transposed()); q = r.to_quaternion(); Q[i, f] = (*p, q.x, q.y, q.z, q.w)
mv = np.abs(np.diff(Q[:, :, :3], axis=1)).max(2); print("corpos", len(NM), "primeiro movimento", sorted({int(np.argmax(v > .004)) for v in mv}), "vel máx", mv.max().round(2), "fora", [(NM[i], Q[i, -1, :3].round(1).tolist()) for i in range(len(NM)) if Q[i, :, 1].min() < -.3 or abs(Q[i, -1, 0]) > 7.5][:6])
for f in (0, 20, 31, 60, 90, 120, 138, 142, 146, 150, 160, 175, 190, 205): print(f, Q[0, f].round(2).tolist())
j = json.dumps(dict(n=N, P=[[t, [round(float(x), 4) for x in d]] for _, t, d in P])).encode(); j += b" " * (-len(j) % 4); E = np.array([4000, 4000, 4000, 32000, 32000, 32000, 32000]); open(OUT + "torre_fis.bin", "wb").write(len(j).to_bytes(4, "little") + j + np.round(Q * E).astype("<i2").tobytes()); print("fis", Q.size * 2 / 1e6, "MB")
