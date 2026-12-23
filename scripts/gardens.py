"""Pavilions, water gardens and main ceremonial axis."""
from layout import *
import gates,green6
tau=2*pi
cream='#efe7d3';steel='#80959a';wood='#96503a';tile='#344b53';stone='#c1b9aa'
def pavilion(m):
    # The 2026 USTC news photograph shows ochre pillars and a red
    # flared roof. No sign is legible. https://zgkdb.ustc.edu.cn/ndetail/9977
    tile='#9f4336'
    wood='#d2be9d'
    m.cyl(0,0,.22,4.6,.54,stone,6)
    m.cyl(0,0,.55,4.28,.2,cream,6)
    def pt(i,r,z):return (r*cos(i*pi/3+pi/6),r*sin(i*pi/3+pi/6),z)
    for i in range(6):
        u=i+.5
        x,y,_=pt(u,3.6,0)
        m.cyl(x,y,2.38,.18,3.92,'#dcb88e',12)
        for z in [.78,3.92,4.20]:m.cyl(x,y,z,.26,.20,cream,12)
        x,y,_=pt(i,3.08,0)
        m.box(x,y,4.25,3.8,.44,.32,wood,i*pi/3+pi/6+pi/2)
        if i not in (1,0):
            for z,h,d,c in [(1.13,.18,.53,wood),(1.66,.11,.12,wood),(.90,.50,.25,stone)]:
                m.box(x,y,z,3.56,d,h,c,i*pi/3+pi/6+pi/2)
        def surface(t,r):
            # Endpoints along the six radial ridges, with curved eaves.
            z=4.46+2.32*(1-r)**2+.62*r**3*abs(2*t-1)**3
            a=pt(i-.5,5.45*r,z);b=pt(i+.5,5.45*r,z)
            return tuple(a[j]*(1-t)+b[j]*t for j in range(3))
        for k in range(12):
            a,b=k/12,(k+1)/12
            for j in range(6):
                c,d=max(.025,j/6),(j+1)/6
                m.face([surface(a,c),surface(a,d),surface(b,d),surface(b,c)],tile if k%2==0 else '#b85948')
                if k==0:m.beam(surface(0,c),surface(0,d),.116,'#8e3329',7)
            m.beam(surface(a,1),surface(b,1),.11,tile,6)
            m.beam(surface(a,.14),surface(a,.52),.048,'#9a392f',5)
            m.beam(surface(a,.52),surface(a,1),.046,'#9a392f',5)
    m.cyl(0,0,6.92,.26,.95,tile,12,.06)
    m.ell(0,0,7.22,.19,.19,.24,'#983626')


def bridge(m,q,ends=(0,-1),junction=None):
    # The top of the deck is at .60 m. End stones are centred on the walking axis.
    for end in ends:
        x,y=q[end];u,v=q[1 if end==0 else -2];a=atan2(y-v,x-u)
        for i,z in enumerate([.444,.287]):
            b=.245+(i+.5)*.366
            m.box(x+cos(a)*b,y+sin(a)*b,z/2, .372,2.01,z,stone,a)
            m.box(x+cos(a)*(b+.146),y+sin(a)*(b+.146),z-.014,.048,2.013,.032,cream,a)
        m.box(x+cos(a)*1.48,y+sin(a)*1.48,.071,1.04,2.24,.119,'#bfaf97',a)
    for (x,y),(u,v) in zip(q,q[1:]):
        a=atan2(v-y,u-x);L=hypot(u-x,v-y)
        m.box((x+u)/2,(y+v)/2,.43,L+.49,1.97,.34,'#b7ad98',a)
        n=max(2,round(L/1.55))
        # Stone edging and transverse joints follow each turn of the bridge.
        for j in range(1,n):
            m.box(x+(u-x)*j/n,y+(v-y)*j/n,.599,.025,1.86,.007,'#968a7a',a)
        for s in (-.86,.86):
            def at(t,z):return (x+(u-x)*t-s*sin(a),y+(v-y)*t+s*cos(a),z)
            lo=hi=0
            if 0 not in ends and (x,y)==tuple(q[0]):lo=min(1.,1.19/L)
            if junction and s<0:
                if (x,y)==tuple(junction):lo=min(1.,1.18/L)
                if (u,v)==tuple(junction):hi=min(1.,1.18/L)
            for j in range(n):
                if j/n<lo or j/n>1-hi:continue
                m.box(*at(j/n,1),.14,.14,.95,cream,a)
                m.box(*at(j/n,1.51),.19,.19,.12,stone,a)
            for z in [.8,1.05,1.36]:
                m.beam(at(lo,z),at(1-hi,z),.063,cream,6)
            m.cyl(*at(.5,.25),.13,.56,'#80786a',6)
