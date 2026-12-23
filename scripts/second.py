"""东校区教二楼（205），以 (135.86,100.51) 为模型原点。局部已含方位角。
主楼八层、东部阶梯教室和南侧两层副楼按教务处各层平面分开建模。
https://www.teach.ustc.edu.cn/service/svc-resource/12388.html#h02
https://www.sohu.com/a/244456217_761531
https://www.wenxuecity.com/blog/202207/64531/453.html
OSM 271958257 and adjoining 1135310337. Exterior and entrance screen geometry from campus panorama
https://vr.shouxi360.com/index.php?m=content&c=index&a=show&catid=26&id=pNiHHxiHjPg
scene 18, kd_09. The floor plans do not specify elevations. Windows, recesses, stair
volumes and roof profile are estimates, including the gallery to 204.
"""
from math import cos,sin,pi
from facade5 import frame as reveal
from featured import _line,_wall,_window,_rim,_curtain,_mechanical,_steps

def second(m,w,d,h):
    begin=len(m.v)
    light='#e6e5dc'
    grey='#d6cebd'
    dark='#6a7a83'
    glass='#536977'
    frame='#d1d7d5'
    sill='#f1efe6'
    floor=3.77
    H=floor*8+.38
    # Facade spans follow the plan rotated back by 3.55 degrees.
    def slab(x0,x1,y0,y1,z0,z1,wall=grey,top=True):
        x=(x0+x1)/2;y=(y0+y1)/2
        if y0==7.67 and x0==-32.94:
            m.box(x,y+2.18,(z0+z1)/2,x1-x0,y1-y0-4.36,z1-z0,wall)
            for a,b in [(x0,-11.855),(-5.805,x1)]:m.box((a+b)/2,y0+2.18,(z0+z1)/2,b-a,4.36,z1-z0,wall)
            m.box(-8.83,y0+2.18,(z1+3.394)/2,6.05,4.36,z1-3.394,wall)
        else:m.box(x,y,(z0+z1)/2,x1-x0,y1-y0,z1-z0,wall)
        if top:
            m.box(x,y,z1-.21,x1-x0+.48,y1-y0+.48,.23,sill)
            _rim(m,x,y,x1-x0,y1-y0,z1,light,.58)
        if z0<.01:
            m.box(x,y,.28,x1-x0+.13,y1-y0+.13,.71,dark)
    # Classroom bar. South classrooms occupy five groups, north four.
    slab(-32.94,16.03,7.67,24.53,-.14,H)
    south=_wall(m,-8.45,7.67)
    north=_wall(m,-8.45,24.53,2)
    # White tiled piers and the darker recessed penultimate storey appear in
    # the upward face of panorama 18. The upper ribbon frame projects.
    for f in range(1,6):
        z=.37+f*floor
        for j in range(15):
            u=(j-7)*3.081
            south(u,.086,z+1.965,2.47,.223,2.178,'#574f46')
            south(u,.211,z+1.96,2.29,.1,2.01,('#52626a','#748183','#9d9c84','#7a827c')[(j+f)%4])
            reveal(m,south.point,u,z+1.96,2.29,2.01,.261,'#655b52',.135,.075,True)
            south(u,.285,z+2.463,2.34,.085,.079,'#494640')
            if (j+f)%4 in (1,2):
                for side in [-1,1]:
                    n=2+((j*3+f)%4)
                    for k in range(n):
                        south(u+side*(1.03-k*.157),.276,z+1.73,.153,.032,1.331,
                              ['#a9a697','#d3cbb7','#afa995'][k%3])
            south(u,.284,z+1.895,.059,.087,1.98,'#574f46')
            south(u,.185,z+3.24,2.99,.362,.132,'#958e80')
    for j in range(16):
        u=(j-7.5)*3.081
        wide=j in (0,4,8,11,15)
        low=4.061 if abs(u)<6.13 else -.079
        south(u,.298,(23.789+low)/2,.884 if wide else .426,.89 if wide else .638,23.789-low,sill)
    for s in [-1,1]:
        south(s*23.71,.339,15.39,1.422,.865,30.9,light)
    south(0,.391,22.845,47.15,1.091,.443,sill)
    south(0,.553,23.61,47.15,.47,1.106,'#998f83')
    south(0,.733,24.202,47.15,.382,.16,sill)
    _curtain(south,0,25.198,45.93,2.065,28,1,'#68645e','#444c4d')
    for k in range(-7,8):
        south(k*3.069,.223,25.209,.44,.624,2.147,light)
    south(0,.44,26.925,46.77,1.668,1.276,sill)
    south(0,.452,30.149,46.79,1.727,1.473,sill)
    _curtain(south,0,28.5,46.08,1.91,33,1,dark,glass,.836,.066)
    for k in [-1.5,-.5,.5,1.5]:
        south(k*15.313,.751,28.484,.62,.985,2.11,sill)
    for f in range(8):
        z=.37+f*floor
        north(0,.07,z+floor-.16,48.96,.22,.22,light)
        for u in _line(-18.8,32.6,12):
            _window(north,u,z+1.98,2.28,2.12,frame,True)
    for j in range(5):
        north(-18.8+j*8.15,.14,H/2,.39,.38,H,light)
    # North stairwell and east landing.
    slab(-32.10,-27.05,24.49,25.34,0,H+2.47,light)
    _curtain(_wall(m,-29.57,25.34,2),0,H/2,3.67,H-1.6,3,16,dark,glass)
    _curtain(_wall(m,16.03,12.06,1),0,H/2,5.26,H-1.55,4,16,dark,glass)
    _curtain(_wall(m,-32.94,11.8,3),0,H/2,2.15,H-1.65,2,8,dark,glass)
    for f in range(8):
        _window(north,17.44,.38+(f+.53)*floor,1.32,2.24,light)
    # Open ground-level passage and orange-red entrance. Each asymmetric
    # group of rectangular holes is built from the surrounding solid strips.
    entry=-.38
    copper='#ce744d'
    terracotta='#b85836'
    from vestibule6 import hall
    hall(south,entry,.212,6.05,3.184,4.27,'class',.315)
    _curtain(south,entry,1.81,6.05,3.17,6,1,'#514c48','#507b7e',.264,.086)
    south(entry,.409,2.782,6.05,.123,.097,'#716962')
    south(entry,.426,1.297,6.05,.126,.087,'#34548a')
    for s in (-1,1):
        south(entry+s*.119,.559,1.553,.039,.141,.709,frame)
    from closeup import handles
    for dx in [-2.015,2.015]:handles(south,entry+dx,.518,.212)
    south(entry,.477,.306,6.042,.132,.169,'#87837b')
    south(entry,1.379,.093,7.81,3.13,.237,'#baa88c')
    for dx in (-2,0,2):
        south(entry+dx,1.82,3.892,1.16,.223,.083,'#5c5f60')
        south(entry+dx,1.82,3.851,1.08,.175,.034,'#fff1cd')
    for dx in range(-4,5):south(entry+.853*dx,1.69,.211,.017,2.51,.005,'#958372')
    _steps(m,entry-8.45,4.739,7.78,.728,.208,2)
    for j in range(10):
        south(entry+(j-4.5)*2.752,1.089,4.142,2.743,2.39,.439,light)
    south(entry,2.759,4.759,27.121,.395,1.765,copper)
    south(entry,2.962,4.539,27.082,.022,.023,'#975236')
    for j in range(-6,7):
        south(entry+j*2.06,2.962,4.758,.025,.023,1.744,'#ad6346')
    south(entry,2.894,3.888,15.286,.391,.142,sill)
    for s in [-1,1]:
        for j in range(8):
            south(entry+s*(3.83+j*.47),2.692,1.873,.158,.519,3.934,copper)
        for u in [3.52,11.331,18.63]:
            south(entry+s*u,1.583,1.926,.429,.451,4.04,grey)
        south(entry+s*18.641,1.044,4.177,10.353,2.757,.498,light)
        south(entry+s*13.422,1.481,2.002,.27,2.691,4.159,copper)
        # Extents measured relative to the inside edge of each side screen.
        cuts=[(.391,.821,.44,1.073),(1.053,1.581,2.868,3.471),
              (2.66,3.194,1.013,1.541),(3.461,3.863,2.161,2.862),
              (4.484,5.113,.3,.82),(4.891,5.911,1.204,2.23)]
        if s<0:cuts=[(.4,1.096,.426,.96),(1.189,2.09,2.754,3.419),
                     (2.296,2.848,.75,1.44),(4.269,5.416,1.206,2.592)]
        heights=sorted({-.13,3.876}|{z for r in cuts for z in r[2:]})
        for l,r in zip(heights,heights[1:]):
            edges=[0]
            for a,b,c,e in cuts:
                if c<=l and r<=e:edges.extend((a,b))
            edges.append(6.23)
            for a,b in zip(edges[::2],edges[1::2]):
                south(entry+s*(7.331+(a+b)/2),2.759,(l+r)/2,b-a,.395,r-l,copper)
    # White and blue plaque, traced Chinese characters from kd_09 panorama.
    south(entry,3.001,4.566,2.119,.112,1.112,sill)
    south(entry,3.071,4.474,2.123,.069,.801,'#23397a')
    _plaque(m,entry-8.45,7.67-3.124,4.566)
    # East lecture rooms: numbered entrances on 1/3/4/6/7, suggesting a mix
    # of double and single height halls. No east room on the eighth floor.
    slab(15.96,36.89,16.71,24.56,-.105,26.77)
    slab(18.82,36.86,24.54,27.79,-.128,26.77)
    # East stair core with terracotta south wall and a largely glazed return.
    slab(30.71,36.93,10.62,16.75,-.134,28.25,terracotta)
    m.box(33.81,10.576,14.132,6.35,.197,28.318,terracotta)
    m.box(33.81,22.034,13.422,6.491,11.664,26.87,terracotta)
    for z in [7.55,15.085,22.608]:
        m.box(33.81,22.084,z,6.57,11.759,.161,sill)
    for side in [_wall(m,23.33,16.71),_wall(m,24.53,27.79,2)]:
        for z0,z1 in [(0,7.54),(7.54,11.31),(11.31,18.85),(18.85,22.62),(22.62,26.39)]:
            high=(z1-z0)>5
            for u in _line(-5.32,10.64,4):
                _window(side,u,(z0+z1)/2+.49,1.94,3.53 if high else 2.16,frame,True)
            side(0,.09,z1,11.33,.34,.24,sill)
    _curtain(_wall(m,36.93,13.73,1),0,13.54,3.8,25.12,3,14,dark,glass)
    for j in range(7):
        _window(_wall(m,37.05,22.365,1),-.7,2.3+j*floor,1.78,2.04,light)
    # Gallery to 少年班学院. Preserve the through passage underneath.
    slab(-37.04,-32.9,16.24,21.11,3.84,11.68,light)
    for y,face in [(16.24,0),(21.11,2)]:
        _curtain(_wall(m,-34.97,y,face),0,7.73,3.82,6.55,3,2,frame,glass)
    # Staggered 2105/2106 and 2211/2210 block with a glazed elevated link.
    # Outdoor gallery to the low lecture rooms: open passage below, short
    # parapets above instead of the fully enclosed glazed tube.
    slab(11.99,16.06,-2.08,7.69,3.8,4.23,light,False)
    for x in [11.99,16.06]:
        m.box(x,2.812,4.698,.22,9.771,1.094,light)
        for y in (-1.5,2.8,7.05):m.box(x+(.24 if x<14 else -.24),y,1.88,.35,.39,3.89,light)
    slab(8.41,30.61,-9.0,-2.03,-.11,9.48)
    slab(13.10,30.60,-13.51,-8.96,-.15,9.48)
    slab(-1.11,15.17,-27.64,-15.32,-.13,9.48)
    slab(15.16,19.69,-27.63,-20.29,-.125,9.48)
    slab(13.08,15.19,-15.41,-13.49,-.11,9.19,light)
    for x,y,face,n,width in [(9.29,-27.64,0,7,19.96),(5.91,-15.32,2,5,12.80),
                            (22.07,-13.51,0,5,13.54),(23.33,-2.03,2,5,13.47)]:
        side=_wall(m,x,y,face)
        for f in range(2):
            for u in _line(-width/2,width,n):
                _window(side,u,2.71+4.44*f,width/n-.58,2.37,frame,True)
            side(0,.18,4.71+4.44*f,width+.58,.57,.27,sill)
    for x,y,face in [(-1.11,-21.41,3),(30.61,-7.74,1)]:
        side=_wall(m,x,y,face)
        _curtain(side,0,4.85,3.42,7.77,3,4,frame,glass)
        side(0,.76,3.41,4.17,1.72,.24,light)
    slab(10,15.71,12.13,20.18,H,33.20,light)
    _mechanical(m,-21,18,H+.08,3)
    _mechanical(m,4,13,H+.08,2)
    for x in [-26.44,9.62]:
        m.box(x,12.33,H+1.336,7.87,5.72,2.821,sill)
        m.box(x,12.33,H+2.752,8.156,6.188,.169,grey)
    c,s=cos(.062),sin(.062)
    m.v[begin:]=[(x*c-y*s,x*s+y*c,z) for x,y,z in m.v[begin:]]

