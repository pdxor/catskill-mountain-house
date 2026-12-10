"""Nightly 2026-12-09: additive piazza details and UV-mapped CC0 timber.
Run through Blender MCP with the saved twin open. Safe to rerun: replaces only
this script's named detail collection. Geometry proportions remain inferred.
"""
import bpy,math,pathlib,json
from mathutils import Vector
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house');A=P/'public/assets';scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
interior=next(c for c in scene.collection.children if c.name.startswith('Interiors'))
name='Piazza details • 2026-12-09'
old=bpy.data.collections.get(name)
if old:
 for o in list(old.objects):bpy.data.objects.remove(o,do_unlink=True)
 bpy.data.collections.remove(old)
coll=bpy.data.collections.new(name);scene.collection.children.link(coll)
trim=next(o.data.materials[0] for o in arch.objects if 'Painted cornices' in o.name)
timber=bpy.data.materials.get('Photographic timber • Poly Haven Brown Planks 03') or bpy.data.materials.new('Photographic timber • Poly Haven Brown Planks 03');timber.use_nodes=True
nodes=timber.node_tree.nodes;nodes.clear();bs=nodes.new('ShaderNodeBsdfPrincipled');bs.inputs['Roughness'].default_value=.86;out=nodes.new('ShaderNodeOutputMaterial');timber.node_tree.links.new(bs.outputs[0],out.inputs['Surface'])
for filename,socket in [('brown_planks_03_diff_1k.jpg','Base Color'),('brown_planks_03_nor_gl_1k.jpg','Normal')]:
 im=bpy.data.images.load(str(A/'textures'/filename),check_existing=True);tex=nodes.new('ShaderNodeTexImage');tex.image=im;tex.extension='REPEAT'
 if socket=='Normal':
  im.colorspace_settings.name='Non-Color';normal=nodes.new('ShaderNodeNormalMap');normal.inputs['Strength'].default_value=.38;timber.node_tree.links.new(tex.outputs['Color'],normal.inputs['Color']);timber.node_tree.links.new(normal.outputs[0],bs.inputs[socket])
 else:timber.node_tree.links.new(tex.outputs['Color'],bs.inputs[socket])
# Original floor mesh includes the piazza deck and floor slabs; use world-metric
# planar UVs per face, retaining all original vertices and material boundaries.
for o in arch.objects:
 if 'Piazza and oak floor' not in o.name:continue
 o.data.materials[0]=timber;uv=o.data.uv_layers.active or o.data.uv_layers.new(name='Timber metres')
 for face in o.data.polygons:
  axis=max(range(3),key=lambda k:abs(face.normal[k]));axes=[k for k in range(3) if k!=axis]
  for li in face.loop_indices:
   v=o.data.vertices[o.data.loops[li].vertex_index].co;uv.data[li].uv=(v[axes[0]],v[axes[1]])
def local(v):x,y,z=v;return Vector((-y,x,z+2))
def beam(label,a,b,r,mat,vertices=8):
 a,b=local(a),local(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=r,depth=d.length,location=(a+b)/2);o=bpy.context.object;o.name=label;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat)
 for c in list(o.users_collection):c.objects.unlink(o)
 coll.objects.link(o)
 return o
def box(label,location,size,mat):
 bpy.ops.mesh.primitive_cube_add(size=1,location=local(location));o=bpy.context.object;o.name=label;o.scale=(size[1],size[0],size[2]);o.data.materials.append(mat)
 for c in list(o.users_collection):c.objects.unlink(o)
 coll.objects.link(o)
 return o
# Photograph shows a lower rail and turned balusters, not loose vertical rods.
for side in [-1,1]:
 center=side*11.8
 box('Piazza lower rail',(center,-10.25,4.3),(18.7,.15,.13),trim)
 for i in range(49):
  x=side*(2.6+i*.38)
  beam('Turned baluster belly',(x,-10.25,4.48),(x,-10.25,4.73),.073,trim)
  beam('Baluster collar',(x,-10.25,4.79),(x,-10.25,4.85),.065,trim)
 # Stairs lacked any handrail: connect the top landing with foot of stair.
 beam('Stair handrail',(side*2.25,-15.9,1.05),(side*2.25,-10.5,5.0),.065,trim)
 for j in range(13):
  y=-15.9+j*.45;z=j*.32+.16;beam('Stair spindle',(side*2.25,y,z),(side*2.25,y,z+.9),.034,trim,6)
for x in [-21.8,21.8]:
 box('Piazza return handrail',(x,-8.1,5.2),(.13,4.3,.13),trim);box('Piazza return lower rail',(x,-8.1,4.3),(.13,4.3,.13),trim)
 for j in range(11):beam('Return baluster',(x,-10+j*.38,4.34),(x,-10+j*.38,5.14),.045,trim)
# A thin timber soffit exposes a plank ceiling from the new promenade camera.
soffit=box('Piazza timber soffit',(0,-8,11.73),(43.4,4.35,.06),timber)
bpy.context.view_layer.objects.active=soffit;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
uv=soffit.data.uv_layers.active or soffit.data.uv_layers.new()
for face in soffit.data.polygons:
 for li in face.loop_indices:
  v=soffit.matrix_world@soffit.data.vertices[soffit.data.loops[li].vertex_index].co;uv.data[li].uv=(v.x,v.y)
# Consolidate new details to two meshes, retaining one material per draw call.
for mat in [trim,timber]:
 obs=[o for o in coll.objects if o.data.materials[0]==mat]
 bpy.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
 bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.join();obs[0].name='Piazza detail / '+mat.name
bpy.ops.object.select_all(action='DESELECT')
for c in [arch,interior,coll]:
 for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(A/'hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'hotelBytes':(A/'hotel.glb').stat().st_size,'detailMeshes':len(coll.objects),'texture':'Poly Haven Brown Planks 03, CC0, 1K color + normal','source':'published piazza photograph; railing proportions inferred'}
