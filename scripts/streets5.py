"""USTC East street kit. Geometry in metres on the local projected campus grid.

Direct references for street character: USTC campus panoramas
https://vr.shouxi360.com/index.php?m=content&c=index&a=show&catid=26&id=pNiHHxiHjPg
Jinzhai Road entrance (yellow hatch), Classroom 1 (yellow box and stone stops),
Tianshi/Qinfen (stone path and planted edges), East Library (brick kerb walk,
hydrant and cycles south of the road), School of Physics (painted keep clear).
North lot and dining hall cycle parking: university plans, 10 June 2025,
https://www.ustc.edu.cn/info/1364/23410.htm . Layout based on design drawings,
not an as-built inventory. Fixtures, stall occupancy and dimensions illustrative.
No light sources or lighting changes. Fine parts streamed by grid in the viewer.
"""
from layout import (Mesh,math,cos,sin,pi,atan2,hypot,sh,random,roads,walks,
   footprints,water,camp,fill,polys,streets,area,Point,box,parking,LineString,
   translate,rotate,unary_union,green)
from collections import Counter
from layout import ROOT,json
obstacles=[]
def collider(x,y,t,span,r,h,typ):
    # Rounded line segments for nearby street objects. No estimated colliders
    # for the buildings themselves: the walker indexes their exported faces.
    dx=span*cos(t);dy=span*sin(t)
    obstacles.append([round(n,4) for n in (x-dx,y-dy,x+dx,y+dy,r,h)]+[typ])
warm='#e7b44f'
linen='#e4dfcd'
cap='#b1b1a8'
pale='#d4ccbd'
dark='#383e40'
greenpaint='#405356'
steel='#778484'
chrome='#bdc7c6'
rim='#9ba6ac'
red='#a74336'
rubber='#272d31'
wood='#a56846'
asphalt='#969d9b'
brick='#b99882'
wheat='#c4b7a7'
soil='#89816f'
mark='#f4edda'
slate='#87949a'
def planar(m,x,y,z,w,d,colour,a=0):
    c,s=cos(a),sin(a)
    m.face([(x+u*w*c/2-v*d*s/2,y+u*w*s/2+v*d*c/2,z)
            for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],colour)

def strip(m,p,q,z,width,col):
    x,y=p;u,v=q
    planar(m,(x+u)/2,(y+v)/2,z,hypot(u-x,v-y),width,col,atan2(v-y,u-x))

def local(m,x,y,a,z=0):
    c,s=cos(a),sin(a)
    def p(u,v,w=0):
        return x+u*c-v*s,y+v*c+u*s,z+w
    def b(u,v,w,dx,dy,dz,col):
        m.box(*p(u,v,w),dx,dy,dz,col,a)
    def f(u,v,w,dx,dy,col):
        planar(m,*p(u,v,w),dx,dy,col,a)
    return p,b,f

def junction(m,x,y,a,w,d,level):
    # Stencil yellow crosshatch without extending into the through lane.
    p,b,f=local(m,x,y,a)
    for side in (-1,1):
        f(0,side*d/2,level,w,.095,warm)
        f(side*w/2,0,level,.095,d,warm)
        for k in range(-round(w/3.3)-2,round(w/3.3)+3):
            x0=k*1.97
            q1=max(-w*.5,x0-d*.5);q2=min(w*.5,x0+d*.5)
            if q2-q1<.24:continue
            strip(m,p(q1,side*(q1-x0))[:2],p(q2,side*(q2-x0))[:2],level+.001,.093,warm)

