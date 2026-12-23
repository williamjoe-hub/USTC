"""Eye-level East campus street fixtures and unit paving, in metres.
See references/street6.md for imagery, dates and scope of estimates.
"""
from layout import (ROOT,math,cos,sin,pi,hypot,atan2,json,random,LineString,Polygon,Point,box,
                    roads,streets,walks,water,camp,footprints,area,sh,unary_union,fill,polys)
from streets5 import local,strip,planar,collider,obstacles
from collections import Counter
grey=['#b5b3b0','#b7b5b2','#bcbab7','#aba9a6','#afada9','#b9b8b4','#aaa8a6','#c2bfbb']
sand=['#d1c9bc','#d7cfc4','#c8c0b3','#d8d1c3']
curb='#afaea9'
russet='#9b7566'
tan='#af9a83'
rim='#90999b'
dark='#363b3d'
paint='#e8dfc5'
iron='#596266'
brass='#c4ad78'
soil='#57483c'
red='#c13c30'
rng=random.Random(66197)
count=Counter()

def cherry(m,detail):
    # The walk has a grey staggered centre, raised aprons and a tree opening
    # set back only slightly from the kerb. Preserve 44 original tree axes.
    a=math.atan(.074)
    c,s=cos(a),sin(a)
    p,b,f=local(m,-17.4,263,a)
    def uv(x,y):return c*(x+17.4)+s*(y-263),c*(y-263)-s*(x+17.4)
    def stone(u,v,w,d,z,col):
        # A slightly eased arris and a real joint, no black grid decal.
        w=w*.5-.004;d=d*.5-.004
        if w<.012 or d<.012:return
        top=z+rng.uniform(.0001,.0018)
        v0=[p(u+i*(w+o),v+j*(d+o),h) for h,o in [(top-.007,.0025),(top,-.004)]
            for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        m.add(v0,[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col)
        count['cherry_blocks']+=1
    low,high=4.77,138.4
    b(0,(low+high)/2,.097,10.64,high-low,.104,'#8a8984')
    pitch=(high-low)/223
    for i in range(223):
        v=low+(i+.5)*pitch
        for k in range(-5,6):
            u=(k+.5*(i%2))*1.33
            l=max(-5.32,u-.665);r=min(5.32,u+.665)
            if r>l:stone((l+r)/2,v,r-l,pitch,.156,rng.choice(grey))
    for sign in (-1,1):
        # continuous solid riser, with a broken joint every two courses.
        b(5.406*sign,(low+high)*.5,.153,.172,high-low,.10,'#7f7d76')
        for i in range(112):
            dz=(high-low)/112
            b(5.407*sign,low+(i+.5)*dz,.183,.174,dz-.009,.063,rng.choice([curb,*grey[:3]]))
        b(sign*8.206,(low+high)*.5,.105,.16,high-low,.208,curb)
        b(sign*6.809,(low+high)*.5,.104,2.635,high-low,.204,'#918880')
        for j in range(22):
            y=269+j*6.22;x=-17.4-.074*(y-263)+sign*6.28
            u,v=uv(x,y)
            near=detail(x,y)
            # The longitudinal slab joint terminates at the square tree pit.
            borders=[low if j==0 else v-3.1185,v-.806,v+.806,high if j==21 else v+3.1185]
            for k,(l,r) in enumerate(zip(borders,borders[1:])):
                n=max(1,round((r-l)/.6))
                for h in range(n):
                    dy=(r-l)/n
                    z=l+(h+.5)*dy
                    if k==1:
                        stone(sign*7.611,z,1.03,dy,.214,rng.choice(sand))
                    else:
                        for i in range(3):
                            stone(sign*(5.494+.877*(i+.5)),z,.877,dy,.214,rng.choice(sand))
            b(sign*6.294,v,.21,1.59,1.6,.021,soil)
            # fine, drooping blades in tufts around the whitewashed trunk.
            grass=['#446331','#526f33','#38603d','#3e5e2c','#758446','#405e3a']
            for t in range(17):
                phi=2*pi*t/17
                X=x+.54*cos(phi);Y=y+.54*sin(phi)
                m.ell(X,Y,.262,.205,.219,.144,rng.choice(grass[:4]),6,3)
                for k in range(9):
                    angle=k*2.399+phi;C,S=cos(angle),sin(angle)
                    wind=rng.uniform(.17,.322);H=rng.uniform(.148,.376)
                    blade=[]
                    for r,w,h0 in ((.0,.022,.243),(.46,.027,.243+H),(.79,.016,.218+H*.84),(1.,0.,.228+H*.38)):
                        blade.extend([(X+wind*r*C-w*S*i,Y+wind*r*S+w*C*i,h0) for i in (1,-1)])
                    near.add(blade[:7],[(0,1,3,2),(2,3,5,4),(4,5,6)],rng.choice(grass))
            count['tree_pits']+=1
    # small round stone stops sit at the southern edge, already in streets5.
    # Protect the abrupt difference between the connecting road and new pavers.
    for v,sg in [(high,1),(low,-1)]:
        for i in range(20):
            u=(i-9.5)*.532
            b(u,v+.085*sg,.12,.527,.17,.069,curb)

def shuttle(m,detail):
    # Panorama no.4 right face. The camera is north of the historical gate.
    from gateletter import _outlines
    x,y=-38.74,415.02;a=.067
    assert box(-43.29,413.35,-34.03,416.97).intersection(footprints).area==0
    p,b,f=local(m,x,y,a,.141)
    q,d,df=local(detail(x,y),x,y,a,.141)
    n=detail(x,y)
    panel='#e3e1d6';frame='#272f33';glass='#384750';black='#22282c'
    green='#33884e';gold='#daac4e';blue='#194883'
    collider(x,y,a,3.19,1.16,3.22,'shuttle')
    # Side apron and wheel cutouts, rear and front canted corners, roof crown.
    b(0,0,.591,8.21,1.83,.596,black)
    b(0,0,1.161,8.36,2.28,.483,panel)
    b(0,0,2.067,8.29,2.265,1.342,frame)
    b(-.038,0,2.793,8.22,2.26,.128,panel)
    b(-.03,0,2.877,8.10,2.048,.064,panel)
    b(-.6,0,2.971,3.525,1.662,.146,curb)
    for j in range(21):d(-2.18+j*.156,0,3.057,.077,1.512,.04,rim)
    for lo,hi in [(-4.17,-2.999),(-1.881,1.922),(3.041,4.172)]:
        b((lo+hi)/2,0,.619,hi-lo,2.28,.607,panel)
    for side in (-1,1):
        def face(poly,y0,col,near=False):
            pts=[p(u,side*y0,z) for u,z in poly]
            (n if near else m).face(pts[::-1] if side>0 else pts,col)
        def leaf(u,z,w,h,col,y0=1.148):
            face([(u-w/2,z-h/2),(u+w/2,z-h/2),(u+w/2,z+h/2),(u-w/2,z+h/2)],y0,col,True)
        b(0,side*1.136,1.39,8.33,.029,.071,black)
        b(-.02,side*1.139,2.692,8.287,.022,.055,black)
        b(-.01,side*1.139,1.637,8.304,.022,.054,black)
        edges=[-4.12,-3.28,-1.75,-.27,1.16,2.45,3.071,4.103]
        for j,(u,v) in enumerate(zip(edges,edges[1:])):
            if side==-1 and j in (1,6):
                # Passenger doors on vehicle's right side.
                w=(v-u)*(.75 if j==1 else 1)
                b((u+v)/2,side*1.153,1.431,w,.05,2.206,frame)
                for k in (-1,1):
                    d((u+v)/2+k*(w*.25),side*1.184,1.78,w*.5-.055,.01,1.382,glass)
                    d((u+v)/2+k*(w*.25),side*1.184,.708,w*.5-.055,.01,.612,panel)
                continue
            col=['#45545a','#39474f','#424e5b','#343f47','#40505a'][j%5]
            b((u+v)/2,side*1.137,2.159,v-u-.048,.012,.963,col)
            b((u+v)/2,side*1.137,1.532,v-u-.048,.012,.127,glass)
            if j<6:
                d((u+v)/2,side*1.15,2.44,v-u,.02,.027,black)
                # Pleated blue curtains at the rear in the photo.
                for k in range(3):
                    d(u+.06+k*.032,side*1.146,2.04,.026,.008,.696,'#31435b' if k!=1 else '#394e63')
        for u in (-2.44,2.48):
            # wheel arch with a semicircular reveal, tyres, hubs and cap bolts.
            def arc(k,r):return u+r*cos(k*pi/16),.488+r*sin(k*pi/16)
            for k in range(16):
                face([arc(k,.519),arc(k,.573),arc(k+1,.573),arc(k+1,.519)],1.149,panel)
                face([arc(k,.50),arc(k,.52),arc(k+1,.52),arc(k+1,.50)],1.151,frame)
            for r,t,thick,col in [(.479,1.043,.267,black),(.439,1.181,.016,dark),(.318,1.192,.051,rim),(.261,1.218,.015,iron),(.19,1.228,.023,rim),(.12,1.246,.03,iron)]:
                m.beam(p(u,(t-thick*.5)*side,.487),p(u,(t+thick*.5)*side,.487),r,col,24)
            for k in range(8):
                U=u+.145*cos(k*pi/4);V=.487+.145*sin(k*pi/4)
                n.beam(p(U,side*1.234,V),p(U,side*1.25,V),.023,paint,6)
                U=u+.231*cos(k*pi/4);V=.487+.231*sin(k*pi/4)
                n.beam(p(U,side*1.227,V),p(U,side*1.234,V),.034,dark,7)
        for k in range(7):leaf(-3.56,.454+k*.059,.939,.022,iron)
        for k in range(4):leaf(-1.852+.926*k,.606,.011,.519,rim)
        leaf(-.60,.487,2.50,.286,gold)
        for j in range(21):
            def path(i):
                t=i/21
                return 1.91-2.565*t,.52+.08*t+.14*sin(t*2*pi)
            u,z=path(j);U,Z=path(j+1)
            face([(u,z+.058),(U,Z+.058),(U,Z-.04),(u,z-.04)],1.154,green)
        # Keep the two original handwritten 学 forms in the badge. Use only
        # the visible, triangulated fronts of the paths. Printed vinyl has no depth.
        name=_outlines()
        for k,glyph in enumerate(name['north']):
            for rings,tri in glyph:
                scale=.205/name['unit']
                vv=[p(-side*((k-3.5)*.243+.12+u*scale),side*1.158,1.122+v*scale) for r in rings for u,v in zip(r[::2],r[1::2])]
                n.add(vv,[tuple(tri[j:j+3]) for j in range(0,len(tri),3)],blue)
        for r,z,col in [(.176,1.158,blue),(.152,1.164,panel),(.123,1.17,blue),(.104,1.176,panel)]:
            n.beam(p(1.34*side,side*(z-.005),1.122),p(1.34*side,side*z,1.122),r,col,22)
        for j in range(3):
            def orbital(t):
                return p(side*1.34+.088*cos(t)*cos(j*pi/3)-.031*sin(t)*sin(j*pi/3),side*1.179,
                         1.122+.088*cos(t)*sin(j*pi/3)+.031*sin(t)*cos(j*pi/3))
            for k in range(14):n.beam(orbital(k*pi/7),orbital((k+1)*pi/7),.005,blue,4)
        for v in (-.978,.978):
            b(side*4.181,v,.654,.157,.234,.225,'#c4543f' if side<0 else '#e2d8ad')
            d(side*4.261,v,.706,.018,.23,.06,'#dc9e3f')
        for z,w,h,col in [(.366,2.08,.16,rim),(.742,1.249,.28,dark),(.49,.488,.163,blue),(1.998,2.173,1.117,glass)]:
            b(side*4.18,0,z,.096,w,h,col)
        for k in range(6):d(side*4.24,0,.643+.041*k,.021,.989,.016,rim)
        if side==1:
            d(4.235,0,2.46,.019,1.72,.188,black)
            d(4.236,0,1.223,.025,2.23,.061,rim)
            for k in range(2):
                d(4.249,0,1.023+.049*k,.021,.706-.18*k,.028,iron)
            for v in (-.955,.955):
                for j in range(2):
                    n.beam(p(4.248,v,.642+.086*j),p(4.273,v,.642+.086*j),.048,'#f2e9d2',9)
                d(4.224,v,1.056,.021,.256,.045,gold)
        # Wing mirrors, wiper pivot and two blades.
        n.beam(p(3.86,side*1.098,2.48),p(4.43,side*1.36,2.434),.025,dark,7)
        d(4.452,side*1.354,2.241,.09,.209,.412,dark)
        n.beam(p(4.241,side*.587,1.39),p(4.241,side*.172,1.769),.013,dark,6)
        n.beam(p(4.256,side*.172,1.769),p(4.256,side*.95,1.661),.018,dark,5)
    count['shuttle']+=1

def gate_aprons(m,detail):
    # The V5 centreline was just the thin OSM spur. Reference 4 shows the
    # broader asphalt turning area and a continuous yellow marker at the gate.
    # Crop the apron at the western footprint. Cover the old central brick edge.
    apron=Polygon([(-45.5,412.42),(-36,411.86),(-22.85,412.22),(-20.38,418.31),
        (-10.92,421.56),(-13.5,430.1),(-29.84,425.8),(-39.56,421.34),(-46.35,419.27)])
    apron=apron.difference(footprints)
    fill(m,apron,.147,'#8e9290')
    for region in polys(apron):
        for A,B in zip(list(region.exterior.coords),list(region.exterior.coords)[1:]):
            m.face([(*A,.147),(*B,.147),(*B,.012),(*A,.012)],iron)
    # A compact arc avoids the abrupt angle between the old gate and the road.
    pts=[]
    for i in range(22):
        t=i/21
        pts.append((-29.35*(1-t)**2-29.4*2*(1-t)*t-23.76*t*t,
                    412.04*(1-t)**2+419.65*2*(1-t)*t+421*t*t))
    pts.append((-12.45,423.54))
    for A,B in zip(pts,pts[1:]):strip(m,A,B,.153,.134,'#e8b959')
    # Raised threshold between the projected curb and the turned coach.
    for A,B in [((-46.35,419.27),(-39.56,421.34)),((-39.56,421.34),(-29.84,425.8))]:
        dx=B[0]-A[0];dy=B[1]-A[1];L=hypot(dx,dy);steps=round(L/1.17)
        for i in range(steps):
            t=(i+.5)/steps
            m.box(A[0]+t*dx,A[1]+t*dy,.108,L/steps-.009,.18,.202,curb,atan2(dy,dx))
    # Tactile guide paving visible outside the Huangshan Road approach.
    p,b,f=local(m,77.8,497.4,pi+.034)
    for side,x0,x1 in [(1,6.24,24.1),(-1,-22.4,-10.91)]:
        L=x1-x0;tiles=round(L/.32);pitch=L/tiles
        b((x0+x1)/2,-5.63,.082,L,1.949,.134,'#b99882')
        for i in range(tiles):
            u=x0+(i+.5)*pitch
            pos=p(u,-5.68)[:2]
            near=detail(*pos)
            q,d,g=local(near,*pos,pi+.034)
            b(u,-5.68,.151,pitch-.007,.301,.021,tan)
            if (i<(tiles-2) if side<0 else i>1):
                for j in [-.09,-.03,.03,.09]:d(0,j,.166,pitch-.039,.032,.014,'#947d69')
            else:
                for j in range(5):
                    for k in range(5):
                        X,Y,_=q(.054*(j-2),.054*(k-2))
                        near.cyl(X,Y,.169,.014,.014,'#947d69',7,.01)
        for k in range(11):
            if side>0:
                X,Y,_=p(6.4+1.53*k,-5.04)
                collider(X,Y,0,0,.12,.65,'bollard')
                n=detail(X,Y)
                n.cyl(X,Y,.19,.154,.068,dark,12)
                for j in range(4):
                    n.cyl(X+.124*cos(j*pi/2),Y+.124*sin(j*pi/2),.233,.014,.018,rim,6)
    # White arrows and twin yellow lines on the west gate pavement.
    p,b,f=local(m,-223.25,126.67,.028)
    for side in (-1,1):
        f(.19,.126*side,.126,10.2,.078,'#ecc569')
    for sign in (-1,1):
        u=-1.68;v=-sign*2.36
        f(u,v,.122,2.36,.17,'#e3e1cf')
        m.face([p(u+1.12*sign,v-.506*sign,.122),p(u+2.44*sign,v,.122),p(u+1.12*sign,v+.506*sign,.122)],'#e3e1cf')

def cover(n,x,y,a,z):
    # Recessed cast-iron utility access cover with a knurled, ribbed lid.
    # Use annuli instead of cylinders for the rings, to avoid coincident caps.
    p,b,f=local(n,x,y,a,z)
    def disk(r,h,col):
        n.face([p(r*cos(i*pi/12),r*sin(i*pi/12),h) for i in range(24)],col)
    disk(.398,.005,'#727672');disk(.355,.008,'#333839');disk(.334,.01,'#535c5a')
    for i in range(24):
        t=i*pi/12
        planar(n,x+.304*cos(t),y+.304*sin(t),z+.013,.034,.022,'#818785',t)
    for i in range(-5,6):
        l=math.sqrt(.259**2-(i*.046)**2)
        f(i*.046,0,.014,.011,l*2,'#69716e')
        f(0,i*.046,.015,l*2,.011,'#69716e')
    for sign in (-1,1):f(.19*sign,0,.016,.023,.085,'#282f2e')
    disk(.084,.018,'#464e4c')
    count['covers']+=1

def roadwork(m,detail):
    # Main traffic edges have a shallow precast drainage channel, a thin
    # sealant gap and a slotted metal catch basin. Use the union boundary to
    # terminate each strip at the mouth of a side street, never across it.
    from worksite5 import safe
    clear=unary_union([footprints.buffer(.32),water,area(298738840),area(1135842416),
            safe,box(-43,262,-6,432),box(-241,111,-205,143),box(59,490,99,512)])
    sh.prepare(clear)
    major=unary_union([l.buffer(w*.5+.72) for l,w,k in streets if w>6.29])
    sh.prepare(major)
    drains=['#818882','#858881','#838887','#898e89']
    for shape in polys(sh.orient_polygons(roads)):
        for ring in [shape.exterior,*shape.interiors]:
            for (x,y),(X,Y) in zip(list(ring.coords),list(ring.coords)[1:]):
                length=hypot(X-x,Y-y)
                if length<4.2:continue
                a=atan2(Y-y,X-x)
                p,b,f=local(m,x,y,a)
                main=sh.contains_xy(major,*p(length/2,.1)[:2])
                n=round(length/(1.76 if main else 2.6))
                step=length/n
                for i in range(n):
                    mid=(i+.5)*step
                    U,V=p(mid,.11)[:2]
                    if not sh.contains_xy(camp,U,V) or sh.contains_xy(clear,U,V):continue
                    # Mortared slabs on road side of curb. Keep the asphalt's
                    # warm aggregate visible through joints.
                    f(mid,.104,.096,step-.014,.202,rng.choice(drains))
                    f(mid,.224,.097,step-.004,.02,'#68726f')
                    if main:
                        ne=detail(U,V)
                        # Narrow face joints on the vertical stone face.
                        if not sh.contains_xy(walks,U,V):
                            ne.face([p(mid+u,-.003,h) for u,h in [(-.007,.093),(.007,.093),(.007,.145),(-.007,.145)]],iron)
                        # Irregular, short asphalt seam repairs.
                        if rng.random()<.085:
                            A=p(mid-.26,.27)[:2]
                            for j in range(6):
                                B=p(mid-.26+.084*(j+1),.27+rng.uniform(.084,.128)*(j+1))[:2]
                                strip(ne,A,B,.094+rng.random()*.0004,rng.uniform(.009,.021),'#737871')
                                A=B
                for j in range(9,int(length)-2,32):
                    U,V=p(j,.205)[:2]
                    if sh.contains_xy(clear,U,V) or not sh.contains_xy(camp,U,V):continue
                    ne=detail(U,V)
                    q,d,g=local(ne,U,V,a)
                    d(0,0,.1004,.756,.358,.0054,'#737975')
                    g(0,0,.104,.686,.307,'#34383a')
                    for i in range(-7,8):
                        g(i*.046,0,.106,.017,.301,'#676f6c')
                    g(0,0,.108,.685,.014,rim)
                    for i in (-1,1):
                        for k in (-1,1):g(i*.352,.149*k,.105,.012,.012,dark)
                    count['grates']+=1
    for l,w,key in streets:
        if w<4.58 or l.length<28:continue
        for j in range(14+key%17,int(l.length)-9,47):
            q=l.interpolate(j);r=l.interpolate(j+.4)
            a=atan2(r.y-q.y,r.x-q.x)
            u=q.x-(w/2-.881)*sin(a);v=q.y+(w/2-.881)*cos(a)
            if not sh.contains_xy(camp,u,v) or sh.contains_xy(clear,u,v):continue
            if -24<u<19 and 42<v<84:continue
            if -45<u<55 and -33<v<-9:continue
            if 58<u<81 and 29<v<187:continue
            cover(detail(u,v),u,v,a+pi*.25,.091)
    cover(detail(-7,-28),-7.26,-28.19,.067,.117)
    cover(detail(-35,417),-35.5,417.3,.07,.147)

def paving(m,detail):
    # Match the widths on the school's photos: Tianshi Road is stone-paved.
    from layout import ways
    # Make the library forecourt meet the street along its oblique kerb,
    # not along the old horizontal edge cutting through the traffic lane.
    library_lane=LineString(ways[265032054]).buffer(3.342,quad_segs=4)
    fill(m,library_lane.intersection(box(-45,-33,55,-16)),.117,'#8e9290')
    pts=ways[265583821]
    # The wider footway receives staggered slabs, with two stone courses on
    # each edge, without adding simulated lane paint.
    for (x,y),(X,Y) in zip(pts,pts[1:]):
        l=hypot(X-x,Y-y)
        a=atan2(Y-y,X-x)
        p,b,f=local(m,x,y,a)
        if y<53:continue
        f(l/2,0,.141,l-.001,7.99,iron)
        n=round(l/.713)
        for j in range(n):
            u=(j+.5)*l/n
            for k in range(-4,5):
                v=k+.5*(j%2)
                e0=max(-4,v-.5);e1=min(4,v+.5)
                if e1<e0+.02:continue
                f(u,(e0+e1)/2,.143+rng.uniform(0,.0008),l/n-.012,e1-e0-.012,rng.choice(grey))
            for sign in (-1,1):f(u,sign*3.87,.146,l/n-.011,.132,curb)
            count['tianshi_courses']+=1
    # Surface joints of student union, cafeteria and north library apron.
    for x,y,a,w,d,z,sw,sd in [(115.47,-61.14,.06,19.89,37.1,.154,1.2,.9),
                             (101.2,43.4,.076,34.85,8.75,.114,.95,.74),
                             (146.38,45,.076,22,12.28,.114,.95,.74),
                             (22.83,-15.29,.064,21.69,10.75,.116,.92,.73),
                             (-12.57,-17.03,.064,17.31,8.24,.116,.92,.73),
                             (-11,170.33,.067,19.9,9.9,.191,.8,.8)]:
        cols=round(w/sw);rows=round(d/sd)
        p,b,f=local(m,x,y,a)
        for i in range(cols):
            for j in range(rows):
                u,v=(i+.5-cols*.5)*w/cols,(j+.5-rows*.5)*d/rows
                col=russet if z>.18 and (i%6==0 or j%6==0) else rng.choice(sand)
                f(u,v,z+rng.uniform(0,.0013),w/cols-.012,d/rows-.012,col)
                count['apron_blocks']+=1
    # The photograph of the flag axis shows longitudinal red stone bands.
    p,b,f=local(m,-8.20,132,.067)
    for side in (-1,1):
        for k in (-1,1):f(5.8*side+k*2.378,1,.179,.109,61.93,russet)
        for j in range(-30,32):
            for k in range(5):f(5.8*side+(.944*(k-2)),j+.5,.173,.933,.99,rng.choice(sand))

def build(item,place):
    rng.seed(66197)
    count.clear()
    m=item('Street','近人步道与广场','05 · 校园设施')
    tiles={}
    def detail(x,y):
        key=(math.floor((x+415)/116),math.floor((y+521)/116))
        if key not in tiles:
            n=item('Detail','街物·%02d·%02d'%key,'07 · 近景细节')
            n.meta={'detail_tile':'street','visibility_m':120}
            tiles[key]=n
        return tiles[key]
    cherry(m,detail)
    gate_aprons(m,detail)
    shuttle(m,detail)
    roadwork(m,detail)
    paving(m,detail)
    first_hall(m,detail)
    count['tiles']=len(tiles)
    count['triangles']=sum(sum(len(f)-2 for f in ob.f) for ob in [m,*tiles.values()])
    print('First-person streets',dict(count),flush=True)
    if place is not None:
        (ROOT/'output/street-collision.json').write_text(json.dumps(obstacles,separators=(',',':')),encoding='utf8')

def first_hall(m,detail):
    # Panorama 8, looking south from Hanhai Road. The red wagon is on the
    # observer's LEFT. Keep the portico sight line wider than 13 m.
    from streets5 import car,bicycle
    a=.068; p,b,f=local(m,-15.74,246.9,a)
    park=detail(-16,250)
    def spray(x,y,z,r,h,col):
        for j in range(24):
            t=2.399*j+z
            k=(j+.45)/24
            U=x+.14*r*cos(t);V=y+.14*r*sin(t)
            X=x+r*(.35+k*.73)*cos(t);Y=y+r*(.35+k*.73)*sin(t)
            top=z+h*(1.19-k*.78)*rng.uniform(.89,1.15)
            w=r*.49
            dx=-sin(t)*w;dy=cos(t)*w
            m.face([p(U-dx,V-dy,z),p(U+dx,V+dy,z),p(X+dx,Y+dy,top),p(X-dx,Y-dy,top)],col)
    for sign in (-1,1):
        u=10*sign
        b(u,2.02,.314,6.78,3.09,.555,'#838581')
        b(u,2.02,.602,6.9,3.21,.102,curb)
        b(u,2.02,.665,6.53,2.84,.03,soil)
        for k in range(8):
            b(u-3.01+k*.86,3.578,.342,.845,.083,.452,'#acaaa0')
        collider(*p(u,2.02)[:2],a,1.81,1.573,.656,'planter')
        # Mature broadleaf trees and an understory inside the stone planting box.
        for i in range(10):
            col=rng.choice(['#698a42','#466437','#67844a'])
            spray(u+(i-4.5)*.65,2.89,.667,.54,rng.uniform(.45,.82),col)
        for offset,H in [(8.11,4.93),(11.71,4.19)]:
            X=offset*sign;Y=1.92
            m.beam(p(X,Y,.65),p(X+.07,Y,2.69),.132,'#645344',10)
            for j in range(11):
                t=j*2.399
                d=.24+(j%4)*.298
                x=X+d*cos(t);y=Y+d*sin(t);z=H*.69+.49*cos(t*3)-.26*d
                m.beam(p(X,Y,1.66+.083*j),p(x,y,z+.08),.053,'#725b45',6)
                spray(x,y,z-.22,1.23,1.31,'#466437' if j%3==0 else '#67844a')
            spray(X,Y,H-1.14,1.4,1.38,'#698a42')
            count['planter_trees']+=1
        # Hardstand only. Do not occupy the through street to the north.
        b(10*sign,5.99,.06,7.13,4.69,.118,'#929994')
    car(m,park,*p(7.98,6.22)[:2],a-.103,'#ad3336',2,.121)
    for u,v,t,col in [(-7.51,4.92,1.27,'#eca932'),(-9.46,4.71,1.54,'#31565d'),(-11.14,4.91,1.13,'#ac4242')]:
        bicycle(park,*p(u,v)[:2],a+t,col,True)
    count['forecourt_vehicles']+=4
