"""Corrections for northern teaching precinct, staff services and retail arcades.
Registration and evidence are listed per OSM way in references/north.json.
"""
from layout import *
from facade5 import frame as jamb,entry,lamp
SHOP={267646978:1.0199,268836823:1.2065,268836824:1.3531,306371639:1.0248}
ANGLES={265575547:.0338,267646979:.021,270537512:.0392,270537513:.0352,270537514:.0497,271365631:.0839,271365637:.0567,271958263:.0499,306371640:-1.5195,1135310364:.0271,298766878:.0555,**SHOP}
IDS=set(ANGLES)
trim='#eae4d6'
dust='#bdb5a3'
dark='#677476'
frame='#485659'
glass='#456574'
clay='#ad6a4b'
shade='#7e554c'
ash='#958f84'
roof='#999894'

def body(m,p,wall,h,top=True):
    m.poly(list(p.exterior.coords),-.13,h+.13,wall)
    for d,z,t,c in [(.086,-.132,.57,ash),(.27,h-.205,.275,trim)]:
        m.poly(list(p.buffer(d,join_style=2,mitre_limit=1.5).exterior.coords),z,t,c)
    if top:
        m.poly(list(p.exterior.coords),h+.07,.12,roof)
        for a,b in zip(list(p.exterior.coords),list(p.exterior.coords)[1:]):
            m.box((a[0]+b[0])/2,(a[1]+b[1])/2,h+.26,math.dist(a,b)+.12,.2,.46,dust,atan2(b[1]-a[1],b[0]-a[0]))

