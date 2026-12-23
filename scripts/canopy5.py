"""Linked metre-scale plane, camphor, conifer and flowering cherry modules."""
from math import cos,sin,pi,sqrt
from random import Random
from meshlib import Mesh,cross,sub,unit
def add(a,b,k=1):return tuple(i+j*k for i,j in zip(a,b))
def mul(a,k):return tuple(i*k for i in a)
def model(which):
    r=Random(207+which);R=r.uniform
    cherry=which>=8
    evergreen=which==7
    m=Mesh('GEO-Tree-V5-%02d'%which,'06 · 乔木与春樱')
    trunk=['#74533e','#684d39','#846044'][which%3]
    if cherry:trunk=['#4c3a2f','#5b4131','#604533'][which-8]
    paint=['#deded2','#c9cbb9','#d7d7c8'][which%3] if which in (0,2,4,5,6,8,9,10) else trunk
    # Prototype heights are ten metres. Branch roots join the tapered trunk.
    radius=4.56 if cherry else R(3.16,3.65)
    points=[(.0,.0,-.10),(.0,.0,.39),(.04,.02,2.45),(.13,-.09,3.38),(-.03,-.03,4.28),(.14,.12,5.61),(.1,.12,7.85)]
    rad=[.338,.244,.198,.182,.135,.095,.031]
    def timber(p,q,r1,r2,n,bark=trunk):
        axis=unit(sub(q,p))
        v=unit(cross(axis,(1,0,0) if abs(axis[2])>.93 else (0,0,1)))
        w=cross(axis,v);vs=[]
        for t,thick in [(p,r1),(q,r2)]:
            for j in range(n):
                a=2*pi*j/n
                vs.append(add(add(t,v,cos(a)*thick),w,sin(a)*thick))
        m.add(vs,[[j,(j+1)%n,n+(j+1)%n,n+j] for j in range(n)]+[list(range(n,2*n))],bark)
    # A connected trunk with an irregular basal flare and an uneven paint line.
    # One ring at the transition keeps the bleached and dark sections flush.
    nr=14
    rings=[]
    cut=1.59+.12*sin(which) if cherry else 1.2+.14*sin(which)
    for i,(x,y,z,r0) in enumerate([(0,0,-.11,.378),(0,0,.22,.275),
            (.012,.006,.65,.225),(.021,.012,cut,.209),(.04,.02,2.45,.198)]):
        ring=[]
        for j in range(nr):
            a=j*2*pi/nr
            rr=r0*(1+(.13 if i<2 else .055)*sin(5*a+which)+.039*cos(3*a+i*.33))
            ring.append((x+rr*cos(a),y+rr*sin(a),z+(.035*sin(a*5+which) if i==3 else 0.)))
        if i:m.add(rings[-1]+ring,[[j,(j+1)%nr,nr+(j+1)%nr,nr+j] for j in range(nr)],paint if i<=3 else trunk)
        rings.append(ring)
    for i in range(2,len(points)-1):timber(points[i],points[i+1],rad[i],rad[i+1],9)
    for i in range(5):
        a=i*1.257
        timber((0,0,.43),(.54*cos(a),.54*sin(a),-.039),.135,.042,5,paint)
    colors=['#89aa62','#79a557','#699554','#88ab55','#659154','#90a661','#75a660','#487653','#ffd6df','#ffcede','#ffd4da']
    def crown(p,scale,a):
        # Intersecting leaf clusters radiate from fork tips. Uneven distribution
        # and a structured open centre leave daylight visible between branches.
        for i in range(14 if not cherry else 19):
            angle=i*2.399+a
            pitch=R(-.6,1.28)
            if evergreen:pitch=R(-.55,.14)
            u=(cos(angle)*cos(pitch),sin(angle)*cos(pitch),sin(pitch))
            v=(-sin(angle),cos(angle),0)
            t=cross(u,v)
            roll=R(-1.37,1.37)
            side=add(mul(v,cos(roll)),t,sin(roll))
            size=R(.92,1.58)*scale
            left=add(p,side,-size*.5)
            right=add(p,side,size*.5)
            drift=add(mul(u,size),(0,0,R(-.28,.12)))
            c=colors[which]
            if not cherry and i%4==0:c=colors[max(0,which-1)]
            m.face([left,right,add(right,drift),add(left,drift)],c)
    if evergreen:
        for j in range(22):
            t=j/22;a=j*2.399
            p=(0,0,3.37+5.71*t);l=2.23-1.59*t
            q=(l*cos(a),l*sin(a),p[2]+.12)
            timber(p,q,.062,.023,5);crown(q,l*.46+.31,a)
        timber((.1,.12,7.62),(0,0,9.51),.052,.02,5)
        crown((0,0,9.35),.53,0)
        return m
    if cherry:
        # Broad lateral cherry scaffolds pitched into the pedestrian avenue.
        # Cubic rise preserves the clear headroom above the centre promenade.
        for j in range(7):
            a=(-1.22+j*.61 if j<5 else 2.23+(j-5)*1.88)+R(-.12,.12)
            L=(R(5.7,6.86) if j in (1,2,3) else R(4.05,5.24))*1.04
            root=(.04,.02,R(1.82,2.44))
            def limb(f,z,t=0):
                return (cos(a+t)*f*L,sin(a+t)*f*L,z)
            fork=limb(.235,R(3.18,3.77),.15)
            knee=limb(.63,R(4.56,5.27),-.08)
            end=limb(1.,R(5.31,6.4),.02)
            timber(root,fork,.129,.098,7)
            timber(fork,knee,.10,.061,6)
            timber(knee,end,.063,.027,5)
            for k in range(6):
                f=(k+1)/6
                p=add(fork,sub(knee,fork),f*2) if k<3 else add(knee,sub(end,knee),f*2-1)
                side=a+(-1 if k%2 else 1)*R(.71,1.34)
                q=add(p,(cos(side),sin(side),R(-.45,.83)),R(.52,1.34))
                timber(p,q,.032,.012,4)
                for h in range(4):
                    t=side+h*1.57
                    width=R(.38,.79)
                    left=add(q,(-sin(t),cos(t),0),-.47*width)
                    right=add(q,(-sin(t),cos(t),0),.47*width)
                    drift=(cos(t)*width,sin(t)*width,R(-.39,.51))
                    m.face([left,right,add(right,drift),add(left,drift)],colors[8+(j+k+h)%3])
            crown(end,.66,a)
            crown(knee,.65,a+.45)
    for j in range(9):
        a=2.399*j+which*.77
        start=points[2+j//3]
        f=(j+.5)/9;L=radius*(1-.38*f)
        mid=(L*.44*cos(a+.12),L*.44*sin(a+.12),3.92+2.4*f)
        tip=(L*.76*cos(a),L*.76*sin(a),4.77+3.13*f)
        timber(start,mid,.125,.081,6);timber(mid,tip,.087,.046,5)
        for k in range(3):
            s=(k-1)*1.47+a
            q=add(tip,(cos(s)*R(.34,.88),sin(s)*R(.34,.88),R(.35,1.22)))
            timber(tip,q,.042,.018,4)
            crown(q,R(.97,1.32) if cherry else R(1.01,1.34),s)
    for j in range(4):
        p=(cos(j*1.57)*.72,sin(j*1.57)*.83,8.67+R(-.3,.32))
        timber(points[-1],p,.03,.015,4);crown(p,1.15,j)
    return m
def attach(source,trees,add_obj):
    # One mesh datablock per species / growth habit. The glTF writer uses
    # ordinary shared mesh references, compatible with offline GLB readers.
    r=Random(522)
    for j,(x,y,h,cherry) in enumerate(trees):
        key=r.randrange(8,11) if cherry else r.randrange(8)
        if h>16:key=7
        if j>=len(trees)-2:key=4
        ob=add_obj(source[key],'GEO-Tree-Plant-%04d'%j,'06 · 乔木与春樱',(x,y,0))
        size=h/10
        angle=r.random()*2*pi
        if cherry:
            lane=-17.4-.074*(y-263)
            angle=(0 if x<lane else pi)+.074+.27*sin(angle)
        ob.rotation_euler.z=angle
        width=.67 if j>=len(trees)-2 else r.uniform(.93,1.03)
        if h>16:width*=.63
        if cherry:width*=1.085
        ob.scale=(width*size,width*size,size)
        ob['treeSpecies']=key+1
        yield ob
