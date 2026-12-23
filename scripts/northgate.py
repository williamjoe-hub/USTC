"""Huangshan Road, the working north entrance (not the historic gate).
East campus panorama scene_kd_dq1_HDR, views F/L/B/R, especially L level 3
row 3 tiles 4 and 5. https://vr.shouxi360.com/index.php?m=content&c=index&a=show&catid=26&id=pNiHHxiHjPg
The planted island, inscription stone, booth and hardware are inferred from
perspective photos and street centrelines. Interior and dimensions estimated.
"""
from math import pi, sin, cos
from random import Random
from gateletter import draw

X,Y,A=77.8,497.4,pi+.034

def rock(m,x,y):
    # Unequal angular crown, broad incised face and a sloping natural back.
    r=Random(1970)
    edge=[(-3.17,.06),(-3.12,1.34),(-2.78,1.56),(-2.22,2.23),
          (-1.53,2.87),(-1.35,2.91),(-1.09,3.15),(-.64,3.26),
          (-.46,3.17),(-.13,3.29),(.46,3.12),(.82,3.18),(1.41,2.81),
          (1.57,2.78),(2.14,2.45),(2.58,2.08),(3.14,1.81),(3.33,.03)]
    contour=[(x+u,y-.84+r.random()*.28,z) for u,z in edge]
    inset=[(x+u*.822,y-.876,1.63+(z-1.63)*.776) for u,z in edge]
    crown=[(x+u*.963,y-.17+r.random()*.29,z+.12*r.random()) for u,z in edge]
    back=[(x+u*.925,y+.93+r.random()*.26,z*.76) for u,z in edge]
    stone=['#99846c','#977f61','#ac9a78','#8d7d63','#968465']
    m.face(list(reversed(inset)),'#a48e6c')
    count=len(edge)
    for i in range(count):
        j=(i+1)%count
        for f,g in ((inset,contour),(contour,crown),(crown,back)):
            m.face([f[i],f[j],g[j]],r.choice(stone))
            m.face([f[i],g[j],g[i]],r.choice(stone))
        m.face([back[i],back[j],(x,y+1.4,1.28)],r.choice(stone))
    # Chinese relief uses the school's traced vector wordmark. Preserve the
    # authoring system's print fallback for the much smaller English caption.
    start=len(m.v)
    draw(m,y-.896,1.747,.455,.432,'#a32f26')
    m.v[start:]=[(u+x,b,z) for u,b,z in m.v[start:]]
    m.text('University of Science and Technology of China',x,y-.896,1.364,3.63,.14,'#96302a')
    for pts in [[(-2.12,1.347),(-1.927,1.978),(-1.4,2.44),(-.682,2.644),(-.441,3.01)],
                [(-1.37,2.438),(-1.2,2.782)],[(1.88,1.87),(1.76,2.14),(.753,2.593)],
                [(-.94,.39),(-.809,.61),(-.225,.97),(.12,1.19)]]:
        for p,q in zip(pts,pts[1:]):
            m.beam((x+p[0],y-.876,p[1]),(x+q[0],y-.876,q[1]),.005,'#877254',5)
    for u in (-1.7,1.63):
        m.box(x+u,y-1.86,.382,.463,.237,.229,'#475150')
        m.box(x+u,y-1.86,.505,.384,.179,.033,'#dae5de')

def kiosk(m,x,y):
    # Stainless drum with wraparound smoked glass and a projecting double fascia.
    silver='#b1b8ba'
    dark='#4a575b'
    for z,w,h,c in [(.076,1.73,.19,'#bbb6a8'),(.527,1.515,.794,'#828f92'),
                    (1.86,1.491,1.957,'#597573'),(2.907,1.568,.177,silver),
                    (3.022,1.626,.081,dark),(3.136,1.652,.166,'#d0d2c5'),
                    (3.24,1.612,.048,dark),(3.336,1.674,.153,'#d5d5cd')]:
        m.cyl(x,y,z,w,h,c,24)
    for i in range(12):
        t=2*pi*i/12
        m.cyl(x+1.511*cos(t),y+1.511*sin(t),1.508,.066,2.78,silver,10)
    for z in (.903,1.46,1.979,2.799):
        m.cyl(x,y,z,1.537,.055,silver,24)
    for i in range(4):
        t=2*pi*i/4+.18
        m.cyl(x+1.54*cos(t),y+1.54*sin(t),1.55,.113,2.884,'#899496',12)

