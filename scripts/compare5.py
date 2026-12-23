"""Produce a self-contained floor-plan comparison from the final campus GLB."""
from layout import ROOT, buildings, withdrawn, roads, walks, camp, water, field, sh
from survey5 import glb_roofs, read_json
import json,csv
from pathlib import Path

ref=ROOT/'references'
out=ROOT/'output'
def svg(shape,tol=.08):
    def ring(part):
        return 'M'+' '.join(f'{x:.1f},{-y:.1f}' for x,y in list(part.coords)[:-1])+'Z'
    def path(p):
        if p.is_empty:return ''
        if p.geom_type=='Polygon':return ring(p.exterior)+''.join(ring(r) for r in p.interiors)
        return ''.join(path(j) for j in getattr(p,'geoms',[]))
    return path(shape.simplify(tol))
def make():
    places={int(p['id']):p for p in json.loads((out/'places.json').read_text(encoding='utf8')) if str(p['id']).isdigit()}
    cor=read_json('survey5')
    roofs=dict(glb_roofs(out/'USTC-East.glb'))
    assert set(roofs)==buildings.keys()-withdrawn
    pts={}
    with (ref/'survey5.poi.csv').open(encoding='utf-8-sig') as f:
        for row in list(csv.reader(f))[1:]:
            i,n,g,x,y,*_,d=row
            pts.setdefault(int(i),[]).append([n,float(x),-float(y),d,g])
    aux={271958261:'215号楼北侧西附房',271958262:'215号楼北侧东附房',306371641:'校车场南侧附房',306371643:'校车场东侧附房',306371644:'校车场北侧附房',334120554:'专家公寓间北侧小屋',334120555:'专家公寓间南侧小屋',1135842417:'运动场北侧原配套房'}
    data=[]
    for i,b in buildings.items():
        p=b['poly'];c=cor.get(i,{})
        t=places.get(i,{})
        n=t.get('name') or c.get('name') or b['name'] or aux.get(i) or ('附属建筑 '+str(i)[-4:])
        aliases=list(dict.fromkeys(c.get('aliases',[])+t.get('aliases',[])+[a[0] for a in pts.get(i,[])]))
        r=roofs.get(i)
        m=sh.union_all(([p,r] if r else [p])+[sh.Point(x,-y) for _,x,y,d,g in pts.get(i,[])])
        left,bottom,right,top=m.bounds
        data.append(dict(id=str(i),n=n,a=[a for a in aliases if a!=n],b=svg(p),r=svg(r) if r else '',
            rect=[round(j,1) for j in (left,-top,right-left,top-bottom)],
            dist=round(p.centroid.distance(r.centroid),2) if r else None,
            overlap=round(100*r.intersection(p).area/r.union(p).area,1) if r else None,
            east=round(p.centroid.x,1),north=round(p.centroid.y,1),
            pts=pts.get(i,[]),note=c.get('note','') or ('校方资料未提供独立楼名。仅作位置示意，无单独的漫游定位。' if i in aux else ''),place=i in places and i in roofs))
    payload=dict(items=data,base=[svg(g,.45) for g in (camp,water,field,walks,roads)])
    template=Path(__file__).with_suffix('.html').read_text(encoding='utf8')
    target=out/'楼位比对.html'
    target.write_text(template.replace('__DATA__',json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')),encoding='utf8')
    print(target,len(data),target.stat().st_size)
if __name__=='__main__':make()

