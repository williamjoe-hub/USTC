"""Run in an isolated Blender --factory-startup --background process."""
import bpy,sys,math,json,pickle,time,os
from mathutils import Vector
from pathlib import Path
from math import sin,cos,pi
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
dst=ROOT/'output'
work=ROOT/'work'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
draft='draft' in args
assert not bpy.data.filepath and {(o.name,o.type) for o in bpy.data.objects}=={('Cube','MESH'),('Light','LIGHT'),('Camera','CAMERA')},'Start from a fresh factory file'
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
for ob in list(sc.objects):bpy.data.objects.remove(ob,do_unlink=True)
sc.name='南七 · 中国科学技术大学东校区'
sc.unit_settings.system='METRIC'
sc['Source']='© OpenStreetMap contributors • ODbL • https://www.openstreetmap.org/copyright | USTC campus maps and photos | Approximate exterior model'
sc['Lettering']='H2O Auditorium lettering traced from a photo by 德川裕 (CC BY 4.0), see README.md for source, changes and license.'
sc['Origin']='117.26380 E, 31.83900 N • X east Y north Z up • 1 m'
sc.render.engine='CYCLES'
sc.cycles.samples=12
sc.cycles.use_denoising=True
sc.cycles.max_bounces=3
sc.cycles.diffuse_bounces=2
sc.cycles.use_adaptive_sampling=True
try:
    p=bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type='OPTIX'
    p.get_devices()
    if any(d.type=='OPTIX' for d in p.devices):
        for d in p.devices:d.use=d.type=='OPTIX'
        sc.cycles.device='GPU'
except Exception as e: print('CPU fallback',e)
sc.world.use_nodes=True
bg=sc.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.76,.87,1,1);bg.inputs[1].default_value=.52
sc.render.resolution_percentage=100
sc.render.resolution_x=2400;sc.render.resolution_y=1740
sc.render.image_settings.file_format='PNG'
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=.24
cols={}
def col(n):
    if n not in cols:
        c=bpy.data.collections.new('COL-'+n)
        sc.collection.children.link(c);cols[n]=c
    return cols[n]
def add(thing,n,g,loc):
    obj=bpy.data.objects.new(n,thing);col(g).objects.link(obj);obj.location=loc
    return obj
camgroup='00 · 相机与日光'
sun=add(bpy.data.lights.new('LGT-Sun','SUN'),'LGT-春日',camgroup,(-400,-350,650))
sun.data.energy=4.18
sun.data.color=(1,.89,.72)
sun.data.angle=.082
sun.rotation_euler=Vector((.68,-.79,-1.08)).to_track_quat('-Z','Y').to_euler()
def camera(n,target,v,scale=0,lens=40):
    d=bpy.data.cameras.new('CAM-'+n)
    d.clip_start=.15;d.clip_end=6000
    if scale:d.type='ORTHO';d.ortho_scale=scale
    d.lens=lens
    o=add(d,'CAM-'+n,camgroup,Vector(target)+Vector(v))
    o.rotation_euler=(-Vector(v)).to_track_quat('-Z','Y').to_euler()
    return o
