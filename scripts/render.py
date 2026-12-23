"""Render selected camera numbers in the verified saved scene, or export one-object scenes."""
import bpy,sys,json
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene
root=Path(__file__).resolve().parents[1]
args=sys.argv[sys.argv.index('--')+1:]
try:
    pref=bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type='OPTIX';pref.get_devices()
    if any(d.type=='OPTIX' for d in pref.devices):
        for d in pref.devices:d.use=d.type=='OPTIX'
        sc.cycles.device='GPU'
except Exception:pass
sc.render.use_persistent_data=True
for arg in args:
    if not arg.isdigit():continue
    i=int(arg)
    cam=next(o for o in sc.objects if o.name.startswith('CAM-%02d '%i))
    sc.camera=cam
    sc.frame_set(49 if i==36 else 33 if i==41 else 1)
    file=['','campus_aerial','campus_plan','square','lake','old_gate','research','pavilion','west_gate','cherry','library','earth','statue','sgy','first','water_hall','museum','second','hall','sgy_wide','coffee','activity','activity_porch','canteen','fifth','humanities','physics','courtyard','experts','dormitories','residential','sports','management','clinic','shops','badminton','gate_detail','staircase','library_steps','sgy_path','banners','north_gate','bike_racks','construction','walk_old_gate','walk_cherry','walk_center','walk_first','walk_sgy','walk_cafe','walk_food','walk_avenue'][i]
    x,y=(3200,2340) if i==1 else ((1780,2350) if i==2 else (1920,1230))
    if i==2:cam.data.ortho_scale=1110
    quick='quick' in args
    if quick:x//=2;y//=2
    sc.render.resolution_x=x;sc.render.resolution_y=y
    sc.cycles.samples=5 if quick else (16 if i<3 else 24)
    sc.render.filepath=str(root/('work' if quick else 'output')/(file+'.png'))
    bpy.ops.render.render(write_still=True)