def build(item):
    m=item('north','北门·黄山路','05 · 校园设施',X,Y,.13,A)
    m.meta={'reference':'USTC East, Huangshan Road entrance, panorama 3'}
    r=Random(1958)
    # Street-edge forecourt. +X points west, +Y into the campus.
    m.poly([(-10.86,-5.36),(6.33,-5.36),(6.33,3.03),(4.23,6.04),
            (-4.02,7.52),(-10.86,7.52)],-.137,.119,'#969d9b')
    for x in (-.115,.115):
        m.box(x,.17,-.012,.081,10.84,.012,'#d9b978')
    for x in (6.08,-10.84):
        m.box(x,-.64,.035,.15,9.05,.15,'#ccc3ac')
    rock(m,9.91,.696)
    for x,w in [(15.04,17.85),(-15.9,9.96)]:
        m.box(x,-.59,.06,w,8.78,.23,'#718145')
        for k in range(int(w*5.3)):
            u=x+r.uniform(-.5,.5)*w
            v=r.uniform(-4.6,3.24)
            if 6.65<u<13.3 and -1.73<v<1.93:continue
            m.ell(u,v,.248,r.uniform(.53,1.11),r.uniform(.63,1.24),r.uniform(.19,.39),
                  r.choice(['#7e913f','#839141','#728138','#a0a35b']),7,4)
    # Fence behind the stone, then the low hedge along Huangshan Road.
    for i in range(11):
        x=8.6+2.23*i
        m.box(x,2.795,.372,2.23,.459,.83,'#b6a78f')
        for z in (.91,2.37):
            m.box(x,2.8,z,2.23,.047,.05,'#554d43')
        for j in range(12):
            m.box(x-1.107+j*.186,2.8,1.65,.034,.034,1.80,'#4e5248')
        m.ell(x,2.48,1.32,1.43,.69,1.473,r.choice(['#476635','#5d7438','#536d3a']),9,5)
    kiosk(m,-8.104,-.12)
    for j in range(11):
        x=6.4+j*1.53
        m.cyl(x,-5.04,.261,.114,.52,'#3a3a37',10)
        for z in (.211,.391):m.cyl(x,-5.04,z,.116,.059,'#d79a2b',10)
    # Parked concertina and entrance lane furniture identifiable in the view
    # looking towards the glass booth. Keep the central pedestrian route clear.
    for j in range(10):
        x=5.756-.132*j
        for v in (-.22,.22):
            m.box(x,v,.843,.056,.066,1.363,'#c5b894')
            if j:
                for a in (-1,1):
                    m.beam((x,v+.038*a,.777+.498*a),(x+.132,v+.038*a,.777-.498*a),.018,'#a78d64',6)
        m.box(x,0,1.54,.069,.54,.063,'#d2c69f')
        m.beam((x,-.233,.071),(x,.233,.071),.079,'#393a3c',8)
    m.box(4.314,0,.829,.324,.52,1.482,'#bca572')
    for s in (-1,1):
        m.box(4.314,.266*s,1.223,.248,.031,.432,'#253446')
        m.box(4.314,.286*s,1.323,.19,.013,.047,'#b47f4d')
    m.box(-5.863,.262,.619,.45,.49,1.281,'#8e9794')
    m.box(-5.872,.262,1.23,.465,.512,.093,'#403936')
    m.box(-5.87,.262,.841,.476,.512,.067,'#c6422c')
    m.beam((-5.863,-.164,1.066),(-5.863,.329,1.066),.12,'#445052',10)
    # Hinge-local origin. X extends over the inbound lane, pitch -88 degrees
    # around Y raises the arm without deforming the red reflectors.
    px=X-5.863*cos(A)+.09*sin(A)
    py=Y-5.863*sin(A)-.09*cos(A)
    arm=item('north','Boom','05 · 校园设施',px,py,1.196,A)
    arm.meta={'northBoom':True}
    arm.box(2.25,0,0,4.62,.077,.125,'#ede9dd')
    for i in range(8):
        arm.box(.415+i*.528,0,0,.229,.084,.128,'#b6403e')
    arm.box(4.541,0,0,.044,.083,.132,'#373834')
    return m
