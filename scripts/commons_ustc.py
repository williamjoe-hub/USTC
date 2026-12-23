"""East campus activity centre and refectory. Local +X east, -Y south.
Northwest corner calibrated against the USTC XWZX campus panorama, 东区全景 1,
2021 imagery. Satellite roof planes / OSM lower outlines. Side entrances,
heights, underside of the covered stairs and the service yard are estimates.
See references/core.json and output/实景核查.csv.
"""
from vestibule6 import hall,shell as cut_shell,glazing
from math import cos,sin,pi
from featured import _wall,_window,_rim,_steps,_line,_mechanical,_curtain
sand='#cba993';tile='#c29981';peach='#d0ad99';cream='#eadac3';shell='#d9b8a2'
dark='#394247';glass='#354b52';iron='#697980';recess='#634737';base='#754536'
white='#e6e5d9';concrete='#b9b2a5'
def ribbon(f,u,z,w,h,n,frame=iron,sill=True):
    f(u,.036,z,w+.22,.13,h+.22,recess)
    _curtain(f,u,z,w,h,n,1,frame,glass,.122,.06)
    f(u,.233,z+.24*h,w,.069,.054,frame)
    if sill:f(u,.16,z-h*.5-.1,w+.32,.34,.114,cream)
def zone(m,x0,x1,y0,y1,h,wall=peach,b=0,openings=None):
    x=(x0+x1)/2;y=(y0+y1)/2;w=x1-x0;d=y1-y0
    if openings:cut_shell(m,x0,x1,y0,y1,h,wall,openings)
    else:m.box(x,y,(h+b)*.5,w,d,h-b,wall)
    _rim(m,x,y,w+.11,d+.12,h,wall,.53)
    if b<.1:m.box(x,y,.27,w+.19,d+.19,.65,base)
    return [_wall(m,0,y0),_wall(m,x1,0,1),_wall(m,0,y1,2),_wall(m,x0,0,3)]
def high(m,x0,x1,y0,y1,h,lo):
    s,e,n,w=zone(m,x0,x1,y0,y1,h,peach,lo)
    # Bright roofs and characteristic band of shallow clerestories along the west wall.
    x=(x0+x1)/2;y=(y0+y1)/2
    m.box(x,y,h+.10,x1-x0-.66,y1-y0-.66,.14,'#e2e2dc')
    for k in range(1,19):
        m.box(x,y0+.32+k*(y1-y0-.64)/19,h+.19,x1-x0-.7,.046,.035,'#c4c1b8')
    d=(y1-y0-1.44)/4
    for k in range(4):
        u=-y1+.72+(k+.5)*d
        w(u,.083,h-1.28,d-.32,.23,.63,'#a17660')
        w(u,.239,h-1.35,d-.53,.101,.30,'#5e544c')
        w(u,.336,h-1.02,d-.39,.61,.11,cream)
        w(u,.31,h-1.62,d-.48,.36,.085,cream)
    for s0 in [s,n]:
        for u in _line(x0+.71,x1-x0-1.42,2):
            v=u if s0 is s else -u
            a=(x1-x0-1.42)/2-.57
            ribbon(s0,v,h-2.56,a,2.02,6,iron,False)
            s0(v,.24,h-3.19,a*.53,.126,.94,peach)
    return s,e,n,w
