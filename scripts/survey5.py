"""Recheck positions of the indexed buildings in our exported GLB against ways.json.

Run from the campus project: py -3.13 scripts/survey5.py [--write] [FILE.glb]
A discrepancy is a review cue only. Map and model are not independent surveys.
"""
from pathlib import Path
import argparse, csv, json, struct
import numpy as np
from layout import ROOT, buildings, withdrawn, sh

HERE=ROOT/'references'

def glb_roofs(file):
    """Above-ground projection. The campus exporter writes a flat GLB scene."""
    blob=file.read_bytes()
    magic,version,size,length,kind=struct.unpack_from('<4sIII4s',blob,0)
    assert (magic,version,size,kind)==(b'glTF',2,len(blob),b'JSON')
    data=json.loads(blob[20:20+length])
    assert blob[24+length:28+length]==b'BIN\0'
    def array(idx):
        acc=data['accessors'][idx]
        view=data['bufferViews'][acc['bufferView']]
        start=28+length+view.get('byteOffset',0)+acc.get('byteOffset',0)
        dim={'VEC3':3,'SCALAR':1}[acc['type']]
        dtype=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[acc['componentType']])
        stride=view.get('byteStride',dim*dtype.itemsize)
        return np.ndarray((acc['count'],dim),dtype,blob,start,(stride,dtype.itemsize))
    roofs={}
    for node in data['nodes']:
        if 'mesh' not in node:continue
        key=node.get("extras",{}).get("map_key")
        if not key and node.get('name','').startswith('GEO-267624862-'):key=267624862
        if not key or not str(key).isdigit() or int(key) not in buildings:continue
        i=int(key)
        if 'matrix' in node:raise ValueError("Expected a TRS campus node")
        shift=node.get('translation',[0,0,0])
        scale=node.get('scale',[1,1,1])
        a,b,c,d=node.get('rotation',[0,0,0,1])
        rot=np.array([[1-2*(b*b+c*c),2*(a*b-c*d),2*(a*c+b*d)],
                      [2*(a*b+c*d),1-2*(a*a+c*c),2*(b*c-a*d)],
                      [2*(a*c-b*d),2*(b*c+a*d),1-2*(a*a+b*b)]])
        for primitive in data['meshes'][node['mesh']]['primitives']:
            if primitive.get('mode',4)!=4:continue
            xyz=(array(primitive['attributes']['POSITION'])*scale)@rot.T+shift
            ids=array(primitive['indices']) if 'indices' in primitive else np.arange(len(xyz))
            triangles=xyz[ids.reshape((-1,3))]
            levels=triangles[:,:,1]
            xy=triangles[:,:,[0,2]]
            xy[:,:,1]*=-1.
            e1,e2=xy[:,1]-xy[:,0],xy[:,2]-xy[:,0]
            area=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0])*.5
            mask=(levels.min(axis=1)>1.50)&(area>.08)
            if np.any(mask):
                roofs.setdefault(i,[]).append(sh.union_all(sh.polygons(xy[mask]),grid_size=.01))
    for i,parts in roofs.items():
        yield i,sh.union_all(parts).buffer(.10,quad_segs=2).buffer(-.10,quad_segs=2)

def read_json(name):
    return {int(k):v for k,v in json.loads((HERE/(name+'.json')).read_text(encoding='utf-8')).items()}

def run(path,write=False):
    corrections=read_json('survey5')
    refs={}
    for file in ('north','south','residence','core'):refs.update(read_json(file))
    roofs=dict(glb_roofs(path))
    wanted=buildings.keys()-withdrawn
    if set(roofs)!=wanted:
        raise ValueError(f"Missing projection for {sorted(wanted-roofs.keys())}, unexpected {sorted(roofs.keys()-wanted)}")
    rows=[['模型编号','名称','显示情况','底图质心东m','底图质心北m','投影质心东m','投影质心北m','相差东m','相差北m','偏心距m','交并比','投影与底图面积比','既有外观资料类别','地图补记']]
    distances={}
    for i,b in sorted(buildings.items()):
        cor=corrections.get(i,{})
        title=cor.get('name') or b['name'] or '未命名配套'
        p=b['poly']
        center=p.centroid
        record=[i,title,'保留' if i in roofs else '存疑未显示',round(center.x,2),round(center.y,2)]
        if i in roofs:
            r=roofs[i];q=r.centroid
            offset=center.distance(q)
            distances[i]=offset
            vals=(q.x,q.y,q.x-center.x,q.y-center.y,offset,r.intersection(p).area/r.union(p).area,r.area/p.area)
            record.extend([round(val,2 if idx<5 else 3) for idx,val in enumerate(vals)])
        else:record.extend(['']*7)
        record.extend([refs.get(i,{}).get('level','待核'),cor.get('note','')])
        rows.append(record)
    arr=np.array(list(distances.values()))
    print(f"Records {len(buildings)}, visible {len(roofs)}, withheld {len(withdrawn)}.")
    print(f"Projection vs base median {np.median(arr):.2f} m, 95th percentile {np.percentile(arr,95):.2f} m.")
    for i,d in sorted(distances.items(),key=lambda pair:-pair[1])[:8]:
        print(i,corrections.get(i,{}).get('name',buildings[i]['name']),f"{d:.2f} m")
    if write:
        with (HERE/'survey5.csv').open('w',encoding='utf-8-sig',newline='') as f:
            csv.writer(f).writerows(rows)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='refresh references/survey5.csv')
    parser.add_argument('file',nargs='?',type=Path,default=ROOT/'output'/'USTC-East.glb')
    args=parser.parse_args()
    run(args.file,args.write)

