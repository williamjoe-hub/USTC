"""Render an independent orthographic thumbnail per active campus building.
Run on the saved v006 scene in an isolated background process. No scene save.
"""
from pathlib import Path
import bpy,math,json
from mathutils import Vector, Matrix
sc=bpy.context.scene
root=Path(__file__).resolve().parents[1]
dst=root/'output'
places={p['id']:p for p in json.loads((dst/'places.json').read_text('utf8'))}
sc.render.engine='CYCLES'
try:
    prefs=bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type='OPTIX';prefs.get_devices()
    if any(d.type=='OPTIX' for d in prefs.devices):
        for d in prefs.devices:d.use=d.type=='OPTIX'
        sc.cycles.device='GPU'
except Exception: pass
long=12
cam=sc.camera
cam.location=(0,0,90);cam.rotation_euler=(0,0,0)
cam.data.type='ORTHO';cam.data.ortho_scale=long*4
thumbs={}
for o in sc.objects:
    if o.type=='LIGHT':
        o.rotation_euler=Vector((.43,-.35,-1.16)).to_track_quat('-Z','Y').to_euler()
        o.data.energy=3.25
        continue
    if o.type!='MESH':continue
    if o.get('gateMover') or o.get('banner'):o.hide_render=True;continue
    key=o.name.split('-')[1]
    if not (o.get('map_key') or key=='267624862'):o.hide_render=True;continue
    thumbs[key]=o
records={}
for index,(key,o) in enumerate(thumbs.items()):
    p=places.get(key,{})
    a=math.radians(p.get('azimuth',0)+24)
    if key=='267624861':a=math.radians(231)
    if key=='284161542':a=math.radians(297)
    if key=='265575547':a=math.radians(327)
    if key=='1135360068':a=math.radians(115)
    if key=='267624862':a=math.radians(63)
    if key=='271958257':a=math.radians(23)
    el=math.radians(24)
    v=Vector((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)))
    rot=v.to_track_quat('Z','Y').inverted().to_matrix() @ o.rotation_euler.to_matrix()
    pts=[rot@Vector(p) for p in o.bound_box]
    lo,hi=[Vector([fn(u[j] for u in pts) for j in range(3)]) for fn in [min,max]]
    scale=min(3.7/(hi.x-lo.x),2.77/(hi.y-lo.y))
    o.scale=(scale,)*3;o.rotation_euler=rot.to_euler()
    pos=Vector((4*(index%long-5.5),3*(5.5-index//long),0))
    o.location=pos-(lo+hi)*(.5*scale)
    records[key]=[index%long,index//long,round(max(v.co.z for v in o.data.vertices),2)]
assert len(thumbs)==136,len(thumbs)
(dst/'study.json').write_text(json.dumps(records),encoding='utf8')
sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.78
sc.render.film_transparent=True
sc.render.image_settings.color_mode='RGBA'
sc.render.resolution_x=long*368;sc.render.resolution_y=long*276
sc.cycles.samples=6;sc.cycles.max_bounces=2
sc.render.filepath=str(dst/'study.png')
bpy.ops.render.render(write_still=True)

