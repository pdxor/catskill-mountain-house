"""2026-12-15: remove wall/glazing overlaps in the front piazza-level row.
Bounds come from existing glass geometry, not a claimed historical measurement.
Run through Blender MCP after refine_shutters.py. Idempotent, eight vertices only.
"""
import bpy,pathlib
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house')
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
wall=next(o for o in arch.objects if 'Weathered ivory' in o.name)
glass=next(o for o in arch.objects if 'Blue grey window glass' in o.name)
zvals=sorted(set(round(v.co.z,4) for v in glass.data.vertices if v.co.x>5.9 and 7<v.co.z<9.3))
assert zvals==[7.175,9.125],zvals
before=[tuple(v.co) for v in wall.data.vertices]
groups=[]
for oldz,newz in [(7.23,zvals[0]),(8.95,zvals[1])]:
    group=[v for v in wall.data.vertices if abs(v.co.x-6)<.13 and abs(abs(v.co.y)-43.5)<.001
           and (abs(v.co.z-oldz)<.001 or abs(v.co.z-newz)<.001)]
    assert len(group)==4,(oldz,len(group))
    groups.append((group,newz))
changed=set()
for group,z in groups:
    for v in group:v.co.z=z;changed.add(v.index)
assert len(changed)==8
assert all(tuple(v.co)==before[v.index] for v in wall.data.vertices if v.index not in changed)
wall.data.update()
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture','Piazza shutter')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'alignedWallVertices':len(changed),'glazingBounds':zvals,'otherWallVerticesUnchanged':True,'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
