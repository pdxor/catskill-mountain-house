"""2026-12-16: clear remaining front/rear window rows using existing glass bounds.
Run after refine_window_clearance.py. Model consistency, not measured history.
"""
import bpy,pathlib,json
P=pathlib.Path(r'C:/Users/kahli/OneDrive/Desktop/catskill-mountain-house')
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
wall=next(o for o in arch.objects if 'Weathered ivory' in o.name)
glass=next(o for o in arch.objects if 'Blue grey window glass' in o.name)
before=[tuple(v.co) for v in wall.data.vertices]
changed=set(); rows=[]
for x in [-6,6]:
    for center in [4.05,8.15,12.25]:
        if x==6 and center==8.15: continue
        bounds=sorted(set(round(v.co.z,4) for v in glass.data.vertices if abs(v.co.x-x)<.1 and abs(v.co.z-center)<1))
        assert bounds==[round(center-.975,4),round(center+.975,4)],bounds
        for oldz,newz in [(center-.92,bounds[0]),(center+.8,bounds[1])]:
            group=[v for v in wall.data.vertices if abs(v.co.x-x)<.13 and abs(abs(v.co.y)-43.5)<.001 and (abs(v.co.z-oldz)<.001 or abs(v.co.z-newz)<.001)]
            assert len(group)==4,(x,center,oldz,len(group))
            for v in group:v.co.z=newz;changed.add(v.index)
        rows.append({'wallX':x,'centerZ':center,'glassBounds':bounds})
assert len(changed)==40
assert all(tuple(v.co)==before[v.index] for v in wall.data.vertices if v.index not in changed)
wall.data.update()
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture','Piazza shutter')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'alignedWallVertices':len(changed),'rows':rows,'otherWallVerticesUnchanged':True,'hotelBytes':(P/'public/assets/hotel.glb').stat().st_size}
(P/'evidence/nightly-2026-12-16').mkdir(parents=True,exist_ok=True)
(P/'evidence/nightly-2026-12-16/export-check.json').write_text(json.dumps(result,indent=2))
