"""2026-12-14: additive relief on the thirty piazza-level shutter panels.
LOC exterior / Allen figure 9 guide louvered form, not exact profiles or counts.
Run through Blender MCP after refine_deck_uv.py. Named collection is replaceable.
"""
import bpy,bmesh,math,pathlib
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
    if len(part)==8 and abs(c[0]-6.13)<.01 and abs(c[2]-8.15)<.01 and abs(c[1])<22.1:
        centers.append(c)
bm.free();assert len(centers)==30,len(centers)
name='Piazza shutter relief • 2026-12-14'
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
mesh=bpy.data.meshes.new('Piazza shutter frames and louvers');mesh.from_pydata(verts,[],faces)
mesh.materials.append(source.data.materials[0])
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('Thirty framed louvered shutter overlays',mesh);coll.objects.link(obj)
windowys=sorted(set(round(c[1]/3)*3 for c in centers));assert len(windowys)==15
# Complete exterior jamb infill and put sash bars in front of the glazing.
# Original interior-facing bars remain useful from inside the rooms.
for label,material_key in [('Jamb infill','Weathered ivory'),('Exterior sash','Painted cornices')]:
    verts=[];faces=[]
    for y in windowys:
        if label=='Jamb infill':
            for dy in [-.875,.875]:box(6.0,y+dy,8.15,.24,.30,2.12)
        else:
            for dy in [-.68,0,.68]:box(6.13,y+dy,8.15,.08,.09 if dy else .055,2.12)
            for dz in [-1.03,0,1.03]:box(6.13,y,8.15+dz,.08,1.45,.07)
    detail=bpy.data.meshes.new(label);detail.from_pydata(verts,[],faces)
    detail.materials.append(next(o.data.materials[0] for o in arch.objects if material_key in o.name))
    bm=bmesh.new();bm.from_mesh(detail);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(detail);bm.free()
    part=bpy.data.objects.new(label+' • fifteen piazza windows',detail);coll.objects.link(part)
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture','Piazza shutter')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'shutters':len(centers),'louvers':len(centers)*20,'completedWindowOpenings':len(windowys),'addedMeshes':3,'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