def _plaque(m,x,y,z):
    from layout import sh
    # Perspective-rectified white characters on blue. The smaller header
    # and English line are below the resolution of this reference.
    shape=sh.Polygon()
    for raw in _PLATE:
        q=sh.Polygon(list(zip(raw[::2],raw[1::2]))).buffer(0)
        shape=shape.symmetric_difference(q)
    for tri in sh.constrained_delaunay_triangles(shape).geoms:
        pts=[(x+(u-180)*.00585,y,z+(92-v)*.00597) for u,v in list(tri.exterior.coords)[:3]]
        if tri.exterior.is_ccw:pts.reverse()
        m.face(pts,'#f2f0df')

_PLATE=[[112, 108, 113, 109, 149, 109, 150, 108, 149, 107, 113, 107], [282, 107, 284, 104, 286, 104, 288, 106, 286, 108], [71, 101, 73, 99, 78, 99, 81, 101, 79, 103, 73, 103], [283, 96, 281, 101, 278, 103, 273, 100, 274, 98, 277, 98, 281, 95], [211, 104, 211, 106, 226, 106, 228, 108, 228, 110, 226, 112, 224, 112, 225, 115, 231, 115, 233, 112, 232, 110, 235, 106, 236, 107, 247, 107, 249, 105, 247, 104, 246, 105, 244, 104, 241, 105, 236, 104, 235, 102, 240, 97, 235, 97, 234, 96, 219, 96, 218, 98, 221, 99, 227, 98, 230, 101, 226, 104, 216, 104, 215, 105], [85, 97, 85, 95, 87, 93, 92, 93, 93, 94, 93, 96, 91, 98, 86, 98], [190, 91, 192, 91, 194, 94, 191, 101, 188, 99, 188, 93], [85, 90, 88, 86, 90, 86, 93, 90, 90, 92, 87, 92], [70, 86, 72, 86, 74, 89, 71, 92, 67, 90], [116, 86, 117, 88, 145, 88, 146, 87, 145, 86], [263, 83, 264, 84, 263, 88, 259, 89, 263, 93, 263, 96, 259, 102, 259, 104, 263, 107, 264, 115, 267, 114, 267, 104, 266, 103, 268, 100, 276, 106, 276, 108, 280, 111, 278, 113, 274, 113, 273, 114, 276, 116, 286, 112, 297, 115, 297, 113, 293, 112, 291, 109, 294, 105, 297, 105, 298, 103, 288, 103, 286, 101, 286, 98, 288, 96, 297, 99, 297, 97, 293, 94, 294, 91, 297, 91, 294, 88, 294, 84, 292, 84, 289, 88, 287, 86, 287, 83, 284, 82, 283, 87, 281, 89, 279, 85, 276, 84, 277, 87, 274, 90, 277, 91, 278, 93, 276, 96, 271, 98, 267, 95, 267, 93, 270, 91, 267, 88, 267, 83, 266, 82], [248, 91, 243, 90, 241, 88, 244, 83, 241, 82, 234, 89, 224, 89, 222, 87, 222, 85, 220, 83, 218, 83, 217, 84, 218, 88, 215, 90, 212, 89, 211, 90, 211, 95, 213, 96, 215, 95, 216, 92, 220, 91, 221, 92, 239, 91, 247, 96], [227, 82, 227, 84, 229, 86, 232, 86, 232, 84, 230, 82], [188, 82, 182, 99, 184, 99, 189, 106, 180, 113, 184, 114, 191, 110, 196, 114, 198, 114, 199, 112, 193, 106, 196, 101, 197, 92, 200, 89, 191, 88, 190, 87, 191, 83], [170, 82, 167, 85, 164, 86, 164, 87, 168, 87, 170, 89, 168, 91, 161, 92, 161, 93, 169, 95, 168, 97, 165, 98, 162, 101, 164, 102, 169, 99, 171, 101, 171, 103, 167, 106, 165, 105, 162, 106, 162, 108, 169, 108, 170, 110, 168, 113, 173, 114, 175, 108, 177, 106, 181, 106, 180, 104, 178, 105, 176, 104, 176, 101, 178, 98, 175, 95, 181, 93, 180, 89, 183, 86, 181, 84, 178, 86, 175, 86, 173, 82], [68, 82, 64, 89, 67, 90, 68, 93, 77, 93, 81, 96, 79, 98, 68, 98, 67, 103, 72, 105, 73, 107, 70, 110, 65, 111, 64, 113, 67, 113, 79, 107, 81, 109, 81, 114, 84, 114, 84, 107, 88, 104, 95, 106, 95, 109, 92, 110, 91, 112, 98, 112, 99, 106, 95, 103, 94, 104, 93, 103, 87, 103, 85, 100, 86, 99, 97, 99, 97, 93, 95, 91, 95, 88, 98, 85, 99, 86, 101, 85, 100, 84, 94, 85, 90, 82, 87, 82, 83, 87, 84, 91, 83, 92, 78, 92, 76, 89, 80, 84, 74, 84, 72, 82]]
