"""Street furnishings, planting and circulation. Deterministic scene dressing."""
from layout import *
import gardens,worksite5
from collections import defaultdict
rng=random.Random(1958)
R=rng.uniform
greenery=['#648640','#568150','#77974d','#527647','#7d9a43','#68914d','#598953','#82a75a','#739f68','#759a58','#4e774d','#477557']
bark='#725744'
def tree(m,x,y,h,cherry=False):
    pine=not cherry and rng.random()<.12
    r=h*(R(.29,.40) if not cherry else .48)
    m.cyl(x,y,h*.263,h*.028,h*.54,bark,7,h*.014)
    if pine:
        for j in range(3):m.cyl(x,y,h*(.49+j*.16),r*(.74-.13*j),h*.44,'#386448' if j==0 else '#42745a',8,.02)
        return
    color=rng.choice(greenery)
    k=R(.82,1.23)
    a=R(0,pi*2)
    m.ell(x,y,h*.73,r*.87,r*.93,h*.34*k,color if not cherry else '#f8ced0',8,4)
    for j in range(6 if cherry else 3):
        t=a+j*2.4
        u=x+cos(t)*r*R(.41,.76);v=y+sin(t)*r*R(.41,.76)
        z=h*R(.53,.78)
        m.beam((x,y,h*.31),(u,v,z),h*.011,bark,5)
        scale=R(.44,.70)
        c=rng.choice(['#eda6b8','#f6bfcd','#f9d4d6','#e390ad','#ffe0df']) if cherry else (color if j!=1 else rng.choice(greenery))
        m.ell(u,v,z,r*scale,r*scale,h*.23,c,7,4)
        if cherry:
            for _ in range(4):
                m.ell(u+R(-1.2,1.2),v+R(-1.2,1.2),z+R(-.6,1.2),.59,.65,.57,rng.choice(['#ffe2e3','#f3acbc','#f5cfce']),6,3)
def street(m):
    # Low granite edging, continuous footways, dashed centrelines.
    fill(m,roads.buffer(1.45,quad_segs=3).intersection(camp),.06,'#d4ccbd')
    fill(m,walks.buffer(.21,quad_segs=2).intersection(camp),.068,'#b4aea1')
    fill(m,roads.buffer(.23,quad_segs=2).intersection(camp),.083,'#ede5ce')
    fill(m,footprints.buffer(2.35,quad_segs=2).intersection(camp),.045,'#d5cdbf')
    fill(m,water.buffer(.84,quad_segs=3),.052,'#adac91')
    for i,c in [(306371638,'#8eaf6e'),(298811995,'#9fbe72'),(1135360033,'#98b770'),(1135310351,'#93b974'),(1135360027,'#9eba6c'),(264871518,'#a0ba69'),(306496885,'#a0c479')]:
        fill(m,area(i),.018,c)
    fill(m,green,.014,'#8bac68')
    fill(m,area(298743232),.131,'#d8d1c5')
    for i in [298738840,1135842416]:
        fill(m,area(i),.145,'#dbcabd')
    fill(m,box(-42,-28,52,-9),.10,'#d9d0be')
    fill(m,box(-23,54,18,79),.103,'#d5c9b2')
    fill(m,box(-23,194,-3,228),.107,'#d2c8b9')
    fill(m,box(-26,165,2,175),.129,'#d8cdbc')
    for line,w,key in streets:
        if w<6.3:continue
        for d in range(8,int(line.length)-4,7):
            p=line.interpolate(d);u=line.interpolate(d+1);a=atan2(u.y-p.y,u.x-p.x)
            if not camp.contains(p) or -31<p.x<-15 and p.y>250:continue
            m.box(p.x,p.y,.129,2.9,.147,.021,'#f6edca',a)
        if line.length<50:continue
        for d in (7,line.length-7):
            p=line.interpolate(d);u=line.interpolate(d+1);a=atan2(u.y-p.y,u.x-p.x)
            if not camp.contains(p):continue
            for j in range(-3,4):
                m.box(p.x+j*.82*sin(a),p.y-j*.82*cos(a),.142,2.88,.43,.018,'#f9f5e7',a)
