"""Plan registration. OSM way ids are stable model keys, local ENU metres."""
from pathlib import Path
import sys, math, json, random
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'work/libs'))
import shapely as sh
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely.affinity import rotate,translate
from meshlib import Mesh
from math import cos,sin,pi,atan2,hypot
data=json.loads((ROOT/'references/ways.json').read_text(encoding='utf8'))
ways={int(t['id']):t['q'] for t in data}
def area(i):return Polygon(ways[i]).buffer(0)
camp=area(262614785)
water=unary_union([area(i) for i in [290098995,290098996,306373626]]).difference(area(840391562))
field=area(1502386122)
court=unary_union([area(i) for i in [1135310343,1135310344,271959064,1135310356]])
green=unary_union([area(int(o['id'])) for o in data if o['t'].get('natural')=='wood' or o['t'].get('landuse')=='forest'])
walks=[];roads=[];paths=[];parking=[];streets=[]
for o in data:
    k=o['t'];q=o['q'];i=int(o['id'])
    if i in (298738991,315718867,308701268,365518967):continue  # 2026 worksite
    if k.get('amenity')=='parking': parking.append(area(i))
    if 'highway' not in k or 'tunnel' in k or k.get('highway') in ('primary','secondary'):continue
    if k.get('area')=='yes':
        if i!=306372994:walks.append(area(i))
        continue
    if k.get('bridge') or i==290098999:continue
    width={'residential':6.7,'footway':1.85,'service':4.6,'steps':3.0,'pedestrian':3.7,'path':1.9}.get(k['highway'],3)
    if k.get('name') in ('玉泉北路','中直路','勤奋路','红专路','郭沫若路','天使路','瀚海路','四牌楼路'):width=8.0
    line=LineString(q)
    (roads if width>=4 else walks).append(line.buffer(width/2,quad_segs=4))
    if width>=4:streets.append((line,width,i))
    paths.append(line)
walks.extend([area(298743232),area(482219339),area(482219340)])
roads=unary_union(roads).intersection(camp)
walks=unary_union(walks).intersection(camp)
parking=unary_union(parking).intersection(camp)
# measured extents and local heading of photo-modelled modules
spec={
267624861:('activity',156.41,-61.34,59.89,50.12,28.02,.0603),
284161542:('canteen',139.46,10.39,74.22,47.94,12.86,.0692),
271365634:('museum',66.89,-111.3,74.36,22.21,14.7,pi+.074),
271958257:('second',135.86,100.51,74.53,57.78,33.8,0),
271958271:('hall',-109.8,-308.75,74.97,51.58,16.52,0),
1135310337:('sgy',90,104,48.69,16.22,20.6,-1.4877),
268207470:('coffee',-55.11,163.87,18.85,8.94,4.86,-.01),
1135310338:('earth',198.09,-426.55,105.1,86.68,42,0),
267646980:('water_hall',94.74,156.39,28.38,31.94,12,-1.5338),
284161540:('old_library',1.54,36.18,117.1,32.02,17.6,3.2224),
284161541:('library',4.99,3.35,122.72,34.14,26.4,.064),
686068242:('research_a',86.04,-268.01,84.66,26.47,40,.055),
686068854:('research_b',166.56,-266.88,76.74,33.41,68,.06),
686069052:('research_c',176.74,-336.12,80.39,28.17,68,.071),
1135360053:('research_link',147.39,-304.41,39.4,16.4,31,-1.488),
1135310350:('gate',-29.4,410.7,21,4,6.4,pi+.025),
298813543:('west',-213.8,126.9,24,5,9.5,-pi/2+.03),
}
manual={1135842417:'',267646978:'高科技广场（北区北段）',306371639:'高科技广场（北区南段）',268836823:'高科技广场（南区北段）',268836824:'高科技广场（南区南段）',270537516:'专家楼',1135310350:'老北门',298813543:'西门',284161540:'老图书馆',271958258:'学生公寓222号楼',271958268:'学生公寓230号楼',271958260:'学生公寓215号楼',298741849:'专家公寓1号楼',298741850:'专家公寓2号楼',271958262:'',1135360053:'物质科研楼连廊',271958261:'',271958263:'档案馆',271959068:'研究生公寓364、365号楼',271959067:'羽毛球馆',271958264:'浴室',271365637:'服务楼',271958265:'',267624862:'田径场看台',268207470:'1958咖啡馆',271958271:'东区大礼堂',1135310336:'人文与社会科学学院',290097998:'出版社',270048434:'学生公寓216号楼',270048432:'学生公寓229号楼',270048433:'学生公寓221号楼'}
manual.update({267624861:'东区活动中心',284161542:'东区学生食堂',1135360068:'人文与社会科学学院',1135310336:'人文楼南侧附楼',285860078:'校医院附楼',1135310354:'家属区自行车棚',271958265:'球场旁商店'})
# Unconfirmed historic geometry is retained in the audit rather than shown in the walk.
withdrawn={270334645,270334647,1135842417,334120281,334120282,334120556,334120557,9000000007,9000000015,9000000018}
levels={271365631:3,271365634:3,267646979:8,270537512:11,270537513:9,270537514:5,270537516:5,271958271:3,1135310341:8,1135310338:10,1135310337:5,284161542:3,271959067:2,271959068:6,268207470:1,267624862:1,1135310364:2,1135842417:1,306371640:1,271365637:2,271958264:2,267646978:3,306371639:3,268836823:3,268836824:3,1135310336:5,298742273:6,298766164:5,1135310347:6,285860077:4,267624861:5}
def info(i,k,poly):
    name=manual.get(i,k.get('name',k.get('ref','')))
    if name.endswith('#') and name[:-1].isdigit():
        num=int(name[:-1])
        name=('学生公寓' if num>200 else '家属区')+str(num)+'号楼'
    name=name.replace('学生公寓 ','学生公寓').replace('#','号楼')
    g='教学科研'
    if any(s in name for s in ('医院','超市','服务','咖啡','门诊','商业','广场','浴室','校车','活动中心','门岗','急诊','食堂','幼儿园','保障','公寓','仓库','出版社')):g='生活服务'
    if '家属区' in name:g='住宅'
    if not name or i in (1135310354,271958265,270537516):g='生活服务'
    if '球馆' in name or '看台' in name:g='运动'
    if i in (298813543,1135310350,271365634,271958271):g='校园地标'
    if i in (271365631,271958263,270537512):g='行政办公'
    f=int(k.get('building:levels',levels.get(i,1 if poly.area<110 else (2 if poly.area<250 else (6 if '公寓' in name else (5 if g=='住宅' else 4))))))
    if i==265575551:f=3
    h=f*(3.05 if '公寓' in name or g=='住宅' else 3.85)+.55
    if i in (267624862,268207470,271958271,271959067):h={267624862:4.3,268207470:4.5,271958271:15,271959067:10.2}[i]
    return name,g,f,h
