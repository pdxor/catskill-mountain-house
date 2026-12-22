"""2026-12-21: additive relief on the 58 upper east-facade shutter panels.
LOC exterior / Allen figure 9 guide louvered form, not exact profiles or counts.
Run through Blender MCP after refine_east_sash.py. Named collection is replaceable.
"""
import bpy,bmesh,math,pathlib,json
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house')
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
source=next(o for o in arch.objects if 'Shutter charcoal green' in o.name)
bm=bmesh.new();bm.from_mesh(source.data);unseen=set(bm.verts);centers=[]
while unseen:
    seed=unseen.pop();part={seed};queue=[seed]
    while queue:
        v=queue.pop()
        for e in v.link_edges:
            other=e.other_vert(v)
            if other in unseen: unseen.remove(other);part.add(other);queue.append(other)
    lo=[min(v.co[k] for v in part) for k in range(3)]
    hi=[max(v.co[k] for v in part) for k in range(3)]
    c=[(lo[k]+hi[k])/2 for k in range(3)]
    if len(part)==8 and abs(c[0]-6.13)<.01 and abs(c[2]-12.25)<.01:
        centers.append(c)
bm.free();assert len(centers)==58,len(centers)
name='Upper east shutter relief • 2026-12-21'
old=bpy.data.collections.get(name)
if old:
    for o in list(old.objects):bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.collections.remove(old)
coll=bpy.data.collections.new(name);scene.collection.children.link(coll)
verts=[];faces=[]
def box(x,y,z,depth,width,height,tilt=0):
    start=len(verts)
    for a,b,c in [(-1,-1,-1),(-1,-1,1),(-1,1,-1),(-1,1,1),(1,-1,-1),(1,-1,1),(1,1,-1),(1,1,1)]:
        xx=a*depth/2;zz=c*height/2
        verts.append((x+xx*math.cos(tilt)+zz*math.sin(tilt),y+b*width/2,z-xx*math.sin(tilt)+zz*math.cos(tilt)))
    for f in [(0,4,6,2),(1,3,7,5),(0,1,5,4),(2,6,7,3),(0,2,3,1),(4,5,7,6)]:faces.append(tuple(start+i for i in f))
for x,y,z in centers:
    for dy in [-.2025,.2025]:box(6.215,y+dy,z,.07,.045,2.07)
    for dz in [-1.005,0,1.005]:box(6.215,y,z+dz,.07,.36,.06)
    for half in [-1,1]:
        for j in range(10):
            zz=z+half*(.10+j*.09)
            box(6.215,y,zz,.025,.35,.085,math.radians(-28))
mesh=bpy.data.meshes.new('Upper east shutter frames and louvers');mesh.from_pydata(verts,[],faces)
mesh.materials.append(source.data.materials[0])
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('Fifty-eight upper east shutter overlays',mesh);coll.objects.link(obj)
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture','Piazza shutter','Ground-floor window','Upper-floor window','East facade sash','Upper east shutter')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'shutters':len(centers),'louvers':len(centers)*20,'addedMeshes':1,'addedTriangles':len(faces)*2,'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
(P/'evidence/nightly-2026-12-21').mkdir(parents=True,exist_ok=True)
(P/'evidence/nightly-2026-12-21/export-check.json').write_text(json.dumps(result,indent=2))
