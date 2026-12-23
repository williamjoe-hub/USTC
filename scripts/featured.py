"""East campus landmarks. Facade coordinates u face right, v faces outside.
Plan units and local rotations from OpenStreetMap ways dated at extraction in ways.json.
Exteriors reconstructed from the campus photos at sz.ustc.edu.cn/wdxz_show/61.html,
lib.ustc.edu.cn/本馆概况/东区图书馆简介/, news.ustc.edu.cn/info/1056/85636.htm
and the Wikimedia Commons USTC H2O Auditorium photo. No photographs embedded.
Unseen elevations, roof equipment, dimensions of openings and heights are estimates.
"""
from math import cos, sin, pi, sqrt

clay, terracotta, brick, tile = '#b65e40', '#c7734f', '#9c5039', '#db9263'
chalk, ivory, travertine, stone = '#efeee6','#e7dfcd','#d7c7ac','#c9c2b7'
roof, ash, slate, steel = '#a8aaa7','#929a9c','#44505a','#727f83'
glass, sky, night, azure = '#466677','#7599a8','#2c4453','#568497'
alloy, silver, shadow = '#e0ded8','#bbc3c6','#85634c'

def _line(start, width, n):
    return (start + width*(i+.5)/n for i in range(n))

def _wall(m,x,y,q=0):
    # Planes in quarter turns from -Y. Keeps corner mullions square.
    c,s = (1,0,-1,0)[q], (0,1,0,-1)[q]
    def wall(u,v,z,w,d,h,col):
        m.box(x+c*u+s*v, y+s*u-c*v, z,w,d,h,col, q*pi/2)
    wall.point=lambda u,v,z:(x+c*u+s*v,y+s*u-c*v,z)
    wall.mesh=m
    return wall

def _curtain(wall,u,z,w,h,nx,nz,frame=steel,tint=glass,v=.04,bar=.12):
    if tint=='#507b7e':
        from vestibule6 import glazing
        glazing(wall,u,v+.055,z,w,h)
    else:wall(u,v,z,w,.11,h,tint)
    for i in range(nx+1):
        wall(u+w*(i/nx-.5),v+.082,z,bar,.14,h,frame)
    for j in range(nz+1):
        wall(u,v+.088,z+h*(j/nz-.5),w,.15,bar,frame)

def _window(wall,u,z,w,h,frame=stone,fancy=False):
    from facade5 import frame as reveal, panel
    tint=['#496372','#385265','#587485','#5e777f','#4d6871'][int(abs(8.52*u+3.41*z))%5]
    panel(wall.mesh,wall.point,u,.073,z,w+.014,h+.016,tint)
    reveal(wall.mesh,wall.point,u,z,w,h,.073,frame,.117,.088,not fancy and z<6.76)
    wall(u,.118,z,.067,.114,h,frame)
    if not fancy and z<8.6:panel(wall.mesh,wall.point,u,.1595,z+h*.27,w,.069,frame)
    if fancy:
        wall(u,.151,z+h*.225,w,.082,.076,frame)
        wall(u,.174,z-h*.5-.057,w+.32,.36,.115,ivory)

def _rim(m,x,y,w,d,z,finish=stone,h=.47):
    m.box(x,y,z-.075,w-.12,d-.12,.20,roof)
    for a in (-1,1):
        m.box(x,y+a*(d/2-.12),z+h*.44,w,.24,h,finish)
        m.box(x+a*(w/2-.12),y,z+h*.44,.24,d-.48,h,finish)
        m.box(x,y+a*(d/2-.12),z+h*.94-.011,w+.092,.335,.045,'#888f90')
        m.box(x+a*(w/2-.12),y,z+h*.94-.011,.333,max(.029,d-.589),.045,'#888f90')

def _mechanical(m,x,y,z,count=3):
    for u in _line(x-1.1*count,2.2*count,count):
        m.box(u,y,z+.47,1.92,2.12,.99,silver)
        m.cyl(u,y,z+1,.72,.11,slate,12)
        for k in range(6):
            a=k*pi/3
            m.box(u+.384*cos(a),y+.384*sin(a),z+1.071,.498,.142,.045,steel,a+.264)
        for r in [-1,1]:
            m.box(u,y+.927*r,z+.069,2.197,.164,.192,slate)
            m.box(u+r*.723,y-1.102,z+.472,.09,.126,.919,ash)
        m.box(u,y+1.077,z+.423,1.465,.05,.594,steel)
        for k in range(4):
            m.box(u,y+1.119,z+.183+k*.147,1.512,.105,.051,silver)
        m.box(u,y,z+.943,1.99,2.18,.092,alloy)
        m.cyl(u,y,z+1.08,.19,.075,alloy,8)
        for i in range(3):
            m.box(u,y-1.095,z+.3+.17*i,1.58,.08,.086,steel)

def _steps(m,x,y,w,run,h,n):
    # y = top landing edge, decreasing toward street
    for i in range(n):
        z=h*(i+1)/n
        m.box(x,y-run+(i+.5)*run/n,z/2,w,run/n,z,stone)
        m.box(x,y-run+(i+.044)*run/n,z-.023,w+.01,.069,.049,ivory)

