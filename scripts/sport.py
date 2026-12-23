"""East campus outdoor facilities. All geometry is generated locally in metres.
Footprints: ways.json (OpenStreetMap contributors).
Field, spectator railing, press booth, artificial pitch:
https://www.hfnl.ustc.edu.cn/2026/1207/c26133a761864/page.htm
https://news.ustc.edu.cn/info/1049/71153.htm
https://marx.ustc.edu.cn/2026/1110/c30319a759121/page.htm
Five tennis courts reported by https://ustcguide.cn/admission/e0dpa8qv/
Internal layouts, equipment, line markings and unspecified court uses are illustrative.
"""
from layout import *

LIME='#f6f6e4'
POST='#38666a'
NET='#b9c8b8'
MARK=.18
G='05 · 运动场地'

def strip(m,x0,y0,x1,y1,width=.135,z=MARK,c=LIME):
    a=atan2(y1-y0,x1-x0)
    u,v=-sin(a)*width/2,cos(a)*width/2
    m.face([(x0-u,y0-v,z),(x1-u,y1-v,z),(x1+u,y1+v,z),(x0+u,y0+v,z)],c)

def panel(m,x,y,w,d,z,c):
    strip(m,x-w/2,y,x+w/2,y,d,z,c)

def rim(m,x,y,w,d,t=.135,z=MARK,c=LIME):
    for side in [-1,1]:
        panel(m,x+w*.5*side,y,t,d-t,z,c)
        panel(m,x,y+d*.5*side,w+t,t,z,c)

def arc(m,x,y,r,start=0,end=2*pi,n=36,t=.135,z=MARK,c=LIME):
    vs=[]
    for j in range(n+1):
        a=start+(end-start)*j/n
        for k in [r-t/2,r+t/2]:vs.append((x+k*cos(a),y+k*sin(a),z))
    m.add(vs,[(j,j+1,j+3,j+2) for j in range(0,n*2,2)],c)

def clip_local(i,x,y,a):
    return rotate(translate(area(i),-x,-y),-a,origin=(0,0),use_radians=True)

def fence(m,poly,h=3.2):
    # Perimeter wire screens are intentionally thinned for distance viewing.
    shell=poly.buffer(-.25,join_style=2)
    pts=list(shell.exterior.coords)
    for (x,y),(u,v) in zip(pts,pts[1:]):
        length=hypot(u-x,v-y)
        steps=max(2,round(length/3.15))
        theta=atan2(v-y,u-x)
        for k in range(steps):
            m.box(x+(u-x)*k/steps,y+(v-y)*k/steps,h/2+.08,.08,.08,h,POST)
        for z in [.32,h*.42,h*.76,h+.045]:
            m.box((x+u)/2,(y+v)/2,z,length,.047,.055,POST,theta)

def light(m,x,y,h=10):
    m.cyl(x,y,h/2,.13,h,'#ced1c9',8,.068)
    m.cyl(x,y,.54,.21,1,'#858d90',8)
    m.box(x,y,h-.03,1.75,.11,.105,POST)
    for k in [-1,0,1]:
        m.box(x+k*.59,y,h+.196,.505,.26,.409,'#7b888c')
        m.box(x+k*.59,y,h+.076,.445,.295,.124,'#fff3d8')

def running(item,place):
    x,y,a=-219.789,-57.101,.073
    m=item(1502386122,'东区田径场',G,x,y,0,a)
    # 400 m oval with 84.39 m tangents; 8 lanes; 100 m western straight.
    half=42.195
    for j in range(9):
        r=36.5+1.22*j
        arc(m,0,half,r,0,pi,72,.17,.154)
        arc(m,0,-half,r,pi,2*pi,72,.17,.154)
        panel(m,r,0,.17,half*2,.154,LIME)
        panel(m,-r,-2.2,.17,132,.154,LIME)
        if j<8:
            r+=.61
            # Broken staggered start line on the south turn.
            theta=pi+.09+j*.081
            strip(m,(r-.61)*cos(theta),-half+(r-.61)*sin(theta),(r+.61)*cos(theta),-half+(r+.61)*sin(theta),.16,.184)
            for t in [-41.6,2,22,42]:
                strip(m,-r-.43,t,-r-.12,t+.15,.084,.188,'#f7d887')
    for t in [half,half-100,half-110]:
        panel(m,-41.38,t,9.76,.16,.188,LIME)
    for s in [-1,1]:
        m.cyl(0,68.9*s,.125,1.36,.04,'#b5b0a0',20)
        arc(m,0,68.9*s,1.15,n=20,t=.092,z=.174)
        for k in [-1,1]:
            light(m,46.61*k,37.32*s,15.4)
    place(1502386122,'东区田径场',x-1.7,y+22,1,96,180,'运动',a)
    m=item(1502386124,'足球场',G,x,y,0,a)
    grass=clip_local(1502386124,x,y,a)
    for j in range(16):
        lo=-55+j*6.875
        fill(m,grass.intersection(box(-37,lo,37,lo+6.875)),.119,'#669b61' if j%2 else '#72a562')
    rim(m,0,0,66.2,103,.17)
    panel(m,0,0,66.2,.16,MARK,LIME)
    arc(m,0,0,9.15,n=52,t=.164)
    m.cyl(0,0,.16,.195,.046,LIME,12)
    for s in [-1,1]:
        for depth,width in [(16.5,40.32),(5.5,18.32)]:
            for k in [-1,1]:
                panel(m,k*width*.5,s*(51.5-depth*.5),.16,depth,MARK,LIME)
            panel(m,0,s*(51.5-depth),width,.16,MARK,LIME)
        m.cyl(0,s*40.5,.157,.183,.046,LIME,12)
        mid=-pi*s/2
        arc(m,0,s*40.5,9.15,mid-.925,mid+.925,22,.164)
        # Net posts, back stay and fine mesh with a sloped return.
        for k in [-1,1]:
            m.cyl(3.66*k,s*51.5,1.37,.078,2.48,LIME,8)
            m.beam((3.66*k,s*51.5,2.57),(3.66*k,s*53.57,.17),.049,LIME,6)
        for z,v in [(.20,53.57),(2.57,51.50)]:
            m.box(0,s*v,z,7.46,.134,.137,LIME)
        for q in range(1,26):
            u=7.32*q/26-3.66
            m.beam((u,s*53.57,.18),(u,s*51.5,2.57),.014,NET,4)
        for q in range(1,9):
            m.box(0,s*(53.57-2.07*q/9),.17+2.4*q/9,7.32,.029,.029,NET)
    place(1502386124,'足球场',x,y,1,72,109,'运动',a)

