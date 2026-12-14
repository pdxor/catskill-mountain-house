"""2026-12-13: align photographic deck boards across the piazza.
Reference: Courtney Allen 2014 figure 9, 1897 piazza photograph.
Only the deck's upper face changes UVs; scale and finish remain inferred.
Run through Blender MCP after the dining fixture pass. Idempotent.
"""
import bpy, pathlib
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house')
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
obj=next(o for o in arch.objects if 'Piazza and oak floor' in o.name)
uv=obj.data.uv_layers.active
assert uv is not None
faces=[p for p in obj.data.polygons if p.normal.z>.99
       and abs(p.center.x-8)<.01 and abs(p.center.z-6.2)<.01]
assert len(faces)==1, 'Expected exactly the deck upper face'
face=faces[0]
assert all(5.64<obj.data.vertices[i].co.x<10.36 and abs(obj.data.vertices[i].co.y)<=22.01 for i in face.vertices)
before=[tuple(item.uv) for item in uv.data]
# The image's boards run in V. Map V across east-west deck width,
# with U along the north-south promenade. Preserve a right-handed UV basis.
for li in face.loop_indices:
    v=obj.data.vertices[obj.data.loops[li].vertex_index].co
    uv.data[li].uv=(v.y,-v.x)
assert all(tuple(uv.data[i].uv)==value for i,value in enumerate(before) if i not in face.loop_indices)
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'face':face.index,'uvCorners':len(face.loop_indices),'otherUVsUnchanged':True,
        'geometryUnchanged':True,'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