def _rail(m,x,y,run,h,width=.34):
    # Solid cheek wall and raised coping along the stairs.
    for dz,col,pad in ((0,stone,0),(.085,chalk,.042)):
        t=width*.5+pad
        a,b=y-run,y
        verts=[(x+u,v,z) for u in (-t,t)
               for v,z in ((a,0 if dz==0 else .93),(b,0 if dz==0 else .93+h),
                           (b,h+.95+dz),(a,.95+dz))]
        m.add(verts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),
                     (2,3,7,6),(3,0,4,7)],col)

def library(m,w=122.72,d=34.14,h=26.4):
    """East Library, 6 floors. Split entrance to L2, with a lower underpass."""
    floor=(h-1.2)/6
    # Glazed link and spine, stepped in plan toward the older building.
    # Leave 3.9 m of actual depth behind both glazing banks and keep the
    # brick structure at the sides and the upper part of the original spine.
    m.box(0,6.35,11.8,25,21.30,23.6,terracotta)
    m.box(0,-6.25,17.975,25,3.90,11.25,terracotta)
    for sign in (-1,1):m.box(sign*9.72,-6.25,6.18,5.56,3.90,12.36,terracotta)
    _rim(m,0,4.4,25,25.2,23.6)
    m.box(0,1.85,18.625,13.99,20.3,12.55,ash)
    rear=_wall(m,0,17,2)
    for u in _line(-12,24,10):
        for j in range(2,6):
            _window(rear,u,(j+.32)*floor,1.55,2.32,ivory)
    m.box(0,17.17,23.65,25.27,.54,.36,alloy)
    for s in (-1,1):
        # Offset service towers, envelope and staggered rear bays.
        m.box(s*13,-1.1,h*.5,12.1,28.85,h,clay)
        _rim(m,s*13,-1.1,12.1,28.85,h,brick)
        m.box(s*24.05,.66,10.35,10.1,25.55,20.7,terracotta)
        m.box(s*38.1,-2.91,10.34,38.4,23.96,20.68,terracotta)
        _rim(m,s*38.1,-2.91,38.4,23.96,20.68,ivory)
        m.box(s*35.84,-1.19,21.99,32.9,17.81,3.24,ivory)
        _rim(m,s*35.84,-1.19,32.9,17.81,23.61,alloy)
        for q,y in ((0,-10.095),(2,7.715)):
            top=_wall(m,s*35.84,y,q)
            _curtain(top,0,22.05,31.8,2.56,25,2,alloy,sky)
            for u in _line(-16.44,32.88,7):
                top(u,.21,22.09,.26,.5,3.16,ivory)
        # Tall narrow slits on the paired main stair shafts.
        for j in range(1,6):
            _window(_wall(m,s*12.7,-15.525),0,(j+.5)*floor,1.01,2.75,brick)
        m.box(s*12.7,-15.58,1.68,1.82,.22,3.35,slate)
        m.box(s*12.7,-16.14,3.32,2.5,1.51,.17,steel)
        m.box(s*54.52,-14.98,10.57,5.67,1.03,21.15,clay)
        # Four monumental brick bays on each wing. Ground level sits back.
        center=s*35.78
        front=_wall(m,center,-14.89)
        _curtain(front,0,2.11,31.5,3.62,17,1,ash,night)
        front(0,.46,12.43,31.88,1.24,16.82,travertine)
        for i in range(5):
            front((i-2)*8.1,1.03,12.29,1.19,1.91,16.94,terracotta)
            front((i-2)*8.1,.22,2.05,.72,.57,4.1,stone)
        for z in (4.12,20.65):
            front(0,1.08,z,33.59,2.04,.73,terracotta)
        for bay in _line(-16.2,32.4,4):
            for j in range(4):
                z=6.36+4.05*j
                _curtain(front,bay,z,6.42,3.14,5,1,ivory,glass,v=1.1)
                front(bay,1.235,z+.73,6.42,.16,.12,ivory)
                front(bay,1.21,z-1.59,6.62,.48,.16,ivory)
        for j in range(1,5):
            front(0,1.15,4.37+j*4.05,31.7,.25,.22,ivory)
        # End stair blocks and ribbon glazing along outer and rear elevations.
        side=_wall(m,s*57.3,-2.91,1 if s>0 else 3)
        for j in range(5):
            for u in (-8,8):
                _curtain(side,u,2.3+4.09*j,6.17,2.57,4,1,ivory)
        m.box(s*59.3,-2.77,10.99,4.02,8.68,21.98,clay)
        _rim(m,s*59.3,-2.77,4.02,8.68,21.98,brick)
        _curtain(_wall(m,s*61.31,-2.77,1 if s>0 else 3),0,11,3.5,19.9,3,10,alloy)
        for cx,cy,l in ((43.12,9.07,26.72),(24,13.435,8.85)):
            facade=_wall(m,s*cx,cy,2)
            for j in range(5):
                _curtain(facade,0,2.25+4.08*j,l,2.18,round(l/1.86),1,ivory)
        _mechanical(m,s*30,2,23.63)
        _mechanical(m,s*40,2,23.63)
        m.box(s*14.52,3.4,h+.58,5.7,6,1.17,terracotta)
        _rim(m,s*14.52,3.4,5.7,6,h+1.17,alloy,.25)
    # Recessed glass lobby behind a four-stage stone portal.
    f=_wall(m,0,-8.3)
    from vestibule6 import hall,glazing
    from closeup import handles,ceiling
    from front6 import awning
    # Main threshold: 4.04 m over the pavement. The flanking leaves and
    # central glass are separate panes with a full-height return behind.
    hall(f,0,4.042,13.75,8.228,3.917,'library')
    hall(f,0,.024,4.47,3.77,3.875,'library')
    f(0,-1.925,3.93,13.95,3.936,.224,stone)
    for t in (-1,1):
        f(t*4.61,-1.93,1.936,4.74,3.93,3.88,stone)
    # A double-height gallery behind fine aluminium framing, parametrised
    # from the two symmetric door widths in the library's front photograph.
    for z in (6.79,8.052,9.413,10.791,12.232):
        f(0,.142,z,13.55,.137,.085,slate)
        f(0,.217,z+.017,13.55,.027,.032,'#788889')
    for j in range(13):
        x=(j-6)*1.106
        f(x,.128,9.514,.072,.138,5.471,slate)
        f(x,.206,9.514,.034,.033,5.461,'#84908e')
        if j==12:continue
        glazing(f,x+.553,.116,9.511,1.092,5.411)
    for j in range(4):
        glazing(f,(j-1.5)*1.088,.134,5.421,1.077,2.695)
    for j in range(5):f((j-2)*1.088,.181,5.422,.071,.113,2.744,slate)
    f(0,.171,4.235,4.292,.155,.367,steel)
    # Lower reading room entry recessed under the two flights.
    for j in range(5):
        x=(j-2)*.886
        f(x,.124,1.876,.077,.13,3.702,'#39484c')
        if j<4:glazing(f,x+.443,.084,1.884,.875,3.646)
    for z in (.136,2.596,3.664):
        f(0,.135,z,4.448,.136,.154,steel)
    for x in (-.886,.886):handles(f,x,.155,.071)
    f(0,.18,1.116,4.411,.061,.072,'#647e87')
    ceiling(m,0,-11.797,4.528,6.603,3.781)
    for s in (-1,1):
        u=s*4.05
        glazing(f,s*6.311,.122,5.427,.772,2.669)
        for j in range(5):
            x=u+(j-2)*.9375
            f(x,.315,5.425,.078,.184,2.762,steel)
            f(x,.411,5.425,.028,.027,2.712,'#bec4be')
            if j==4:continue
            glazing(f,x+.46875,.297,5.417,.922,2.708)
            for z in (4.436,6.345):
                f(x+.108,.42,z,.132,.059,.059,'#b2aaa0')
                f(x+.849,.42,z,.122,.055,.051,'#b2aaa0')
            f(x+.469,.411,6.616,.429,.067,.082,steel)
            f(x+.469,.461,6.621,.327,.053,.061,silver)
        f(u,.345,6.762,3.859,.311,.166,'#5a6466')
        f(u,.238,6.904,3.892,.511,.058,silver)
        # Narrow shelving on both sides of the upper gallery, visible from
        # the approach. No labels or display text reconstructed by guess.
        for floorz in (4.061,7.725):
            cx=s*5.681
            f(cx,-3.417,floorz+1.064,1.775,.47,2.114,'#855e48')
            for j in range(5):
                z=floorz+.092+.396*j
                f(cx,-3.127,z,1.778,.624,.064,'#936746')
                for k in range(13):
                    bh=.245+.021*((k+2*j)%4)
                    f(cx+(k-6)*.123,-3.021,z+.027+bh/2,.113,.289,bh,
                      ['#936146','#586975','#8b5236','#52635b','#b29267'][(k*3+j)%5])
        # Upper wall reveals and narrow metal flanking trims at the ends.
        f(6.666*s,.145,8.127,.138,.231,8.127,'#465759')
        for j in range(7):
            f(s*6.669,3.853,4.562+1.104*j,.063,7.173,.027,'#c6bfae')
        m.box(s*7.79,-12.04,6.06,2.21,7.54,12.12,ivory)
        m.box(s*5.06,-11.68,2.02,5.5,7,4.04,stone)
    m.box(0,-11.69,13.61,14.66,7.05,2.64,ivory)
    m.box(0,-12.11,21.98,14.18,7.67,5.42,alloy)
    m.box(0,-11.67,17.08,14.04,6.92,4.5,night)
    upper=_wall(m,0,-15.13)
    _curtain(upper,0,17.11,13.88,4.23,10,3,steel,azure)
    for x in (-4.164,0,4.164):
        awning(m,upper.point,x-1.316,x-.069,16.489,17.743,slate,.311)
        awning(m,upper.point,x+.069,x+1.316,16.489,17.743,slate,.311)
    for i in range(4):
        x=6.87+.46*i
        y=-14.94-.52*i
        z=12.43+.61*i
        m.box(0,y,z,x*2+.52,.86,.58,alloy)
        for s in (-1,1):
            m.box(s*x,y,z*.5,.53,.86,z,alloy)
    m.text('图 书 馆',0,-16.04,22.06,8.36,1.67,'#b68a38')
    for i in range(1,9):
        m.box(14.12*(i/9-.5),-15.96,21.98,.025,.05,5.36,silver)
    for i in range(1,5):
        m.box(0,-15.96,19.27+1.084*i,14.06,.05,.029,silver)
    ceiling(m,0,-11.73,12.88,6.42,12.285)
    for side in [-1,1]:
        u=side*4.05
        # Recessed entrance with divided leaves, kick plates and safety markings.
        for shift in (-.9375,.9375):handles(f,u+shift,.468,4.04)
        f(u,.481,4.154,3.727,.109,.16,steel)
        f(u,.467,5.196,3.69,.051,.087,'#7a969d')
        for j in range(10):f(side*7.734,7.638,.67+j*1.14,1.511,.041,.019,'#bdbbb3')
        for j in range(3):
            m.box(side*4.49,-10.235-j*1.77,4.041,4.21,.023,.006,'#918a82')
        for dx in (-1.66,-.84,0,.84,1.66):
            m.box(side*4.52+dx,-11.85,4.04,.015,6.51,.005,'#918a82')
        # Segmented mullion anchors and cladding joints on the two stair shafts.
        for j in range(6):
            m.box(side*12.7,-15.54,3.88+4.18*j,12.01,.048,.044,'#a3563e')
            if j:
                for sign in [-1,1]:
                    m.box(side*12.7+sign*.67,-15.60,(j+.5)*floor,.172,.36,2.98,'#c98564')
        for dx in [-3.3,3.3]:
            x=side*12.7+dx
            m.box(x,-15.55,13.02,.17,.29,25.84,'#a55137')
            for j in range(6):m.box(x,-15.59,2.37+j*4.08,.25,.38,.062,'#b77152')
    # The split stair extends beyond the OSM wall outline.
    m.box(0,-11.72,3.96,5.03,7.0,.33,stone)
    m.box(0,-15.18,4.45,4.89,.16,.81,sky)
    m.box(0,-15.19,4.89,4.97,.17,.11,steel)
    for s in (-1,1):
        _steps(m,s*5.06,-15.14,5.23,7.75,4.04,24)
        for x in (2.42,7.75):
            _rail(m,x*s,-15.14,7.75,4.04)
            m.beam((s*x,-22.87,1.18),(s*x,-15.14,5.22),.042,steel,9)
            for k in range(6):
                m.cyl(x*s,-22.87+1.545*k,1.092+.807*k,.031,.191,steel,8)
        for j in range(24):
            y=-22.89+j*7.75/24
            z=4.04*(j+1)/24
            for dd in [.082,.116]:
                m.box(s*5.06,y+dd,z,4.88,.019,.004,'#89867e')
            for dx in (-1.46,0,1.46):
                m.box(s*5.06+dx,y+.16,z,.012,.318,.004,'#a09b8f')
        for i in range(4):
            m.cyl(s*(2.14+i*1.25),-11.4,12.237,.18,.114,chalk,8)


