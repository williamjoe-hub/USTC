"""USTC History Museum, way 271365634. Local north is -Y.
Entrance: biomed.ustc.edu.cn/2025/0916/c27361a701346/page.htm
Whole building: sz.ustc.edu.cn/upload/202202/23/202202231536321586.jpg
Climbing ivy and hidden elevations are illustrative. Dimensions in metres.
"""
import random
from math import sin,cos,pi
import historyletter
from featured import _wall, _line, _rim, _mechanical
wall='#a69c87'
buff='#beb59f'
stone='#8c877b'
slab='#c7bfab'
walnut='#512d2c'
dark='#342427'
red='#67332f'
glass='#475756'
steel='#707c76'
shade='#303e3d'
leafs=['#435f35','#577740','#71904c','#688644','#86a85d','#496738']
stem='#635341'

def _frame(f,u,z,w,h,full=False):
    f(u,.053,z,w+.37,.23,h+.37,stone)
    f(u,.145,z,w+.16,.136,h+.17,dark)
    f(u,.22,z,w,.11,h,glass)
    for i in (-1,1):
        f(u+i*w*.5,.31,z,.092,.14,h+.12,walnut)
        f(u,.3,z+i*h*.5,w,.12,.1,walnut)
    f(u,.309,z,.11,.144,h,walnut)
    for i in (-1,0,1) if full else (0,):
        f(u,.321,z+i*h*.246,w,.138,.09,red)
    f(u,.18,z-h*.5-.14,w+.47,.64,.12,buff)

def _wing(m,x,y,w,d,h,n=3):
    m.box(x,y,h*.5,w,d,h,wall)
    m.box(x,y,.31,w+.11,d+.11,.62,stone)
    m.box(x,y,h-.24,w+.38,d+.41,.48,buff)
    _rim(m,x,y,w+.23,d+.24,h,stone,.32)
    for j in range(1,n):
        m.box(x,y,h*j/n,w+.17,d+.17,.14,buff)

def _leaves(m,rng,x,y,z,r):
    # Five lobes and a folded central vein. Single-sided faces look outward.
    u=rng.uniform(-.75,.75)
    a,b=cos(u),sin(u)
    uv=[(0,.66),(-.58,.95),(-.62,.42),(-1.05,.21),(-.67,-.1),(-.76,-.4),
        (-.33,-.42),(0,-1),(.31,-.48),(.72,-.43),(.66,-.07),(1.03,.26),
        (.61,.42),(.56,.99)]
    def p(s,t,d):
        return (x+r*(a*s-b*t),y+r*(.14*t+d),z+r*(a*t+b*s))
    ring=[p(s,t,0) for s,t in uv]
    c=rng.choice(leafs)
    m.add([*ring,p(0,0,-.37)],[(i,(i+1)%14,14) for i in range(14)],c)

def _ivy(m,rng,x,y,lo,hi,r=.32,fancy=False):
    # Staggered hand-sized clusters with trailing fine stems.
    n=max(3,round((hi-lo)/(.75*r)))
    path=[]
    phase=rng.random()*6.28
    for i in range(n+1):
        z=lo+(hi-lo)*i/n
        u=x+sin(i*.64+phase)*r*.42
        a=r*rng.uniform(.67,1.31)*min(1,.35+i*.2)
        path.append((u,y,z))
        if i and fancy and r<.19:
            m.beam(path[-2],path[-1],.011,stem,4)
        if fancy:
            for k in (-1,1):
                _leaves(m,rng,u+k*a*.39,y-rng.uniform(.03,.12),z,a*.84)
        else:
            # Compact volume in the more distant wing bays.
            _leaves(m,rng,u,y-.055,z,a*.94)
            _leaves(m,rng,u+r*.33,y-.093,z+.26*a,a*.65)

