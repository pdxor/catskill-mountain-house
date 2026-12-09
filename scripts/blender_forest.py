"""Add the same web forest to the editable Blender scene; preserve all architecture."""
import bpy,json,pathlib,math
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house');A=P/'public/assets';T=json.loads((A/'terrain.json').read_text());trees=json.loads((A/'forest.json').read_text());s,w,n,e=T['bbox'];lon,lat=T['origin'];mx=111320*math.cos(math.radians(lat));N=T['N'];scene=bpy.context.scene
def height(x,z):
 u=max(0,min(N-1.001,(x/mx+lon-w)/(e-w)*(N-1)));v=max(0,min(N-1.001,(n-(lat-z/111320))/(n-s)*(N-1)));i=int(u);j=int(v);a=u-i;b=v-j;hh=T['heights'];return (hh[j*N+i]*(1-a)+hh[j*N+i+1]*a)*(1-b)+(hh[(j+1)*N+i]*(1-a)+hh[(j+1)*N+i+1]*a)*b
coll=bpy.data.collections.new('Forest • canopy-guided illustrative trees');scene.collection.children.link(coll)
for group in range(8):
 verts=[];faces=[]
 for index,(x,z,h,r) in enumerate(trees):
  if index%8!=group:continue
  y=-z;base=height(x,z)
  for j in range(3):
   cx=x+math.sin(j*2.1+r)*h*.14;cy=y+math.cos(j*2.1+r)*h*.14;cz=base+h*(.51+j*.14);rad=h*(.28-j*.035);start=len(verts)
   verts.append((cx,cy,cz-h*.27))
   for k in range(7):a=k*math.tau/7;verts.append((cx+math.cos(a)*rad,cy+math.sin(a)*rad,cz))
   verts.append((cx,cy,cz+h*.27))
   for k in range(7):faces.extend([(start,start+1+(k+1)%7,start+1+k),(start+8,start+1+k,start+1+(k+1)%7)])
  start=len(verts)
  for zz,rad in [(base,.25),(base+h*.7,.14)]:
   for k in range(5):a=k*math.tau/5;verts.append((x+math.cos(a)*rad,y+math.sin(a)*rad,zz))
  for k in range(5):faces.append((start+k,start+(k+1)%5,start+(k+1)%5+5,start+k+5))
 mesh=bpy.data.meshes.new('Forest batch');mesh.from_pydata(verts,[],faces);mat=bpy.data.materials.new('Canopy '+str(group));mat.diffuse_color=(.12+group*.013,.19+group*.012,.08+group*.008,1);mesh.materials.append(mat);o=bpy.data.objects.new('Canopy batch '+str(group),mesh);coll.objects.link(o)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'trees':len(trees),'forestBatches':8,'blendBytes':(P/'catskill-mountain-house.blend').stat().st_size}