def old_library(m,w=117.1,d=32.02,h=17.6):
    """207, looking south from Guo Moruo Plaza. Wings project over 6 m."""
    # The north aerial (campus panorama scene 0) shows an open grid only
    # above the east stack, and a stepped flat-roofed lantern over the hall.
    coping='#839199'
    fired='#ad6148'
    # Centre crowds slightly toward the west half of the plan.
    m.box(0,-.57,8.32,49.1,16.66,16.64,clay)
    m.box(0,12.31,5.5,7.73,9.12,11,clay)
    _rim(m,0,12.31,7.73,9.12,11,ivory)
    for s in (-1,1):
        for j in range(3):
            _curtain(_wall(m,3.865*s,12.2,1 if s>0 else 3),0,2.02+3.62*j,7.8,2.33,6,1,ivory)
    _rim(m,0,-.57,49.1,16.66,16.64,ivory)
    for s in (-1,1):
        depth=17.31 if s<0 else 14.65
        cy=-15.71+depth/2
        x=s*37.91
        m.box(x,cy,6.53,41.21,depth,13.06,clay)
        m.box(x,cy,.36,41.47,depth+.34,.72,shadow)
        m.box(x,cy,13.05,42.08,depth+.87,.45,coping)
        _rim(m,x,cy,41.57,depth+.39,13.35,coping,.49)
        # Top lights, vertical brick fins and paired divided windows.
        f=_wall(m,x,-15.71)
        for j in range(3):
            for u in _line(-16.4+1.05*s,32.8,13):
                _window(f,u,2.69+4.01*j,1.56,2.48,'#67473c')
                if j:
                    f(u,.29,1.06+4.01*j,1.63,.47,1.15,fired)
                    for z in (.79,1.05,1.31):
                        f(u,.539,z+4.01*j,1.49,.064,.06,terracotta)
        for k in range(14):
            f((k-6.5)*32.8/13+1.05*s,.195,8.49,.38,.48,8.76,terracotta)
        f(-18.08*s,.29,6.47,4.73,.66,12.89,coping)
        for u in (-19.99,19.99):
            f(u,.41,6.31,.88,.97,12.62,terracotta)
        f(0,.16,4.14,41.1,.36,.14,brick)
        g=_wall(m,x,cy+depth/2,2)
        for j in range(3):
            for u in _line(-12.83,32.12,10):
                _window(g,s*u,2.69+4.01*j,1.75,2.68,ivory)
        end=_wall(m,x+s*20.605,cy,1 if s>0 else 3)
        for j in range(3):
            for u in _line(-depth/2+.5,depth-1,5):
                _window(end,u,2.69+4.01*j,1.57,2.52,travertine)
        for i in range(3):
            m.box(s*17.26,-12.62,2.46+i*4, .15,4.11,2.52,glass)
            m.box(s*17.14,-12.62,2.46+i*4,.12,.11,2.52,ivory)
        if s<0:
            for u in _line(-54.6,29.4,13):
                m.box(u,cy,13.99,.16,15.03,.18,'#755845')
                for v in _line(cy-7.5,15,6):
                    m.box(u,v,13.64,.21,.24,.67,'#90725d')
            for v in _line(cy-7.5,15,6):
                m.box(-39.9,v,14.04,29.41,.15,.17,'#795e4f')
    # Central raised entrance and taller roof.
    f=_wall(m,0,-8.9)
    for i in range(3):
        for u in _line(-16.3,32.6,11):
            _window(f,u,6.45+4.03*i,1.56,2.53,'#654137')
            if i<2:f(u,.28,8.28+4.03*i,1.68,.54,1.25,fired)
    for x in (-21,21):
        for u in _line(x-3.6,7.2,3):
            _window(f,u,14.51,1.48,2.59,'#654137')
    for i in range(12):
        f((i-5.5)*32.6/11,.19,10.5,.48,.71,12.26,terracotta)
    _curtain(f,0,2.37,30.38,3.9,21,2,steel,night)
    f(0,.28,16.73,49.21,.67,.61,coping)
    f(0,3.46,4.34,35.42,7.23,.61,ivory)
    f(0,3.4,4.71,34.86,7.05,.13,slate)
    for u in _line(-17,34,32):f(u,3.4,4.87,.14,7.1,.23,shadow)
    for v in _line(.1,6.9,8):f(0,v,4.96,34.5,.1,.13,brick)
    for x in (-13.53,-8.97,8.97,13.53):
        m.box(x,-14.87,2.33,.55,.55,3.45,terracotta)
    m.box(0,-12.4,.35,34.7,7.16,.7,stone)
    _steps(m,0,-15.98,34.6,1.63,.7,5)
    for x in (-6,0,6):
        _curtain(f,x,2.23,4.86,3.02,4,1,alloy,glass,v=.28)
    m.box(0,1.18,17.73,33.2,6.86,2.17,clay)
    _rim(m,0,1.18,33.2,6.86,18.83,coping,.22)
    for u in _line(-14.35,28.7,15):
        m.box(u,-2.32,17.79,1.38,.17,1.63,night)
    m.box(0,-2.79,18.81,34.51,1.78,.18,ivory)
    m.box(0,-3.63,18.61,34.51,.18,.32,alloy)
    m.box(0,1.3,19.13,22.71,5.73,.58,stone)
    _rim(m,0,1.3,22.71,5.73,19.42,shadow,.17)
    r=_wall(m,0,7.76,2)
    for j in range(4):
        for u in _line(-22.22,44.44,14):
            if abs(u)>4:
                _window(r,u,2.65+j*4.02,1.8,2.62,ivory)

