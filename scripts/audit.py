"""Compile the footprint survey, portable HTML viewer and register.
Load the JSON sidecars after staging the campus, with a fresh study render.
"""
from layout import *
from collections import Counter
import csv
out=ROOT/'output'
ref=ROOT/'references'
def read(p):return json.loads(p.read_text(encoding='utf8'))
records={}
for path in ('core','north','south','residence'):
    sub=read(ref/(path+'.json'))
    assert not set(records).intersection(sub)
    records.update(sub)
assert set(records)==set(map(str,buildings))
survey=read(ref/'survey5.json')
places={d['id']:d for d in read(out/'places.json')}
table=read(out/'study.json')
assert set(table)==set(str(k) for k in buildings if k not in withdrawn)
tabledata=[]
priority=[267624861,284161542,265575547,271958257,265575551,1135360068,271365631,271365634,1135310341,271959067,270537516,1135310337,284161540,284161541,686068242,686068854,686069052,1135360053]
rank={n:i for i,n in enumerate(priority)}
def order(i):
    return (i in withdrawn,rank.get(i,1000),buildings[i]['group'],i)
names={271958261:'215 号楼北侧西附房',271958262:'215 号楼北侧东附房',306371641:'校车场南侧附房',306371643:'校车场东侧附房',306371644:'校车场北侧附房',334120554:'专家公寓间北侧小屋',334120555:'专家公寓间南侧小屋',1135842417:'田径场北侧旧配套房'}
retained={267646980,271958271}
sheet=[];inventory=[]
for i in sorted(buildings,key=order):
    key=str(i);b=buildings[i];r=records[key];p=places.get(key)
    title=names.get(i,p['name'] if p else b['name'])
    level={'航拍':'俯视影像','仅地图':'地图示意','图纸':'图纸与俯视'}.get(r['level'],r['level'])
    action='暂不展示' if i in withdrawn else '复核保留' if i in retained else '修订'
    thumb=table.get(key)
    h=thumb[2] if thumb else ''
    assert title and r['note'] and (thumb or i in withdrawn)
    note=r['note']+{267624861:' 已连通西门厅平台、四段折梯和上层平台。',284161542:' 补足西侧入口平台和双扶手。',267624862:' 增加两条连接座席的梯道，位置为推估。',284161541:' 细化二层入口、双侧楼梯、分格与金属扶手。',298813543:' 电动伸缩门使用刚性剪刀杆，感应方式和时长为交互模拟。',1135310350:' 保留中央通行，两侧铁栅及四个挡车石。'}.get(i,'')
    if i in withdrawn and b['group']=='住宅':
        note='旧校图标出住宅，俯视影像中该地块未能辨认对应屋顶。现状待核，保留位置记录，不显示旧楼。'
    if i in (270334645,270334647,1135842417):
        note+=' 该处与周光召楼勘察用地重合。2026 年 9 月已奠基，场地边界为示意。'
    if i==1135360068:note+=' 南侧附楼用途不确定。'
    changes=survey.get(key,{})
    if changes.get('note'):note+=' '+changes['note']
    if i==1135310350:note+=' 北侧104个车位按2025年校方方案布置，竣工情况待核。'
    east,north=changes.get('x',b['x']),changes.get('y',b['y'])
    y=north/110880+31.839;x=east/94650+117.2638
    url=r['url']
    aerial=f'https://www.arcgis.com/apps/mapviewer/index.html?basemap=satellite&center={x:.6f},{y:.6f}&level=19'
    if 'arcgis.com' in url:url=''
    floors='待核' if not thumb else str(r.get('floors') or b['f'])
    if floors=='None':floors='估计'
    basis='校图插值' if i>=9000000000 else 'OpenStreetMap'
    group=b['group']
    sheet.append([key,title,group,level,action,note,floors,h,url,aerial,round(east,2),round(north,2)])
    inventory.append([key,title,group,basis,action,round(east,2),round(north,2),h,floors,level,note])
    tabledata.append(dict(id=key,title=title,aliases=p.get('aliases',[]) if p else [],group=group,level=level,state=action,note=note,h=h,thumb=thumb,url=url,aerial=aerial,focus=bool(p),floors=floors))
for name,headers,rows in [('实景核查','编号 名称 分组 核查依据 处理 核查结果与限制 参考层数 模型顶高m 实景或图纸来源 对应位置俯视影像 东向m 北向m',sheet),('建筑清单','编号 名称 分组 平面依据 本版处理 东向m 北向m 模型顶高m 参考层数 核查依据 说明',inventory)]:
    with (out/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f);writer.writerow(headers.split());writer.writerows(rows)
template=(ROOT/'scripts/audit.html').read_text(encoding='utf8')
(out/'实景核查.html').write_text(template.replace('__DATA__',json.dumps(tabledata,ensure_ascii=False).replace('</','<\\/')),encoding='utf8')
for k in ['level','state']:print(k,Counter(t[k] for t in tabledata))

