"""East-campus auditorium. Orientation is built in, so set the object angle to zero.

Footprint 271958271 from OpenStreetMap. Front elevation is fitted to the
east-campus auditorium photograph, corroborated by a USTC group photo.
https://image2.slideserve.com/5019956/slide6-l.jpg
https://physics.ustc.edu.cn/2019/0723/c3588a389327/page.htm
The red heading above the building is slide typography. No sign is inferred.
Unseen flanks, rear exits, roof construction and heights are interpretations.
"""
from math import pi,cos,sin
from meshlib import Mesh

FRONT_AZIMUTH = pi/2 + .042
HEIGHT = 16.52

def hall(m,w=74.97,d=51.58,h=16.52):
    # Local X goes along the entrance, +Y into the auditorium. The wall
    # coordinates were measured after projecting the way into this frame.
    g=Mesh()
    b=g.box
    tile='#d8ccc0'
    grout='#ada49b'
    top='#c9c4bd'
    glint='#ece4d6'
    band='#b2a597'
    plinth='#906754'
    rub='#694e46'
    steel='#8f9694'
    silver='#c5cdca'
    shadow='#494d53'
    glass='#577e89'
    steps='#bdb5a9'

    def parapet(y,span,width,length,z):
        # The roof slab, dark drip groove and standing seams read separately.
        b(0,y,z-.19,span,length,.38,band)
        b(0,y,z+.025,width,length+.22,.09,shadow)
        b(0,y,z+.105,width+.1,length+.27,.108,glint)
        for s in [-1,1]:
            b(s*(width/2-.09),y,z+.28,.178,length+.25,.372,top)
            b(0,y+s*(length/2+.024),z+.27,width,.19,.37,top)
            b(s*width/2,y,z-.177,.078,length+.3,.417,top)

    # Wide hall behind the projected foyer, with flanking egress galleries.
    b(0,3.495,6.41,48.86,66.19,12.82,tile)
    b(-22.075,-29.908,6.41,4.7,.618,12.82,tile)
    b(0,3.494,.63,48.95,66.33,1.26,plinth)
    b(0,3.494,1.294,49,66.4,.092,band)
    b(0,3.495,12.627,49.35,66.67,.854,top)
    parapet(3.49,49.9,50.36,67.71,13.33)
    # A shallow raised central roof is visible above the front coping.
    b(0,2.924,14.14,35.81,58.67,1.527,band)
    b(0,2.924,15.31,35.5,58.4,.82,'#b5b1a8')
    parapet(2.92,36.26,36.45,59.06,16.03)
    for i in range(-15,16):
        b(i*1.128,2.92,16.225,.053,58.29,.088,'#cecac2')
    for s in (-1,1):
        # Broad unglazed acoustic wall panels, narrow high lights at the sides.
        for j in range(13):
            y=-26.98+j*5.074
            b(s*24.453,y,6.77,.083,.073,10.93,grout)
            b(s*24.507,y,6.88,.174,.48,10.81,top)
            if j==12:continue
            t=y+2.535
            if j in [0,3,6,9,11]:
                b(s*24.501,t,1.648,.149,2.793,3.276,rub)
                b(s*24.594,t,1.619,.116,2.535,3.075,shadow)
                for sign in [-1,1]:
                    b(s*24.667,t+.602*sign,1.986,.053,1.084,1.741,glass)
                b(s*25.132,t,3.376,1.473,3.852,.252,glint)
                b(s*25.005,t,.126,1.21,3.29,.242,steps)
            b(s*24.461,t,10.31,.081,3.2,1.249,shadow)
            for k in [-1,0,1]:
                b(s*24.513,t+k*1.03,10.312,.053,.962,1.081,'#79919a')
        for z in [4.014,8.139,11.632]:
            b(s*24.46,3.486,z,.075,66.21,.057,band)
        # Carved plinth and paired rear service entries.
        b(13.98*s,36.645,1.631,3.67,.195,3.266,rub)
        for side in [-1,1]:
            b(13.98*s+side*.802,36.784,1.558,1.544,.141,3.07,shadow)
        b(13.98*s,37.1,3.45,4.614,1.148,.221,top)
    for i in range(-9,10):
        b(i*2.55,36.605,6.721,.038,.047,10.736,grout)
    for z in (3.811,6.441,9.09,11.637):
        b(0,36.618,z,48.85,.066,.041,grout)

    # Stone-clad entrance block. Open across the central three glazed bays.
    front=-36.59
    floor=1.84
    opening=11.445
    lintel=11.538
    b(0,-33.11,.915,39.367,7.015,1.83,steps)
    b(0,-30.136,7.343,39.367,1.168,11.025,shadow)
    b(0,-33.111,12.907,39.367,6.974,2.738,tile)
    for s in [-1,1]:
        x=s*15.563
        b(x,-33.107,6.673,8.235,6.974,9.701,tile)
        b(x,-33.101,2.46,8.304,7.1,1.327,plinth)
        b(x,-33.108,3.161,8.327,7.119,.091,rub)
        for i in range(1,13):
            b(s*(opening+.642*i),front-.028,7.361,.019,.033,8.33,band)
        for i in range(1,9):
            z=3.157+i*.926
            b(x,front-.027,z,8.233,.038,.029,grout)
            if i%2==0:b(x,front-.03,z+.105,8.228,.038,.024,grout)
            b(s*19.704,-33.11,z,.041,6.959,.023,grout)
    for k in range(-30,31):
        b(k*.643,front-.026,12.83,.018,.032,2.591,band)
    for z in [11.529,12.86,12.961,13.954]:
        b(0,front-.026,z,39.343,.039,.031,grout)
    # Two projecting full-height piers, retaining the inset copper-brown centre.
    for s in [-1,1]:
        x=5.407*s
        b(x,front+.444,6.701,1.283,1.273,9.735,tile)
        b(x,front-.212,6.739,.257,.093,9.386,plinth)
        b(x,front-.01,2.441,1.334,.623,1.238,plinth)
        b(x,front-.149,11.065,1.278,.238,.154,rub)
        b(x,front-.165,11.464,1.304,.238,.151,rub)
    # Dark recessed inner door plane, translucent-looking blue-green outer panels.
    from vestibule6 import hall as vestibule,glazing
    from featured import _wall
    foyer=_wall(g,0,front,0)
    vestibule(foyer,0,1.84,22.88,9.68,5.62,'auditorium',-.119)
    for i in range(-10,11):
        b(i,-33.11,7.92,.062,5.11,.091,steel)
    for x,span,n in [(-8.751,5.422,3),(0,9.565,4),(8.751,5.422,3)]:
        b(x,front+.049,8.01,span,.495,.805,tile)
        for j in range(n):
            u=x+(j-.5*(n-1))*span/n
            glazing(foyer,u,-.076,9.978,span/n,3.043)
            glazing(foyer,u,-.053,6.07,span/n,2.911)
            b(u,front-.206,8.02,.018,.028,.767,band)
        for j in range(n+1):
            u=x+(j-.5*n)*span/n
            b(u,front+.051,9.981,.052,.074,3.115,steel)
            b(u,front+.029,6.099,.05,.079,2.978,steel)
        b(x,front+.056,4.568,span,.106,.11,steel)
        # Brushed metal details, vertical pull handles and a blue safety stripe.
        leaves=6 if x==0 else 4
        for j in range(leaves):
            dx=span/leaves
            u=x+(j-.5*(leaves-1))*dx
            glazing(foyer,u,-.129,3.191,dx,2.656)
            b(u-dx/2,front+.094,3.191,.043,.125,2.737,steel)
            b(u,front+.098,3.033,dx,.07,.094,'#335b8a')
            b(u,front+.095,1.942,dx,.073,.159,rub)
            b(u+(.5*dx-.146)*(1 if j%2==0 else -1),front+.012,2.974,.039,.118,.829,silver)

    # Oversailing folded fascia and broad ten-riser granite stair.
    b(0,-33.66,14.352,42.934,10.851,.724,band)
    b(0,-33.661,15.22,42.934,10.848,1.022,top)
    b(0,-33.661,15.778,43.125,10.931,.111,glint)
    b(0,-33.66,15.805,42.565,10.501,.121,'#b2aea8')
    for j in range(-32,33):
        b(j*.657,-39.119,15.089,.031,.078,1.35,grout)
    for s in (-1,1):
        b(s*18.81,-39.24,15.356,1.55,.282,.47,steel)
        b(s*18.81,-39.411,15.361,1.308,.123,.308,'#e9e4d9')
    b(0,front-.651,1.748,43.305,1.425,.184,steps)
    for k in range(10):
        z=floor*(10-k)/10
        y=front-1.541-k*.381
        b(0,y,z/2,44.763,.385,z,steps)
        b(0,y-.183,z-.047,44.826,.058,.085,glint)
    for i in range(-12,13):
        b(i*1.735,front-.65,1.843,.021,1.317,.011,grout)

    a=FRONT_AZIMUTH
    ca,sa=cos(a),sin(a)
    m.v.extend((ca*x-sa*y,sa*x+ca*y,z) for x,y,z in g.v)
    offset=len(m.v)-len(g.v)
    m.f.extend(tuple(i+offset for i in face) for face in g.f)
    m.c.extend(g.c)