def water_hall(m,w=28.38,d=31.94,h=12):
    """West entry, elevated white auditorium over the lake to the east."""
    m.box(.6,-7.12,.28,18.96,17.86,.56,stone)
    m.box(.6,-5.72,4.89,18.72,15.21,8.86,ivory)
    m.box(-4.34,-7.17,6.01,8.98,16.12,12.02,clay)
    _rim(m,-4.34,-7.17,8.98,16.12,12.02,brick,.33)
    m.box(-4.57,-15.41,7.86,6.15,.53,6.81,alloy)
    for i in range(4):
        m.box(-4.57,-15.68,5.75+i*1.52,6.17,.044,.04,silver)
    _curtain(_wall(m,-4.57,-15.23),0,2.31,6.01,3.84,6,2,slate,glass)
    m.box(4.78,-13.99,7.63,9.51,1.57,3.51,chalk)
    m.box(9.57,-13.89,3.01,.67,1.33,6.02,chalk)
    m.text('水上报告厅',5.64,-14.82,7.57,4.93,.91,'#233748')
    m.text('H2O Auditorium',5.64,-14.82,6.67,4.93,.43,'#233748')
    _curtain(_wall(m,4.78,-13.325),0,3.24,9.35,5.39,6,2,slate,glass)
    _steps(m,4.68,-16.05,10.64,1.34,.56,4)
    _rim(m,4.86,-5.7,10.2,15.13,9.32,alloy,.31)
    for s in (-1,1):
        x=9.96 if s>0 else -8.83
        f=_wall(m,x,-6.44,1 if s>0 else 3)
        for j in range(2):
            _curtain(f,0,2.8+4.15*j,11.52,2.89,8,2,steel,glass)
        f(0,.13,4.62,12.45,.39,.43,chalk)
    # Cantilever and piles, including slab above water level.
    for y in (4.14,9.54,14.51):
        for x in (-9.55,-3,3,12.47):
            m.cyl(x,y,.73,.34,1.87,ash,10)
    m.box(1.65,8.93,1.65,25.09,14.07,1.19,chalk)
    m.box(1.65,8.87,6.39,24.35,13.68,8.42,stone)
    m.box(1.65,8.95,9.89,25.09,13.98,1.94,chalk)
    _rim(m,1.65,8.95,25.09,13.98,10.86,chalk,.32)
    m.box(-12.35,6.33,5.74,3.62,9.77,9.02,chalk)
    _rim(m,-12.35,6.33,3.62,9.77,10.25,alloy,.32)
    north=_wall(m,-14.16,6.33,3)
    for z in (4.08,7.72):
        _curtain(north,0,z,8.54,2.25,6,2,alloy,glass)
    for u in (-3.8,3.8):
        m.cyl(-13.11,6.33+u,.88,.29,1.92,ash,10)
    for q,x in ((1,13.825),(3,-10.525),(2,1.65)):
        a=8.87 if q!=2 else 15.71
        l=12.82 if q!=2 else 23.87
        f=_wall(m,x,a,q)
        _curtain(f,0,6.88,l,4.26,round(l/1.4),3,silver,glass)
        f(0,.35,4.73,l+.34,.93,.23,alloy)
        for u in _line(-l*.5,l,round(l/2.6)):
            f(u,.31,6.86,.15,.45,4.25,chalk)
        f(0,.36,2.08,l+.67,.91,1.39,chalk)
        f(0,.13,3.72,l,.31,1.92,ivory)
        for u in _line(-l*.5,l,round(l/3)):
            f(u,.23,3.55,.46,.39,2.16,ash)
    _mechanical(m,-4.6,-3,12.07,2)