def activity(m,w,d,h):
    b=m.box
    # Three different roof levels over the central halls. The west hall
    # bridges a genuinely walkable two-storey void. Do not fill its footprint.
    zone(m,-18.48,16.6,-14.4,10.1,12.13,sand,openings=[(u,6.24,.46,4.428) for u in (-4,3.2,10.08)])
    high(m,-29.91,-17.47,-13.03,8.91,17.99,11.74)
    # Recess in the underside of the elevated hall, complete with jambs at the stair exit.
    for x0,x1,y0,y1 in [(-29.91,-17.47,-13.03,-.15),(-29.91,-17.47,8.22,8.91),
                       (-29.91,-26.22,-.15,8.22),(-20.51,-17.47,-.15,8.22)]:
        b((x0+x1)/2,(y0+y1)/2,10.155,x1-x0,y1-y0,3.17,peach)
    for x0,x1 in [(-29.91,-26.22),(-20.51,-17.47)]:
        b((x0+x1)/2,7.87,8.48,x1-x0,1.08,.55,tile)
    for j in range(11):
        b(-29.918,-12.68+2.12*j,12.55,.018,.029,7.74,'#c5a18a')
    for z in [8.82,12.15,15.49,17.8]:
        b(-29.93,-2.06,z,.065,21.99,.056,'#b79480')
    high(m,-14.88,-1.74,-13.44,9.84,21.94,11.89)
    _,_,hn,_=high(m,1.93,15.72,-15.23,8.89,27.48,11.97)
    # Tall square piers with rusticated bases and capitals.
    for x in [-28.8,-19.5]:
        for y in (-12.04,-2.11,7.91):
            b(x,y,4.36,1.03,1.03,8.74,tile)
            b(x,y,.38,1.37,1.37,.82,base)
            b(x,y,8.22,1.28,1.28,.61,shell)
            for j in range(1,9):b(x,y,.78+.86*j,1.055,1.055,.034,'#9d735f')
            for z in [7.93,8.53]:b(x,y,z,1.32,1.32,.104,base)
    for y in (-11.98,-2.08):b(-24.45,y,8.48,10.02,1.08,.55,tile)
    # Shaded glazed lobby with nine double doors under the projection.
    west=_wall(m,-18.495,0,3)
    for u in [-4,3.2,10.08]:
        _curtain(west,u,2.51,6.24,3.83,6,2,'#ad9d86','#507b7e',.08,.079)
        hall(west,u,.46,6.24,3.964,4.31,'activity',.134)
        west(u,.268,1.76,6.24,.054,.094,'#587986')
        west(u,.26,1.74,6.3,.08,.071,'#7393a0')
        ribbon(west,u,6.48,6.41,2.57,7)
    # The visible stair and its landings are the walker's actual support surfaces.
    from closeup import handles,ceiling,stairs
    b(-22.71,-2.84,.217,8.68,21.22,.486,concrete)
    for j in range(4):
        rise=(4-j)*.115
        b(-27.05-(.5+j)*.3175,-2.84,rise/2-.04,.321,21.22,rise+.08,concrete)
        b(-27.05-(.94+j)*.3175,-2.84,rise-.011,.048,21.22,.024,cream)
    for j in range(10):b(-22.71,-12.39+j*2.108,.46,8.68,.012,.003,'#9d998e')
    for u in [-4,3.2,10.08]:
        for du in [-2.08,0,2.08]:handles(west,u+du,.255,.46)
        west(u,.264,2.91,6.26,.099,.109,iron)
        west(u,.285,.56,6.26,.08,.155,iron)
    ceiling(m,-23.63,-6.59,9.4,11.79,8.57)
    stairs(m)
    # Lower northern terrace, four horizontal slots, pillars and open roof frame.
    _,_,nf,nw=zone(m,-23.48,4.94,8.85,24.96,11.95,tile)
    for k in range(4):
        u=-(1.59-7.04*k)
        ribbon(nf,u,8.93,5.88,1.71,6)
        _curtain(nf,u,3.03,5.87,4.41,6,2,iron,dark)
        nf(u,.21,5.66,5.97,.36,.24,base)
        nf(u,.13,10.65,5.79,.32,.18,shell)
    for u in [-12.2,-20.46]:
        ribbon(nw,u,3.25,6.5,1.78,5)
    for y in [10.57,24.44]:
        for j in range(9):b(-23.0+j*3.42,y,13.36,.24,.23,2.1,white)
        b(-9.34,y,14.33,27.77,.36,.21,white)
    for j in range(9):b(-23+j*3.42,17.52,14.27,.21,14.25,.23,white)
    for j in range(5):
        m.ell(-19.8+j*3.74,14.05,12.77,1.34,1.02,.91,'#6d8749',8,4)
    # Set-back tall spine running north–south and its square stair cores.
    _,east,north,_=zone(m,15.64,29.89,-25.02,25.0,23.02,sand)
    for y in [-19.38,19.43]:
        zone(m,16.08,29.74,y-5.54,y+5.54,25.18,shell,22.88)
        b(22.92,y,25.35,12.78,10,.15,white)
    for j in range(6):
        for y in [-16.32,-5.38,5.38,16.32]:
            ribbon(east,y,2.24+3.73*j,8.86,1.57,7)
        for u in (-19.52,-26.24):ribbon(north,u,2.23+j*3.73,5.13,1.85,5)
        north(-22.76,.139,3.66+j*3.73,14.32,.31,.183,shell)
    for j in range(4):
        for u in [4.33,8.67,13.07]:
            ribbon(hn,-u,13.32+j*3.25,1.61,1.40,2)
    # Link, entrance below east wing and low service side.
    _,_,front,_=zone(m,4.91,15.7,8.8,24.97,19.56,sand)
    for j in range(5):
        for u in [-7.77,-12.91]:ribbon(front,u,2.36+j*3.79,4.27,1.81,4)
    sf,_,_,sw=zone(m,-22.76,15.71,-25.02,-13.0,12.29,sand)
    for j in range(3):
        for u in _line(-22.37,37.71,6):
            if j==0 and min(abs(u+13.56),abs(u-5.12))<2:continue
            ribbon(sf,u,2.21+3.9*j,5.04,1.78,6)
        ribbon(sw,19.54,2.21+3.9*j,7.27,1.78,6)
    for u in [-13.56,5.12]:
        _curtain(sf,u,1.93,6.1,3.59,6,1,iron,dark,.24)
        sf(u,1.19,4.01,7.4,2.51,.26,cream)
    _mechanical(m,23.47,6.94,23.17,4)
    # West entrance forecourt.
    from green6 import clipped
    b(-30.2,-1.44,-.037,11.45,23.8,.074,'#d4c5b4')
    # Paving joints, border strips and low benches along the activity square.
    for j in range(10):b(-31.1-2.37*j,-2,.009,.033,27.77,.018,'#baa993')
    for j in range(12):b(-42.21,-15.09+j*2.38,.011,22.34,.033,.018,'#baa993')
    for q in [-1,1]:
        for x in [-36,-45]:
            y=-2+q*14.16
            b(x,y,.39,4.61,1.87,.82,'#957a68')
            b(x,y,.83,4.78,2.03,.17,cream)
            b(x,y,1.07,4.18,1.49,.45,'#506a3b')
            for u in [-1.5,-.5,.5,1.5]:
                clipped(m,x+u,y,1.41,.76,.927,.602)
            for j in range(6):b(x,y-q*(1.002+j*.096),.484,4.616,.088,.086,'#986144' if j%2 else '#ac7351')
            for i in (-1.95,0,1.95):b(x+i,y-q*1.24,.267,.092,.496,.389,iron)
            for u in [-1.8,1.8]:b(x+u,y-q*1.25,.19,.26,.51,.47,'#998877')