def fixtures(m):
    # Stone piers and sliding rails at secondary campus entrances.
    for x,y,a in [(359.4,81.5,1.60),(134,-484,-.11),(-228,-436,-.1),(347,413,1.6)]:
        for s in (-1,1):
            for x0 in [5.4,9.7]:
                xx=x+s*x0*cos(a);yy=y+s*x0*sin(a)
                m.box(xx,yy,1.43,1.24,1.24,2.83,'#b8aa95',a)
                m.box(xx,yy,2.92,1.47,1.47,.24,'#ded7c4',a)
            for j in range(11):
                xx=x+s*(6.12+j*.29)*cos(a);yy=y+s*(6.12+j*.29)*sin(a)
                m.cyl(xx,yy,1,.06,2.05,'#4b5859',6)
            for z in [.29,1.76]:m.box(x+s*7.5*cos(a),y+s*7.5*sin(a),z,4.1,.16,.085,'#425155',a)
def planting(item):
    pool=defaultdict(list)
    plants=[]
    def put(x,y,r,h,cherry=False):
        i=int(x//8);j=int(y//8)
        for di in range(-1,2):
            for dj in range(-1,2):
                for u,v,rr in pool[i+di,j+dj]:
                    if (x-u)**2+(y-v)**2<(.97*(r+rr))**2:return
        pool[i,j].append((x,y,r))
        plants.append((x,y,h,cherry))
    for s in [-1,1]:
        for i in range(22):
            y=269+i*6.22
            x=-17.4-.074*(y-263)+s*6.28
            put(x,y,2.29,R(5.6,7.62),True)
    # Reserve clear sight lines through the arches, water, steps and campus squares.
    no=unary_union([footprints.buffer(3.3),roads.buffer(1.79),walks.buffer(1.6),parking.buffer(.7),water.buffer(1.5),field.buffer(2.35),court.buffer(2.1),box(-23,81,8,177),box(-38,399,-18,447),box(-32,185,1,227),box(-19,42,19,89),box(-19,-65,33,-9),box(-291,111,-194,142),box(15,326,33,349),box(-41,254,-6,417)])
    yes=camp.buffer(-3.15).difference(no)
    sh.prepare(yes);sh.prepare(green)
    for line,w,i in streets:
        if w<4.4:continue
        for d in range(5,int(line.length)-2,10):
            p=line.interpolate(d);u=line.interpolate(d+1);a=atan2(u.y-p.y,u.x-p.x)
            for s in (-1,1):
                x=p.x+s*(w/2+2.35)*sin(a);y=p.y-s*(w/2+2.35)*cos(a)
                if sh.contains_xy(yes,x,y):put(x,y,3.15,R(7.4,12.7))
    for _ in range(7100):
        x=R(-370,370);y=R(-481,505)
        if not sh.contains_xy(yes,x,y):continue
        grove=sh.contains_xy(green,x,y)
        if not grove and rng.random()<(.83 if -80<x<80 and -185<y<178 else .46):continue
        h=R(8.45,15) if grove else R(5.6,12.5)
        put(x,y,h*.27,h)
    # Clear the steps and approaches to the two auditoria. Keep the seeded
    # tree shape sequence unchanged outside these forecourts.
    kept=[]
    reserve=unary_union([Polygon(q) for q in [[(62,445),(54,482),(-24,465),(-16,428)],[(176,38),(175,57),(78,50),(79,31)],[(76,56),(82,56),(81,80),(74,80)]]])
    reserve=reserve.union(worksite5.safe)
    for x,y,h,cherry in plants:
        if reserve.contains(Point(x,y)):continue
        if (87<x<127 and -22<y<9) or (129<x<166 and 398<y<425) or (-29<x<0 and 247<y<263) or (94<x<132 and -79<y<-40) or (103<x<133 and -43<y<-20) or (91<x<121 and -4<y<17) or (50<x<80 and 148<y<156) or (-71<x<-30 and -324<y<-292) or (58<x<66 and 98<y<106):continue
        kept.append((x,y,h,cherry))
    import green6
    green6.avenue(kept)
    b=buildings[1135310337]
    x,y,a=b['x'],b['y'],b['a']
    for u in (-1.35-5.57,-1.35+5.57):
        kept.append((x+cos(a)*u+sin(a)*11.96,y+sin(a)*u-cos(a)*11.96,14,False))
    # Pull three generated trunks off the actual entrance axes at the
    # computing annexe, fifth lecture building and science block A.
    shift={(-55.37,-438.17):2.5,(154.09,428.25):-3.5,(90.55,-285.71):2.5}
    plants=[(x+shift.get((round(x,2),round(y,2)),0),y,h,c) for x,y,h,c in kept]
    print('Trees',len(plants),flush=True)
    shrubs=item('Tree','绿篱与花灌木','06 · 乔木与春樱')
    for j in range(2050):
        x=R(-365,360);y=R(-475,501)
        if not sh.contains_xy(yes,x,y):continue
        r=R(.59,1.39)
        foliage=rng.choice(greenery)
        if (-71<x<-61 and -330<y<-283) or reserve.contains(Point(x,y)):continue
        shrubs.ell(x,y,r*.49,r*1.3,r,r*.83,foliage,7,4)
    for i in range(2):
        for j in range(11):
            x=(47 if i==0 else 77)+j*.36
            y=-56-j*4
            shrubs.box(x,y,.52,1.56,4.04,.95,'#638a45',.069)
    (ROOT/'output'/'planting.json').write_text(json.dumps([[round(x,2),round(y,2),round(h,2),int(c)] for x,y,h,c in plants]),encoding='utf8')
def build(item,place):
    m=item('Paths','人行道与路面标线','01 · 地形与水系')
    street(m)
    m.box(-66.20,-306.92,.083,4.72,44.98,.082,'#cbc2b2',.042)
    m.box(75.56,502.4,.057,51.4,3.08,.089,'#bdb6a8',.034)
    forecourt=item('Plinth','西门前场','01 · 地形与水系')
    forecourt.poly([(-242,108),(-217,104),(-216,151),(-226,158),(-241,133)],-3.97,3.995,'#cbc6b7')
    forecourt.box(-228,126.65,.06,24,8,.05,'#969d9b',.028)
    for k in range(-4,5):forecourt.box(-232,126.57+k*.83,.105,3.4,.41,.033,'#f0ecde',.028)
    import streets5
    streets5.build(item,vehicles)
    fixtures(item('Lamps','次要入口','05 · 校园设施'))
    import northgate
    northgate.build(item)
    gardens.build(item,place)
    planting(item)
    for i,n,x,y,a in [('north','北门',77.8,497.4,pi+.034),('east','东门',359.4,81.5,pi/2),('south','东南门',134,-484,-.11),('small','小南门',-228,-436,-.1)]:
        place(i,n,x,y,3,20,6,'校园地标',a)

def vehicles(m,detail):
    """Indicative parked cars, stall stripes and low planting islands."""
    import streets5
    count=0
    prng=random.Random(324)
    for i in [686071141,298741848,306495982]:
        p=area(i).difference(unary_union([footprints.buffer(1),roads.buffer(1.2),walks.buffer(.4)]))
        a=.073
        l,b,r,t=rotate(p,-a,use_radians=True,origin=(0,0)).bounds
        def at(x,y,z):return (x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),z)
        def block(x,y,z,w,d,h,color):m.box(*at(x,y,z),w,d,h,color,a)
        for row in range(int((t-b)/8.3)):
            y=b+3.85+row*8.3
            for col in range(int((r-l)/2.8)):
                x=l+1.65+col*2.8
                if not p.contains(Point(*at(x,y,0)[:2]).buffer(2.78)):continue
                if col%10==0:
                    block(x,y,.18,2.15,4.4,.24,'#afad96')
                    for j in (-1.25,0,1.25):m.ell(*at(x,y+j,.74),1.07,1.03,.83,'#648849',7,4)
                    continue
                block(x-1.38,y,.085,.09,5.21,.025,'#eceadf')
                block(x,y-2.6,.085,2.76,.09,.025,'#eceadf')
                if prng.random()>.52:continue
                c=prng.choice(['#e0e2dc','#d3d7d8','#f3f3ea','#627584','#475059','#42627e','#dadcd8','#b35745'])
                X,Y,_=at(x,y,0)
                streets5.car(m,detail(X,Y),X,Y,a+(pi if row%2 else 0),c,(row+col)%3)
                count+=1
    return count
