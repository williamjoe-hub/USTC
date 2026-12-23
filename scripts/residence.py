"""East campus housing, service and reception buildings. Dimensions in metres.
The survey log in references/residence.json distinguishes visible roof forms
from inferred facade details. The module does not sample imagery at run time.
"""
import re
from math import sin,cos,pi,hypot,atan2
from shapely.affinity import rotate,translate
from shapely.geometry import box as rect
from shapely.geometry.polygon import orient
from layout import buildings
from facade5 import frame as jamb,condenser
IDS={i for i,v in buildings.items() if re.search('公寓|家属|学生服务|退休|专家|浴室|国际学院',v['name'])}
cream='#e1dccf'
dark='#474949'
glass=['#49616d','#3e525e','#596f76','#708288']
old={7,8,9,15,16,17,18}
red={78,79,80}
gables={12,13,14,19,20,21}
expert={298741849,298741850}
solar={320:4,321:3,322:2,323:2,364:2,366:2,367:2,221:2,229:2}

def params(i,v):
    n=int((re.findall('[0-9]+',v['name']) or ['0'])[0])
    f=(2 if n in old else 5 if n in (24,34,68,76,77) else 6 if n in red else v['f'])
    return n,f

def hip(m,x,y,w,d,z,h,col,edge=cream):
    m.box(x,y,z,w,d,.26,edge)
    z+=.13
    corners=[(x+u*w/2,y+v*d/2,z) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    a,b=(max(0,w-d)*.5,max(0,d-w)*.5)
    rr=[(x-a,y-b,z+h),(x+a,y+b,z+h)]
    links=(0,1,1,0) if a else (0,0,1,1)
    for k,j in enumerate(links):
        t=(k+1)%4
        p,q=rr[j],rr[links[t]]
        m.face([corners[k],corners[t],q]+([p] if p!=q else []),col)
        m.beam(corners[k],p,.085,edge,5)
    m.beam(*rr,.12,edge,6)

def walls(poly):
    pts=list(orient(poly,1).exterior.coords)
    for (x,y),(xx,yy) in zip(pts,pts[1:]):
        L=hypot(xx-x,yy-y)
        if L<.1: continue
        c,s=(xx-x)/L,(yy-y)/L
        def pt(u,v,z):return (x+u*c+v*s,y+u*s-v*c,z)
        yield L,c,s,pt

def reception(m):
    # View 1L. South terrace, stepped roofs and high central stair.
    m.a=.051
    for x,y,w,d,f in [(-31,4.6,13,19,3),(-14.3,4.9,20.4,19.5,4),(.5,7,9.2,16.8,5),(16.95,10,23.7,15.9,4),(-3.6,-7.9,17.7,6.5,2),(-6.2,-16.15,14,10.75,2)]:
        h=f*3.48+.28
        m.box(x,y,h/2,w,d,h,'#b37652' if f>2 else '#896147')
        m.box(x,y,.42,w+.13,d+.13,.84,'#877262')
        for L,c,s,P in walls(rect(x-w/2,y-d/2,x+w/2,y+d/2)):
            a=atan2(s,c)
            bays=round(L/3.35) if f!=5 else 2 if abs(c)>.8 else 4
            step=(L-.74)/bays
            for j in range(bays):
                u=.37+(j+.5)*step
                m.box(*P(u-step/2,.14,h/2),.29,.3,h,'#dcaa71',a)
                balcony=(x<0 and c>.9 and f>2 and j%3==1)
                for k in range(f):
                    z=k*3.48+2.06
                    m.box(*P(u,.09,z),step*(.87 if balcony or f<=2 else .63),.19,2.37 if balcony else 1.86,'#594135',a)
                    m.box(*P(u,.20,z),step*(.81 if balcony or f<=2 else .57),.055,2.10 if balcony else 1.65,'#3e4b4e',a)
                    if balcony:
                        m.box(*P(u,.63,z-1.17),step,1.4,.24,'#ebc898',a)
                        m.box(*P(u,1.21,z-.76),step,.21,.87,'#dba976',a)
            if f!=5:m.box(*P(L-.37,.1,h/2),.29,.3,h,'#d9aa72',a)
        if f==2 and y>-10:
            m.box(x,y,h,w+.18,d+.18,.22,cream)
            for sign in (-1,1):m.box(x+sign*w/2,y,h+.4,.22,d,.84,cream)
        else:hip(m,x,y,w+1.08,d+1.08,h,min(w,d)*.112,'#555457','#d6bf91')
    m.box(-37.7,5,3.28,4.15,7.9,.4,'#d9c6a8')
    for k in (-1,1):m.box(-39.35,5+k*3.42,1.65,.51,.51,3.3,'#9b6950')
    return m.a

def office(m,p,i,f):
    intl=i==270334649
    bath=i==271958264
    ret=i==1135360046
    h=(3.85 if intl else 3.53)*f+.25
    q=list(p.exterior.coords)
    m.poly(q,0,h,'#b97158' if intl else '#d8c9ad' if ret else '#dedcd1')
    m.poly(q,h,.28,'#676765')
    if intl:
        m.poly(list(p.buffer(-.92,join_style=2).exterior.coords),h+.28,.09,'#9c9d98')
        m.box(0,1,h+.6,15,9,.73,'#bbb49f')
        m.box(0,1,h+1,14.5,8.5,.13,'#888377')
    for L,c,s,P in walls(p):
        a=atan2(s,c)
        def b(u,v,z,w,d,t,col):m.box(*P(u,v,z),w,d,t,col,a)
        b(L/2,0,h+.38,L+.22,.38,.48,'#40474b' if intl else cream)
        if intl:
            b(L/2,.37,(h+4)/2,L+1.54,.81,h-4,'#253239')
            b(L/2,.39,4,L+1.6,.89,.55,'#222c33')
            bays=round(L/1.69)
            for j in range(bays):
                u=L/bays*(j+.5)
                for k in range(6):
                    t=(h-4.2)/6
                    b(u,.816,4.24+(k+.5)*t,L/bays-.076,.073,t-.073,['#3a5363','#364e5d','#4f6b7a','#334550'][(k+j//3)%4])
                    if k%2==0 and j%3==1:
                        b(u,.87,4.48+k*t,L/bays-.1,.11,.51,'#253942')
                        b(u,.97,4.27+k*t,L/bays-.11,.28,.08,dark)
        elif L>3:
            bays=round(L/3.15)
            for k in range(f):
                z=3.53*k+(2.6 if bath else 2.03)
                if not bath:b(L/2,.08,k*3.53+.2,L,.2,.38,'#a89277' if ret else '#bcb6a7')
                for j in range(bays):
                    u=L/bays*(j+.5)
                    b(u,.055,z,L/bays*.67,.12,.8 if bath else 1.94,'#91a7a5' if bath else glass[(j+k)%3])
                    b(u,.16,z,L/bays*.035,.12,.81 if bath else 1.98,cream)
        if c>.9 and L>10:
            U=L*(.46 if intl else .5)
            w=7.3 if intl else 3.2
            # Keep a flat top landing at the threshold. Each riser ends
            # closer to the wall than the one before it, facing the street.
            count=7 if intl else 3
            floor=.146*count
            head=3.57 if intl else 3.07
            b(U,.17,(floor+head)/2,w,.42,head-floor,'#273f46')
            for side in (-1,1):
                b(U+side*(w/2+.23),.46,1.86,.47,.93,3.72,cream)
                b(U+side*.145,.483,floor+1.12,.051,.076,.81,'#c7c8bf')
                b(U+side*(w*.43),.405,(floor+head)/2,.064,.087,head-floor,cream)
            b(U,.42,(floor+head)/2,.12,.12,head-floor,cream)
            b(U,.409,floor+1.07,w,.041,.088,'#4d7181')
            if not intl:b(U,1.11,3.2,w+1.73,2.52,.25,'#90785f')
            for j in range(count):
                reach=1.77+(count-j-1)*.331
                z=(j+1)*.146
                b(U,reach/2,z/2,w+2.36,reach,z,'#b9b9b2')
                b(U,reach-.036,z-.017,w+2.37,.079,.035,'#dcd8c7')
                b(U,reach-.13,z,w+2.34,.023,.004,'#887e71')
            if ret:
                for k in range(10):b(U+2.93+.41*k,1.53,.22-.021*k,.43,1.53,.44-.042*k,'#c1bba8')
    return m.a

def construct(m,i,v):
    if i==270537516:return reception(m)
    n,f=params(i,v)
    p=translate(v['poly'],-v['x'],-v['y'])
    axis=list(p.minimum_rotated_rectangle.exterior.coords)
    L,dx,dy=max((hypot(a-x,b-y),a-x,b-y) for (x,y),(a,b) in zip(axis,axis[1:]))
    m.a=(atan2(dy,dx)+pi/2)%pi-pi/2
    if abs(m.a)>1:m.a+=(-1 if m.a>0 else 1)*pi/2
    p=rotate(p,-m.a,origin=(0,0),use_radians=True)
    if i in (270334649,270334648,271958264,1135360046):return office(m,p,i,f)
    ex=i in expert
    dorm=n>=200
    western=n in (320,321,322,323)
    X,Y,R,T=p.bounds
    w,d=R-X,T-Y
    zstep=3.18 if ex else 3.09 if dorm else 2.96
    H=f*zstep+.31
    shade='#ad674f' if ex else '#dfdbce' if dorm else '#dfd1b5' if n in old else ['#d2c5b0','#d5c4b9','#c9c1b2','#d8d3c8'][n%4]
    q=list(p.exterior.coords)
    m.poly(q,0,H,shade)
    m.poly(q,H,.24,'#c5c5bd' if n in (322,323,221) else '#666868' if n in (35,37,42,43) else '#736e69')
    for L,c,s,P in walls(p):
        a=atan2(s,c)
        def b(u,v,z,w,d,t,col):m.box(*P(u,v,z),w,d,t,col,a)
        def pane(u,v,z,w,h,col):
            m.face([P(u+du*w/2,v,z+dz*h/2) for du,dz in ((-1,-1),(1,-1),(1,1),(-1,1))],col)
        b(L/2,.01,H+.25,L+.17,.24,.54,'#9a594b' if western else '#91a5ab' if n in (35,37) else cream)
        if L<4:continue
        b(L/2,.022,.37,L,.1,.76,'#9c9285')
        if abs(c)<.64:
            if L>=8 and n not in old:
                for k in range(f):
                    pane(L*.49,.095,k*zstep+1.89,.84,1.49,glass[1])
                    jamb(m,P,L*.49,k*zstep+1.89,.84,1.49,.095,'#b8b9ac',.118,.043,k==0)
                    pane(L*.49,.122,k*zstep+2.13,.84,.055,dark)
                if ex or western:b(L*.44,.1,H/2,.55,.28,H,cream)
            continue
        count=max(1,round((L-.73)/(3.78 if dorm else 3.27)))
        span=(L-.73)/count
        continuous=western or ex and L>10
        if continuous:
            for j in range(0,count+1,2):
                b(.365+j*span,.36,H/2,.27,.75,H,cream)
        for k in range(f):
            z=k*zstep+.31
            if continuous:
                pane(L/2,.099,z+1.64,L-.68,2.51,'#364451')
                b(L/2,.436,z+.06,L,.96,.2,cream)
                b(L/2,.82,z+.48,L-.36,.14,.73,'#d4d3c3' if western else '#995746')
                b(L/2,.82,z+1.04,L-.36,.094,.075,'#424747')
            for j in range(count):
                u=.365+(j+.5)*span
                tint=glass[(n+9*j+5*k+j*k)%4]
                if continuous:
                    if western:
                        for dx in (-.36,0,.36):
                            pane(u+span*dx,.888,z+.923,.042,.231,'#495350')
                        pane(u,.144,z+2.147,span*.79,.06,cream)
                        b(u,.232,z+2.727,span*.803,.418,.076,cream)
                    pane(u,.131,z+1.62,span*.81,2.22,tint)
                    if k<=1:jamb(m,P,u,z+1.62,span*.81,2.22,.131,cream,.089,.042)
                    if k<=2 and (j%2==0 or j==count-1):
                        b(u-.46*span,.805,z+.918,.065,.102,.255,dark)
                    if k<3 and j%4==1:
                        for s0 in (-1,1):
                            pane(u+s0*span*.267,.139,z+1.819,.253*span,1.78,['#beaa95','#90989c','#d4c3a5'][(j+k+n)%3])
                    pane(u,.138,z+1.62,.095,2.22,cream)
                    if ex:
                        for g in range(-3,4):pane(u+g*span/7,.829,z+.918,.055,.31,dark)
                elif c>0 and n not in old and (dorm or j%4 in (1,2)):
                    width=span-.18
                    b(u,.47,z+.49,width,1.01,.98,'#bd7960' if n in red else '#b1a498' if not dorm else '#c3bcb3')
                    if dorm:
                        pane(u,.108,z+1.65,span*.84,2.39,tint)
                        if k<=1:jamb(m,P,u,z+1.65,span*.84,2.39,.108,cream,.116,.061)
                        if j%2==0:b(u-width*.5,.483,z+1.914,.095,.917,1.925,cream)
                        b(u,.46,z+zstep-.06,span,1.08,.14,cream)
                        pane(u,1.01,z+1.13,width,.085,dark)
                        for dx in (-.42,-.21,0,.21,.42):
                            pane(u+dx*width,1.018,z+1.061,.044,.229,dark)
                        for dx in (-.23,.23):pane(u+dx*span,.149,z+1.63,.072,2.34,cream)
                        pane(u,.147,z+2.15,width,.063,cream)
                    else:
                        b(u,.45,z+1.79,width,.94,1.66,tint)
                        pane(u,.94,z+1.77,.08,1.69,cream)
                        pane(u,.953,z+2.167,width,.052,cream)
                        if k==0:jamb(m,P,u,z+1.79,width,1.66,.92,cream,.082,.035)
                        b(u,.48,z+2.64,width+.13,1.11,.14,cream)
                else:
                    pane(u,.083,z+1.69,span*.67,1.66,tint)
                    if k==0 or dorm and k<=2:
                        jamb(m,P,u,z+1.69,span*.67,1.66,.083,cream,.104,.061,k==0)
                    pane(u,.089,z+1.69,.086,1.68,cream)
                    pane(u,.093,z+2.11,span*.67,.07,cream)
                    if not dorm and n not in old and (k+j)%4==0:
                        b(u+.46,.21,z+.59,.88,.41,.52,'#ddd9ce')
                        if k==0:condenser(m,P,u+.46,z+.59)
                        else:pane(u+.31,.425,z+.59,.42,.35,'#8d928c')
        if L>9 and (dorm or ex):
            for offset in (.37,L-.37):
                step=.995 if continuous or c>0 else .22
                m.beam(P(offset,step,.21),P(offset,step,H+.31),.072,'#b3b3a7',8)
                m.beam(P(offset,step,.21),P(offset,step+.24,.118),.079,'#878b82',8)
                for k in range(f):
                    b(offset,step,.84+k*zstep,.181,.173,.077,'#807d70')
                    b(offset,step*.5,.84+k*zstep,.1,step,.059,'#87847b')
        if c<0 and L>6:
            units=1 if dorm or ex else max(1,round(L/17))
            for j in range(units):
                u=(j+.5)*L/units
                if not (ex or western):
                    b(u,.25,H/2,2.12,.53,H,'#b5a594' if not dorm else '#cdc5b7')
                    for k in range(1,f):pane(u,.525,zstep*k,1.33,1.83,glass[1])
                b(u,.60,1.37,1.95,1.25,2.76,'#444744')
                b(u,1,2.81,2.67,2.27,.18,cream)
                from closeup import handles
                for dx in (-.46,.46):
                    pane(u+dx,1.231,1.526,.816,1.698,'#425960')
                    pane(u+dx,1.238,1.922,.814,.049,cream)
                    pane(u+dx,1.236,.417,.818,.357,'#646960')
                b(u,1.253,1.347,.069,.064,2.63,'#91978d')
                b(u,1.257,2.401,1.85,.071,.063,'#91978d')
                handles(b,u,1.264,.136)
                b(u,1.702,.048,2.38,1.169,.217,'#aeaba4')
                for dx in (-.973,.973):b(u+dx,1.222,1.311,.095,.147,2.67,cream)
                b(u,1.727,2.695,.64,.241,.073,'#ffefd3')
                b(u,2.133,2.844,2.714,.044,.079,'#97948b')
                for dx in (-1.13,1.13):
                    m.beam(P(u+dx,1.15,2.152),P(u+dx,1.973,2.755),.034,dark,6)
    cx,cy=(X+R)/2,(Y+T)/2
    if ex:
        for s in (-1,1):
            hip(m,cx+s*w*.246,cy-.81,w*.487,d-2.05,H+.61,1.66,'#686971','#beb9ae')
        for L,c,s,P in walls(p):
            if c<-.99 and 6<L<10:
                m.box(*P(L/2,-1.3,H+.32),L,2.63,.72,'#857e76',atan2(s,c))
                m.box(*P(L/2,-1.3,H+.73),L+.14,2.77,.14,cream,atan2(s,c))
    elif n in gables:
        # Both campus panorama viewpoints show projecting dormer windows on
        # the pitched upper storey of the two parallel bands of faculty flats.
        ht=H+.38; peak=ht+2.19
        for side in [-1,1]:
            x=cx+side*w*.5
            end=cy+side*(d*.5+.35)
            m.face([(x,Y,ht),(x,T,ht),(x,cy,peak)],cream)
            m.face([(X-.21,end,ht),(R+.21,end,ht),(R+.21,cy,peak),(X-.21,cy,peak)],'#645e59')
            for j in range(round(w/6.77)):
                x0=X+w*(j+.5)/round(w/6.77)
                y=cy+side*d*.32
                m.box(x0,y,ht+1.07,2.13,d*.21,1.46,'#d6cbb8')
                m.box(x0,y+side*d*.112,ht+1.28,1.64,.13,.77,'#475359')
                m.box(x0,y,ht+1.84,2.39,d*.24,.14,'#746b65')
            m.box(cx,end,ht,w+.43,.17,.23,'#cec1ac')
        m.box(cx,cy,peak,w+.51,.33,.16,'#6a5d52')
    elif n in old|red|{23,27,28,29,30}:
        roof='#bb6447' if n in red else '#906049' if n in (23,27) else '#656463'
        hip(m,cx,cy,w+.72,d+.54,H+.58,d*.182,roof,'#c0805b' if n in red else '#ada99a')
        if n in red:
            for j in range(3):
                x=X+(j+.5)*w/3
                m.box(x,Y+.6,H/2+.246,7.45,4.22,H+.492,'#cb947b')
                for k in range(f):
                    for s in (-1,1):m.box(x+1.65*s,Y-1.56,k*zstep+1.91,2.61,.16,1.74,'#52646b')
                hip(m,x,Y+d*.19,8.55,d*.38+4,H+.58,2.27,roof,'#c87f60')
    elif n in solar:
        for k in range(solar[n]):
            for y in ([Y+4.5+k*3,T-8.4+k*3] if n==364 else [Y+3.74+k*(2.75 if n in (320,321) else 3.15)]):
                for j in range(int(w/5.3)):
                    x=X+3.4+j*5.3
                    if p.contains(rect(x-2.6,y-1.2,x+2.6,y+1.2)):
                        m.box(x,y,H+.41,4.94,1.79,.34,'#8a9492')
                        for g in range(4):
                            u=x+(g-1.5)*1.24
                            m.face([(u-.594,y-1,H+.6),(u+.594,y-1,H+.6),(u+.594,y+1,H+1.34),(u-.594,y+1,H+1.34)],'#385160')
                        m.box(x,y+.95,H+.9,4.94,.12,.9,'#b9c0bb')
        for x in (X+.25*w,X+.75*w):
            for y in (T-3,T-6,Y+3):
                if p.contains(rect(x-1.6,y-1.6,x+1.6,y+1.6)):
                    m.cyl(x,y,H+1.17,1.27,1.87,'#c5c6c2',12)
                    m.cyl(x,y,H+2.16,1.3,.18,cream,12,1.15)
                    break
    elif not dorm:
        for j in range(max(1,round(w/19))):
            x=X+(j+.5)*w/round(max(1,w/19))
            for y in (T-3,T-6,cy,Y+3):
                if p.contains(rect(x-1.92,y-1.61,x+1.92,y+1.61)):
                    m.box(x,y,H+1.15,3.69,3.1,1.88,'#beb7ab')
                    m.box(x,y,H+2.14,4.06,3.47,.18,'#e3e0cf')
                    if n in (42,43,71,72,73,74,75):m.cyl(x,y,H+2.72,.87,1.03,'#d5d7cb',10)
                    break
    return m.a