main=camera('01 鸟瞰',(45,-52,8),(-1120,-590,1350),1270)
top=camera('02 正北',(0,0,0),(0,0,1800),1120)
top.rotation_euler=(0,0,0)
camera('03 郭沫若广场',(-6,102,6),(-7,74,16),0,32)
camera('04 眼镜湖',(-20,337,4),(64,-101,68),0,34)
camera('05 老北门',(-29.4,410,2.7),(-4,27,1.6),0,37)
camera('06 物质科研楼群',(132,-302,26),(-150,-46,59),0,36)
camera('07 一鉴亭',(20,335,3),(-16,-27,3),0,45)
camera('08 西门',(-213,127,5),(-39,-10,1.5),0,43)
camera('09 樱花大道',(-26,380,3), (5,-64,-.8),0,39)
camera('10 图书馆',(5,-8,12),(3,-78,10),0,26)
camera('11 地空中心',(198,-425,19),(-133,-94,39),0,34)
camera('12 郭沫若像',(-11,171,2.6),(3,-12,1.0),0,44)
camera('13 少年班学院',(82.55,106.47,5.38),(-17.7,-1.48,-2.95),0,32)
camera('14 第一教学楼',(-15.74,248.49,4.68),(-1.18,17.9,-2.5),0,34)
camera('15 水上报告厅',(80,154.8,5.2),(-23,-.9,-2),0,33)
camera('16 校史馆',(66.3,-105.9,4.2),(-1.1,19.6,-1.4),0,34)
camera('17 第二教学楼',(135,106,13),(42,-81,31),0,35)
camera('18 东区大礼堂',(-78,-307,7),(49,-7,6),0,30)
camera('19 少年班全景',(88,104,10),(-58,-20,18),0,35)
camera('20 1958咖啡馆',(-54,163,2.5),(18,-21,6),0,33)
camera('21 东区活动中心',(155,-61,12),(-70,54,24),0,29)
camera('22 东活西廊',(130,-64,6.8),(-31,-2,1),0,29)
camera('23 东区学生食堂',(128,12,6),(-54,-24,22),0,28)
camera('24 第五教学楼',(194,438,10),(-60,-88,27),0,27)
camera('25 人文楼',(-292,-121,8),(75,17,13),0,30)
camera('26 理化楼',(37,-423,18),(75,72,44),0,31)
camera('27 传统院落',(63,-74,7),(81,6,74),0,27)
camera('28 专家楼',(33,385,9),(-27,-60,21),0,29)
camera('29 学生公寓',(-125,-55,10),(-103,-43,49),0,31)
camera('30 住宅片区',(284,46,8),(83,-101,94),0,29)
camera('31 运动场',(-255,-78,3),(-113,-128,118),0,25)
camera('32 教学行政楼群',(231,457,15),(-103,-155,78),0,29)
camera('33 校医院',(-306,-395,9),(45,-74,23),0,32)
camera('34 高科技广场',(-165,219,5),(-94,-37,47),0,31)
camera('35 羽毛球馆',(-293,-189,5),(19,62,38),0,32)
camera('36 西门伸缩门',(-213.6,126.9,1.6),(-16,1.1,.9),0,36)
camera('37 东活折梯',(132.7,-58.64,3.92),(-8,-6.9,-.81),0,23)
camera('38 图书馆正阶',(6.1,-11.77,4.53),(1.92,-16.51,-1.07),0,26)
camera('39 少年班通道',(84.71,113.76,2.87),(-10.48,-3.18,-.74),0,26)
camera('40 旗台',(-8.1,136,10.26),(7.79,-21.72,-3.3),0,42)
camera('43 周光召楼建设用地',(-164,63,2),(101,-135,121),0,32)
camera('42 校园自行车位',(105.91,47,.54),(-5.49,-3.08,.95),0,33)
camera('41 黄山路北门',(76,497.4,2.02),(2,21,2.44),0,28)
camera('44 中直路步行',(-29.1,397,1.65),(-1.64,32,.13),0,24)
camera('45 樱花道步行',(-21.6,325,1.82),(-1.4,28,-.04),0,25)
camera('46 活动中心西廊',(137.6,-67.48,3.11),(-14.4,3.65,-1.33),0,23)
camera('47 一教广场',(-16.18,244.8,5.41),(-1.22,20.2,-3.63),0,21)
camera('48 少年班门前',(82.97,106.58,4.61),(-8.2,-.686,-2.83),0,21)
camera('49 咖啡馆外摆',(-56.6,159.95,1.93),(2.44,-8.65,-.15),0,24)
camera('50 食堂门廊',(120.49,1.11,4.17),(-13.28,-1.1,-2.39),0,21)
camera('51 天使路行人',(75.56,110.5,2.39),(-5.6,19.5,-.61),0,24)
sc.camera=main
materials={}
def mat(c):
    if c in materials:return materials[c]
    val=c.lstrip('#')
    rgb=[int(val[i:i+2],16)/255 for i in (0,2,4)]
    rgb=[((v+.055)/1.055)**2.4 if v>.04045 else v/12.92 for v in rgb]
    b=bpy.data.materials.new('MAT-'+val.upper());b.use_nodes=True
    b.diffuse_color=(*rgb,1);bs=b.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=b.diffuse_color
    bs.inputs['Roughness'].default_value=.78 if rgb[2]<=rgb[0] else .39
    materials[c]=b
    return b
fonts={}
def font(fn):
    if fn not in fonts:fonts[fn]=bpy.data.fonts.load(os.getenv('CAMPUS_FONT','C:/Windows/Fonts/'+fn))
    return fonts[fn]
