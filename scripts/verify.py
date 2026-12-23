"""Independent clean-process GLB and Blender checks."""
import bpy,pathlib,json,math
root=pathlib.Path(__file__).resolve().parents[1]
out=root/'output'
s=json.loads((out/'model-stats.json').read_text(encoding='utf8'))
places=json.loads((out/'places.json').read_text(encoding='utf8'))
assert len(set(p['id'] for p in places))==len(places)
assert len({p['name'] for p in places})==len(places)
assert not bpy.data.filepath and len(bpy.context.scene.objects)==3
for o in list(bpy.context.scene.objects):bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.import_scene.gltf(filepath=str(out/'USTC-East.glb'))
obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
tri=sum(len(o.data.polygons) for o in obs)
assert tri==s['draw_triangles'] and len(obs)==s['instances'],(len(obs),tri)
assert all(o.data.color_attributes for o in obs)
assert all(math.isfinite(u) for o in obs for u in o.location)
assert len(bpy.data.actions)>0 and sum(bool(o.data.shape_keys) for o in obs)==3
print('GLB import verified',tri,len(obs),'including',len(bpy.data.actions),'actions')
modules=sorted((root/'assets'/'buildings').glob('*.blend'))
assert len(modules)==31
for f in modules:
    with bpy.data.libraries.load(str(f),link=False) as (src,dest):
        assert len(src.scenes)==1 and len(src.objects)==3+sum('-Door-' in o or o.endswith('-Boom') for o in src.objects),(f,src.objects)
        dest.objects=[next(n for n in src.objects if n.startswith('GEO-') and '-Door-' not in n and not n.endswith('-Boom'))]
    ob=dest.objects[0]
    assert ob.type=='MESH' and len(ob.data.polygons)>10 and len(ob.data.materials)>1
print('Verified modules',len(modules))
bpy.ops.wm.open_mainfile(filepath=str(out/'USTC-East_v006.blend'),load_ui=False,use_scripts=False)
sc=bpy.context.scene
assert sc.camera and len([o for o in sc.objects if o.type=='CAMERA'])==51
assert len([o for o in sc.objects if o.type=='MESH'])==s['instances']+1
assert len([o for o in sc.objects if o.type=='FONT'])==0
assert all(not o.library for o in sc.objects)
assert all(not m.library for m in bpy.data.meshes)
gate=[o for o in sc.objects if o.get('gateMover')]
assert len(gate)>35 and all(o.animation_data and o.animation_data.action for o in gate)
assert len([im for im in bpy.data.images if im.packed_file])>=35
assert sc.frame_end==241
boom=next(o for o in sc.objects if o.get('northBoom'))
assert boom.animation_data and abs(boom.rotation_euler.y)<.001
sc.frame_set(53)
assert abs(boom.rotation_euler.y+math.pi*.49)<.001
sc.frame_set(1)
p=[[o.location.copy() for o in gate]]
for t in [85,157,241]:
    sc.frame_set(t)
    p.append([o.location.copy() for o in gate])
def travel(i,j):return max((a-b).length for a,b in zip(p[i],p[j]))
assert travel(0,1)>8.9 and travel(0,3)<.001 and travel(1,2)<.001
print('Retraction, m',travel(0,1))
print('Verified project',len(sc.objects),len(sc.collection.children),'collections',len(bpy.data.materials),'materials',len(places),'places')
print('Checks passed')