def canteen(m,w,d,h):
    # North dining hall and southwest entrance are visible together in the
    # east-campus panorama. The service side is inferred from roof setbacks.
    red='#bc705c'; darkred='#934b40';coral='#d78267'
    b=m.box
    s,e,n,west=zone(m,-37.13,37.09,1.55,20.94,9.15,red)
    zone(m,-37.1,-19.11,-2.8,1.58,9.15,red)
    for j in range(2):
        height=2.47+4.59*j
        for k in range(9):
            u=-32.68+8.16*k
            ribbon(n,u,height,7.68,2.58,7,dark)
            if k>=2:ribbon(s,u,height,7.59,2.28,6,dark)
            if not j:n(u+3.92,.21,2.36,.46,.48,4.72,coral)
        for side in (west,e):
            for u in [5.01,11.26,17.53]:ribbon(side,u*(-1 if side is west else 1),height,5.81,2.53,5,dark)
    for u in (-23.9,-5.5,11.88,28.4):
        b(u,10.86,9.47,6.3,12.81,.56,'#d0d1c8')
        for j in range(8):b(u,5.24+j*1.61,9.81,6.32,.09,.21,'#a1abae')
    for x0,x1 in ((-33.35,-20.54),(-7.59,33.08)):
        _,_,back,_=zone(m,x0,x1,20.85,23.84,8.55,red)
        count=max(1,round((x1-x0)/6.17))
        bay=(x1-x0)/count
        for j in range(count):
            for z in [2.43,6.67]:
                if z<3 and j==0:continue # service-door bay
                if z>3 and j%2:continue # kitchen exhaust
                ribbon(back,-x0-(j+.5)*bay,z,bay-.459,2.53,6,dark)
    # Red west portal, deep recess and broad stair connecting two dining rooms.
    s,e,n,west=zone(m,-19.18,-7.62,-18.23,1.53,12.32,coral,openings=[(8.2,13.32,1.036,9.795)])
    hall(west,8.2,1.036,13.32,8.746,4.64,'refectory',.51)
    for sign in (-1,1):west(8.2+sign*7.099,.14,5.4,.87,.44,9.98,darkred)
    glazing(west,8.2,.534,6.665,13.32,6.251)
    for i in range(11):west(1.54+1.332*i,.562,6.63,.102,.137,6.33,iron)
    for j in (4.67,7.24,9.765):west(8.2,.567,j,13.32,.146,.114,iron)
    west(8.23,1.47,10.62,18.05,3.19,1.89,red)
    for x in [-.44,16.83]:west(x,1.35,5.03,1.12,3.15,10.24,red)
    from closeup import handles,ceiling
    b(-20.48,-8.18,.501,2.62,14.04,1.07,concrete)
    for k in range(7):
        x=-21.96-k*.344;z=(7-k)*.148
        b(x,-8.18,z*.5,.348,14.04,z,concrete)
        b(x-.15,-8.18,z-.017,.058,14.04,.039,cream)
    for v in [-14.41,-1.95]:
        for j in range(4):
            x=-24.13+.8*j;z=(1+j*2)*.148
            b(x,v,z+.464,.057,.056,.93,iron)
        m.beam((-24.13,v,1.08),(-21.73,v,1.968),.044,iron)
        m.beam((-21.73,v,1.968),(-20.22,v,1.968),.044,iron)
        b(-20.22,v,1.49,.063,.055,.93,iron)
    b(-22.93,-8.18,-.049,9.14,15.92,.104,'#ccbead')
    for i in range(10):
        u=8.2+(i-4.5)*1.332
        glazing(west,u,.512,2.269,1.332,2.466)
        west(u-.642,.567,2.25,.085,.117,2.43,iron)
        west(u,.619,2.17,1.253,.046,.106,'#9bafb0')
        if i%2:handles(west,u-.666,.643,1.036)
    west(8.2,.551,3.59,13.32,.221,.221,iron)
    west(8.2,.603,1.13,13.32,.121,.152,iron)
    ceiling(m,-20.89,-8.22,2.56,15.57,9.67)
    for j in range(7):west(8.23,3.112,10.14+.156*j,15.84,.22,.061,'#a65d4b')
    for u in [-.42,16.84]:
        for j in range(1,10):west(u,2.944,j*1.004,1.12,.08,.025,'#ad5d45')
    for i in range(3):ribbon(_wall(m,0,-2.805),-25.02-4.44*i,4.07,3.87,4.78,4)
    s,e,n,west=zone(m,-7.71,36.81,-23.96,-7.85,10.55,red)
    zone(m,-7.71,29.33,-7.98,1.57,10.55,red)
    for j in range(2):
        for k in range(6):
            u=-3.94+7.37*k
            ribbon(s,u,2.59+j*4.91,6.56,2.76,6,dark)
            s(u+3.44,.22,2.55+j*4.98,.35,.55,5.02,coral)
        ribbon(west,20.85,2.59+j*4.91,5.42,2.76,6,dark)
        for u in [-19.9,-11.86]:ribbon(e,u,2.65+j*4.93,5.64,1.82,5,dark)
    for x in [-2,10.98,24.07]:
        _mechanical(m,x,-11.21,10.72,3)
        b(x,-16,11.39,5.52,3.13,1.4,'#688592')
        b(x,-16,12.16,5.81,3.38,.17,cream)
    _mechanical(m,24,16.4,9.48,4)