def aquatic(m):
    rng=random.Random(1507)
    decking=unary_union([LineString(ways[k]) for k in (290098998,290098999,306372996,306372998)]).buffer(2.18)
    for p in polys(water):
        n=int(p.length/1.9)
        for j in range(n):
            x,y=p.exterior.interpolate(j/n,normalized=True).coords[0]
            if rng.random()<.64:
                detail=(rng.uniform(.48,1.12),rng.uniform(.52,1.21),rng.uniform(.23,.79),rng.choice(['#949380','#a59d8b','#8b9084']))
                if not decking.contains(Point(x,y)):green6.bankstone(m,x,y,.12,*detail)
        for j in range(30):
            x,y=p.exterior.interpolate(rng.random(),normalized=True).coords[0]
            for k in range(13):
                a=x+rng.uniform(-5,5);b=y+rng.uniform(-5,5)
                if not p.contains(Point(a,b)):continue
                green6.floating(m,a,b,.111+rng.random()*.039,rng.uniform(.13,.47),rng.choice(['#75954f','#a3b65b','#53845b']),rng.random()<.12)
        for j in range(70):
            x,y=p.exterior.interpolate(rng.random(),normalized=True).coords[0]
            x=x*.67+p.centroid.x*.33;y=y*.67+p.centroid.y*.33
            if p.contains(Point(x,y)):m.box(x,y,.12,rng.uniform(.58,2.6),.09,.01,'#95c4bd',.07)
def square(item,place):
    g='02 · 园林与纪念物'
    m=item('guo','郭沫若像',g,-11,170.33,.15,.067)
    gates.statue(m,14,8,5.1)
    place('guo','郭沫若像',-11,170.33,5.4,13,7,'校园地标',.067)
    m=item('plaza','郭沫若广场',g,-8.20,132,.12,.067)
    place('plaza','郭沫若广场',-8.2,132,1.9,88,79,'校园地标',pi+.067)
    m.box(0,35.66,-.03,20,10,.13,'#dbd2c8')
    for i in [-1,1]:
        m.box(5.8*i,1,.018,5.23,62,.061,'#d7cbbf')
        for j in range(-9,10):
            m.box(5.8*i,3.15*j,.053,5.24,.14,.019,'#a38173')
        for j in range(8):
            x=i*10.9;y=-25+j*7.8
            green6.clipped(m,x,y,.89,1.95,2.05,1.5)
            green6.clipped(m,x+i*2,y,.48,1.32,1.53,.94)
    for y in [-9.7,18.15]:
        m.box(0,y,.115,5.13,20,.23,'#a48c76')
        m.box(0,y,.24,4.82,19.7,.1,'#ded3b9')
        m.box(0,y,.301,4.28,19.15,.06,'#629faa')
        for i in (-1,1):m.box(2.3*i,y,.37,.31,19.8,.23,'#cec3b0')
    m.box(0,4,.15,5.95,4.44,.34,stone)
    m.box(0,4,.4,5.32,4.02,.2,cream)
    for x,c in [(-2,'#eeeade'),(0,'#cf3425'),(2,'#f4f4f0')]:
        h=13 if x==0 else 11.3
        m.cyl(x,4,h/2,.081,h,steel,9,.046)
        m.ell(x,4,h,.11,.11,.11,'#dbb86b',8,4)
        from breeze import banner
        cloth=item('plaza','旗面'+str(int(x)),g,*m.loc,m.a)
        banner(cloth,x,4,h,c)
    m.cyl(.1,-42.8,.04,5.55,.2,'#789337',32)
    for i in range(30):
        a=i*tau/30
        m.ell(4.8*cos(a)+.1,4.8*sin(a)-42.8,.32,.61,.64,.38,'#be5656' if i%2 else '#edb364',7,4)
def build(item,place):
    g='02 · 园林与纪念物'
    m=item('pavilion','一鉴亭',g,19.86,336.15,.04)
    pavilion(m)
    place('pavilion','一鉴亭',19.86,336.15,7.8,12,12,'校园地标',-.41)
    m=item('lake','眼镜湖',g)
    aquatic(m)
    bridge(m,ways[290098999],junction=ways[290098998][0])
    # The short spur terminates over open water. Close it with the same
    # stone guard as the rest of the walkway; there is no far shore here.
    bridge(m,ways[290098998],ends=())
    (x,y),(u,v)=ways[290098998]
    a=atan2(v-y,u-x)
    for s in [-.86,0,.86]:
        m.box(u-s*sin(a),v+s*cos(a),1.056,.122,.129,1.028,cream,a)
        m.box(u-s*sin(a),v+s*cos(a),1.545,.176,.187,.141,stone,a)
    for z in [.8,1.05,1.36]:
        m.beam((u-.86*sin(a),v+.86*cos(a),z),(u+.86*sin(a),v-.86*cos(a),z),.063,cream,6)
    # Continue the two island walks to the open sides of the pavilion plinth.
    bridge(m,ways[306372996],ends=(0,))
    bridge(m,ways[306372998],ends=(0,))
    for q in [[(19.41,342.67),(19.86,340.62),(19.86,339.73)],
              [(29.51,338.67),(24.03,338.52),(22.88,337.89)]]:
        for (x,y),(u,v) in zip(q,q[1:]):
            a=atan2(v-y,u-x);length=hypot(u-x,v-y)
            m.box((x+u)/2,(y+v)/2,.32,length+.39,1.998,.56,'#c3bba8',a)
            for side in [-1,1]:
                off=.938*side
                m.box((x+u)/2-sin(a)*off,(y+v)/2+cos(a)*off,.608,length+.22,.117,.05,cream,a)
    place('lake','眼镜湖',-22,319,.62,131,86,'景观',-.12)
    place('cherry','樱花大道',-22,329,6,24,114,'景观',.075)
    square(item,place)