def label(s,x,y,z,w,h,c,a):
    curve=bpy.data.curves.new('SIGN','FONT')
    curve.body=s;curve.align_x='CENTER';curve.align_y='CENTER'
    curve.font=font('simhei.ttf')
    curve.extrude=.012;curve.resolution_u=3
    ob=bpy.data.objects.new('LABEL',curve)
    sc.collection.objects.link(ob);bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    vs=[v.co.copy() for v in me.vertices];fs=[tuple(f.vertices) for f in me.polygons]
    bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(curve);bpy.data.meshes.remove(me)
    if not vs:return [],[]
    xl,xr=min(u.x for u in vs),max(u.x for u in vs);yl,yr=min(u.y for u in vs),max(u.y for u in vs)
    def pt(v):
        s1=(v.x-(xr+xl)/2)*w/(xr-xl);s2=(v.y-(yr+yl)/2)*h/(yr-yl)
        return (x+s1*cos(a)+v.z*sin(a),y+s1*sin(a)-v.z*cos(a),z+s2)
    return [pt(v) for v in vs],fs
ms=pickle.loads((work/('draft.pkl' if draft else 'model.pkl')).read_bytes())
import finish5
obs=[];prototypes=[]
if not draft and 'core' not in args:
    import canopy5
    ms.extend(canopy5.model(k) for k in range(11))
for i,m in enumerate(ms):
    for tx in m.texts:
        vs,fs=label(*tx);m.add(vs,fs,tx[6])
    if not m.f: continue
    me=bpy.data.meshes.new(m.name)
    me.from_pydata(m.v,[],m.f)
    pal={color:j for j,color in enumerate(dict.fromkeys(m.c))}
    for c in pal:me.materials.append(mat(c))
    ix=np.asarray([pal[c] for c in m.c],dtype=np.int32)
    me.polygons.foreach_set('material_index',ix)
    if me.validate():print('cleaned',m.name)
    me.update()
    if not draft:finish5.apply(me,m,pal,ix)
    if m.name.startswith('GEO-Tree-V5-'):
        prototypes.append(me)
        continue
    ob=add(me,m.name,m.group,m.loc);ob.rotation_euler.z=m.a
    if hasattr(m,'meta'):
        for k,v in m.meta.items():ob[k]=v
    obs.append(ob)
    ms[i]=None
    if i%50==0:print('assembled',i,flush=True)
if prototypes:
    obs.extend(canopy5.attach(prototypes,json.loads((dst/'planting.json').read_text('utf8')),add))
from gate_motion import animate_gates
from breeze import animate_flags
animate_gates(sc,obs)
animate_flags(sc,obs)
# Neutral receiver below the cut edge, excluded from the portable model.
me=bpy.data.meshes.new('GEO-Backdrop')
me.from_pydata([(-5000,-5000,0),(5000,-5000,0),(5000,5000,0),(-5000,5000,0)],[],[(0,1,2,3)])
me.materials.append(mat('#e8ebe6'))
floor=add(me,'GEO-Backdrop',camgroup,(0,0,-4));floor.hide_select=True
bpy.context.view_layer.update()
for fn in fonts.values():
    bpy.data.fonts.remove(fn,do_unlink=True)
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=='VIEW_3D':
            sp=a.spaces.active
            sp.clip_start=.25;sp.clip_end=5000
            sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO'
            sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
            sp.overlay.show_overlays=False;sp.region_3d.view_distance=1150
            sp.region_3d.view_location=(-4,-28,5);sp.region_3d.view_rotation=main.rotation_euler.to_quaternion()
            sp.region_3d.view_perspective='ORTHO'
sc.render.filepath='//campus_aerial.png'
if 'core' in args:
    from portable import export
    export(sc,obs,work/'core.glb')
    sc.render.resolution_x=1420;sc.render.resolution_y=1030;sc.cycles.samples=5
    sc.render.filepath=str(work/'core.png')
    bpy.ops.render.render(write_still=True)
elif not draft:
    from portable import export
    export(sc,obs,dst/'USTC-East.glb')
    bpy.ops.wm.save_as_mainfile(filepath=str(dst/'USTC-East_v006.blend'),compress=True)
else:
    sc.render.resolution_x=1050;sc.render.resolution_y=770;sc.cycles.samples=3
    sc.render.filepath=str(work/'blockout.png')
    bpy.ops.render.render(write_still=True)

