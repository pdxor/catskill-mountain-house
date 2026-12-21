"""2026-12-20: complete exterior sash on remaining east-facade windows. Dimensions inferred.
Run through Blender MCP after refine_upper_reveals.py.
"""
import bpy,bmesh,math,pathlib,json
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house')
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
glass=next(o for o in arch.objects if 'Blue grey window glass' in o.name)
name='East facade sash • 2026-12-20'
coll=bpy.data.collections.get(name)
if coll:
    for o in list(coll.objects):bpy.data.objects.remove(o,do_unlink=True)
else:
    coll=bpy.data.collections.new(name);scene.collection.children.link(coll)
verts=[];faces=[]
def box(x,y,z,depth,width,height,tilt=0):
    start=len(verts)
    for a,b,c in [(-1,-1,-1),(-1,-1,1),(-1,1,-1),(-1,1,1),(1,-1,-1),(1,-1,1),(1,1,-1),(1,1,1)]:
        xx=a*depth/2;zz=c*height/2
        verts.append((x+xx*math.cos(tilt)+zz*math.sin(tilt),y+b*width/2,z-xx*math.sin(tilt)+zz*math.cos(tilt)))
    for f in [(0,4,6,2),(1,3,7,5),(0,1,5,4),(2,6,7,3),(0,2,3,1),(4,5,7,6)]:faces.append(tuple(start+i for i in f))

# Retain the existing inferred sash divisions; put exterior bars ahead of glass.
count=0
for z in [4.05,8.15,12.25]:
    for y in range(-42,43,3):
        if z==8.15 and abs(y)<=21:continue
        found=[v for v in glass.data.vertices if abs(v.co.x-6)<.03 and abs(v.co.y-y)<.63 and abs(v.co.z-z)<.98]
        assert len(found)==8,(y,z,len(found))
        for dy in [-.68,0,.68]:box(6.13,y+dy,z,.08,.09 if dy else .055,2.12)
        for dz in [-1.03,0,1.03]:box(6.13,y,z+dz,.08,1.45,.07)
        count+=1
assert count==72
mesh=bpy.data.meshes.new('East facade exterior sash');mesh.from_pydata(verts,[],faces)
mesh.materials.append(next(o.data.materials[0] for o in arch.objects if 'Painted cornices' in o.name))
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('Exterior sash • 72 east-facade windows',mesh);coll.objects.link(obj)
assert len(mesh.polygons)==2592
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture','Piazza shutter','Ground-floor window','Upper-floor window','East facade sash')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'windows':72,'sashBars':432,'addedMeshes':1,'addedTriangles':5184,'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
(P/'evidence/nightly-2026-12-20').mkdir(parents=True,exist_ok=True)
(P/'evidence/nightly-2026-12-20/export-check.json').write_text(json.dumps(result,indent=2))
