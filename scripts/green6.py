
# Pedestrian-scale seasonal planting. Source views and assumptions in green6.md.
from layout import (ROOT,sh,cos,sin,pi,atan2,hypot,random,math,streets,water,field,court,
    footprints,walks,roads,parking,camp,area,box,LineString,Point,unary_union,polys,json,ways)
from collections import Counter
from worksite5 import safe as worksite

def axis(y):
    return -17.4-.074*(y-263)

def avenue(kept):
    # Re-establish the high, narrow second row behind flowering cherries.
    # A height over 16 m selects the narrow cedar-like prototype in canopy5.
    avoid=unary_union([roads.buffer(1.86),walks.buffer(1.39),water.buffer(.80),footprints.buffer(4)])
    sh.prepare(avoid)
    rng=random.Random(100)
    for side in (-1,1):
        for i in range(15):
            y=274+i*8.09+rng.uniform(-.71,.71)
            x=axis(y)+side*rng.uniform(11.7,13.01)
            if sh.contains_xy(avoid,x,y):continue
            if any((x-u)**2+(y-v)**2<4.85**2 for u,v,_,_ in kept):continue
            kept.append((x,y,rng.uniform(16.8,19.45),False))

def build(item,place):
    trees=json.loads((ROOT/'output/planting.json').read_text('utf8'))
    tiles={}
    count=Counter()
    rng=random.Random(361)
    R=rng.uniform
    choose=rng.choice
    def section(x,y):
        k=(math.floor((x+415)/78),math.floor((y+521)/78))
        if k not in tiles:
            m=item('Tree',f'微景·{k[0]:02}·{k[1]:02}','06 · 乔木与春樱')
            m.meta={'detail_tile':'green','visibility_m':82}
            tiles[k]=m
        return tiles[k]


    # Preserve the uninterrupted walking axes, private buildings and existing
    # planted or paved squares. Keep natural ground cover behind the kerb.
    reserved=[box(-43,-33,52,-9),box(-28,52,20,82),box(-35,185,1,263),box(-20,85,7,179),
        box(56,489,99,512),box(-241,109,-209,142),box(-48,398,-9,446),
        box(-86,-330,-36,-287),box(-15,435,61,480),box(73,31,180,57),box(72,52,86,80),
        box(94,-85,135,19),box(125,401,157,430),box(48,143,87,158),box(57,99,87,110),
        box(115,81,141,100),box(-281,-50,-254,-30),area(298738840),area(1135842416),
        LineString([(axis(266),266),(axis(403),403)]).buffer(8.39,cap_style=2),worksite]
    trunks=unary_union([Point(x,y).buffer(.34+.015*h,quad_segs=4) for x,y,h,c in trees])
    bare=unary_union([*reserved,footprints.buffer(1.65,quad_segs=2),water.buffer(.15),field.buffer(1.38),
        parking.buffer(.52),court.buffer(1.4),walks.buffer(.35),roads.buffer(1.70,quad_segs=2)])
    turf=camp.buffer(-1.).difference(bare).difference(trunks)
    sh.prepare(turf)
    def grass(x,y):return sh.contains_xy(turf,x,y)
    def card(m,x,y,z,a,w,h,bend,col):
        # Tilt from the base rather than the midplane so tufts stay rooted.
        c=cos(a);s=sin(a)
        dx,dy=c*w/2,s*w/2; wx,wy=-bend*s,bend*c
        m.face([(x-dx,y-dy,z),(x+dx,y+dy,z),
                (x+dx+wx,y+dy+wy,z+h),(x-dx+wx,y-dy+wy,z+h)],col)
    green=('#688838','#729145','#90a151')
    leaf=('#698a42','#466437','#67844a')
    wine=('#99535d','#823b48')
    def tuft(m,x,y,h,z=-.013,col=None,angle=None):
        a=R(0,pi*2) if angle is None else angle
        card(m,x,y,z,a,min(.88,h*R(1.94,3.27)),h,R(-.44,.46)*h,col or choose(green))
        count['tuft']+=1
    def crown(m,x,y,h,r,clr=leaf,z=-.015,lush=11):
        # Layered arcs of clipped broad leaves around a non-spherical core.
        # Root all shoots at ground level and splay them towards the limits.
        count['shrubs']+=1
        phase=R(0,6.28)
        for j in range(lush):
            f=(j+.5)/lush
            a=j*2.399+phase
            w=R(.74,1.38)*r
            b=r*(.21+.89*f)
            card(m,x+.16*b*cos(a),y+.16*b*sin(a),z,a+pi/2+R(-.36,.36),
                 w,h*R(.94,1.11)*(1-.43*f*f),-b,choose(clr))
    def fleck(m,x,y,z,a,size,c,petal=False):
        # Small folded blades. Less than 6 mm lift over the high edge.
        dx=cos(a)*size;dy=sin(a)*size
        w=.41 if petal else .24
        m.face([(x-dx,y-dy,z+.002),(x+dy*w,y-dx*w,z),
            (x+dx,y+dy,z+R(.001,.005)),(x-dy*w,y+dx*w,z)],c)
    # Pink petals collect in the wider joints next to the avenue's kerbstones.
    # Pavement surface levels and outlines shared with street6.py.
    for side in [-1,1]:
        for j in range(265):
            y=R(268.5,398.67)
            u=5.22-abs(rng.gauss(0,1.17))
            if j%4==0:u=R(5.45,8.1)
            m=section(axis(y)+side*u,y)
            for k in range(rng.randint(5,16)):
                v=u+rng.gauss(0,.25)
                b=y+rng.gauss(0,.41)
                x=axis(b)+side*v
                if not 268.08<b<399.74 or v>8.13 or abs(v-5.32)<.076:continue
                if abs(v-6.28)<.885 and abs(((b-269+3.11)%6.22)-3.11)<.91:continue
                z=(.161 if v<5.32 else .219)+R(0,.0019)
                fleck(m,x,b,z,R(0,6.28),R(.012,.027),choose(('#fadbe3','#e6a9bb','#fbecf1','#efa5bb')),True)
                count['petals']+=1
        # Low mixed evergreen and dark red beds behind, not between, tree pits.
        for j in range(294):
            v=268+j*.435
            x=axis(v)+side*(9.36+.33*sin(v*.23))
            if j%56>47 or not grass(x,v):continue
            m=section(x,v)
            crown(m,x,v,.72+.09*sin(v*.39),R(.55,.76),wine if (j//45)%3==1 else leaf)
            for k in range(4):
                q=x-side*R(.45,.95)
                if grass(q,v):tuft(m,q,v+R(-.25,.25),R(.18,.31))
        for j in range(730):
            y=R(268,400);x=axis(y)+side*R(9.6,14.72)
            if grass(x,y):tuft(section(x,y),x,y,R(.137,.281))
    # Establish an irregular fringe of grass tufts, leaf litter and shrubs
    # along pedestrian approaches, broken at street and building junctions.
    for line,w,i in streets:
        for (x0,y0),(x1,y1) in zip(line.coords,list(line.coords)[1:]):
            length=hypot(x1-x0,y1-y0)
            if length<.38:continue
            c=(x1-x0)/length;s=(y1-y0)/length
            main=w>=6.7
            for side in (-1,1):
                span=.72 if main else 1.42
                for j in range(max(1,round(length/span))):
                    t=(j+R(.09,.91))*span
                    if t>length:continue
                    q=(w*.5+R(1.87,2.82))*side
                    x=x0+t*c-q*s;y=y0+t*s+q*c
                    if not grass(x,y):continue
                    m=section(x,y)
                    mood=sin(.22*x+.43*y)+.57*cos(.73*x-.42*y)
                    h=R(.124,.246)+.04*mood
                    tuft(m,x,y,h)
                    if mood>.16:
                        # Rows of low clipped hedge on lengths of continuous bed.
                        if main and sin(x*.088-y*.093)>.63 and grass(x-side*s*.51,y+side*c*.51):
                            crown(m,x,y,.56+.126*mood,.57,leaf if sin(x*.071+y*.154)>.04 else wine,lush=8)
                        else:
                            for _ in range(3):
                                X=x+R(-.54,.54);Y=y+R(-.54,.54)
                                if grass(X,Y):tuft(m,X,Y,h*R(.71,1.21))
                    elif rng.random()<.30:
                        fleck(m,x,y,.008,R(0,6.28),R(.028,.068),choose(('#a08345','#8d764c','#c69c47','#8c904d')))
                        count['litter']+=1
    # More compact ground cover radiates from trunks on unpaved ground.
    for x,y,h,flower in trees:
        if flower:continue
        m=None
        for j in range(9):
            a=2.399*j+R(0,.42)
            r0=R(.55,1.51)
            u=x+r0*cos(a);v=y+r0*sin(a)
            if not grass(u,v):continue
            if m is None:m=section(x,y)
            tuft(m,u,v,R(.158,.33))
            if j==0 and r0>1 and R(0,1)<.23 and grass(u+.5*cos(a),v+.5*sin(a)):
                crown(m,u,v,R(.42,.93),R(.36,.66))
    # Damp ground beneath the willows, and low reed swathes on the lake margin.
    no_reeds=unary_union([LineString(ways[q]) for q in (290098998,290098999,306372996,306372998)]).buffer(3.2)
    sh.prepare(no_reeds);sh.prepare(water)
    for pond in polys(water):
        ring=pond.exterior
        for j in range(int(ring.length*1.28)):
            x,y=ring.interpolate(j/1.28).coords[0]
            if sh.contains_xy(no_reeds,x,y) or sin(x*.37-y*.614)<-.03:continue
            m=section(x,y)
            for _ in range(8):
                u=x+R(-1.12,1.12);v=y+R(-1.12,1.12)
                if sh.contains_xy(water,u,v):
                    tuft(m,u,v,R(.32,.83),z=.054)
                    count['reeds']+=1
                elif grass(u,v):
                    tuft(m,u,v,R(.21,.42))
    print('Landscaping',dict(count),'tiles',len(tiles),'triangles',sum(len(f)-2 for m in tiles.values() for f in m.f),flush=True)

def clipped(m,x,y,z,rx,ry,rz):
    # Clipped shrubs around the ceremonial pool. Splay leaves from the core.
    rng=random.Random(round((x+24)*696+(y+34)*262));R=rng.uniform
    m.ell(x,y,z,rx*.82,ry*.82,rz*.82,'#4c6d35',13,8)
    for k in range(198):
        a=2.399963*k;v=(k+.5)/198*1.58-.58;f=math.sqrt(1-v*v)
        c=cos(a);s=sin(a);w=R(.26,.41);h=R(.24,.36)
        def p(i,j,r):
            return (x+rx*(r*f*c-s*i-v*c*j),y+ry*(r*f*s+c*i-v*s*j),z+rz*(r*v+f*j))
        m.face([p(-w,-h,.675),p(w,-h,.675),p(w,h,.985),p(-w,h,.985)],
            '#67844a' if v<.42 and rng.random()>.38 else '#698a42')

def bankstone(m,x,y,z,rx,ry,rz,col):
    # Rounded riprap on the lake margin.
    rng=random.Random(int(x*819+y*327));R=rng.uniform;n=9
    rings=[]
    for k,(h,r) in enumerate([(-.94,.46),(-.17,1),(.55,.79),(.86,.4)]):
        q=[]
        for j in range(n):
            a=2*pi*j/n+.18*k;d=r*R(.81,1.08)
            q.append((x+rx*(cos(a)*d+.12*h),y+ry*sin(a)*d,z+rz*(h+R(-.098,.072)+.14*sin(a))))
        if k:m.add(rings[-1]+q,[[j,(j+1)%n,n+(j+1)%n,n+j] for j in range(n)],col)
        else:m.face(q[::-1],col)
        rings.append(q)
    m.face(q,col)

def floating(m,x,y,z,r,col,flower):
    # Split, loosely folded leaf fans with occasional floating blossoms.
    rng=random.Random(int(x*681+y*357));R=rng.uniform
    phase=R(0,2*pi);n=14;top=[]
    for j in range(n+1):
        a=phase+(2*pi-.16)*j/n;w=r*R(.926,1.02)
        top.append((x+w*cos(a),y+w*sin(a)*.92,z+w*(.074+.058*sin(3*a)+.05*cos(a))))
    m.add([(x,y,z-.013)]+top,[(0,j+1,j+2) for j in range(n)],col)
    if flower:
        h=R(.15,.28)
        m.cyl(x,y,z+h*.5,.008,h,'#658952',5)
        m.cyl(x,y,z+h,.022,.042,'#ddbb51',7)
        for k in range(11):
            a=2.39996*k
            r0=R(.047,.105);c=cos(a);s=sin(a)
            def p(u,v,w):return (x+r0*c*u-s*v,y+r0*s*u+c*v,z+h+w)
            m.face([p(0,0,-.028),p(.69,-.034,.013),p(1.14,0,.048+.004*k),
                    p(.69,.034,.013)],rng.choice(['#f2abc3','#f4c5cd','#ffdde0']))
