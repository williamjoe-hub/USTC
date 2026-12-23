"""Walk-scale facade parts for the East Campus, dimensions in metres.

Registration follows the individual building modules and references/*json.
Part families derived from USTC's East campus panorama (especially 0, 1, 7
and 18), street photos from the campus paper and the 2025 EMBA visit:
https://vr.shouxi360.com/index.php?m=content&c=index&a=show&catid=26&id=pNiHHxiHjPg
https://emba.ustc.edu.cn/2025/0721/c21859a692119/page.htm
The rigging, opening mix, blinds, frames, drains, access panels and hardware
are indicative, not measured. Do not use dimensions for engineering.
"""
from math import sin,cos,pi,atan2,hypot
from closeup import handles
cream='#e1ded1'
grey='#b3b1a8'
seal='#475158'
zinc='#a0a9a7'
alloy='#b8c0c1'
iron='#54616a'
slate='#374851'
lintel='#c9c4b7'
terracotta='#b36f52'
def frame(m,P,u,z,w,h,at=.08,metal=cream,depth=.123,border=.058,sill=False):
    """Three real returns around a pane. Outer legs go back into substrate;
    the inner leg stops behind glass. No extra surface covering the glazing."""
    if w<.34 or h<.33:return
    def loop(d,l):
        return [P(u+su*(w*.5+l),d,z+sv*(h*.5+l)) for su,sv in ((-1,-1),(1,-1),(1,1),(-1,1))]
    foot=loop(-.005 if at<.17 else at-.095,border)
    front=loop(at+depth,border)
    edge=loop(at+depth,-.022)
    stop=loop(at-.013,-.022)
    idx=[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
    # Ordered from outer back to the nose, then back down the reveal.
    if z>6.2:
        # On upper storeys a sloped outside return resolves the same wall contact in two loops.
        m.add(foot+edge+stop,idx+[tuple(j+4 for j in f) for f in idx],metal)
    else:
        m.add(foot+front+edge+stop,idx+[tuple(j+4 for j in f) for f in idx]+[tuple(j+8 for j in f) for f in idx],metal)
    if sill:
        d=at+depth+.073;bottom=z-h*.5-border-.014
        m.box(*P(u,d*.49,bottom),w+2*border+.089,d*1.04,.066,lintel,angle(P))
def panel(m,P,u,d,z,w,h,c):
    m.face([P(u+su*w/2,d,z+sv*h/2) for su,sv in [(-1,-1),(1,-1),(1,1),(-1,1)]],c)
def angle(P):
    a,b=P(0,0,0),P(1,0,0)
    return atan2(b[1]-a[1],b[0]-a[0])
def aluminium(m,P,u,z,w,h,at,trim=cream):
    # Upper ventilation lights and lower latch. Recessed beneath the sill projection.
    a=angle(P)
    m.box(*P(u,at+.053,z+h*.238),w,.074,.053,trim,a)
    m.box(*P(u,at+.055,z),.066,.076,h,trim,a)
    if z<5:
        m.box(*P(u+.036,at+.112,z-.135),.034,.055,.142,iron,a)
def condenser(m,P,u,z):
    # Fan shroud, support angle and guard replace the flat panel on existing units.
    a=angle(P)
    m.box(*P(u-.012,.423,z),.767,.044,.424,'#c3c2b7',a)
    pts=[P(u-.136+.179*cos(k*pi/7),.456,z+.179*sin(k*pi/7)) for k in range(14)]
    m.face(pts,'#596266')
    for k in range(-3,4):
        panel(m,P,u-.136,.464,z+k*.047,(.179**2-(.047*k)**2)**.5*2,.015,alloy)
    for k in range(4):
        panel(m,P,u+.221,.451,z+.11-k*.041,.19,.017,'#8c928f')
    for sign in (-1,1):
        m.box(*P(u+sign*.301,.229,z-.287),.063,.491,.052,'#83847d',a)
        m.beam(P(u+sign*.301,.024,z-.455),P(u+sign*.301,.349,z-.295),.025,iron,5)
def lamp(face,u,z,at):
    face(u,at+.074,z,.481,.149,.188,seal)
    face(u,at+.142,z-.016,.418,.071,.117,'#e6e0c6')
    face(u,at+.124,z+.103,.504,.251,.041,zinc)
def entry(face,u,z,w=3.9,at=.235,h=2.63,n=4):
    # A glazed bank of paired doors with transom, insulated stiles, rail and rub strip.
    pitch=w/n
    if not getattr(face,'omit_panel',False):face(u,at,z+h*.5,w,.106,h,'#304953')
    for j in range(n+1):
        k=u+(j-n/2)*pitch
        face(k,at+.064,z+h*.5,.064,.133,h+.021,alloy)
        if j%2:handles(face,k,at+.122,z)
    for t,b in [(.078,.136),(h-.27,.075),(h,.084)]:
        face(u,at+.069,z+t,w+.071,.14,b,zinc)
    face(u,at+.079,z+1.11,w,.066,.088,'#7595a0')
    for k in [-1,1]:face(u+k*(w*.5+.073),at*.51+.019,z+h*.5,.086,at+.192,h+.078,iron)
def louvre(face,u,z,w,h,at,n=8):
    face(u,at,z,w,.143,h,seal)
    for s in [-1,1]:face(u+s*(w/2-.038),at+.093,z,.078,.158,h,alloy)
    for k in range(n):
        face(u,at+.116,z+h*((k+.5)/n-.5),w-.141,.123,h/n*.38,zinc)
    face(u,at+.167,z+h*.5,w+.115,.39,.065,cream)
    face(u,at+.102,z-h*.5,w+.059,.245,.062,iron)
def drain(m,face,u,lo,top,at=.171,r=.058,color=grey):
    # Local facade coordinates make the offset and bends follow the same plane.
    P=face.point
    m.beam(P(u,at,lo+.119),P(u,at,top-.113),r,color,8)
    m.beam(P(u,at,lo+.133),P(u,at+.197,lo+.027),r,color,8)
    m.beam(P(u,at,top-.142),P(u,.012,top-.01),r,color,8)
    m.beam(P(u,at+.155,lo+.045),P(u,at+.224,lo+.009),r+.012,iron,8)
    for j in range(max(1,round((top-lo)/3.1))):
        z=lo+.551+j*3.084
        if z>top-.115:break
        face(u,at*.467,z,.103,at,.091,iron)
        m.cyl(*P(u,at,z),r+.014,.105,iron,8)
def skins(m,x,y,w,d,z,n):
    # Roof-top duct with service grille, drip cap and paired maintenance doors.
    from featured import _wall
    m.box(x,y,z+.581,w,d,1.162,'#bdbfb5')
    m.box(x,y,z+1.181,w+.14,d+.19,.121,alloy)
    for f in (_wall(m,x,y-d*.5,0),_wall(m,x,y+d*.5,2)):
        for j in range(n):
            louvre(f,w*((j+.5)/n-.5),z+.641,w/n-.197,.719,.056,6)
def refine(m,i,v):
    if i==267624861:activity(m)
    elif i==284161542:canteen(m)
    elif i in (686068242,686068854,686069052,1135360053):labs(m,i,v)
def activity(m):
    from featured import _wall
    from commons_ustc import ribbon
    bronze='#7d5945';cap='#e9d2b7'
    # Western suspended hall. Narrow clerestories within a deep, flared sill.
    w=_wall(m,-29.91,0,3)
    for j in range(4):
        u=-8.19+(j+.5)*5.125
        for dy in (-1.5,-.5,.5,1.5):
            w(u+dy,.31,16.64,.058,.122,.316,bronze)
        for du in (-2.36,2.36):w(u+du,.163,16.685,.132,.403,.592,cap)
    for z in [8.66,17.89]:w(2.06,.077,z,22.14,.196,.094,bronze)
    # Cap every open corner of the terracotta curtain wall.
    for u in (-8.82,12.94):
        w(u,.048,13.18,.15,.136,9.16,cap)
    nf=_wall(m,0,24.96,2)
    for k in range(4):
        u=7.04*k-1.59
        frame(m,nf.point,u,3.03,5.87,4.41,.095,bronze,.193,.123,True)
        for j in [-2,-1,0,1,2]:
            nf(u+.978*j,.235,3.03,.063,.145,4.38,iron)
        for z in (1.24,4.67):nf(u,.201,z,5.82,.078,.077,iron)
        for j in (-1,1):
            nf(u+3.062*j,.102,8.93,.137,.453,1.99,cap)
        if k<3:
            drain(m,nf,u+3.52,.17,11.76,.174,.061,bronze)
            lamp(nf,u+3.77,5.2,.041)
    nw=_wall(m,-23.48,0,3)
    for u in (-12.2,-20.46):
        ribbon(nw,u,8.93,6.5,1.71,6)
        for z in (3.25,8.93):
            frame(m,nw.point,u,z,6.5,1.73,.182,bronze,.182,.076,False)
    drain(m,nw,-24.44,.17,11.74,.196,.063,bronze)
    # Plinths and flashing tie the rooftop pergola and its planters to the deck.
    for j in range(5):
        x=-19.8+j*3.74
        m.box(x,14.05,12.234,3.24,2.16,.496,'#9d7259')
        m.box(x,14.05,12.481,3.35,2.28,.128,cap)
        m.box(x,14.05,12.553,3.18,2.08,.041,'#594635')
    for y in [10.57,24.44]:
        for j in range(9):
            x=-23.+3.42*j
            m.box(x,y,12.183,.43,.43,.512,grey)
            m.box(x,y,12.435,.49,.49,.086,cream)
        for z in [12.91,13.39]:
            m.box(-9.328,y,z,27.49,.096,.064,alloy)
    east=_wall(m,29.89,0,1)
    for u in (-21.94,0,21.94):drain(m,east,u,.16,22.85,.156,.058,bronze)
    for u in (-16.32,-5.38,5.38,16.32):
        for k in range(6):
            z=2.24+3.73*k
            frame(m,east.point,u,z,8.86,1.57,.189,bronze,.144,.079)
    south=_wall(m,0,-25.02)
    for u in [-13.56,5.12]:
        entry(south,u,.095,4.024,.493,2.826)
        for s in (-1,1):
            m.beam(south.point(u+s*2.95,.027,4.96),south.point(u+s*2.95,2.274,4.108),.042,iron)
        south(u,2.45,3.989,7.41,.071,.147,bronze)
        south(u,1.189,3.821,2.19,.356,.165,iron)
        south(u,1.189,3.738,2.1,.283,.064,'#f4e6d1')
    for u in (-22.16,15.21):drain(m,south,u,.164,12.2,.154,.064,bronze)

def canteen(m):
    from featured import _wall
    red='#994f43'
    w=_wall(m,-19.18,0,3)
    # Paired accents on the broad side piers. Keep the clear width of the flight.
    for u in (-.42,16.84):
        for z,h,d in [(.44,.885,.154),(.94,.102,.238),(9.31,.243,.202)]:
            w(u,2.961,z,1.19,d,h,red)
        lamp(w,u,3.76,2.935)
    for k in range(11):
        w(1.54+1.332*k,.618,6.62,.079,.155,5.97,'#728889')
    for z in (5.94,8.49):w(8.2,.621,z,13.38,.155,.144,alloy)
    w(8.23,3.104,9.762,18.12,.144,.132,red)
    w(8.23,3.037,11.529,18.21,.472,.151,cream)
    q=_wall(m,-19.18,-18.23,0)
    for t in (3.683,7.8):louvre(q,t,6.55,2.87,2.44,.067,14)
    service=_wall(m,-37.1,0,3)
    louvre(service,.647,6.485,3.46,1.26,.061,10)
    entry(service,.622,.067,2.56,.149,2.899,2)
    service(.622,.713,3.26,3.56,1.44,.176,cream)
    for x0,x1,n in ((-33.35,-20.54,2),(-7.59,33.08,7)):
        rear=_wall(m,0,23.84,2)
        for j in range(n):
            u=-x0-(j+.5)*(x1-x0)/n
            if j==0:
                entry(rear,u,.125,3.69,.055)
                rear(u,.978,3.997,4.41,2.07,.209,cream)
            elif j%2:louvre(rear,u,6.68,3.94,1.99,.055,12)
    east=_wall(m,36.81,0,1)
    for u in (-23.54,-8.32):drain(m,east,u,.144,10.387,.169,.059,red)
    s=_wall(m,0,-23.96)
    for j in range(6):
        u=-3.94+7.37*j
        for z in (2.59,7.5):
            frame(m,s.point,u,z,6.56,2.76,.178,red,.181,.073)
            s(u,.313,z+1.493,6.74,.75,.139,cream)
            for dx in (-2.964,2.964):
                m.beam(s.point(u+dx,.039,z+1.974),s.point(u+dx,.61,z+1.56),.035,iron,6)
    for x in (-2,10.98,24.07):
        for q in (0,2):
            vent=_wall(m,x,-16+(q-1)*1.565,q)
            for k in (-1,1):louvre(vent,k*1.33,11.406,2.48,.912,.053,7)

def labs(m,i,v):
    from featured import _wall
    w,d=v['w'],v['d']
    if i==686068242:
        f=_wall(m,0,-d*.5+1.09)
        f.omit_panel=True
        for u in (-2.184,8.495,13.832):
            entry(f,u,.49,3.41,.224,2.946)
        for k in range(9):
            u=5.825+(k-4)*48.05/9
            f(u,.617,.485,1.34,.061,.158,alloy)
            lamp(f,u,3.722,.614)
        for u in (-5.5,-.18,5.14,10.46,15.78):
            f(u,2.131,4.227,.145,4.53,.138,iron)
            for dist in (1.2,3.1):f(u,dist,4.15,.351,.881,.095,cream)
        f(5.22,4.455,4.419,24.59,.088,.17,iron)
        for u in (32.558,-20.106):
            for k in range(2):
                louvre(f,u,2.066+3.621*k,.854,2.69,.062,15)
    elif i==1135360053:
        f=_wall(m,0,-d*.5+4.44)
        for u in (-8.96,-2.98,8.96):entry(f,u,1.02,4.158,.222,3.036)
        for j in range(-3,4):
            x=j*(w+3.2-.82)/7
            for z in (1.049 if abs(j)<3 else .112,10.3):
                m.cyl(x,-6.07,z,.709,.212,iron,16)
        for u in [-11.73,-5.85,0,5.85,11.73]:
            f(u,3.724,17.16,.106,.164,10.81,alloy)
    else:
        x1=-w*.5+(3.1 if i==686068854 else .2)
        x2=w*.5-.91; span=x2-x1; pitch=(span-6)/15
        for q in (0,2):
            f=_wall(m,(x1+x2)/2,(q-1)*(d-2.11)*.5,q)
            for t in (-4.5,4.5):
                u=t*pitch
                entry(f,u,.109,pitch-1.43,.748,3.144)
                f(u,1.416,3.646,pitch-.47,2.41,.176,alloy)
                for s in (-1,1):
                    m.beam(f.point(u+s*1.263,.493,4.48),f.point(u+s*1.263,2.441,3.72),.033,iron)
            for k in range(-7,8):
                u=k*pitch
                f(u,1.003,.245,.937,.129,.493,iron)
                if k%2:lamp(f,u,3.45,1.016)
            for s in (-1,1):
                x=s*(span*.5-1.09)
                if q==0 and s<0:continue
                for z in (2.437,6.395):louvre(f,x,z,1.57,2.49,1.119 if s>0 else .067,14)

