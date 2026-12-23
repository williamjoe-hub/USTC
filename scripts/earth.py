"""East campus, #1135310338. Axis-aligned origin at (198.09,-426.55).
OSM wall edges, ten-storey tower and low wings from the public construction brief.
References https://ess.ustc.edu.cn/ and https://news.ustc.edu.cn/info/1055/88962.htm
https://www.ustcif.org.cn/default.php/content/4453/
The relative positions of the massing, setbacks and equipment are interpreted.
"""
from math import atan2, hypot, sin, cos, pi
from featured import (_wall, _curtain, _line, _rim, _mechanical, _steps,
                      ivory, chalk, alloy, silver, slate, ash, stone, steel,
                      glass, sky, night, azure, roof)
sienna='#c96440'
sand='#b6a69b'
mid='#d4c5bb'

def _rotate(m,angle,tx,ty,start,txt):
    c,s=cos(angle),sin(angle)
    m.v[start:]=[(tx+x*c-y*s,ty+x*s+y*c,z) for x,y,z in m.v[start:]]
    m.texts[txt:]=[(label,tx+x*c-y*s,ty+x*s+y*c,z,w,h,col,a+angle)
                   for label,x,y,z,w,h,col,a in m.texts[txt:]]

def _wall_edge(m,p,q,draw):
    # Clockwise sightline is outward. Edge is traced CCW in the XY plane.
    x1,y1=p
    x2,y2=q
    b=len(m.v);t=len(m.texts)
    draw(m,hypot(x2-x1,y2-y1))
    _rotate(m,atan2(y2-y1,x2-x1),(x1+x2)*.5,(y1+y2)*.5,b,t)

def _tower(m,h):
    b,t=len(m.v),len(m.texts)
    w,d=59.74,30.36
    m.box(0,0,h/2,w,d,h,sand)
    _rim(m,0,0,w,d,h,sand,.62)
    for q in (0,2):
        f=_wall(m,0,d/2 if q else -d/2,q)
        f(0,.26,41.51,w+.45,.81,1.15,sand)
        for u in (-24.62,24.62):
            for j in range(10):
                _curtain(f,u,j*4.085+2.37,8.77,2.97,7,2,steel,sky)
        # Two double-storey windows per slot, pier joints line up vertically.
        for i,u in enumerate(_line(-19.66,39.32,16)):
            f(u,.02,24.91,1.31,.12,15.55,glass)
            for j in range(4):
                f(u,.17,18.67+j*4.1,1.33,.19,.09,silver)
                if j<3:
                    f(u,.22,20.71+j*4.1,1.37,.42,1.16 if j!=1 else 1.61,mid)
            if i in (2,5,9,10):
                z=18.87 if i<8 else 31.11
                f(u,.16,z,1.31,.22,2.94,steel)
                for z1 in _line(z-1.36,2.72,8):
                    f(u,.31,z1,1.31,.11,.07,ash)
        for j in (0,1,2,3,8,9):
            for u in _line(-19.66,39.32,4):
                _curtain(f,u,2.32+4.085*j,8.96,2.96,6,1,steel,sky)
        f(0,.32,16.46,w+.37,.72,1.19,sienna)
    for q in (1,3):
        f=_wall(m,w*.5 if q==1 else -w*.5,0,q)
        for j in range(10):
            for u in (-11.65,11.65):
                _curtain(f,u,2.37+4.085*j,5.38,2.96,4,2,steel,sky)
            for u in (-6.24,-2.08,2.08,6.24):
                f(u,.06,2.31+j*4.085,1.88,.19,2.84,glass)
                f(u,.175,2.7+j*4.085,1.88,.135,.105,steel)
        f(0,.32,16.46,d+.37,.72,1.19,sienna)
    # White radome visible above roof, its mounting and narrow ribs.
    x,y=-10.1,-1.44
    m.cyl(x,y,h+.71,4.31,1.46,alloy,24)
    m.cyl(x,y,h+1.42,4.43,.19,ash,24)
    m.ell(x,y,h+1.56,4.06,4.06,4.11,chalk,n=24,rings=12)
    for k in range(6):
        a=k*pi/6
        pts=[(x+4.076*cos(a)*cos(b*pi/12),y+4.076*sin(a)*cos(b*pi/12),
              h+1.56+4.13*sin(b*pi/12)) for b in range(13)]
        for p1,p2 in zip(pts,pts[1:]):
            m.beam(p1,p2,.028,silver,4)
    for u in (-15.32,-4.88):
        m.cyl(u,y,h+3.16,.052,6.34,steel,8)
    m.box(12.1,1.4,h+1.19,11.86,8.82,2.48,sand)
    _rim(m,12.1,1.4,11.86,8.82,h+2.43)
    for i in (-1,1):
        _mechanical(m,12.1,1.4+2.1*i,h+2.5,4)
    _rotate(m,.031,-22.11,27.24,b,t)