def stand(item,place):
    # The 129 m east-facing gallery steps back at the central covered box.
    x,y,a=-271.25,-64.29,pi/2+.06484
    m=item(267624862,'田径场看台',G,x,y,.08,a)
    wall='#acaeaa'
    m.box(0,0,1.07,129,6.14,2.14,wall)
    for i in range(23):
        u=5.59*(i-11)
        m.box(u,-3.084,1.244,2.43,.053,.664,'#56676d')
        for dx in [-.57,0,.57]:
            m.box(u+dx,-3.123,1.244,.045,.055,.664,'#b3b9b7')
    for i in range(8):
        v=-2.37+i*.724
        m.box(0,v,2.12+i*.133,128.95,.732,.218+i*.267,'#cecbc0')
        for k in range(10):
            u=(k-4.5)*12.79
            if abs(u)<11:continue
            m.box(u,v+.072,2.292+i*.2665,11.61,.38,.146,'#6e958b' if k%2 else '#738f87')
        for k in range(11):
            m.box((k-5)*12.78,v+.179,2.24+i*.267,1.12,.365,.255,'#b6b3aa')
    # Leave two openings in the guard at the same pitch as the seating aisles.
    # The first access stair rises to the front cross-aisle, then each aisle
    # has one intermediate step per row. Dimensions are inferred for the walk.
    for u1,u2 in [(-64.48,-26.62),(-24.5,24.5),(26.62,64.48)]:
        for z in [2.49,3.114]:m.box((u1+u2)/2,-2.996,z,u2-u1,.068,.06,POST)
    for k in range(385):
        u=(k-192)*.335
        if abs(abs(u)-25.56)>1.03:m.box(u,-2.996,2.604,.04,.047,1.04,POST)
    for u in (-25.56,25.56):
        m.box(u,-3.39,1.073,2.15,1.414,2.146,wall)
        for k in range(14):
            v=-4.088-(k+.5)*.309
            z=2.146*(14-k)/14
            m.box(u,v,z*.5,2.15,.31,z,'#c6bfb0')
            m.box(u,v-.124,z-.018,2.16,.048,.037,'#efe5ce')
        for dx in (-1.028,1.028):
            for k in range(6):
                v=-4.088-k*.865
                z=2.146*(5-k)/5
                m.box(u+dx,v,z+.49,.056,.056,.995,POST)
            for z in [.61,1.0]:
                m.beam((u+dx,-8.414,z),(u+dx,-4.088,z+2.146),.038,POST)
                m.beam((u+dx,-4.088,z+2.146),(u+dx,-2.996,z+2.146),.038,POST)
    for z in [4.57,5.085]:m.box(0,3.02,z,128.96,.066,.067,POST)
    for k in range(161):m.box((k-80)*.80,3.02,4.584,.059,.07,1.06,POST)
    m.box(0,5.99,2.929,24.9,5.984,5.858,'#8799a0')
    m.box(0,2.975,4.606,24.9,.284,3.036,'#8a9a9f')
    for side in [-1,1]:
        m.box(11.935*side,1.43,4.231,.842,6.81,4.685,'#8a9ca3')
        m.box(11.935*side,-1.991,5.687,.508,.534,.595,'#44525a')
    m.box(0,3.255,6.681,25.42,11.8,.417,'#bec8cc')
    m.box(0,-2.669,6.493,25.42,.168,.428,'#76868c')
    for z in [3.37,3.79,4.21,4.63,5.05,5.47,5.89,6.31]:
        m.box(0,2.817,z,23.106,.051,.022,'#526367')
    place(267624862,'田径场看台',x,y,7.1,129,12,'运动',a)

