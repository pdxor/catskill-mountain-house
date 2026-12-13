"""Complete existing interpretive dining fixtures through Blender MCP.
The floor plan supports the room, not these fixtures. No historical match claimed.
Adds connecting arms, sockets, hubs and ceiling mounts without replacing old meshes.
"""
import bpy, bmesh, math, pathlib
from mathutils import Vector
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house')
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
interior=next(c for c in scene.collection.children if c.name.startswith('Interiors'))
brass=next(o.data.materials[0] for o in interior.objects if 'Aged brass' in o.name)
name='Dining fixture connections • 2026-12-12'
old=bpy.data.collections.get(name)
if old:
    for o in list(old.objects): bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.collections.remove(old)
coll=bpy.data.collections.new(name);scene.collection.children.link(coll)
verts=[];faces=[]
def tube(path,r=.028,sides=8):
    start=len(verts)
    for i,p in enumerate(path):
        p=Vector(p);t=(Vector(path[min(i+1,len(path)-1)])-Vector(path[max(i-1,0)])).normalized()
        side=t.cross(Vector((0,0,1)))
        if side.length<.001: side=t.cross(Vector((0,1,0)))
        side.normalize();up=t.cross(side).normalized()
        for k in range(sides):
            a=k*math.tau/sides;verts.append(tuple(p+r*(math.cos(a)*side+math.sin(a)*up)))
    for i in range(len(path)-1):
        for k in range(sides):
            a=start+i*sides+k;b=start+i*sides+(k+1)%sides;faces.append((a,b,b+sides,a+sides))
    faces.append(tuple(start+k for k in range(sides-1,-1,-1)))
    last=start+(len(path)-1)*sides;faces.append(tuple(last+k for k in range(sides)))
def lathe(x,y,profile,n=24):
    start=len(verts)
    for z,r in profile:
        for k in range(n):
            a=k*math.tau/n;verts.append((x+r*math.cos(a),y+r*math.sin(a),z))
    for j in range(len(profile)-1):
        for k in range(n):
            a=start+j*n+k;b=start+j*n+(k+1)%n;faces.append((a,b,b+n,a+n))
    faces.append(tuple(start+k for k in range(n-1,-1,-1)))
    last=start+(len(profile)-1)*n;faces.append(tuple(last+k for k in range(n)))
for y in [-38,-32,-26,-20,-14]:
    # Existing model's ceiling is z=5.98; stem ends at 6.05.
    lathe(0,y,[(5.88,.055),(5.91,.11),(5.96,.18),(5.98,.18)])
    # Hub bridges the lower stem (z=4.85) to the six curved arms.
    lathe(0,y,[(4.43,.035),(4.46,.065),(4.50,.09),(4.58,.11),
               (4.68,.10),(4.78,.075),(4.88,.055)])
    for k in range(6):
        a=k*math.tau/6
        # Match original candle locations after the architecture rotation.
        dx=-math.sin(a);dy=math.cos(a)
        path=[]
        for j in range(17):
            t=j/16;r=.07+.53*t;z=4.65-.20*math.sin(math.pi*t)-.08*t
            path.append((r*dx,y+r*dy,z))
        tube(path)
        lathe(.6*dx,y+.6*dy,[(4.55,.035),(4.57,.065),(4.59,.10),
                            (4.61,.10),(4.63,.065),(4.68,.062)])
mesh=bpy.data.meshes.new('Dining fixture arms and sockets')
mesh.from_pydata(verts,[],faces);mesh.materials.append(brass)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
for p in mesh.polygons:p.use_smooth=len(p.vertices)==4
obj=bpy.data.objects.new('Five interpretive six-arm fixture assemblies',mesh);coll.objects.link(obj)
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'fixtures':5,'connectingArms':30,'detailMeshes':1,'vertices':len(mesh.vertices),'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