def hip(m,x,y,w,d,z,h):
    w+=.92;d+=.92
    long=w>=d
    r=.5*abs(w-d)
    vx=[(x+u*w/2,y+v*d/2,z) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    if long:vx += [(x-r,y,z+h),(x+r,y,z+h)]
    else:vx += [(x,y-r,z+h),(x,y+r,z+h)]
    ix=[4,5,5,4] if long else [4,4,5,5]
    for j,k in enumerate(ix):
        n=(j+1)%4
        m.face([vx[j],vx[n],vx[ix[n]]] + ([vx[k]] if ix[n]!=k else []),['#b3634c','#bf7458','#ad6048','#c88163'][j])
        m.beam(vx[j],vx[k],.093,shade,6)
    m.beam(vx[4],vx[5],.108,shade,6)
    m.box(x,y,z-.08,w,d,.167,trim)

def facades(m,p):
    q=list(p.exterior.coords)
    for (x,y),(u,v) in zip(q,q[1:]):
        w=hypot(u-x,v-y)
        if w<2.45:continue
        a=atan2(v-y,u-x);ca,sa=cos(a),sin(a)
        def point(k,d,t):
            return x+ca*k+sa*d,y+sa*k-ca*d,t
        def boxface(k,d,z,b,l,h,c):
            m.box(*point(k,d,z),b,l,h,c,a)
        def panel(k,d,z,b,h,c):
            m.face([point(k+du*b/2,d,z+dv*h/2) for du,dv in [(-1,-1),(1,-1),(1,1),(-1,1)]],c)
        yield w,a,point,boxface,panel

def shop(m,i,p):
    # Broad street-facing display bays with inner service stairs. All four
    # segments show rounded rear bays in the aerial image.
    body(m,p,'#d3cabb',10.45)
    rng=random.Random(i)
    for w,a,pt,b,panel in facades(m,p):
        frontage=cos(a)<-.78 and w>16
        n=max(1,round(w/4.14))
        dx=w/n
        if frontage:
            for z in [3.87,7.19,10.31]:
                b(w/2,.17,z,w,.44,.21,dust)
        for k in range(n):
            x=(k+.5)*dx
            if frontage:
                b(x,.11,1.719,dx-.25,.217,3.39,frame)
                panel(x,.245,1.663,dx-.4,2.835,rng.choice([glass,'#4c686f','#53696b']))
                for du in [-.21,.21]:
                    panel(x+du*dx,.284,1.696,.058,2.86,trim)
                b(x,.16,3.467,dx-.121,.376,.794,rng.choice(['#8a5148','#595a57','#58768a','#887666']))
                b(x,.503,2.979,dx-.124,1.012,.141,trim)
                for j in [0,3]:b(x+dx*(j-1.5)*.239,.505,2.891,.046,.971,.059,frame)
                if k%2==1:entry(b,x,.055,min(dx*.51,2.15),.263,2.73,2)
                b(x,.404,.092,dx-.271,.54,.178,dust)
            for j in [1,2] if frontage else [0,1,2]:
                z=2.12+3.194*j
                ww=dx*(.78 if frontage else .518)
                panel(x,.044,z,ww+.127,1.875,trim)
                panel(x,.069,z,ww,1.711,glass)
                jamb(m,pt,x,z,ww,1.711,.069,frame,.097,.069,j==0)
                panel(x,.087,z,.081,1.713,dust)
        midx,midy,_=pt(w*.5,0,0)
        if w<10.32 or w>25 or cos(a)<.93 or midy>-.8:continue
        if i==268836824 and midx<-20:continue
        rr=min(w*.45,5.35)
        m.cyl(midx,midy+rr*.43,5.275,rr,10.49,'#b9ab97',18)
        for h in [3.81,7.13,10.58]:
            m.cyl(midx,midy+rr*.43,h,rr+.21,.184,trim,18)
    return pi

def admin(m,p):
    import museum
    rng=random.Random(218)
    body(m,p,'#b1a794',10.91,False)
    # Hip ridges visible in imagery. Wing junctions meet over the main corridor.
    for args in [(0,0,60.4,8.55,11.06,2.04),(-33.18,-1.59,8.13,21.54,11.06,2.19),(33.01,-2.47,8.74,19.75,11.06,2.21),(.05,3.19,14.2,18.32,11.13,3.34),(-26.79,6.2,5.91,5.7,11.08,1.11),(27.49,5.56,3.9,3.37,11.08,.91)]:
        hip(m,*args)
    for w,a,pt,b,panel in facades(m,p):
        mid=pt(w/2,0,0)
        n=max(1,round((w-.69)/2.952))
        pitch=(w-.61)/n
        door=abs(mid[0])<2 and cos(a)>.9
        for j in range(3):
            if j:
                b(w/2,.037,j*3.525+.187,w,.145,.112,dust)
            for k in range(n):
                u=.305+(k+.5)*pitch
                if door and j==0 and abs(u-w/2)<4.5:continue
                z=2.132+j*3.505
                panel(u,.038,z,1.729,2.263,'#593f34')
                panel(u,.071,z,1.55,2.109,'#445655')
                jamb(m,pt,u,z,1.55,2.109,.071,'#714b3e',.115,.084)
                panel(u,.093,z,.084,2.108,'#905648')
                panel(u,.111,z+.463,1.57,.078,'#744b3e')
                b(u,.145,z-1.127,1.888,.328,.146,dust)
        if door:
            for k in range(4):b(w/2,1.5-k*.16,.094+k*.15,9.96-k*.17,3.69-k*.29,.157,'#b5afa4')
            b(w/2,.117,1.992,5.58,.314,2.893,'#5b3e32')
            for k in [-2,-1,0,1,2]:
                b(w/2+k*1.066,.274,1.917,.966,.13,2.421,'#783c34')
            for x in [-4.2,-2.86,2.86,4.2]:
                b(w/2+x,2.151,2.18,.497,.62,3.318,dust)
            b(w/2,1.25,3.901,9.52,2.81,.453,'#c4bca7')
        if cos(a)>.98:
            for k in range(n+1):
                x,y,_=pt(.295+k*pitch,.164,0)
                if door and abs(x)<4:
                    low=4.2
                else:low=.53
                if k%3!=1:museum._ivy(m,rng,x,y,low,rng.uniform(7.3,10.97),rng.uniform(.32,.47))
    return 0

def depot(m,p):
    # Open vehicle canopy, columns along bus loading side.
    m.poly(list(p.exterior.coords),-.125,.208,'#a3a49f')
    m.poly(list(p.buffer(.12,join_style=2).exterior.coords),4.18,.236,'#dbdeda')
    for w,a,pt,b,panel in facades(m,p):
        b(w/2,0,4.151,w,.19,.273,trim)
        n=max(1,round(w/5.347))
        for j in range(n):
            b(j*w/n,0,2.116,.181,.162,4.257,dark)
        if cos(a)>0 and w>20:b(w/2,0,2.111,w,.169,4.187,'#b7b3a9')
    for j in range(36):
        x=-21.65+j*1.219
        l=max(-6.86,-.384*(x+22.45))
        m.box(x,(6.84+l)/2,4.423,.062,6.84-l,.061,'#c8cdcb')
    return pi

# 王璞楼 gold lettering contours from the on-site panorama (kd_03, front, column 5).
def five_sign(m):
    shape=Polygon()
    for raw in _FIVE:
        pts=[]
        for x,y in zip(raw[::2],raw[1::2]):
            dy=(x-100)*(.53-y*.00062)
            u=(x-100)*.009
            z=14.17-(y+dy)*.0087
            pts.append((u,z))
        shape=shape.symmetric_difference(Polygon(pts).buffer(0))
    for p in polys(shape):
        for t in sh.constrained_delaunay_triangles(p).geoms:
            tri=list(t.exterior.coords)[:3]
            if not t.exterior.is_ccw:tri.reverse()
            m.face([(-32.989,-11.22-u,z) for u,z in tri],'#d4a340')

def fifth(m,p):
    h=20.4
    body(m,p,'#d7cbbc',h)
    for w,a,pt,b,panel in facades(m,p):
        x,y,_=pt(w/2,0,0)
        if -41<x<-35 and y<0 and w>12:
            az=a
            # Multistory glazed stair curtain and cantilevered glass canopy.
            center=w*.53
            b(center,.083,9.904,10.14,.18,19.674,'#62858d')
            for j in range(5):
                z=j*4.04
                b(center,.201,z+.355,10.38,.221,.31,dark)
                for v in [.71,1.13,3.036]:
                    panel(center,.259,z+v,10.036,.079,'#cad2c8')
            for d in range(-4,5):b(center+d*1.257,.28,10.052,.083,.157,19.501,frame)
            for d in [-1,1]:
                b(center+1.74*d,.34,1.937,3.43,.108,3.009,'#304752')
            from closeup import handles
            for j in range(-4,5):
                b(center+.861*j,.442,1.946,.057,.152,3.023,'#909994')
            for dx in [-2.583,-.861,.861,2.583]:handles(b,center+dx,.527,.414)
            b(center,.465,.483,6.907,.131,.163,frame)
            b(center,.477,3.357,6.922,.149,.136,frame)
            panel(center,.535,1.64,10.18,.121,'#3b7ba2')
            for offset in (-4.931,-2.427,2.427,4.931):
                m.beam(pt(center+offset,.334,6.47),pt(center+offset,3.64,4.598),.037,frame,8)
                b(center+offset,.362,6.47,.194,.203,.241,frame)
            for j in (1,2,3):b(center,j*1.21,4.372,13.51,.088,.139,frame)
            for j in range(3):b(center,3.795-.335*j,.125+.139*j,13.16,.081,.03,trim)
            for offset in [-5.47,5.47]:
                b(center+offset,1.91,.397,.352,3.964,.86,dust)
                b(center+offset,1.91,.861,.402,4.04,.078,trim)
            b(center,1.86,4.54,13.423,3.799,.123,'#99adb2')
            for d in range(-5,6):b(center+d*1.274,1.86,4.427,.089,3.887,.158,frame)
            for k in range(3):b(center,1.846-k*.17,.068+.139*k,13.15,3.981-k*.33,.146,'#c4b9a7')
            continue
        if w<12 or abs(x)>51:continue
        for j in range(5):
            z=2.34+j*4.018
            b(w/2,.049,z,w-.85,.137,2.525,'#8d9884')
            n=max(3,round(w/4))
            for k in range(n):
                u=(k+.5)*w/n
                panel(u,.157,z,w/n*.75,2.425,glass)
                for sign in [-1,1]:
                    panel(u+.122*sign*w/n,.18,z,.07,2.42,dust)
                    b(u+.375*sign*w/n,.161,z,.065,.095,2.43,frame)
                b(u,.185,z+.687,w/n*.753,.091,.071,frame)
                b(u,.13,z-1.25,w/n*.801,.349,.102,trim)
            b(w/2,.174,z+1.28,w-.82,.343,.178,trim)
            b(w/2,.129,z-1.306,w-.62,.292,.14,trim)
        for k in [-1,1]:b(w/2+k*(w/2-.392),.118,h/2,.786,.281,h,trim)
    for x in [-23.63,.52,24.37,48.19]:
        m.box(x,-4.46,h+.31,18.87,21.1,.329,'#9c9890')
        for sign in [-1,1]:
            m.box(x+sign*9.27,-4.46,h+.63,.17,21.18,.75,trim)
        for j in range(5):
            m.box(x-3.5+j*1.677,4.25,h+.877,1.302,1.42,.883,dust)
    five_sign(m)
    return az

def offices(m,p,i):
    teach=i==270537512
    management=i==270537513
    tall=teach or management
    mba=i==270537514
    nfloor={270537512:15,270537513:14,270537514:5,267646979:7}[i]
    h=nfloor*3.582
    col='#c6bbae' if tall else '#d0c9b9'
    body(m,p,col,h)
    for w,a,pt,b,panel in facades(m,p):
        x,y,_=pt(w/2,0,0)
        front=cos(a)>.45
        if w<3:continue
        if tall and abs(cos(a))<.35:
            b(w/2,.034,h/2,w,.09,h,'#948f87')
            if w>8:
                for j in range(nfloor):panel(w*.62,.092,j*3.58+2.02,.879,1.95,glass)
            continue
        if mba or (tall and x>30 and not front) or (i==267646979 and y>24):
            b(w/2,.073,h/2,w-.114,.172,h-.37,'#587582')
            n=max(1,round(w/1.62))
            for j in range(n+1):
                b(w*j/n,.218,h/2,.072,.132,h-.24,'#939d9a')
            for j in range(1,nfloor):panel(w/2,.203,3.58*j,w,.225,frame)
            continue
        if tall:
            b(w/2,.042,3.86,w,.119,6.96,glass)
            for k in range(round(w/4.89)):
                b(1.74+k*4.89,.45,3.662,.84,.947,7.23,dust)
            b(w/2,.347,7.326,w,.926,.529,trim)
            b(w/2,.214,3.918,w,.403,.35,ash)
        n=max(1,round(w/3.491))
        dx=(w-.536)/n
        for j in range(2 if tall else 0,nfloor):
            z=3.58*(j+.546)
            for k in range(n):
                u=(k+.5)*dx+.268
                narrow=(x>16 and management) or not front
                ww=dx*(.63 if narrow else .763)
                panel(u,.037,z,ww+.189,2.382,'#847e76')
                panel(u,.071,z,ww,2.245,'#637982' if (k//2+j)%3 else '#4e636b')
                jamb(m,pt,u,z,ww,2.245,.071,'#9d968a',.147,.076,j<3)
                panel(u,.111,z,.084,2.227,dust)
                panel(u,.134,z+.482,ww,.065,'#bdc5be')
            if front:
                b(w/2,.11,z+1.48,w,.292,.152,trim)
                if j%4==1:b(w/2,.169,z+1.594,w,.345,.29,trim)
        if front and w>17:
            for k in range(n+1):b(k*dx+.25,.147,(h+7.2)/2,.43,.36,h-7.2,trim)
            if tall:
                b(w/2,1.13,4.455,8.031,2.442,.219,'#90a9b0')
                for t in range(-3,4):
                    b(w/2+t*1.21,1.13,4.301,.123,2.51,.183,frame)
                    if t%2:m.beam(pt(w/2+t*1.21,2.203,4.553),pt(w/2+t*1.21,.028,5.961),.042,frame,6)
                entry(b,w/2,.111,6.68,.627,3.191,6)
                b(w/2,1.17,.022,7.78,2.77,.168,dust)
                for s in [-1,1]:lamp(b,w/2+s*3.67,3.785,.408)
    if tall:
        for x in [-27,9,30]:
            m.box(x,4,h+1.668,9.572,7.48,3.19,col)
            m.box(x,4,h+3.327,9.907,7.624,.19,trim)
        for j in range(22):
            m.box(-29+j*2.456,1.83,h+.747,1.341,1.52,1.194,'#b6b4aa')
            m.cyl(-29+j*2.456,1.83,h+1.393,.506,.072,dark,10)
    if i==267646979:
        m.box(21.94,0,h+1.77,14.75,40.84,3.24,col)
        m.box(21.94,0,h+3.439,15.112,41.1,.31,roof)
        for s in [-1,1]:
            m.box(-4,-16+s*4.341,h+1.173,40.83,1.675,2.148,dust)
            for k in range(12):m.box(-22+k*3.283,-16+s*4.397,h+2.373,2.87,1.51,.227,frame)
    return 0

def utility(m,i,p):
    store=i==271365637
    lab=i==1135310364
    energy=i==298766878
    count=2 if (store or lab or energy) else 4
    h=count*3.58
    body(m,p,'#cac1af' if not store else '#d4b59d',h)
    for w,a,pt,b,panel in facades(m,p):
        if w<6:continue
        n=max(1,round(w/3.67))
        for j in range(count):
            if store and j==0:
                b(w/2,.112,1.786,w-.19,.283,3.285,frame)
                for k in range(n):
                    u=(k+.5)*w/n
                    panel(u,.281,1.489,w/n-.215,2.49,'#4f7478')
                    b(u,.256,2.99,w/n-.046,.413,.661,['#796046','#49736c','#914937'][k%3])
                    b(u,.845,2.693,w/n-.046,1.561,.107,trim)
                continue
            for k in range(n):
                u=(k+.5)*w/n
                if energy and j==0 and k%3==1:
                    b(u,.11,1.6,w/n-.135,.251,3.187,dark)
                    for v in range(12):panel(u,.264,.144+v*.244,w/n-.371,.068,dust)
                else:
                    z=2.25+j*3.58
                    panel(u,.052,z,2.375,1.865,trim)
                    panel(u,.087,z,2.217,1.656,glass)
                    jamb(m,pt,u,z,2.217,1.656,.087,dust,.137,.058,j==0)
                    panel(u,.116,z,.079,1.656,dust)
            if j:b(w/2,.074,j*3.58+.39,w,.235,.162,trim)
        if not store and cos(a)>.87 and w>14:
            b(w/2,.201,1.58,4.11,.212,3.13,frame)
            entry(b,w/2,.083,3.66,.327,2.903,4)
            b(w/2,1.13,3.245,5,2.467,.196,dust)
    if lab or energy:
        for j in range(7):
            m.box(-11+3.4*j,0,h+.743,2.58,1.57,.964,'#ccc7b5')
            m.cyl(-11+3.4*j,0,h+1.237,.551,.103,dark)
    return 0

def construct(m,i,v):
    m.a=ANGLES[i]
    p=sh.orient_polygons(rotate(translate(v['poly'],-v['x'],-v['y']),-m.a,origin=(0,0),use_radians=True))
    if i==265575547:a=fifth(m,p)
    elif i==271365631:a=admin(m,p)
    elif i in SHOP:a=shop(m,i,p)
    elif i==306371640:a=depot(m,p)
    elif i in (270537512,270537513,270537514,267646979):a=offices(m,p,i)
    else:a=utility(m,i,p)
    if hasattr(m,'meta'):m.meta['estimated_height_m']=round(max(q[2] for q in m.v),2)
    return m.a+a
_FIVE=[[102, 539, 104, 541, 99, 547, 98, 552, 102, 555, 87, 565, 85, 560, 93, 550, 93, 546, 91, 544], [102, 527, 104, 529, 93, 541, 88, 536, 89, 533, 98, 526], [135, 513, 137, 515, 130, 520, 128, 518], [137, 498, 140, 500, 138, 503, 135, 501], [141, 487, 131, 487, 128, 484, 128, 479, 125, 476, 120, 475, 113, 482, 113, 486, 116, 491, 114, 502, 98, 517, 91, 514, 91, 507, 88, 503, 83, 503, 78, 507, 77, 528, 59, 547, 52, 550, 49, 554, 51, 559, 62, 560, 71, 553, 73, 555, 70, 561, 62, 568, 63, 580, 67, 580, 75, 576, 78, 579, 80, 586, 87, 588, 89, 584, 86, 577, 100, 565, 102, 565, 106, 570, 102, 577, 108, 577, 119, 571, 126, 564, 152, 563, 157, 559, 156, 553, 137, 552, 135, 550, 140, 542, 165, 533, 168, 527, 166, 524, 161, 524, 139, 532, 137, 530, 137, 528, 148, 519, 148, 516, 145, 514, 140, 516, 136, 514, 143, 505, 139, 499, 142, 494], [100, 322, 102, 324, 99, 330, 102, 335, 97, 341, 100, 345, 98, 347, 95, 345, 92, 347, 89, 346, 84, 349, 82, 347, 85, 337, 84, 331], [143, 252, 137, 253, 132, 262, 130, 260, 130, 252, 128, 250, 119, 253, 117, 260, 118, 265, 115, 268, 104, 272, 104, 282, 92, 292, 92, 301, 89, 306, 89, 312, 94, 316, 86, 323, 83, 320, 86, 314, 83, 305, 83, 297, 75, 296, 67, 302, 66, 307, 61, 313, 63, 319, 61, 330, 66, 332, 68, 335, 66, 339, 59, 344, 54, 353, 56, 358, 62, 357, 64, 359, 62, 365, 57, 371, 57, 378, 59, 380, 67, 378, 85, 360, 95, 361, 98, 359, 100, 361, 96, 368, 97, 370, 102, 369, 112, 359, 115, 345, 123, 339, 127, 338, 129, 340, 126, 347, 130, 354, 140, 355, 145, 351, 146, 344, 141, 340, 136, 340, 131, 337, 144, 327, 145, 323, 143, 321, 135, 324, 133, 322, 134, 318, 131, 315, 134, 304, 129, 301, 129, 297, 132, 293, 153, 283, 156, 279, 150, 273, 150, 265, 146, 264, 142, 260], [99, 71, 90, 76, 83, 89, 67, 101, 68, 108, 82, 106, 85, 109, 85, 112, 62, 135, 63, 142, 71, 148, 70, 153, 60, 161, 57, 166, 57, 171, 62, 175, 67, 172, 71, 172, 76, 168, 74, 164, 77, 160, 87, 158, 87, 156, 91, 152, 92, 153, 93, 150, 90, 152, 87, 150, 93, 145, 95, 148, 99, 148, 105, 142, 100, 143, 98, 141, 100, 139, 108, 136, 116, 129, 120, 132, 122, 131, 121, 129, 126, 127, 130, 122, 130, 116, 126, 112, 105, 121, 101, 126, 98, 124, 108, 105, 108, 100, 101, 93, 102, 81, 105, 76, 105, 72]]