def sidewalks(m,detail):
    # Drainage and raised edges follow the UNION of roads. Internal seams
    # disappear at junctions. No kerbs across sidewalks, driveways or steps.
    special=unary_union([box(-42,-28,52,-9),box(-23,54,18,79),box(-23,194,-3,228),
                         box(-26,165,2,175),area(298738840),area(1135842416),
                         box(56,494,99,512),box(-241,109,-209,142)])
    trim=unary_union([footprints.buffer(.5),water,parking,walks.buffer(.15),special])
    deck=roads.buffer(1.53,quad_segs=3).difference(roads).intersection(camp).difference(trim)
    fill(m,deck,.119,brick)
    edges=roads.buffer(.21,quad_segs=2).difference(roads).intersection(camp).difference(trim)
    fill(m,edges,.145,cap)
    def skirt(poly,height):
        for a in polys(poly):
            for r in [a.exterior,*a.interiors]:
                points=list(r.coords)
                for (x,y),(u,v) in zip(points,points[1:]):
                    if hypot(x-u,y-v)<.02:continue
                    m.face([(x,y,.013),(u,v,.013),(u,v,height),(x,y,height)],'#8c8e89')
    skirt(edges,.145)
    skirt(deck,.119)
    # Smooth granite side bands and stone slab joints on principal streets.
    fill(m,roads.buffer(1.54,quad_segs=2).difference(roads.buffer(1.365,quad_segs=2)).intersection(deck),.123,cap)
    sh.prepare(deck);sh.prepare(edges)
    keepouts=unary_union([rm.buffer(w/2+1.2) for rm,w,k in streets if w>6.25])
    sh.prepare(keepouts)
    for r in polys(sh.orient_polygons(roads)):
        for ring in (r.exterior,*r.interiors):
            pts=list(ring.coords)
            for (x,y),(u,v) in zip(pts,pts[1:]):
                L=hypot(u-x,v-y)
                if L<3.4:continue
                a=atan2(v-y,u-x)
                c=cos(a);s=sin(a)
                major=sh.contains_xy(keepouts,(x+u)/2,(y+v)/2)
                def q(i,off):
                    return (x+c*i+s*off,y+s*i-c*off)
                if major:
                    # Segmented edges and the brick planting strip.
                    N=max(1,round(L/1.44))
                    for k in range(1,N):
                        t=L*k/N
                        if not sh.contains_xy(edges,*q(t,.1)):continue
                        near=detail(*q(t,.1))
                        planar(near,*q(t,.1),.147,.019,.197,soil,a)
                        if k%2==0 and sh.contains_xy(deck,*q(t,1.35)):
                            planar(near,*q(t,.795),.121,.022,1.148,'#a58c7b',a)
                for k in range(9,int(L)-2,32):
                    if not sh.contains_xy(edges,*q(k,.12)):continue
                    dx,dy=q(k,-.203)
                    near=detail(dx,dy)
                    p,b,f=local(near,dx,dy,a)
                    f(0,0,.094,.74,.349,'#7a8080')
                    f(0,0,.096,.674,.297,dark)
                    for j in range(-4,5):f(.071*j,0,.099,.024,.304,'#767e7f')
    # Playable pavement at the cherry avenue. Photo 8 shows street granite,
    # staggered stones and a short line of vehicle stops facing the first hall.
    a=.074
    p,b,f=local(m,-17.37,263.35,a)
    f(0,66.3,.12,7.87,126.7,'#bdb6a7')
    b(0,66.3,.058,7.87,126.7,.116,'#bdb6a7')
    for side in (-1,1):
        f(side*3.68,66.3,.125,.37,126.72,'#918f87')
        f(side*1.78,66.3,.123,.048,126.7,soil)
        f(side*3.456,66.3,.124,.042,126.7,linen)
    for k in range(84):
        f(0,3.6+1.49*k,.123,7.04,.016,'#9e9d95')
    for u in (-3.45,-1.73,0,1.73,3.45):
        # Keep the primary north-south centreline free.
        if u==0:continue
        X,Y=p(u,4.87)[:2]
        m.cyl(X,Y,.201,.272,.161,'#aba89a',10)
        m.ell(X,Y,.477,.292,.292,.288,'#bbb7ac',12,6)
    m.box(-16.77,255.06,.049,20.22,10.29,.121,asphalt,.073)
    m.box(6.30,-20.87,.05,19.52,4.21,.12,pale,.065)
    junction(m,-16.77,256.06,.073,11.02,5.25,.138)
    junction(m,6.30,-20.87,.065,17.31,3.31,.126)
    junction(m,29.91,-351.98,.073,13.03,6.01,.167)
    # Faint amber curb lines and transverse joints in the two broad forecourts.
    for x,y,a,w,d in [(115.47,-61.14,.06,19.89,37.1),(22.83,-15.29,.064,21.69,10.75),
                    (-12.57,-17.03,.064,17.31,8.24)]:
        p,b,f=local(m,x,y,a)
        deck_z=.149 if x>80 else .108
        for i in range(-int(d/3.6),int(d/3.6)+1):f(0,i*1.8,deck_z,w,.014,'#bcb29f')
        for i in range(-int(w/3.6),int(w/3.6)+1):f(i*1.8,0,deck_z,.014,d,'#bcb29f')
    # West gate per scene 2, soft cones mark the no-stopping area.
    for s in [-1,1]:
        junction(m,-218.5,126.93+6.23*s,.028,5.5,3.36,.117)
        for k in range(4):
            x=-220.41+k*1.27;y=127+s*4.47
            m.box(x,y,.114,.335,.335,.054,dark)
            m.cyl(x,y,.393,.139,.531,'#d24737',9,.031)
            m.cyl(x,y,.407,.093,.083,mark,9,.074)
            m.cyl(x,y,.54,.067,.045,mark,9,.057)