def basketball(m,x,y,w,d):
    panel(m,x,y,w,d,.119,'#538494')
    rim(m,x,y,w,d)
    panel(m,x,y,w,.125,MARK,LIME)
    arc(m,x,y,1.8,n=26)
    for s in [-1,1]:
        end=y+s*d/2
        line=end-s*5.8
        panel(m,x,end-s*2.9,4.9,5.8,.149,'#cb744e')
        rim(m,x,end-s*2.9,4.9,5.8)
        arc(m,x,line,1.8,n=26)
        mid=-pi*s/2
        arc(m,x,end-s*1.60,6.75,mid-pi/2,mid+pi/2,26,.132)
        for k in [-1,1]:
            panel(m,x+k*6.75,end-s*.8,.132,1.6,MARK,LIME)
        m.box(x,end+s*.39,.287,1.23,.747,.362,POST)
        m.box(x,end+s*.39,1.663,.22,.247,2.98,POST)
        m.beam((x,end+s*.38,2.773),(x,end-s*1.153,3.48),.099,POST,6)
        m.box(x,end-s*1.153,3.638,1.828,.089,1.062,'#e5ede9')
        m.box(x,end-s*1.153,3.533,.612,.122,.391,'#a44c30')
        m.box(x,end-s*1.153,3.533,.503,.143,.288,'#dce4de')
        arc(m,x,end-s*1.463,.232,n=12,t=.052,z=3.178,c='#cc501c')
        for j in range(6):
            theta=j*pi/3
            m.beam((x+.221*cos(theta),end-s*1.463+.221*sin(theta),3.174),
                   (x+.15*cos(theta),end-s*1.463+.15*sin(theta),2.842),.018,LIME,4)

def tennis(m,x,y,a=0):
    # Local axes permit the fifth court to turn across the narrow south plot.
    def p(u,v):
        return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
    def line(u,v,s,t,width=.121,c=LIME,z=MARK):
        strip(m,*p(u,v),*p(s,t),width,z,c)
    line(0,-11.88,0,11.88,10.97,'#4d819b',.122)
    for side in [-1,1]:
        for u in [5.485,4.115]:line(u*side,-11.88,u*side,11.88)
        line(-5.485,11.88*side,5.485,11.88*side)
        line(-4.115,6.4*side,4.115,6.4*side)
        m.cyl(*p(6.37*side,0),.657,.07,1.15,POST,8)
    line(0,-6.4,0,6.4)
    for j in range(7):
        m.box(x,y,.203+j*.151,12.72,.029,.031,POST,a)
    for j in range(-28,29):
        m.box(*p(.224*j,0),.636,.022,.022,1.0,POST)
    m.box(x,y,1.16,12.72,.072,.076,LIME,a)

def other(item,place):
    i=271959064
    x,y,a=-292.296,-78.108,.047
    m=item(i,'门球场',G,x,y,0,a)
    rim(m,0,0,16,20)
    for u,v in [(-4.1,-5.6),(4.1,5.6),(-3.8,5.6)]:
        for s in [-1,1]:
            m.cyl(u+.15*s,v,.282,.027,.34,LIME,6)
        m.box(u,v,.453,.349,.059,.063,LIME)
    m.cyl(0,0,.29,.039,.349,'#bb4a30',8)
    fence(m,clip_local(i,x,y,a),1.43)
    place(i,'门球场',x,y,1.6,19,23,'运动',a)
    i=1135310356
    x,y,a=317.923,201.584,.063
    m=item(i,'家属区活动场地',G,x,y,0,a)
    for u in [-11,11]:
        rim(m,u,0,18,9)
        panel(m,u,0,.113,9,MARK,LIME)
        for sign in [-1,1]:
            panel(m,u+sign*3,0,.113,9,MARK,LIME)
    place(i,'家属区活动场地',x,y,1,45,14,'运动',a)

def build(item,place):
    running(item,place)
    stand(item,place)
    i=1135310343
    x,y,a=-209,-195,.066
    m=item(i,'篮球场',G,x,y,0,a)
    for u in [-30.87,-14.42]:basketball(m,u,26.78,14.55,24.93)
    for u in [-5.39,12.31,30.01]:basketball(m,u,-15.6,15,27.59)
    fence(m,clip_local(i,x,y,a))
    for u,v in [(-36,39.5),(-8,39.5),(-13,-30),(37,-30),(38,.3)]:light(m,u,v,8.95)
    place(i,'篮球场',x,y,3.6,82,74,'运动',a)
    i=1135310344
    x,y,a=-152,-219,.066
    m=item(i,'网球场',G,x,y,0,a)
    for u in [2.51,20.34]:
        for v in [-11.21,26.46]:tennis(m,u,v)
    tennis(m,-30,-19.86,pi/2)
    fence(m,clip_local(i,x,y,a),3.81)
    for u,v in [(-52,-28),(-52,-9.8),(-5.2,44),(26,44),(29,-28),(-5.3,-28),(-5.3,9),(26.9,9)]:light(m,u,v,8.52)
    place(i,'网球场',x,y,2.51,86,77,'运动',a)
    other(item,place)