def _entry(m,w):
    f=_wall(m,0,0)
    _curtain(f,0,2.75,w-1,4.36,22,2,slate,glass)
    _curtain(f,0,10.16,w-1.76,10.22,25,6,slate,azure)
    for u in (-15.34,-8.38,8.38,15.34):
        f(u,.46,2.56,.66,1.1,4.9,mid)
    _curtain(f,0,2.38,8.51,3.75,6,1,steel,night,v=.43)
    for u in (-2.96,0,2.96):
        for side in (-1,1):
            f(u+.13*side,.66,2.1,.06,.1,1.12,silver)
    f(0,1.4,4.79,w+.2,3.14,.86,sienna)
    f(0,.41,15.93,w+.1,1.19,1.57,sienna)
    f(0,.53,16.7,w+.16,1.39,.15,mid)
    f(0,1.04,17.26,27.36,.13,1.29,slate)
    m.text('地球和空间科学前沿研究中心',0,-1.18,17.27,26.28,1.14,chalk)
    m.text('FRONTIER RESEARCH CENTER FOR EARTH AND SPACE SCIENCES',
           0,-1.083,16.02,26.46,.58,ivory)
    for u in (-w*.5+.68,w*.5-.68):
        f(u,.51,8.34,1.42,1.13,16.7,sienna)
    # A stone landing clears the depth of the projecting door and its pulls.
    m.box(0,-1.025,.315,26.72,2.052,.63,stone)
    for i in range(-8,9):
        m.box(i*1.52,-1.36,.63,.018,1.37,.004,ash)
    _steps(m,0,-2.05,26.72,2.21,.63,4)

def _south(m,w):
    f=_wall(m,0,0)
    _curtain(f,-21.7,2.57,40.19,4.38,23,2,steel,glass)
    _curtain(f,-21.7,10.06,40.19,10,25,6,slate,sky)
    for u in (-42.36,-27.61,-8.88,-1.54):
        f(u,.52,8.2,1.45,1.27,16.43,sienna)
    f(-21.63,.33,4.98,42.08,.79,.97,sienna)
    f(-21.59,.46,15.69,42.33,1.09,1.77,sienna)
    f(-21.59,.5,16.65,42.33,1.14,.16,mid)
    _curtain(f,-34.32,10.12,10.38,9.12,7,5,slate,azure,v=1.31)
    f(-34.32,.64,10.12,10.41,1.26,9.26,slate)
    f(-33.21,.95,17.21,15.82,.14,1.13,slate)
    m.text('地球和空间科学学院',-33.21,-1.09,17.25,15.31,1.04,chalk)
    m.text('SCHOOL OF EARTH AND SPACE SCIENCES',-33.2,-1.06,15.89,16.52,.56,chalk)
    for i in range(2):
        _curtain(f,20.76,2.53+i*4.12,40.32,3.07,24,2,steel,glass)
    for u in _line(.03,41.82,8):
        f(u,.27,4.34,.69,.74,8.66,mid)
    f(20.66,.28,8.63,42.31,.73,.88,sienna)