buildings={}
# Missing blocks interpolated from the university plan and neighbouring rows.
supplements=[(7,180,397,41,10),(15,233,400,44,10),(18,234,306,52,13)]
for num,x,y,w,d in supplements:
    poly=rotate(box(x-w/2,y-d/2,x+w/2,y+d/2),3.7)
    key=9000000000+num
    ways[key]=list(poly.exterior.coords)
    data.append(dict(id=str(key),t={'building':'residential','name':str(num)+'#'},q=ways[key]))
for o in data:
    k=o['t'];i=int(o['id'])
    if k.get('building','no')=='no' or i in (1135725449,):continue
    poly=sh.orient_polygons(area(i))
    if not camp.buffer(3).covers(poly.centroid):continue
    name,g,f,h=info(i,k,poly)
    x,y=poly.minimum_rotated_rectangle.centroid.coords[0]
    l,b,r,t=poly.bounds
    w,d=r-l,t-b
    a=0
    func=''
    if i in spec:func,x,y,w,d,h,a=spec[i]
    buildings[i]=dict(name=name,group=g,f=f,h=h,x=x,y=y,w=w,d=d,a=a,poly=poly,func=func,levels_source='OSM' if k.get('building:levels') else 'estimated')
footprints=unary_union([v['poly'] for i,v in buildings.items() if i not in withdrawn])
def polys(p):
    if p.is_empty:return
    if p.geom_type=='Polygon':yield p
    elif hasattr(p,'geoms'):
        for part in p.geoms:yield from polys(part)
def fill(m,p,z,c):
    for part in polys(p):
        if part.area<.005:continue
        for tri in sh.constrained_delaunay_triangles(part).geoms:
            pts=list(tri.exterior.coords)[:3]
            if not tri.exterior.is_ccw:pts.reverse()
            m.face([(x,y,z) for x,y in pts],c)
if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1200,1590),'#f8f6f1');dr=ImageDraw.Draw(im)
    def screen(x,y):return (600+1.5*x,795-1.5*y)
    def shape(poly,col):
        for a in polys(poly):
            dr.polygon([screen(x,y) for x,y in a.exterior.coords],col)
    shape(camp,'#bdce96')
    shape(field,'#cf7852');shape(court,'#4ba097')
    shape(water,'#5eacc7')
    for a in paths:dr.line([screen(x,y) for x,y in a.coords],'#fff',3)
    for line,width,i in streets:dr.line([screen(x,y) for x,y in line.coords],'#918a81',int(width*1.5))
    for i,v in buildings.items():
        poly=v['poly'];shape(poly,'#994331' if v['func'] else '#7d6760')
        dr.text(screen(*poly.representative_point().coords[0]),str(i)[-3:],'white',anchor='mm')
        for j,u in buildings.items():
            if i>j and poly.intersection(u['poly']).area>2:print('overlap',i,j,v['name'],u['name'],poly.intersection(u['poly']).area)
    print(len(buildings),len(streets),len(paths),camp.area)
    im.save(ROOT/'work/registration.png')