def _vase(m,x,y,z):
    # Two dark glazed, handled vases flank the open doors.
    plum='#533e58'; glint='#96677d'
    profile=[(0,.33),(.1,.36),(.19,.3),(.48,.24),(.85,.32),
             (1.28,.34),(1.49,.24),(1.73,.22),(1.82,.35),(1.88,.36)]
    for (l,r),(h,s) in zip(profile,profile[1:]):
        m.cyl(x,y,z+(l+h)/2,r,h-l,plum,14,s)
    for t,r in ((.14,.36),(.89,.34),(1.31,.36),(1.88,.37)):
        m.cyl(x,y,z+t,r,.043,glint,14)
    m.cyl(x,y,z+1.905,.32,.012,dark,14)
    for sign in (-1,1):
        last=(x+sign*.26,y,z+1.7)
        for a,b in ((.43,1.72),(.48,1.55),(.32,1.25)):
            p=(x+sign*a,y,z+b)
            m.beam(last,p,.055,plum,6)
            last=p

def museum(m,w=74.36,d=22.21,h=14.7):
    rng=random.Random(219)
    # Projecting middle block and end pavilions match the irregular OSM footprint.
    _wing(m,.31,3.93,13.43,14.25,14.7)
    m.box(.31,1.96,6.54,14.77,10.29,13.08,wall)
    m.box(.31,-3.41,9.96,14.4,1.29,9.47,wall)
    m.box(.31,-3.57,14.53,14.64,1.46,.39,buff)
    m.box(.31,-3.51,14.9,14.45,1.34,.36,stone)
    for s,xc,yc,span,depth,mid,run,y0,y1 in (
        (-1,-32.15,-.38,10.05,21.53,-17.06,20.2,-2.74,7.56),
        (1,32.84,-.51,8.68,20.88,18.0,21.02,-2.85,7.09)):
        _wing(m,xc,yc,span,depth,12.74)
        m.box(xc-s*span*.5-s*.83,y1-.93,6.32,2.37,7.13,12.64,wall)
        _wing(m,mid,(y0+y1)/2,run,y1-y0,12.81)
        outer=_wall(m,xc+s*span/2,yc,1 if s>0 else 3)
        inner=_wall(m,xc-s*span/2,yc-6.98,3 if s>0 else 1)
        for j in range(3):
            z=2.51+j*4.08
            for u in _line(-9.78,19.56,6):
                _frame(outer,u,z,1.76,2.46)
            for u in (-1.47,1.47):
                _frame(inner,u,z,1.62,2.34)
            for q,ys in ((0,yc-depth/2),(2,yc+depth/2)):
                end=_wall(m,xc,ys,q)
                for u in _line(-span*.5+.39,span-.78,3):
                    _frame(end,u,z,1.71,2.47)
            for q,ys in ((0,y0),(2,y1)):
                bay=_wall(m,mid,ys,q)
                for u in _line(-8.72,17.44,6):
                    _frame(bay,u,z,1.93,2.48,q==0)
        for u in _line(-9.9,19.8,7):
            m.box(mid+u,y0-.12,6.4,.46,.48,12.2,buff)
            _ivy(m,rng,mid+u,y0-.43,rng.uniform(.44,8.71),12.85,.47)
        for u in (-span/2+.33,0,span/2-.33):
            _ivy(m,rng,xc+u,yc-depth/2-.37,rng.uniform(.5,7),12.64,.52)
    # Five-light vertical window bays framed by deep masonry ribs.
    facade=_wall(m,.31,-4.055)
    rear=_wall(m,.31,11.055,2)
    for j in range(2):
        for u in _line(-5.74,11.48,5):
            _frame(facade,u,7.47+4.31*j,1.56,2.62,True)
    for j in range(3):
        for u in _line(-6,12,5):
            _frame(rear,u,2.69+4.3*j,1.53,2.76)
    for i in range(6):
        u=(i-2.5)*2.296
        facade(u,.36,9.97,.49,.82,9.36,buff)
        _ivy(m,rng,.31+u,-4.876,5.54,14.67,.263,True)
        _ivy(m,rng,.31+u+.19,-4.855,rng.uniform(5.5,10),14.73,.24,True)
    for s in (-1,1):
        facade(s*6.61,.28,9.93,1.31,.69,9.48,wall)
        _ivy(m,rng,.31+s*6.63,-4.75,5.6,14.66,.51)
    # Five intersecting tiled hip roofs on the aerial image.
    def hip(x,y,w,d,z,h):
        a=w/2+.35;b=d/2+.35
        e=[(x-a,y-b,z),(x+a,y-b,z),(x+a,y+b,z),(x-a,y+b,z)]
        ridge=[(x+sign*max(0,a-b),y+sign*max(0,b-a),z+h) for sign in (-1,1)]
        m.box(x,y,z-.13,w+.7,d+.7,.27,'#8a4638')
        for j in range(4):
            p=e[j];q=e[(j+1)%4]
            r=ridge[0 if (p[0]<x if a>b else p[1]<y) else 1]
            t=ridge[0 if (q[0]<x if a>b else q[1]<y) else 1]
            m.face([p,q,t]+([r] if r!=t else []),'#af5742' if j%2 else '#b55d46')
            m.beam(p,r,.105,'#dc8965',7)
        m.beam(*ridge,.128,'#d98161',8)
    hip(.31,3.61,14.46,15.25,15.11,3.13)
    hip(-32.15,-.38,10.05,21.53,13.06,2.38)
    hip(32.84,-.51,8.68,20.88,13.06,2.17)
    hip(-17.06,2.41,22.82,10.31,13.12,2.24)
    hip(18.0,2.12,23.21,10.17,13.12,2.24)
    # Recessed entrance, wood-framed glass, transoms, panel doors, stone steps.
    m.box(.31,-4.25,.24,14.29,2.4,.48,stone)
    for i in range(3):
        m.box(.31,-5.63-.37*i,.08*(3-i),14.33,.372,.16*(3-i),slab)
    m.box(.31,-4.39,5.39,14.59,2.78,.64,wall)
    m.box(.31,-4.41,5.68,14.74,2.89,.16,buff)
    f=_wall(m,.31,-3.195)
    for sign in (-1,1):
        for u in (3.98,6.97):
            f(sign*u,1.07,2.76,.59,2.17,4.69,wall)
        f(sign*5.43,.13,2.69,2.37,.23,4.53,dark)
        f(sign*5.43,.23,4.16,2.09,.16,.69,'#c2ae7a')
    f(0,.058,2.62,7.52,.21,4.59,dark)
    f(0,.17,4.22,7.2,.19,.76,'#dec496')
    f(0,.17,2.11,3.16,.21,3.21,'#534630')
    f(0,.277,3.31,3.04,.15,.72,'#ba9458')
    f(0,.26,1.8,2.99,.13,2.49,'#846942')
    for i in range(5):
        f(0,.363,3.02+.15*i,3.05,.042,.055,'#f1d68e')
    for sign in (-1,1):
        for u in (2.55,5.43):
            f(sign*u,.245,2.05,1.97,.22,3.13,walnut)
            for j in range(4):
                f(sign*u,.35,.92+j*.76,1.58,.067,.59,dark)
                f(sign*u,.38,.92+j*.76,1.44,.061,.47,red)
            f(sign*(u-.8),.403,1.85,.048,.109,.75,'#bca165')
        _vase(m,.31+sign*3.08,-4.39,.48)
    f(0,.55,4.21,3.46,.42,1.08,'#252423')
    historyletter.draw(m,'校史馆',.31,-3.958,4.21,2.54,.65,'#d9a548',0)
    # A continuous fringe over the canopy with irregular hanging vines.
    for i in range(96):
        x=-6.77+.151*i
        y=-5.83+rng.uniform(-.095,.038)
        z=5.48+.095*sin(.28*i)
        _leaves(m,rng,x,y,z,rng.uniform(.19,.32))
        _leaves(m,rng,x+.088,y-.055,z-.178,rng.uniform(.16,.24))
        if i%6==0:
            lo=rng.uniform(4.93,5.17) if abs(x-.31)<2.2 else rng.uniform(3.12,4.59)
            _ivy(m,rng,x,y,lo,z,.128,True)
