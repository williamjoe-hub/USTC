"""Rebuild the deck, ribbed canopy and interior of the walk-up cafe.
Campus panorama 13, front, left and right. Unseen furnishings are illustrative."""
from math import sin,cos,pi
from random import Random
from vestibule6 import glazing
from featured import _wall
iron='#282c2c'; stool='#373936';light='#d4d1c2';wood='#8f694d';tile='#63645c'
def counter(m):
    b=m.box;R=Random(1958)
    b(0,0,.073,18.72,8.74,.143,tile)
    b(0,4.38,.51,18.74,.26,1.02,tile)
    b(-6.21,-4.38,.51,6.314,.22,1.02,tile)
    b(4.702,-4.38,.51,9.335,.22,1.02,tile)
    b(-1.52,-4.16,.169,2.87,1.61,.046,'#5f6261')
    for x in (-9.36,9.36):b(x,0,1.89,.19,8.78,3.78,'#4f6861')
    b(0,0,3.584,18.76,8.94,.386,'#d5cbb6')
    for t in [-1,1]:
        f=_wall(m,0,t*4.43,0 if t==-1 else 2)
        for j in range(6):
            x=(j-2.5)*3.05
            if not(t<0 and j==2):
                glazing(f,x,.076,2.26,2.86,2.47)
                f(x,.135,2.83,2.86,.14,.095,iron)
                f(x,.13,1.04,2.95,.66,.16,light)
                f(x,.14,2,.046,.13,1.94,iron)
            for s in (-1,1):f(x+s*1.393,.134,2.26,.067,.142,2.47,iron)
            f(x+1.527,.045,1.89,.214,.415,3.76,light)
    # Glass entry, rubber seals, double pull bars and transom.
    door=_wall(m,-1.52,-4.85)
    glazing(door,0,.04,1.79,2.71,3.215)
    for x in (-1.32,0,1.32):door(x,.085,1.79,.073,.103,3.226,iron)
    for h in (.16,2.793,3.351):door(0,.09,h,2.71,.135,.079,iron)
    for s in (-1,1):
        door(s*.146,.169,1.407,.036,.058,.91,'#b5bab9')
        for h in (1.,1.81):door(s*.146,.127,h,.041,.096,.037,iron)
    b(0,-2.16,.736,17.44,1.27,1.177,wood)
    b(0,-2.16,1.324,17.62,1.39,.09,light)
    for x in (-6.82,2.62,6.34):
        b(x,-2.12,1.662,1.26,.78,.602,iron)
        b(x,-2.526,1.762,1.21,.079,.283,'#868584')
        for j in [-.37,0,.37]:
            m.cyl(x+j,-2.677,1.56,.084,.246,'#b3ada4',9)
            m.cyl(x+j,-2.525,2.07,.091,.215,'#dfd9c8',10,.113)
    for x in range(-8,9,2):
        m.cyl(x,-1,3.062,.012,.74,iron,5)
        m.cyl(x,-1,2.615,.187,.236,iron,12,.069)
        m.cyl(x,-1,2.488,.154,.019,'#e8c998',12)
    for y in [1.32,3.62]:
        for h in [1.34,1.77,2.2]:
            b(0,y,h,17.7,.372,.062,wood)
            for j in range(32):
                m.cyl(R.uniform(-8.5,8.5),y,h+.16,.082,.28,R.choice([wood,light,iron,'#81523b']),8)
