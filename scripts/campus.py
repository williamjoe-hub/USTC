"""Stage the map and procedural geometry without touching any open .blend."""
from layout import *
import pickle
draft='draft' in sys.argv
meshes=[];places=[]
survey=json.loads((ROOT/'references/survey5.json').read_text('utf8'))
def label(key,name):
    # Keep the short names used on saved tour routes.
    return name if key in (267624861,284161540,1135310341) else survey.get(str(key),{}).get('name',name)
def item(key,title,group,x=0,y=0,z=0,a=0):
    m=Mesh(f'GEO-{key}-{title}',group,x,y,z,a);meshes.append(m);return m
def place(key,name,x,y,z,w,d,g,a=0):
    places.append(dict(id=str(key),name=name,x=round(x,2),y=round(y,2),z=round(z,2),w=round(w,2),d=round(d,2),group=g,azimuth=round(math.degrees(a)%360,2)))
base=item('Land','地形','01 · 地形与水系')
base.poly(list(camp.exterior.coords),-3.98,3.78,'#b0b09a')
base.poly(list(camp.exterior.coords),-.20,.20,'#a9c988')
water_mesh=item('Water','湖面','01 · 地形与水系')
fill(water_mesh,water,.08,'#64acb4')
fill(base,roads,.09,'#969d9b')
fill(base,walks,.115,'#ddd5c4')
fill(base,parking,.04,'#bbc0b9')
fill(base,field,.08,'#b95e48');fill(base,court,.08,'#539c8a')
if not draft:
    import architecture,north,south,residence,commons_ustc
    import featured,gates,earth,sgy,lettering,libraryletter,hall,second,museum
for i,v in buildings.items():
    if i==267624862 or i in withdrawn:continue
    name=label(i,v['name']);g=v['group'];poly=v['poly']
    x,y,h,w,d,a=[v[k] for k in ('x','y','h','w','d','a')]
    grp='04 · '+g
    if v['func'] or i in [265575551,271958257,271365634,271365631,1135310341,271958271]:grp='03 · 重点建筑'
    m=item(i,name or '配套用房',grp,x,y,.13,a)
    m.meta={'map_key':str(i),'height_source':v['levels_source'],'estimated_height_m':h}
    if draft:
        m.a=0
        m.poly([(u-x,t-y) for u,t in poly.exterior.coords],0,h,'#b6694e' if v['func'] else '#e6d9c4')
    elif v['func']:
        module=earth if i==1135310338 else (gates if i in (1135310350,298813543) else featured)
        module={'activity':commons_ustc,'canteen':commons_ustc,'sgy':sgy,'coffee':sgy,'hall':hall,'museum':museum,'second':second}.get(v['func'],module)
        getattr(module,v['func'])(m,w,d,h)
        if module is gates:meshes.extend(gates.movers(m))
        if i==1135310338:a=-.94
        if i==271958271:a=hall.FRONT_AZIMUTH
        if i==271958257:a=.062
        if i in (267624861,284161542):a=m.a-pi/2
    elif i in commons_ustc.MINOR:a=commons_ustc.minor(m,i,v)
    elif i in north.IDS:a=north.construct(m,i,v)
    elif i in south.IDS:a=south.construct(m,i,v)
    elif i in residence.IDS:a=residence.construct(m,i,v)
    else:
        a=architecture.construct(m,i,v)
    if not draft:
        import facade5
        facade5.refine(m,i,v)
        import front6
        front6.refine(m,i,v)
    m.meta['estimated_height_m']=round(max(p[2] for p in m.v),3)
    if name:
        place(i,name,x,y,m.meta['estimated_height_m']+.2,w,d,g,a)
if not draft:
    if 'core' not in sys.argv:
        import landscape,sport
        landscape.build(item,place)
        import green6,street6
        street6.build(item,place)
        green6.build(item,place)
        sport.build(item,place)
        import worksite5
        worksite5.build(item,place)
        places[-1]['aliases']=worksite5.info['aliases']
    for m in meshes:
        plain=[]
        for tx in m.texts:
            if libraryletter.draw(m,*tx) or lettering.draw(m,*tx):continue
            plain.append(tx)
        m.texts=plain
    (ROOT/'output/retired.json').write_text(json.dumps(sorted(withdrawn)),encoding='utf8')
    for p in places:
        s=survey.get(p['id'])
        if not s:continue
        p['aliases']=sorted(set([s['name']]+s['aliases'])-{p['name']})
        if 'x' in s:
            p['origin']=[p['x'],p['y']]
            p['x'],p['y']=s['x'],s['y']
    (ROOT/'output/places.json').write_text(json.dumps(places,ensure_ascii=False,indent=1),encoding='utf8')
print('Objects',len(meshes),'faces',sum(len(m.f) for m in meshes),'labels',len(places),'vertices',sum(len(m.v) for m in meshes))
with open(ROOT/'work'/('draft.pkl' if draft else 'model.pkl'),'wb') as f:pickle.dump(meshes,f,protocol=5)