def _molecular_screen(m,x,y,q,width,height,base,cols=6,cut=0):
    """Framed screen of hexagonal rings with staggered long molecular bonds.
    q is either 0 (south) or 3 (west). Each wall has its own curtain beneath.
    """
    wall=_wall(m,x,y,q)
    _curtain(wall,0,base+height/2,width,height,cols*2,round(height/2.15),steel,glass)
    c,s=(1,0) if q==0 else (0,-1)
    def point(u,z,depth=.41):
        return (x+c*u+s*depth,y+s*u-c*depth,z)
    def strip(a,b,thick):
        u0,z0=a;u1,z1=b
        du,dz=u1-u0,z1-z0
        k=thick*.5/sqrt(du*du+dz*dz)
        p=(-dz*k,du*k)
        vs=[(u0-p[0],z0-p[1]),(u1-p[0],z1-p[1]),(u1+p[0],z1+p[1]),(u0+p[0],z0+p[1])]
        m.add([point(*t,d) for d in (.278,.41) for t in vs],
              [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],chalk)
    # Alternating offset rows of flat vertical segments. Some cells join into long slots.
    dx=width/(cols+.5); r=dx/sqrt(3)
    rows=int((height-2*r)/(1.5*r))+1
    z0=base+(height-1.5*r*(rows-1))*.5
    slots=[(dx*(i+.5+.5*(j%2))-width*.5,z0+1.5*r*j)
           for j in range(1,rows-2,4) for i in range(cols) if (i+j//4)%3==1]
    drawn=set()
    for j in range(rows):
        for i in range(cols):
            u=-width*.5+dx*(.5+i+.5*(j%2))
            z=z0+1.5*r*j
            if cut and z<base+height*.68 and i<cut: continue
            ring=[(u+r*sin(k*pi/3),z+r*cos(k*pi/3)) for k in range(6)]
            for k in range(6):
                a,b=ring[k],ring[(k+1)%6]
                key=(round((a[0]+b[0])*.5,3),round((a[1]+b[1])*.5,3))
                if key in drawn:continue
                drawn.add(key)
                if any(abs(key[0]-u0)<dx*.48 and z1+.49*r<key[1]<z1+2.51*r for u0,z1 in slots):continue
                strip(a,b,.235)
    for u,z in slots:
        for a in (u-dx/2,u+dx/2):strip((a,z+.5*r),(a,z+2.5*r),.235)
    for sgn in (-1,1):
        wall(sgn*width*.5,.34,base+height*.5,.36,.52,height,alloy)
    wall(0,.35,base+height,width,.5,.33,alloy)
    wall(0,.35,base,width,.5,.33,alloy)

def _labs(f,x,z,w,h,bays,pairs,finish):
    # Pierced, double-storey punched windows. Recessed blue sill band.
    f(x,.28,z,w,1.05,h,finish)
    spacing=(w-1.33)/bays
    level=(h-.42)/pairs
    for u in _line(x-w*.5+.665,w-1.33,bays):
        f(u,.86,z,spacing*.47,.14,h-1.28,glass)
        for s in (-1,1):
            f(u+s*.243*spacing,.934,z,.081,.263,h-1.24,steel)
            f(u+s*.271*spacing,.992,z,.112,.394,h-1.14,alloy)
        for j in range(pairs):
            f(u,1.022,z+level*(j+.26-pairs*.5),spacing*.47,.22,.075,silver)
            f(u,1.027,z+level*(j+.74-pairs*.5),spacing*.47,.22,.075,silver)
            f(u,.958,z+level*(j+.5-pairs*.5)-.312,spacing*.46,.048,.561,'#394d5a')
        f(u,.99,z,spacing*.055,.13,h-1.23,silver)
    for j in range(pairs):
        f(x,.995,z-h/2+level*(j+.5)+.21,w-1.06,.20,.17,silver)
        if j:
            f(x,1.02,z-h/2+level*j+.21,w,.28,1.72,finish)

def _tower_roof(m,x,y,w,d,z):
    _rim(m,x,y,w,d,z,stone,.98)
    m.box(x+.5,y,z+.94,w*.37,d*.4,1.94,stone)
    _rim(m,x+.5,y,w*.37,d*.4,z+1.92,silver,.32)
    for i in range(6):
        m.box(x+.5,y-1.61+i*.62,z+2.09,w*.27,.34,.21,steel)
    for s in (-1,1):
        _mechanical(m,x+s*w*.315,y-1.74,z+.02,3)
        _mechanical(m,x+s*w*.315,y+2,z+.02,3)
    for s in (-1,1):
        for k in range(4):
            m.box(x+s*(w*.254+.098*k),y,z+.483,.086,d*.58,.6 if k==0 else .104,steel)
        m.box(x+s*w*.235,y+d*.236,z+.817,w*.144,.491,1.627,steel)
        for j in range(4):
            m.box(x+s*w*.254,y+d*(j-1.5)*.162,z+.494,.876,.086,.157,alloy)
        for j in range(8):m.box(x+s*w*.235,y+d*.236,z+.64+j*.14,w*.142,.476,.082,slate)
    for u in (-w*.4,0,w*.4):
        m.cyl(x+u,y+d*.423,z+1.88,.046,3.9,steel,6)

def _north_labs(f,w,z,h,bays,pairs):
    # Panorama 0 north face: stacked horizontal glazing at the eastern end.
    _labs(f,8,z,w-19,h,bays,pairs,alloy)
    x=-w*.5+9
    _curtain(f,x,z,15.6,h,7,pairs*2,steel,night)
    for j in range(pairs*2):
        f(x,.49,z+h*(j/(2*pairs)-.5),15.68,1.08,.91,alloy)

def research_a(m,w=84.66,d=26.47,h=40):
    """Nine-storey bar. An exposed molecular lattice turns the southwest corner."""
    edge=-w/2; front=-d/2+1.09
    right=w*.5-4.43
    cx=(edge+right)*.5
    depth=d-1.09; foot=right-edge
    # Glazed plinth along the laboratory entrance. Keep the pillars between
    # actual recesses and retain the continuous building volume above level 2.
    m.box(cx,2.735,h*.5,foot,depth-4.38,h,stone)
    for j,k in [(edge,-19.525),(31.285,right)]:
        m.box((j+k)/2,front+2.19,h/2,k-j,4.38,h,stone)
        m.box((j+k)/2,front+2.19,.72,k-j,4.49,1.44,ash)
    m.box(5.88,front+2.19,(h+6.745)/2,50.81,4.38,h-6.745,stone)
    _tower_roof(m,cx,.545,foot,depth,h)
    f=_wall(m,0,front)
    for q,y in ((0,front),(2,d/2)):
        a=_wall(m,cx,y,q)
        _curtain(a,.0,35.86,foot-3.2,5.89,39,2,steel,glass)
        a(0,.56,39.04,foot+.98,1.46,2,alloy)
        for k in range(5):
            a(foot*.5-8.5-9*k,.39,35.6,.93,1.11,5.67,stone)
    _molecular_screen(m,edge+9.1,front,0,18.2,34.32,.4,6)
    _molecular_screen(m,edge,front+2.17,3,4.34,34.32,.4,1)
    _curtain(f,edge+19.98,17.06,3.49,33.74,3,18,silver,azure)
    # Centre laboratory slab and projecting eastern return.
    _labs(f,5.96,21.26,51.2,25.02,16,3,alloy)
    _curtain(f,5.88,7.9,51.03,2.01,26,1,steel)
    from vestibule6 import hall as vestibule
    _curtain(f,5.88,3.53,50.81,6.43,23,3,steel,'#507b7e')
    for j in range(9):
        vestibule(f,5.88+(j-4)*(50.81/9),.315,50.81/9,6.43,4.157,'lab',.092)
    for u in _line(-18.2,48.05,9):
        f(u,.28,3.48,1.32,.67,6.89,stone)
    f(right-2.08,.21,19.46,4.41,1.53,38.94,alloy)
    f(5.22,2.13,4.42,24.52,4.62,.3,silver)
    f(5.22,2.14,4.61,23.93,4.47,.11,sky)
    for u in _line(-6.56,23.55,6):
        m.beam((u,front-4.1,4.55),(u,front,7.6),.092,alloy)
    _steps(m,5.22,front,24.3,2.55,.49,4)
    _north_labs(_wall(m,cx,d/2,2),foot,17.32,33.53,18,4)
    for q,x in ((1,right),(3,edge)):
        e=_wall(m,x,3.91,q)
        for u in (-4,0,4):
            _curtain(e,u,19.71,1.94,37.65,1,17,alloy,glass)
    # A to B: bridge rather than a continuous floor slab.
    m.box(w*.5-.4,1,16.2,9.32,8.91,16.4,alloy)
    for q,y in ((0,-3.455),(2,5.455)):
        a=_wall(m,w*.5-.4,y,q)
        for j in range(4):
            a(0,.06,8.33+4.1*j,9.34,.32,.64,steel)
            for u in _line(-4.1,8.2,6):_curtain(a,u,10.3+4.1*j,.8,2.93,1,2,steel)

def _tower(m,w,d,h,b):
    left=-w*.5+(3.1 if b else .2)
    right=w*.5-.91
    width=right-left
    cx=(left+right)*.5
    depth=d-2.11
    m.box(cx,0,h*.5,width,depth,h,stone)
    _tower_roof(m,cx,0,width,depth,h)
    for q,y in ((0,-depth*.5),(2,depth*.5)):
        f=_wall(m,cx,y,q)
        _curtain(f,0,h-4.45,width-2.47,4.73,round(width/2.3),2,steel,night)
        f(0,.52,h-1.05,width+1.87,1.61,2.14,alloy)
        for x in _line(-width/2+4,width-8,8):
            f(x,.36,h-4.31,.88,1.15,5.41,stone)
        f(0,.14,2.22,width+.48,.65,4.44,stone)
        _curtain(f,0,2.63,width-4.65,4.34,round(width/2),2,steel,glass,v=.48)
        for x in _line(-width/2+3,width-6,15):
            f(x,.38,2.48,.91,1.27,4.96,alloy)
        if q==0:
            _molecular_screen(m,left+5.4,y,0,10.03,h-7.36,.62,4)
            _labs(f,4.87,33.27,width-13.09,57.49,18,7,alloy)
        else:
            _north_labs(f,width,33.27,57.49,18,7)
        f(width*.5-.81,.33,h*.48,2.36,1.48,h*.96,stone)
        for i in range(1,15):
            f(5 if q==0 else 8,1.061,4.64+i*4.09,width-(14 if q==0 else 19),.19,.051,silver)
    for q,x in ((1,right),(3,left)):
        f=_wall(m,x,0,q)
        for u in (-.385,-.299,-.213):
            _curtain(f,u*depth,h*.5,depth*.05,h-3.66,1,32,silver,azure)
        _curtain(f,-.02*depth,h*.49,depth*.12,h-.6,2,32,silver,azure)
        for u in (-.109,.066):
            f(u*depth,.27,h*.5,.47,.73,h,alloy)
        f(0,.19,h-.98,depth+.49,.89,1.97,alloy)
        if q==3:
            _molecular_screen(m,left,-depth*.351,3,depth*.275,h-7.26,.55,3)
            _curtain(f,.351*depth,h-4.41,depth*.256,4.26,3,2,steel,glass)
        else:
            _curtain(f,.322*depth,h*.5,depth*.239,h-4.36,3,31,steel,glass)
    # Narrow open frame at the west end.
    for x in (left-.32,right+.32):
        m.box(x,-.206*depth,h*.5,.84,.13*depth,h,alloy)

def research_b(m,w=76.74,d=33.41,h=68):
    _tower(m,w,d,h,True)

def research_c(m,w=80.39,d=28.17,h=68):
    _tower(m,w,d,h,False)

def research_link(m,w=39.4,d=16.4,h=31):
    """West entry beneath the orange gallery connecting the two 16-storey bars."""
    w+=3.2  # Extend into inset, clad tower faces
    m.box(0,2.22,h*.5,w+.19,d-4.44,h,alloy)
    _rim(m,0,2.22,w+.19,d-4.44,h,stone,.63)
    _mechanical(m,5,3,h+.04)
    _mechanical(m,-5,3,h+.04)
    f=_wall(m,0,-d*.5+4.44)
    _curtain(f,0,5.56,w-.72,10.91,20,5,silver,glass)
    for u in _line(-w/2+.41,w-.82,7):
        m.cyl(u,-6.07,5.68,.67,11.31,alloy,12)
    for j in range(5):
        for u in _line(-w/2+.52,w-1.04,23):
            _curtain(f,u,12.47+4.01*j,1.06,2.97,1,2,steel,glass)
    m.box(0,-5.21,17.15,26.81,4.47,12.27,azure)
    _curtain(_wall(m,0,-7.445),0,17.15,25.98,11.13,16,6,silver,glass)
    orange='#ed812c'
    for s in (-1,1):
        m.box(0,-5.52,17.15+s*6.01,27.76,5.37,1.1,orange)
        m.box(s*13.39,-5.52,17.15,1.02,5.37,11.17,orange)
    _steps(m,0,-3.76,27.43,4.41,1.02,6)
    rear=_wall(m,0,d/2,2)
    for j in range(7):
        _curtain(rear,0,2.57+4.16*j,w-1.43,3.14,21,1,alloy,glass)

