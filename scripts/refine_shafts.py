"""2026-12-11: recessed flutes and molded bases, via Blender MCP.
Photo reference: Courtney Allen 2014, figure 9 (1897 piazza).
Flute count, depth, taper and molding dimensions are interpretations.
Run after refine_capitals.py. Re-running replaces only this pass's collection.
"""
import bpy, bmesh, math, pathlib
P = pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house')
scene = bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch = next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
trim = next(o for o in arch.objects if 'Painted cornices' in o.name)
name = 'Fluted shafts and bases • 2026-12-11'
old = bpy.data.collections.get(name)
pending = []
# Select disconnected components by material, measured bounds and vertex count.
# Check all counts before changing any source mesh.
for obj in arch.objects:
    if not any(s in obj.name for s in ['Painted cornices', 'Weathered ivory']):
        continue
    bm = bmesh.new(); bm.from_mesh(obj.data)
    unseen = set(bm.verts); remove = []; count = 0
    while unseen:
        seed = unseen.pop(); part = {seed}; queue = [seed]
        while queue:
            v = queue.pop()
            for edge in v.link_edges:
                w = edge.other_vert(v)
                if w in unseen:
                    unseen.remove(w); part.add(w); queue.append(w)
        lo = [min(v.co[k] for v in part) for k in range(3)]
        hi = [max(v.co[k] for v in part) for k in range(3)]
        if (lo[0] > 9.3 and hi[0] < 10.7 and lo[2] > 6.52 and hi[2] < 13.41
                and hi[1]-lo[1] < 1.2 and len(part) in [10,32,48]):
            remove.extend(part); count += 1
    expected = 26 if obj == trim else 208
    assert count == (0 if old else expected), (obj.name, count, expected)
    pending.append((obj,bm,remove,count))
for obj,bm,remove,count in pending:
    bmesh.ops.delete(bm,geom=remove,context='VERTS')
    bm.to_mesh(obj.data); bm.free()
if old:
    for obj in list(old.objects): bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.collections.remove(old)
coll = bpy.data.collections.new(name); scene.collection.children.link(coll)
verts = []; faces = []
def rings(profile, segments, fluted=False):
    start = len(verts)
    for z,r,amount in profile:
        for j in range(segments):
            angle = j*math.tau/segments
            # Flat fillets separate gently rounded concave channels.
            phase = (j/(segments/24))%1
            groove = math.sin(math.pi*max(0,min(1,(phase-.12)/.76)))**.7
            radius = r - (.035*amount*groove if fluted else 0)
            verts.append((radius*math.cos(angle),radius*math.sin(angle),z))
    for k in range(len(profile)-1):
        for j in range(segments):
            a=start+k*segments+j; b=start+k*segments+(j+1)%segments
            faces.append((a,b,b+segments,a+segments))
    faces.append(tuple(start+j for j in range(segments-1,-1,-1)))
    last=start+(len(profile)-1)*segments
    faces.append(tuple(last+j for j in range(segments)))
# Torus / scotia / torus profile, seated on the existing square plinth.
rings([(6.52,.54,0),(6.55,.565,0),(6.59,.575,0),(6.63,.56,0),
       (6.67,.515,0),(6.70,.49,0),(6.73,.475,0),(6.77,.46,0),
       (6.81,.475,0),(6.84,.505,0),(6.87,.52,0),(6.90,.515,0),
       (6.94,.48,0),(6.97,.445,0),(7.01,.43,0)],96)
# Grooves terminate softly at both ends; continuous taper keeps them attached.
rings([(6.97,.43,0),(7.02,.43,.5),(7.10,.43,1),(8.2,.425,1),
       (10.2,.403,1),(12.8,.367,1),(13.24,.361,1),
       (13.32,.36,.5),(13.40,.36,0)],192,True)
mesh=bpy.data.meshes.new('Recessed flutes and molded base shared geometry')
mesh.from_pydata(verts,[],faces);mesh.materials.append(trim.data.materials[0])
bm=bmesh.new();bm.from_mesh(mesh)
bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
for poly in mesh.polygons: poly.use_smooth=len(poly.vertices)==4
for i in range(13):
    obj=bpy.data.objects.new('Fluted column shaft %02d'%(i+1),mesh)
    obj.location=(10,-21+i*3.5,0);coll.objects.link(obj)
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts')):
        for obj in c.objects: obj.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'removedComponents':sum(p[3] for p in pending),'shafts':13,'sharedVertices':len(mesh.vertices),'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
