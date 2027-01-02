"""Run through Blender MCP after refine_flagpole.py. Preserve the satellite mesh."""
import bpy, math, pathlib
P=pathlib.Path(bpy.data.filepath).parent
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
land=next(o for o in scene.objects if o.name.startswith('Pine Orchard'))
name='East lawn ground cover'
assert not scene.objects.get(name)
verts=[]; colors=[]; faces=[]; uv=[]
for y in range(-45,44):
    for x in range(5,23):
        hit,p,_,_=land.ray_cast((x,y,100),(0,0,-1))
        assert hit and abs(p.z-1.4)<.01
        i=len(verts)
        verts.append((x,y,p.z+.018))
        if x>5 and y>-45:
            faces.append((i-19,i-18,i,i-1))
        # Vary the grass margin and shading along the inferred rock edge.
        edge=20+.78*math.sin(y*.49)+.44*math.sin(y*1.7)
        a=max(0,min(1,(edge-x)/3,(y+45)/4,(43-y)/4,x-5))
        tone=.89+.08*math.sin(y*.43+x*.63)+.03*math.cos(x-y)
        colors.append((tone*.65,tone,tone*.72,a*a*(3-2*a)))
        uv.append(((x+.13*math.sin(y*.7))/2.51,(y+.15*math.cos(x*.54))/2.51))
mesh=bpy.data.meshes.new(name)
mesh.from_pydata(verts,[],faces)
layer=mesh.uv_layers.new()
for loop in mesh.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
color=mesh.color_attributes.new('Margin','FLOAT_COLOR','POINT')
for c,v in zip(color.data,colors):c.color=v
mat=bpy.data.materials.new(name)
mat.use_nodes=True
mat.surface_render_method='BLENDED'
nodes=mat.node_tree.nodes
link=mat.node_tree.links.new
bs=nodes.get('Principled BSDF')
bs.inputs['Roughness'].default_value=1
tex=nodes.new('ShaderNodeTexImage')
tex.image=bpy.data.images.load(str(P/'public/assets/textures/grass_ground_diff_1k.jpg'))
vc=nodes.new('ShaderNodeVertexColor')
vc.layer_name='Margin'
mul=nodes.new('ShaderNodeMixRGB')
mul.blend_type='MULTIPLY'
mul.inputs[0].default_value=1
link(tex.outputs[0],mul.inputs[1])
link(vc.outputs[0],mul.inputs[2])
link(mul.outputs[0],bs.inputs['Base Color'])
link(vc.outputs[1],bs.inputs['Alpha'])
mesh.materials.append(mat)
obj=bpy.data.objects.new(name,mesh)
land.users_collection[0].objects.link(obj)
bpy.ops.object.select_all(action='DESELECT')
obj.select_set(True)
path=P/'public/assets/lawn.glb'
# Export the mask once as COLOR_0. Keep the full shader in the editable file.
link(tex.outputs[0],bs.inputs['Base Color'])
mat.node_tree.links.remove(bs.inputs['Alpha'].links[0])
try:
    bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_active_scene=True,use_selection=True,export_yup=True,export_vertex_color='ACTIVE')
finally:
    link(mul.outputs[0],bs.inputs['Base Color'])
    link(vc.outputs[1],bs.inputs['Alpha'])
tex.image.pack()
bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'bytes':path.stat().st_size,'faces':len(mesh.polygons)}