def lamps(m,detail):
    # Local +Y points into the road. Low forged pedestrian luminaires line
    # the cherry walk. Taller LED luminaires are set behind the road edge.
    # Cherry Avenue has its own broad granite apron in version 6.
    cherry_walk=LineString([(-17.4,263),(-27.95,405.5)]).buffer(8.44)
    from worksite5 import safe
    forbidden=unary_union([safe,cherry_walk,roads.buffer(.18),footprints.buffer(2.7),water.buffer(.5),walks.buffer(.34),
                           box(-214,112,-187,141),box(-39,400,-18,432),box(70,476,92,510),
                           box(61,98,83,118),box(-30,240,-3,264),box(88,-71,143,-48),
                           box(96,-12,128,10),box(-13,-56,21,-14),box(-76,-316,-37,-296),
                           box(114,78,138,92),box(61,140,88,167),box(-275,-45,-241,-28)])
    sh.prepare(forbidden)
    seen=[]
    def okay(x,y):
        return (camp.contains(Point(x,y)) and not sh.contains_xy(forbidden,x,y)
                and all((x-i)**2+(y-j)**2>11**2 for i,j in seen))
    def post(x,y,t,small=False):
        seen.append((x,y))
        collider(x,y,t,0,.105,3.6,'lamp')
        n=detail(x,y)
        p,b,f=local(n,x,y,t)
        c=greenpaint if small else '#536068'
        m.cyl(x,y,1.657 if small else 3.06,.084,3.11 if small else 5.91,c,8,.055)
        m.cyl(x,y,.36,.157,.51,c,8,.117)
        n.cyl(x,y,.171,.194,.104,dark,8)
        n.cyl(x,y,.651,.121,.087,rim,8)
        if small:
            m.cyl(x,y,3.328,.108,.283,greenpaint,8,.184)
            m.cyl(x,y,3.693,.173,.49,'#e7dec1',8,.237)
            m.cyl(x,y,3.997,.295,.181,greenpaint,8,.094)
            n.cyl(x,y,4.113,.044,.142,greenpaint,6)
            for k in range(4):
                a=t+k*pi/2
                n.beam((x+.18*cos(a),y+.18*sin(a),3.46),(x+.241*cos(a),y+.241*sin(a),3.941),.014,c,4)
        else:
            m.beam(p(0,0,5.15),p(0,1.16,5.986),.057,c,7)
            m.beam(p(0,0,5.97),p(0,1.69,5.97),.064,c,7)
            m.box(*p(0,1.681,5.96),.347,.78,.137,c,t)
            b(0,1.681,5.877,.284,.623,.051,'#ece7d5')
            for k in range(3):b(0,1.421+k*.2,5.843,.239,.016,.014,cap)
            n.cyl(x,y,5.205,.095,.094,dark,6)
        return n,p
    for line,w,i in streets:
        if line.length<19:continue
        t0=7+int(i%12)
        for j,d in enumerate(range(t0,int(line.length)-4,37 if w>6.25 else 53)):
            q=line.interpolate(d);v=line.interpolate(d+1)
            a=atan2(v.y-q.y,v.x-q.x)
            for side in (1,-1):
                t=a+(pi if (j+side//2)%2 else 0)
                x=q.x+(w*.5+.78)*sin(t);y=q.y-(w*.5+.78)*cos(t)
                if not okay(x,y):continue
                small=-37<x<-10 and 261<y<400
                n,p=post(x,y,t,small)
                if j%3==1 or small:
                    X,Y=p(2.79,-.414,0)[:2]
                    if not sh.contains_xy(forbidden,X,Y) and not (-20<X<-12 and 315<Y<326):bench(n,X,Y,t)
                if j%4==0 and w>=6.3:
                    X,Y=p(-1.11,-.33,0)[:2]
                    if not sh.contains_xy(forbidden,X,Y):binset(n,X,Y,t)
                break
    for x,y,a in [(-12.6,271,.07),(-34.9,385,3.2),(-31,341,3.2),(-29,312,3.2),(-25,289,3.2),(10,-53,.06),(55.6,-41,.06)]:
        if okay(x,y):post(x,y,a,True)
    for x,y in [(63.1,-19.7),(33.2,-34.4),(-37,249),(84,24),(164,-143),(-103,142),(-51.1,-188)]:
        if roads.contains(Point(x,y)):continue
        n=detail(x,y)
        n.cyl(x,y,.213,.167,.31,dark,10)
        n.cyl(x,y,.612,.113,.514,red,10)
        n.cyl(x,y,.87,.146,.09,red,10)
        n.ell(x,y,.937,.116,.116,.106,red,10,3)
        n.beam((x-.228,y,.68),(x+.228,y,.68),.071,red,8)
        for side in (-1,1):n.beam((x+.213*side,y,.68),(x+.257*side,y,.68),.094,chrome,8)
    return len(seen)

def bench(m,x,y,t):
    collider(x,y,t,.68,.258,.87,'bench')
    p,b,f=local(m,x,y,t)
    for j in range(5):
        b(0,-.227+j*.112,.584,1.85,.091,.063,(wood,'#b67c55')[j%2])
    for j in range(3):
        b(0,-.267-.037*j,.795+j*.139,1.87,.054,.115,(wood,'#b0724c')[j%2])
    for s in (-1,1):
        a=s*.672
        b(a,0,.518,.082,.564,.081,dark)
        for u in (-.17,.17):b(a,u,.316,.09,.09,.43,greenpaint)
        b(a,0,.16,.147,.5,.071,dark)
        m.beam(p(a,-.215,.517),p(a,-.401,1.071),.045,greenpaint,5)
        m.beam(p(a,-.297,.794),p(a,.148,.794),.033,greenpaint,5)
        m.beam(p(a,.148,.794),p(a,.198,.608),.033,greenpaint,5)
        for j in (-.112,.112):
            u,v,_=p(a,j)
            m.cyl(u,v,.619,.016,.006,chrome,6)
def binset(m,x,y,t):
    collider(x,y,t,.28,.226,1.19,'bin')
    p,b,f=local(m,x,y,t)
    b(0,0,.171,1.018,.47,.124,dark)
    b(0,0,1.16,1.064,.537,.104,greenpaint)
    for a in (-.472,0,.472):b(a,0,.696,.05,.405,.943,greenpaint)
    for side in (-1,1):
        u=.237*side
        b(u,0,.543,.394,.393,.662,'#667578')
        b(u,0,.887,.409,.411,.045,dark)
        b(u,.21,.67,.24,.02,.159,'#568884' if side==1 else '#748ca1')
        for k in (-1,0,1):b(u,.225,.675+k*.037,.122,.009,.013,linen)

def bicycle(m,x,y,a,colour,basket=True):
    collider(x,y,a,.705,.183,1.21,'cycle')
    # Bicycle axis +X. Hoops use a hollow 3-sided cross section with slim
    # rim and crossed wire spokes. Major connections are scaled to 26" tyres.
    p,b,f=local(m,x,y,a,.137)
    def tube(a,b,r=.017,col=dark):
        pa=p(*a);pb=p(*b)
        # Open four-sided links. Ends buried in frame joints.
        from meshlib import unit,cross,sub
        u=unit(sub(pb,pa))
        v=unit(cross(u,(0,1,0) if abs(u[1])<.92 else (0,0,1)))
        w=cross(u,v)
        ring=[tuple(point[k]+r*(v[k]*dv+w[k]*dw) for k in range(3))
            for point in (pa,pb) for dv,dw in ((1,0),(0,1),(-1,0),(0,-1))]
        m.add(ring,[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)],col)
    n=24
    for wheel in (-.535,.535):
        def rimpt(k,t,r):
            phi=2*pi*k/n
            return p(wheel+r*cos(phi),t,.333+r*sin(phi))
        def hoop(p1,p2,col):
            m.add([rimpt(k,*r) for r in [p1,p2] for k in range(n)],
                [(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],col)
        hoop((-.023,.297),(0,.334),rubber)
        hoop((0,.334),(.023,.297),rubber)
        hoop((.023,.297),(-.023,.297),chrome)
        for k in range(n//2):
            m.face([rimpt(k-.04,0,.304),rimpt(k+.04,0,.304),
                    rimpt(k+n*.5-.04,0,.304),rimpt(k+n*.5+.04,0,.304)],rim)
        tube((wheel,-.069,.333),(wheel,.069,.333),.038,dark)
        stripcol=warm if colour!='#d6993e' else linen
        m.face([rimpt(k,0,r) for k,r in [(0,.128),(0,.228),(.49,.228),(.49,.128)]],stripcol)
        # Separate mud guards cover the top of both wheels, leaving tyres clear.
        lo,hi=(3,10) if wheel<0 else (3,8)
        m.add([rimpt(k,j,.363) for j in (-.034,.034) for k in range(lo,hi+1)],
              [(k,k+1,k+hi-lo+2,k+hi-lo+1) for k in range(hi-lo)],colour)
    crank=(-.078,0,.298);seat=(-.254,0,.862);neck=(.382,0,.864)
    for j in (-.043,.043):
        tube((-.535,j,.333),(-.092,j,.298),.016,colour)
        tube((-.535,j,.333),(-.224,j,.716),.018,colour)
        tube((.535,j,.333),(.418,j,.701),.023,colour)
    tube(crank,seat,.027,colour)
    tube((-.115,0,.417),(.411,0,.709),.038,colour)
    tube((-.157,0,.531),neck,.023,colour)
    tube((.418,0,.691),neck,.037,colour)
    tube((-.25,0,.842),(-.273,0,.961),.018,chrome)
    b(-.279,0,.948,.219,.161,.058,rubber)
    b(-.148,0,.95,.132,.088,.043,rubber)
    tube(neck,(.362,0,1.044),.019,chrome)
    tube((.362,-.263,1.044),(.362,.263,1.044),.018,chrome)
    for sign in (-1,1):
        tube((.362,sign*.263,1.044),(.263,sign*.287,1.071),.023,rubber)
        tube((-.077,sign*.058,.298),(-.077+.113*sign,.074*sign,.298+sign*.078),.017,steel)
        b(-.077+.113*sign,.118*sign,.298+sign*.078,.081,.11,.028,dark)
    tube((-.535,-.051,.348),(-.073,-.051,.327),.031,dark)
    tube((-.535,-.053,.304),(-.073,-.056,.242),.012,steel)
    tube((-.184,.021,.272),(-.301,.201,.002),.012,dark)
    tube((-.078,-.074,.298),(-.078,.072,.298),.079,steel)
    if basket:
        for z,dx,dy in [(.799,.201,.267),(1.027,.281,.348)]:
            for s in (-1,1):
                tube((.57-dx*.5,s*dy*.5,z),(.57+dx*.5,s*dy*.5,z),.011,dark)
                tube((.57+s*dx*.5,-dy*.5,z),(.57+s*dx*.5,dy*.5,z),.011,dark)
                if z<.98:
                    for j in (-.5,0,.5):
                        tube((.57+j*.201,s*.134,z),(.57+j*.281,s*.174,1.027),.009,steel)
                    tube((.57+s*.101,0,z),(.57+s*.14,0,1.027),.009,steel)
        b(.57,0,.802,.217,.268,.017,dark)
    else:
        tube((-.537,0,.355),(-.611,0,.748),.013,steel)
        b(-.504,0,.751,.419,.151,.027,steel)
        b(-.721,0,.747,.027,.141,.067,red)

def car(m,near,x,y,a,colour,variant=0,ground=.059):
    # Smoothly bevelled saloon and compact estate shell. Body, glass, roof,
    # tyre walls and hubs remain visible in the overview. Fine trim is tiled.
    p,b,f=local(m,x,y,a,ground)
    pp,detail,s=local(near,x,y,a,ground)
    length=2.23 if variant!=1 else 2.09
    collider(x,y,a+pi/2,length-.763,.891,1.55,'car')
    top=[1.408,1.497,1.583][variant]
    def ring(w,front,rear,z,bevel):
        return [p(i,j,z) for i,j in [(-w+bevel,-front),(w-bevel,-front),(w,-front+bevel),
            (w,rear-bevel),(w-bevel,rear),(-w+bevel,rear),(-w,rear-bevel),(-w,-front+bevel)]]
    def pair(first,second,col):
        m.add(first+second,[(j,(j+1)%8,8+(j+1)%8,8+j) for j in range(8)],col)
    belt=.861 if variant!=2 else .966
    rings=[ring(.807,length-.11,length-.129,.179,.175),
           ring(.905,length-.013,length-.023,.379,.147),
           ring(.918,length,length,.697,.145),
           ring(.902,length-.223,length-.191,belt,.189)]
    for j in range(3):pair(rings[j],rings[j+1],dark if j==0 else colour)
    m.face(rings[-1],colour)
    m.face(rings[0][::-1],dark)
    cabin=(1.587 if variant==0 else length-.241)
    lower=ring(.854,1.301,cabin,belt-.006,.085)
    upper=ring(.723,.61,cabin-(.674 if variant==0 else .274),top-.053,.136)
    pair(lower,upper,'#354954')
    roof=ring(.66,.543,cabin-(.74 if variant==0 else .341),top,.164)
    pair(upper,roof,colour)
    m.face(roof,colour)
    for j in [2,3,6,7]:near.beam(lower[j],upper[j],.049,colour,4)
    # Column and mirror brackets.
    for sign in (-1,1):
        near.beam(p(.85*sign,.087,belt),p(.724*sign,.087,top-.052),.058,dark,4)
        detail(.955*sign,-.838,belt+.084,.239,.132,.101,colour)
        detail(.99*sign,-.764,belt+.084,.139,.019,.07,slate)
        for dy in (-.142,.887):
            detail(.917*sign,dy,belt-.095,.025,.173,.038,chrome)
        detail(.917*sign,0,.356,.031,1.992,.047,dark)
        for dy in (-1.339,1.34):
            # Outward cap of each tyre contains a contrasting alloy disc.
            n=16;axis=sign*.952
            def wheel(k,x,r):
                q=2*pi*k/n
                return p(x,dy+r*cos(q),.322+r*sin(q))
            m.add([wheel(k,s,.325) for s in [axis,sign*.721] for k in range(n)],
                  [(k,(k+1)%n,n+(k+1)%n,k+n) for k in range(n)],rubber)
            for x0,r0,col in [(axis,.325,rubber),(axis+.004*sign,.208,rim)]:
                m.face([wheel(k,x0,r0) for k in range(n)],col)
            for k in range(0,n,2):
                near.face([wheel(k,axis+.007*sign,.175),wheel(k+1,axis+.007*sign,.175),
                           wheel(k+.5,axis+.007*sign,.069)],'#4f595f')
            near.face([wheel(k,axis+.011*sign,.052) for k in range(0,n,2)],steel)
            # Arched black fender trim follows the crease of the shell.
            for k in range(n//2):
                near.face([wheel(j,sign*.924,r) for j,r in [(k,.306),(k,.362),
                            (k+1,.362),(k+1,.306)]],dark)
        for d in [-.913,.122,.965]:
            near.face([p(sign*X,d+v,z) for X,v,z in [(.919,-.008,.381),(.919,.008,.381),
                        (.925,.008,.69),(.925,-.008,.69)]],steel)
        # Split mirrors, indicators and reflective door sills.
        near.face([p(sign*.918,u,z) for u,z in [(-.968,.415),(.968,.415),(.968,.435),(-.968,.435)]],rim)
        for end,z,c in [(-1,.694,'#f9ebc3'),(1,.716,'#b63937')]:
            detail(.581*sign,(length-.037)*end,z,.38,.121,.113,c)
            detail(.731*sign,(length+.026)*end,z,.063,.016,.098,'#d59447')
    detail(0,-length,.503,.923,.072,.183,dark)
    for end in (-1,1):
        detail(0,(length+.043)*end,.489,.429,.042,.132,'#376293' if variant!=1 else '#70a998')
        detail(0,(length-.031)*end,.329,1.153,.068,.055,'#51585b')
    detail(0,length,.676,.762,.04,.03,chrome)
    for side in (-1,1):
        for offset in (.437,.5,.563):
            near.face([p(side*.343+du,-length-.038,offset+dz)
                for du,dz in [(-.115,-.007),(.115,-.007),(.115,.007),(-.115,.007)]],rim)
    for side in [-1,1]:
        # Wipers stand off the inclined glass, with separate resting positions.
        near.beam(p(side*.35-.232,-1.229,belt+.067),p(side*.35+.224,-1.21,belt+.083),.014,dark,4)

def northern_parking(m,detail,counter):
    # Four bands of 2.5 x 5.3 m bays, two 6 m aisles. Plan aligned to the
    # approach to the old gate. Retain a gap on the southern and eastern sides.
    rng=random.Random(610)
    a=.224
    p,b,f=local(m,19,455.2,a)
    b(0,0,.033,76.0,34.4,.096,asphalt)
    b(0,0,.113,65.01,.38,.086,cap)
    b(-14.2,-19.9,.039,7.3,6.9,.116,asphalt)
    b(39.98,-8.1,.039,4.1,6.04,.116,asphalt)
    for side in (-1,1):
        f(0,17.15*side,.087,76,.203,cap)
        f(37.92*side,0,.087,.154,34.19,cap)
        for k in range(5):
            x=-24+12*k
            f(x,8.42*side,.088,3.35,.084,linen)
        f(0,5.49*side,.091,65.1,.109,linen)
    for j in range(4):
        v=[-14.14,-2.84,2.84,14.14][j]
        for k in range(26):
            u=(k-12.5)*2.5
            if j==0 and 5<=k<9:continue
            f(u-1.25,v,.089,.093,5.3,linen)
            if k==25 or (j==0 and k==4):f(u+1.25,v,.089,.093,5.3,linen)
            f(u,v+(1 if j in (0,2) else -1)*2.615,.086,2.5,.089,linen)
            counter['north_stalls']+=1
            if rng.random()>.44:continue
            U,V,_=p(u+rng.uniform(-.098,.098),v)
            car(m,detail(U,V),U,V,a+(pi if j in (0,2) else 0),rng.choice(carpaint),rng.randrange(3),.081)
            counter['north_cars']+=1
    for side in (-1,1):
        for j in range(2):
            u,v=side*35.11,2.5+j*2.5
            counter['north_stalls']+=1
            for s in (-1,1):f(u,v+s*1.25,.092,5.28,.067,linen)
            f(u-side*2.63,v,.089,.073,2.5,linen)
    for u in [-27.5,-7.5,14.5,30.]:
        b(u,0,.287,.73,1.14,.423,'#ada999')
        b(u,0,.489,.81,1.23,.143,cap)
        b(u,0,.572,.68,1.1,.079,soil)
        for dy in [-.33,0,.33]:m.ell(*p(u,dy,.787),.408,.412,.354,'#758e4c',8,4)
    assert counter['north_stalls']==104
carpaint=['#e0e2dc','#d3d7d8','#f3f3ea','#627584','#475059','#42627e','#dadcd8','#b35745']

def bikes(m,detail,counter):
    rng=random.Random(204208)
    painted=['#d99d37','#266288','#54727c','#799286','#b9544a','#22495d','#bac1ba','#374347']
    # West half of the dining-hall setback, two banks east of the existing
    # fire lane, and the narrow strip along Tianshi Road north of its bend.
    for x,y,a,n,number in [
        (100.26,46.6,.076,52,11),(100.68,40.79,.076,51,10),
        (90.76,34.79,.076,29,6),(138.82,44.39,1.647,17,5),
        (146.38,45,1.647,17,5),(154.43,45.59,1.647,17,5),
        (78.49,61.7,1.643,11,3),(77.51,73.32,1.643,11,4),
        
        (-11.86,-35.75,.067,16,5),(-24.14,-36.57,.067,16,5),
        (44.36,258.5,.074,12,4),(95.76,-4.79,.07,9,4),
        (135.76,-33.09,.06,13,4)]:
        if not n:continue
        span=n*.651
        p,b,f=local(m,x,y,a)
        b(0,0,.059,span+.39,2.44,.138,'#aaa89e')
        for s in (-1,1):f(0,s*1.095,.132,span+.08,.061,linen)
        for k in range(n+1):f((k-n/2)*.651,0,.131,.036,2.19,linen)
        nmesh=detail(x,y)
        # Intermittent steel racks can serve both adjacent bays.
        for k in range(0,n+1,4):
            u=(k-.5*n)*.651
            for v in (-.32,.41):
                nmesh.beam(p(u,v,.13),p(u,v,.77),.031,steel,6)
                b0=p(u,v,.158)
                nmesh.cyl(*b0,.067,.042,greenpaint,6)
            nmesh.beam(p(u,-.32,.765),p(u,.41,.765),.032,steel,6)
        chosen=rng.sample(range(n),number)
        for k in chosen:
            X,Y,_=p((k+.5-n/2)*.651,rng.uniform(-.09,.09))
            bicycle(nmesh,X,Y,a+(pi*.5 if k%3 else -pi*.5)+rng.uniform(-.07,.07),rng.choice(painted),rng.random()<.51)
            counter['cycles']+=1
        counter['cycle_stalls']+=n
    # Separated walkways and green beds north of dining hall.
    p,b,f=local(m,101.2,42.97,.076)
    b(0,.43,.046,35.03,8.98,.122,pale)
    for s in (-1,1):
        u=s*17.91
        b(u,0,.146,.298,9.817,.197,cap)
        for i in range(3):
            m.ell(*p(u,-3.18+3.18*i,.518),.704,1.27,.487,'#74894c',8,4)
    p,b,f=local(m,146.38,45,.076)
    b(0,0,.046,22.11,12.308,.126,pale)
    for u in (-11.34,11.34):
        b(u,0,.149,.313,12.56,.222,cap)
        for i in range(4):
            m.ell(*p(u,-4.68+3.06*i,.49),.65,1.28,.43,'#638456',8,4)

def build(item,existing_cars):
    obstacles.clear()
    m=item('Street','道路与街具','05 · 校园设施')
    tiles={}
    counter=Counter()
    def detail(x,y):
        i,j=math.floor((x+415)/119),math.floor((y+521)/119)
        key=(i,j)
        if key not in tiles:
            tile=item('Detail',f'街景·{i:02}·{j:02}','07 · 近景细节')
            tile.meta={'detail_tile':'street','visibility_m':165}
            tiles[key]=tile
        return tiles[key]
    def score():
        return sum(sum(len(f)-2 for f in v.f) for v in [m,*tiles.values()])
    prev=0
    for label,op in [('curb',lambda:sidewalks(m,detail)),('lights',lambda:lamps(m,detail)),
            ('cars',lambda:existing_cars(m,detail)),('lot',lambda:northern_parking(m,detail,counter)),
            ('bike',lambda:bikes(m,detail,counter))]:
        n=op()
        if n:counter[label]=n
        count=score()
        counter[label+'_tris']=count-prev;prev=count
    counter['tiles']=len(tiles)
    counter['all_tris']=prev
    (ROOT/'output/street-collision.json').write_text(json.dumps(obstacles,separators=(',',':')),encoding='utf8')
    print('Street geometry',dict(counter),flush=True)
    return dict(counter)
