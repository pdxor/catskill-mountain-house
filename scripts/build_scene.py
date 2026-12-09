"""Run through Blender MCP. Dimensions inferred from the published plan and LOC photos.
Local architecture X follows the long facade; local Y points behind it.
World X east, Y north, Z up. Rotation +90 places the piazza toward the Hudson.
"""
import bpy, math, json, pathlib, random
from mathutils import Vector
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house'); A=P/'public/assets'
scene=bpy.data.scenes.new('Catskill Mountain House • circa 1900')
bpy.context.window.scene=scene
scene.unit_settings.system='METRIC'
def material(name,color,rough=.7,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*color,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 return m
ivory=material('Weathered ivory clapboard',(.79,.77,.67)); trim=material('Painted cornices',(.94,.91,.80)); glass=material('Blue grey window glass',(.13,.22,.23),.25,.25); shutter=material('Shutter charcoal green',(.14,.20,.16)); roof=material('Standing seam roof',(.25,.28,.28)); stone=material('Catskill sandstone',(.38,.37,.30)); wood=material('Piazza and oak floor',(.35,.23,.12)); walnut=material('Walnut furniture',(.15,.075,.035)); linen=material('Ivory table linen',(.90,.85,.72)); gold=material('Aged brass',(.48,.29,.08),.3,.65); plaster=material('Warm plaster',(.75,.67,.51))
arch=bpy.data.collections.new('Hotel reconstruction');scene.collection.children.link(arch)
interior=bpy.data.collections.new('Interiors • interpretive');scene.collection.children.link(interior)
active=arch
def obj(name,verts,faces,mat):
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.materials.append(mat);o=bpy.data.objects.new(name,mesh);active.objects.link(o);return o
def box(name,loc,size,mat):
 x,y,z=loc;a,b,c=[v/2 for v in size]
 return obj(name,[(x+i*a,y+j*b,z+k*c) for i,j,k in [(-1,-1,-1),(-1,-1,1),(-1,1,-1),(-1,1,1),(1,-1,-1),(1,-1,1),(1,1,-1),(1,1,1)]],[tuple(reversed(f)) for f in [(0,4,6,2),(1,3,7,5),(0,1,5,4),(2,6,7,3),(0,2,3,1),(4,5,7,6)]],mat)
def cyl(name,x,y,z,r,h,mat,n=16,r2=None):
 r2=r if r2 is None else r2
 v=[(x+rr*math.cos(i*2*math.pi/n),y+rr*math.sin(i*2*math.pi/n),zz) for rr,zz in [(r,z-h/2),(r2,z+h/2)] for i in range(n)]
 f=[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
 return obj(name,v,f,mat)
# Main front block: 286 ft / 87 m frontage. Three floors, raised central attic.
for z in [0,4.1,8.2,12.3]:box('Floor slab', (0,0,z),(87,12,.24),wood if z<12 else roof)
for side in [-1,1]:
 y=side*6
 for z in [2.05,6.15,10.25]:
  box('Sill wall',(0,y,z-1.48),(87,.24,1.12),ivory);box('Window header',(0,y,z+1.42),(87,.24,1.24),ivory)
  for i in range(30):
   x=-43.5+i*3
   box('Wall pier',(x,y,z),(.95,.25,4.1),ivory)
   if i<29:
    xx=x+1.5
    box('Sash glass',(xx,y,z), (1.25,.045,1.95),glass)
    for dx in [-.68,.68,0]:box('Window mullion',(xx+dx,y-side*.05,z),(.065,.14,2.12),trim)
    for dz in [-1.03,0,1.03]:box('Window sash',(xx,y-side*.05,z+dz),(1.42,.14,.07),trim)
    for dx in [-1.01,1.01]:box('Shutter',(xx+dx,y+side*.13,z),(.45,.10,2.07),shutter)
 for z in [.1,4.1,8.2,12.3,12.65]:box('Continuous cornice',(0,y,z),(87.5,.5,.18),trim)
 for z in [i*.19+.2 for i in range(64)]:
  # Fine clapboard seams confined to spandrels to leave windows clear.
  if min(abs(z-q) for q in [2.05,6.15,10.25])>1.1:box('Clapboard seam',(0,y+side*.14,z),(87,.025,.025),trim)
for x in [-43.5,43.5]:box('End wall',(x,0,6.15),(.25,12,12.3),ivory)
# Two courtyard wings and rear crossbar.
for x in [-38,38,0]:
 box('Rear wing',(x,21,5.6),(11,30,11.2),ivory);box('Rear wing roof',(x,21,11.3),(11.5,30.5,.3),roof)
 for zz in [2,5.7,9.3]:
  for yy in range(10,35,3):
   for side in [-1,1]:
    box('Wing window',(x+side*5.56,yy,zz),(.05,1.2,1.8),glass)
    for dy in [-.66,.66]:box('Wing trim',(x+side*5.61,yy+dy,zz),(.08,.08,1.95),trim)
box('Rear service block',(0,35,5.6),(87,8,11.2),ivory);box('Rear roof',(0,35,11.3),(87.5,8.5,.3),roof)
box('Central raised attic',(0,0,13.3),(43,12,2),ivory);box('Central roof',(0,0,14.4),(44,13,.26),roof)
for x in range(-19,21,3):box('Attic window',(x,-6.03,13.3),(1.15,.07,.85),glass)
# Piazza is elevated to the first principal floor, with 13 colossal columns.
box('Piazza deck',(0,-8,4.05),(44,4.7,.3),wood)
box('Piazza entablature',(0,-8,12.15),(45,5.1,.8),trim)
for i in range(13):
 x=-21+i*3.5
 box('Piazza pedestal',(x,-10,4.35),(1.1,1.1,.35),trim)
 cyl('Column base',x,-10,4.62,.56,.18,trim)
 cyl('Fluted Corinthian shaft',x,-10,8.05,.43,6.7,trim,24,.36)
 for k in range(16):
  a=k*math.tau/16;cyl('Column flute',x+.40*math.cos(a),-10+.40*math.sin(a),8.05,.025,6.55,ivory,5,.024)
 cyl('Capital neck',x,-10,11.46,.48,.25,trim)
 for k in range(8):
  a=k*math.tau/8;cyl('Capital acanthus',x+.4*math.cos(a),-10+.4*math.sin(a),11.65,.16,.4,trim,5,.24)
 box('Capital abacus',(x,-10,11.93),(1.15,1.15,.22),trim)
 box('Lower porch support',(x,-10,2),(.52,.52,4),ivory)
for x in [i*.38-21 for i in range(112)]:
 if abs(x)>2.4:cyl('Piazza baluster',x,-10.25,4.7,.045,.9,trim,6)
for x in [-11.8,11.8]:box('Handrail',(x,-10.25,5.2),(18.7,.12,.12),trim)
for i in range(25):box('Front stair',(0,-16+i*.22,i*.16+.08),(4.4,.26,.16),stone)
for x in [-33,-13,13,33]:box('Brick chimney',(x,2,14.2),(1,1.4,3),stone)
# Dining room: room position supported by plan; finishes and furniture inferred.
active=interior
box('Dining room end partition',(-6,0,2),(.2,12,4),plaster)
for x in [-38,-32,-26,-20,-14]:
 for y in [-2.6,2.6]:
  box('Dining tabletop',(x,y,1.02),(2.8,1.55,.12),linen)
  for dx in [-1.1,1.1]:
   for dy in [-.55,.55]:box('Table leg',(x+dx,y+dy,.5),(.1,.1,1),walnut)
  for dx in [-.85,.85]:
   for dy in [-1.08,1.08]:
    box('Dining chair seat',(x+dx,y+dy,.52),(.55,.55,.09),walnut)
    box('Dining chair back',(x+dx,y+dy+(.23 if dy>0 else -.23),.94),(.55,.07,.85),walnut)
    for lx in [-.2,.2]:
     for ly in [-.2,.2]:box('Chair leg',(x+dx+lx,y+dy+ly,.25),(.055,.055,.5),walnut)
    cyl('Porcelain plate',x+dx,y+(.47 if dy>0 else -.47),1.1,.20,.025,trim,20)
  cyl('Table flowers vase',x,y,1.3,.1,.4,gold)
 for z in [2.8]:
  cyl('Chandelier stem',x,0,3.45,.04,1.2,gold)
  for k in range(6):
   a=k*math.tau/6;cyl('Chandelier candle',x+.6*math.cos(a),.6*math.sin(a),z,.055,.4,linen)
for x in [8,17,26,35]:
 box('Lounge rug',(x,0,.15),(6,4,.03),shutter)
 for y in [-2,2]:
  box('Lounge settee',(x,y,.5),(2.8,.8,.7),walnut);box('Settee cushion',(x,y,.9),(2.65,.75,.16),plaster)
 box('Lounge table',(x,0,.65),(1.6,.9,.1),walnut)
# Rotate all architecture to geographic north/east.
for coll in [arch,interior]:
 for o in coll.objects:
  for v in o.data.vertices:x,y,z=v.co;v.co=(-y,x,z+2)
# Merge per material to keep web draw calls low, keeping interiors independently selectable.
def merge_collection(coll):
 for mat in list(bpy.data.materials):
  obs=[o for o in coll.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==mat]
  if not obs:continue
  bpy.ops.object.select_all(action='DESELECT')
  for o in obs:o.select_set(True)
  bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.join();obs[0].name=coll.name+' / '+mat.name
merge_collection(arch);merge_collection(interior)
# Regional DEM mesh; exact source sampling retained except a documented small hotel pad.
T=json.loads((A/'terrain.json').read_text());S,W,N,E=T['bbox'];lon,lat=T['origin'];mx=111320*math.cos(math.radians(lat));my=111320;n=T['N']
active=bpy.data.collections.new('Measured terrain');scene.collection.children.link(active)
verts=[];uv=[]
for j in range(n):
 for i in range(n):
  x=(W+(E-W)*i/(n-1)-lon)*mx;y=(N+(S-N)*j/(n-1)-lat)*my;z=T['heights'][j*n+i]
  # Subgrid DEM does not resolve foundations; authored level pad under the historic footprint.
  d=max(abs(y)/51,abs(x+13)/37);a=max(0,min(1,(1.3-d)/.3));z=z*(1-a)+min(1.4,z+30)*a
  verts.append((x,y,z));uv.append((i/(n-1),1-j/(n-1)))
faces=[(j*n+i,(j+1)*n+i,(j+1)*n+i+1,j*n+i+1) for j in range(n-1) for i in range(n-1)]
land=material('Real satellite imagery',(1,1,1));img=bpy.data.images.load(str(A/'satellite.jpg'));tex=land.node_tree.nodes.new('ShaderNodeTexImage');tex.image=img;land.node_tree.links.new(tex.outputs['Color'],land.node_tree.nodes.get('Principled BSDF').inputs['Base Color'])
terrain=obj('Pine Orchard • Mapzen DEM',verts,faces,land);layer=terrain.data.uv_layers.new()
for poly in terrain.data.polygons:
 for li in poly.loop_indices:layer.data[li].uv=uv[terrain.data.loops[li].vertex_index]
for p in terrain.data.polygons:p.use_smooth=True
# Export hotel and terrain independently.
def export(path,collections):
 bpy.ops.object.select_all(action='DESELECT')
 for coll in collections:
  for o in coll.objects:o.select_set(True)
 bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
export(A/'hotel.glb',[arch,interior]);export(A/'terrain.glb',[active])
# Full editable source plus a camera for inspection.
camera_data=bpy.data.cameras.new('Historic east facade');cam=bpy.data.objects.new('Historic east facade',camera_data);scene.collection.objects.link(cam);cam.location=(115,-125,65);cam.rotation_euler=(Vector((0,0,5))-cam.location).to_track_quat('-Z','Y').to_euler();scene.camera=cam
world=bpy.data.worlds.new('Catskill daylight');world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.65,.77,.86,1);world.node_tree.nodes['Background'].inputs[1].default_value=.6;scene.world=world
sun_data=bpy.data.lights.new('Late afternoon sun','SUN');sun_data.energy=3;sun=bpy.data.objects.new('Late afternoon sun',sun_data);scene.collection.objects.link(sun);sun.rotation_euler=(.4,-.5,-.5)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'scene':scene.name,'objects':len(scene.objects),'terrainVertices':len(verts),'hotelBytes':(A/'hotel.glb').stat().st_size,'terrainBytes':(A/'terrain.glb').stat().st_size}