def deck(m):
    r=Random(613);b=m.box
    b(0,-7.3,.018,20.18,5.74,.078,'#5e4536')
    for j in range(115):
        x=-9.975+j*.175
        b(x,-7.298,.078,.168,5.711,.043,r.choice(['#936849','#89654b','#986e52','#805c40','#76553e']))
        for k in range(2):
            y=-9.632+k*4.65
            m.cyl(x-.04,y,.103,.008,.009,iron,5)
    b(-1.52,-7.575,.119,2.858,5.873,.037,'#bcbab7')
    for k in range(5):b(-1.52,-5.04-k*1.203,.142,2.855,.009,.009,'#908a80')
    for i,x in enumerate([-6.82,2.52,7.72]):
        y=-7.47
        m.cyl(x,y,.51,.044,.821,iron,12)
        for j in range(4):
            a=j*pi*.5
            m.beam((x,y,.159),(x+.367*cos(a),y+.367*sin(a),.137),.031,iron,6)
        m.cyl(x,y,.905,.641,.053,iron,32)
        m.cyl(x,y,.938,.611,.028,'#816344',32)
        m.cyl(x,y,1.69,.036,3.081,iron,12)
        # Segmented octagonal umbrella with radial battens and canvas valance.
        def pt(t,d,z):return (x+cos(t)*d,y+sin(t)*d,z)
        for j in range(8):
            a=j*pi*.25
            m.beam(pt(a,.021,2.39),pt(a,.789,2.756),.024,iron,6)
            m.beam(pt(a,.015,3.055),pt(a,1.819,2.371),.027,iron,6)
            for q in range(4):
                def corner(k):
                    t=a+pi/4*k/4
                    return pt(t,1.836*cos(pi*.125)/cos(t-a-pi*.125),2.419-.048*sin(k*pi/4))
                v=corner(q);u=corner(q+1)
                m.face([(x,y,3.137),v,u],'#e0d1ac' if j%2 else '#decba5')
                m.face([v,u,(*u[:2],u[2]-.087),(*v[:2],v[2]-.087)],'#b89f79')
        m.cyl(x,y,3.141,.362,.141,'#c7ac80',8,.054)
        for j in range(4):
            a=j*1.5708+.31+r.uniform(-.18,.21)
            cx=x+cos(a)*.982;cy=y+sin(a)*.982
            def chair(u,d,h):return (cx+u*sin(a)+d*cos(a),cy-u*cos(a)+d*sin(a),h)
            for t in (-1,1):
                for k in (-1,1):
                    m.beam(chair(t*.241,k*.254,.105),chair(t*.207,k*.181,.553),.018,iron,6)
                m.beam(chair(t*.243,-.197,.775),chair(t*.241,.19,.78),.021,stool,6)
                m.beam(chair(t*.207,-.18,.507),chair(t*.243,-.197,.775),.019,iron,6)
            b(cx,cy,.549,.427,.469,.062,stool,a)
            for t in range(13):m.beam(chair((t-6)*.036,.186,.552),chair((t-6)*.039,.279,1.019),.011,iron,5)
            m.beam(chair(-.247,.278,1.019),chair(.247,.278,1.019),.021,iron,6)
    for x in (-3.385,.284):
        y=-5.27
        b(x,y,.391,.851,.849,.56,'#767e76')
        b(x,y,.692,.881,.873,.083,'#aaa9a0')
        b(x,y,.742,.789,.78,.026,'#6d5038')
        for j in range(126):
            a=j*2.39996;h=r.uniform(.81,1.391)
            width=r.uniform(.33,.78)
            def p(t,d):
                return (x+width*t*cos(a)+sin(a)*d,y+width*t*sin(a)-cos(a)*d,.741+(h-.741)*(t+.43*sin(pi*t)))
            m.face([p(0,-.023),p(.54,-.14),p(1,0),p(.51,.14)],'#698a42' if j%3 else '#466437')
        y=-6.03
        b(x,y,.149,.781,.503,.073,iron)
        b(x,y,.611,.046,.056,.978,iron)
        b(x,y,1.435,.853,.071,1.185,iron)
        b(x,y-.04,1.435,.782,.019,1.106,'#ebe6d6')
        # Illustrated product cards, no speculative prices, brands or copy.
        for a in [-1,1]:
            for k in [-1,1]:
                u=x+a*.172;z=1.485+.188*k
                b(u,y-.059,z,.319,.008,.339,r.choice(['#7f9573','#ceb893','#d1c297','#a2b594']))
                for t,col in enumerate(['#f8e2b7','#8e5634','#eadcbe']):
                    rad=(.129,.096,.043)[t]
                    m.face([(u+rad*cos(j*pi/8),y-.067-t*.004,z+rad*sin(j*pi/8)) for j in range(16)],col)
        for j in range(2):b(x,y-.057,1.001+j*.039,.486-j*.097,.016,.019,'#463d2f')