def _east(m,w):
    f=_wall(m,0,0)
    for z in (2.5,6.65):
        _curtain(f,0,z,w-.78,2.9,round(w/1.71),2,steel,glass)
    f(0,.11,8.64,w,.45,.84,sienna)

def earth(m,w=105.1,d=86.68,h=42):
    # The two axes follow the different street alignments north and south.
    _tower(m,h)
    a=(-43.41,4.92);b=(-36.81,-33.4);c=(47.91,-43.34);e=(52.55,-13.73)
    f=(47.41,-12.42);g=(46.5,38.94);k=(7.79,37.38)
    m.poly([a,b,c,e,f,g,k,(7.08,12.22),(-43.46,10.91)],0,8.94,sand)
    m.poly([(-43.2,4.95),(-36.6,-33.2),(4.82,-38.01),(5.78,12.62),
            (-43.28,11.07)],8.88,7.69,sienna)
    # Entrance volume and inset upper terrace, parapets and rooflights.
    m.poly([(-42.1,5.16),(-35.72,-32.17),(3.58,-36.91),(4.63,11.42),
            (-42.36,10.75)],16.49,.215,roof)
    _wall_edge(m,a,b,_entry)
    _wall_edge(m,b,c,_south)
    _wall_edge(m,c,e,_east)
    _wall_edge(m,f,g,_east)
    _wall_edge(m,g,k,_east)
    _wall_edge(m,(-43.25,10.82),a,_east)
    _wall_edge(m,(4.82,-38.01),(5.78,12.62),
               lambda obj,length: _curtain(_wall(obj,0,0),0,12.63,length-.8,6.3,26,4,slate,glass))
    # Northern and eastern stepped research wings.
    m.box(26.74,23.43,10.79,37.21,26.49,3.89,mid)
    _rim(m,26.74,23.43,37.21,26.49,12.74,sand)
    for q,x,y,span in ((0,26.74,10.185,35.7),(1,45.345,23.43,24.95),
                       (2,26.74,36.675,35.7)):
        _curtain(_wall(m,x,y,q),0,10.87,span,2.92,round(span/1.5),1,steel,sky)
    for x in (16.6,36.4):
        _mechanical(m,x,27,12.76)
    m.poly([(7.9,-37.7),(45.82,-42.34),(50.82,-14),(46.28,-13.1),
            (46.1,8.81),(7.9,8.81)],8.87,.14,roof)
    for i in range(3):
        x=-32.51+12.2*i
        m.box(x,-7.66,17.17,8.37,13.33,.98,stone)
        m.box(x,-7.66,17.72,7.81,12.85,.24,sky)
        for y in _line(-14.11,12.89,9):
            m.box(x,y,17.89,7.97,.156,.14,silver)
        for u in _line(-3.91,7.82,4):
            m.box(x+u,-7.66,17.91,.13,12.78,.12,silver)
    _mechanical(m,34,-12.28,9.06,4)
    # Set-back roof above the two-storey wing, with a narrow raised service core.
    m.box(24.08,-18.15,9.81,8.94,14.78,1.69,sand,-.1168)
    m.box(24.08,-18.15,10.74,9.28,15.12,.24,alloy,-.1168)
    for i in range(8):
        y=(i-3.5)*1.16
        m.box(24.08+y*.117,-18.15+y,10.95,7.82,.42,.19,steel,-.1168)
    for p,q in ((c,e),(e,f),(f,g),(g,k)):
        _wall_edge(m,p,q,lambda mesh,l: mesh.box(0,.15,9.17,l,.3,.55,mid))
    _wall_edge(m,((b[0]+c[0])/2,(b[1]+c[1])/2),c,
               lambda mesh,l: mesh.box(0,.15,9.17,l,.3,.55,mid))