MINOR={271958261,271958262,271958265,306371641,306371643,306371644,334120554,334120555,1135310354}
def minor(m,i,v):
    from layout import translate,rotate,atan2
    angle=.062 if i not in (306371641,306371643,306371644) else .014
    m.a=angle
    p=rotate(translate(v['poly'],-v['x'],-v['y']),-angle,origin=(0,0),use_radians=True)
    x1,y1,x2,y2=p.bounds
    w=x2-x1;d=y2-y1
    if i in (334120554,334120555):
        # Paired single-level entrance cabins between the two guest flats,
        # visible at the bottom of the second university panorama.
        m.a=angle-pi/2
        b=m.box
        b(0,0,1.64,6.31,5.42,3.28,'#b69773')
        b(0,0,3.39,6.84,5.95,.29,'#e8debd')
        b(0,-2.74,1.38,1.08,.13,2.75,'#654435')
        b(0,-2.89,2.93,1.45,.8,.18,cream)
        for side in [-1,1]:
            b(side*1.93,-2.74,1.74,1.49,.15,1.46,glass)
            b(side*1.93,-3.09,2.56,1.84,1,.15,white)
            b(side*1.93,-2.86,1.74,.07,.1,1.4,white)
        return m.a
    if i==1135310354:
        for j in range(12):
            for s in [-1,1]:
                m.box(-w*.48+j*w*.96/11,s*d*.43,1.6,.15,.15,3.19,iron)
        for s in [-1,1]:
            for j in range(10):
                m.box(0,s*(j+.5)*d/20,3.92-.076*j,w+.1,d*.051,.13,white)
            m.box(0,s*d*.49,3.13,w,.17,.22,iron)
            for j in range(30):
                m.box(-w*.48+j*w*.96/29,s*2.34,.29,.107,1.76,.42,iron)
        return angle
    h=3.25 if i in (334120554,334120555,306371641,306371643,306371644,271958265) else 3.78
    m.poly(list(p.exterior.coords),-.115,h+.115,'#ac9c8c')
    m.poly(list(p.buffer(.20,join_style='mitre').exterior.coords),h,.19,'#899194')
    if i==271958265:
        f=_wall(m,0,y1)
        _curtain(f,0,1.53,w-.39,2.72,8,2)
        f(0,.86,2.93,w,1.91,.26,'#9e5d41')
    else:
        f=_wall(m,0,y1)
        for u in _line(-w*.41,.82*w,max(1,round(w/4.4))):
            f(u,.08,1.39,min(w*.44,2.92),.17,2.65,'#6a7375')
            for j in range(3):f(u,.19,1.79+j*.28,min(w*.42,2.85),.11,.054,white)
    return angle

