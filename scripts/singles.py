"""Run on Blender's factory startup scene. Append each named mesh independently."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from gate_motion import animate_gates
sc=bpy.context.scene
assert not bpy.data.filepath and {o.name for o in sc.objects}=={'Cube','Light','Camera'}
bpy.data.objects.remove(bpy.data.objects['Cube'],do_unlink=True)
light=bpy.data.objects['Light']
light.data.type='SUN';light.data.energy=3.2
light.rotation_euler=Vector((.5,.4,-1)).to_track_quat('-Z','Y').to_euler()
cam=sc.camera
cam.data.type='ORTHO'
sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.68,.75,.8,1)
sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True
sc.render.resolution_x=1500;sc.render.resolution_y=1190
sc['Source']='© OpenStreetMap contributors • ODbL • https://www.openstreetmap.org/copyright • USTC photographic references'
def singles():
    keys={'north':'北门','1135310350':'老北门','298813543':'西门','guo':'郭沫若像','pavilion':'一鉴亭','265575551':'第一教学楼','271958257':'第二教学楼','271365634':'校史馆','267646980':'水上报告厅','284161540':'老图书馆','284161541':'东区图书馆','686068242':'物质科学教研A楼','686068854':'物质科学教研B楼','686069052':'物质科学教研C楼','1135310338':'地空中心','1135360053':'物质科研楼连廊'}
    keys.update({'1135310337':'少年班学院','268207470':'1958咖啡馆','271958271':'东区大礼堂'})
    keys.update({'267624861':'东区活动中心','284161542':'东区学生食堂','265575547':'第五教学楼','1135360068':'人文楼','1135310341':'理化大楼','271365631':'行政楼','270537516':'专家楼','271959067':'羽毛球馆','270537512':'教学行政楼','270537513':'管理科学教学科研楼','285860077':'校医院综合楼','267624863':'学生公寓320号楼'})
    bpy.context.preferences.filepaths.save_version=0
    out=root/'assets'/'buildings';out.mkdir(exist_ok=True,parents=True)
    for key,n in keys.items():
        with bpy.data.libraries.load(str(root/'output'/'USTC-East_v006.blend'),link=False) as (src,dst):
            dst.objects=sorted([o for o in src.objects if o.startswith('GEO-'+key+'-')],key=lambda o:('-Door-' in o or o.endswith('-Boom'),o))
        ob=dst.objects[0];sc.collection.objects.link(ob)
        sc['Lettering']='H2O Auditorium lettering traced from a photo by 德川裕 (CC BY 4.0), see README.md for source, changes and license.' if key=='267646980' else 'See README.md for photographic sources.'
        sc.name=n;sc['Original placement']=(*ob.location,ob.rotation_euler.z)
        ob.location=(0,0,0);ob.rotation_euler=(0,0,0)
        extras=dst.objects[1:]
        for door in extras:
            assert door.get('gateMover') or door.get('northBoom')
            sc.collection.objects.link(door);door.animation_data_clear()
        if extras:animate_gates(sc,extras,local=True)
        bpy.context.view_layer.update()
        size=max(ob.dimensions)*1.55
        center=sum((Vector(c) for c in ob.bound_box),Vector())/8
        direction=Vector((1,-.45,.58) if key in ('271958271','268207470') else (.45,-1,.58))
        if key in ('267624861','284161542'):direction=Vector((-1,.74,.56))
        if key=='298813543':direction=Vector((.18,-1,.37))
        if key=='1135360068':direction=Vector((1,.4,.48))
        if key=='265575547':direction=Vector((-.55,-1,.4))
        cam.location=center+direction*size
        cam.rotation_euler=(-direction).to_track_quat('-Z','Y').to_euler()
        cam.data.ortho_scale=size;cam.data.clip_end=1500
        for a in bpy.context.screen.areas:
            if a.type=='VIEW_3D':
                sp=a.spaces.active
                sp.shading.color_type='MATERIAL';sp.overlay.show_overlays=False
                sp.region_3d.view_distance=size;sp.region_3d.view_location=center
                sp.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
                sp.region_3d.view_perspective='ORTHO'
        bpy.ops.wm.save_as_mainfile(filepath=str(out/f'{key}-{n}.blend'),copy=True,compress=True)
        for part in dst.objects:
            me=part.data;bpy.data.objects.remove(part,do_unlink=True);bpy.data.meshes.remove(me)
        bpy.data.orphans_purge(do_recursive=True)
singles()
