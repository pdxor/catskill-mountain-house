"""Run after refine_upper_shutters.py on the saved hotel scene."""
import bpy, math, pathlib
P=pathlib.Path(bpy.data.filepath).parent
scene=bpy.context.scene
assert 'Catskill Mountain House' in scene.name
arch=next(c for c in scene.collection.children if c.name.startswith('Hotel reconstruction'))
land=next(o for o in scene.objects if o.name.startswith('Pine Orchard'))
# Approximate offsets scaled from Allen fig. 8. Terrain coordinates are world-aligned.
x,y=17,32
hit,point,_,_=land.ray_cast((x,y,100),(0,0,-1))
assert hit and abs(point.z-1.4)<.05
name='East lawn flagpole • inferred'
assert not arch.objects.get(name), 'Flagpole already present'
verts=[]; faces=[]; n=16
profile=[(-.12,.23),(.16,.23),(.2,.17),(.32,.17),(.36,.145),(16,.065),(16.04,.095),(16.12,.095),(16.16,.045)]
for i,(h,r) in enumerate(profile):
    for j in range(n):
        a=math.tau*j/n
        verts.append((x+r*math.cos(a),y+r*math.sin(a),point.z+h))
        if i:
            b=(i-1)*n
            k=(j+1)%n
            faces.append((b+j,b+k,b+n+k,b+n+j))
faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
mesh=bpy.data.meshes.new(name)
mesh.from_pydata(verts,[],faces)
mesh.materials.append(next(o.data.materials[0] for o in arch.objects if 'Painted cornices' in o.name))
arch.objects.link(bpy.data.objects.new(name,mesh))
bpy.ops.object.select_all(action='DESELECT')
for c in scene.collection.children:
    if c.name.startswith(('Hotel reconstruction','Interiors','Piazza details','Corinthian detail','Fluted shafts','Dining fixture','Piazza shutter','Ground-floor window','Upper-floor window','East facade sash','Upper east shutter')):
        for o in c.objects:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(P/'public/assets/hotel.glb'),export_format='GLB',use_selection=True,use_active_scene=True,export_yup=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(P/'catskill-mountain-house.blend'))
result={'base':list(point),'bytes':(P/'public/assets/hotel.glb').stat().st_size}
