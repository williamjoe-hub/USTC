"""Photo-derived reliefs on the first classroom building, SGY and Guo's pedestal.
The stored paths include internal counters. Locations of very fine marks on the
gold-painted first-building lettering are inferred from a small USTC photograph.
"""
from layout import *
traces=json.loads((ROOT/'references/inscriptions.json').read_text(encoding='utf8'))
def draw(m,s,x,y,z,w,h,color,a=0):
    if s not in traces:return False
    c,t=cos(a),sin(a)
    depth=min(.034,h*.055)
    for loops in traces[s]:
        shape=sh.orient_polygons(Polygon(loops[0],loops[1:]).buffer(0))
        for p in polys(shape):
            points=[];indexes={};edges=[]
            for ring in [p.exterior,*p.interiors]:
                first=len(points)
                for uv in list(ring.coords)[:-1]:
                    indexes[uv]=len(points)
                    points.append(uv)
                edges.extend((i,i+1 if i+1<len(points) else first) for i in range(first,len(points)))
            n=len(points)
            vs=[(x+c*u*w+t*d,y+t*u*w-c*d,z+v*h) for d in (depth,-.009) for u,v in points]
            fs=[]
            for tri in sh.constrained_delaunay_triangles(p).geoms:
                a0,b,k=[indexes[q] for q in list(tri.exterior.coords)[:3]]
                if not tri.exterior.is_ccw:a0,b=b,a0
                fs.extend([(a0,b,k),(k+n,b+n,a0+n)])
            fs.extend((i,i+n,j+n,j) for i,j in edges)
            m.add(vs,fs,color)
    return True
