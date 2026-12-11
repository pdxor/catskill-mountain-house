"""2026-12-10: photo-informed Corinthian ornament, not a measured replica.
Run after refine_piazza.py through Blender MCP with the twin open.
Only removes small isolated original capital pieces in a tightly bounded region.
"""
import bpy,bmesh,math,pathlib,json
from mathutils import Vector
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house');scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
trimobj=next(o for o in arch.objects if 'Painted cornices' in o.name)
mat=trimobj.data.materials[0]
# Find disconnected capital components, never delete a connected facade/rail.
bm=bmesh.new();bm.from_mesh(trimobj.data);unseen=set(bm.verts);remove=[];removed=0
while unseen:
 seed=unseen.pop();part={seed};queue=[seed]
 while queue:
  v=queue.pop()
  for edge in v.link_edges:
   other=edge.other_vert(v)
   if other in unseen:unseen.remove(other);part.add(other);queue.append(other)
 lo=[min(v.co[k] for v in part) for k in range(3)];hi=[max(v.co[k] for v in part) for k in range(3)]
 if lo[0]>8.9 and hi[0]<11.1 and lo[2]>13.27 and hi[2]<14.12 and hi[1]-lo[1]<1.3 and any(abs((lo[1]+hi[1])/2-(-21+i*3.5))<.7 for i in range(13)):
  remove.extend(part);removed+=1
bmesh.ops.delete(bm,geom=remove,context='VERTS');bm.to_mesh(trimobj.data);bm.free()
name='Corinthian detail • 2026-12-10'
old=bpy.data.collections.get(name)
if old:
 for o in list(old.objects):bpy.data.objects.remove(o,do_unlink=True)
 bpy.data.collections.remove(old)
coll=bpy.data.collections.new(name);scene.collection.children.link(coll)
verts=[];faces=[]
def lathe(profile,segments=48):
 start=len(verts)
 for z,r in profile:
  for i in range(segments):a=i*math.tau/segments;verts.append((r*math.cos(a),r*math.sin(a),z))
 for j in range(len(profile)-1):
  for i in range(segments):a=start+j*segments+i;b=start+j*segments+(i+1)%segments;faces.append((a,b,b+segments,a+segments))
def tube(path,r=.025,sides=6):
 start=len(verts)
 for i,p in enumerate(path):
  p=Vector(p);t=Vector(path[min(i+1,len(path)-1)])-Vector(path[max(i-1,0)]);t.normalize();side=t.cross(Vector((0,0,1)))
  if side.length<.001:side=t.cross(Vector((0,1,0)))
  side.normalize();up=t.cross(side).normalized()
  for k in range(sides):a=k*math.tau/sides;verts.append(tuple(p+r*(math.cos(a)*side+math.sin(a)*up)))
 for i in range(len(path)-1):
  for k in range(sides):a=start+i*sides+k;b=start+i*sides+(k+1)%sides;faces.append((a,b,b+sides,a+sides))
# Bell, neck rings and upper lip fit between the shaft and existing entablature.
lathe([(13.32,.37),(13.34,.44),(13.38,.45),(13.40,.40),(13.46,.40),(13.60,.43),(13.77,.50),(13.84,.54),(13.88,.54),(13.91,.49)])
# Two offset tiers of lobed curling leaves. Exact leaf carving is inferred.
for tier in range(2):
 for k in range(8):
  a=k*math.tau/8+tier*math.pi/8;start=len(verts);z0=13.39+tier*.16;hh=.36-tier*.03
  for j in range(9):
   t=j/8;r=.414+.12*t+.105*t**4;width=.18*math.sin(math.pi*(.1+.9*t))*(1+.18*math.sin(t*6*math.pi));z=z0+hh*t-.08*t**6
   for u in [-1,-.5,0,.5,1]:
    angle=a+u*width;rr=r+.025*(1-u*u);verts.append((rr*math.cos(angle),rr*math.sin(angle),z-.018*abs(u)))
  for j in range(8):
   for i in range(4):b=start+j*5+i;faces.append((b,b+1,b+6,b+5))
  tube([((.44+.12*t+.105*t**4)*math.cos(a),(.44+.12*t+.105*t**4)*math.sin(a),z0+hh*t-.08*t**6) for t in [j/12 for j in range(13)]],.009,5)
# Paired outward curls on each face, below a gently concave abacus.
for side in range(4):
 a=side*math.pi/2
 for sign in [-1,1]:
  path=[]
  for j in range(33):
   t=j/32;angle=math.pi*1.35+t*math.pi*2.1;radius=.115*(1-.83*t);u=sign*(.28+radius*math.cos(angle));r=.47;z=13.80+radius*math.sin(angle)
   path.append((r*math.cos(a)-u*math.sin(a),r*math.sin(a)+u*math.cos(a),z))
  tube(path,.026,8)
# Abacus: concave-sided square instead of a crude block silhouette.
start=len(verts);ring=[]
for side in range(4):
 for j in range(9):
  t=j/9;u=-.59+1.18*t;r=.59-.10*math.sin(math.pi*t);a=side*math.pi/2;ring.append((r*math.cos(a)-u*math.sin(a),r*math.sin(a)+u*math.cos(a)))
for z in [13.92,14.05]:
 for x,y in ring:verts.append((x,y,z))
n=len(ring);faces.extend([tuple(start+i for i in range(n-1,-1,-1)),tuple(start+n+i for i in range(n))])
for i in range(n):faces.append((start+i,start+(i+1)%n,start+(i+1)%n+n,start+i+n))
mesh=bpy.data.meshes.new('Corinthian capital shared geometry');mesh.from_pydata(verts,[],faces);mesh.materials.append(mat)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
for poly in mesh.polygons:poly.use_smooth=len(poly.vertices)==4
for i in range(13):
 o=bpy.data.objects.new('Corinthian capital %02d'%(i+1),mesh);o.location=(10,-21+i*3.5,0);coll.objects.link(o)
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
 if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail')):
  for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'removedOriginalComponents':removed,'capitalCount':13,'sharedVertices':len(mesh.vertices),'sharedPolygons':len(mesh.polygons),'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
