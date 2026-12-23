"""Entrance reveals and shallow glazed vestibules. No light sources.
Use real depth behind each sheet. Furniture silhouettes are indicative only.
"""
from math import sin,cos,pi
from random import Random
from featured import _wall
steel='#737f83';dark='#373f44';trim='#a3adb0';stone='#c7bbae';gold='#b29455';umber='#704a35'
def glazing(w,x,y,z,width,height):
    w.mesh.face([w.point(x+du*width,y,z+dv*height) for du,dv in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]],'#507b7e')
def shell(m,x0,x1,y0,y1,h,c,openings):
    # Genuine recesses in the west wall. Keep structure above, below and
    # between each bay. Camera, contact tests and export use this geometry.
    depth=4.34
    def block(x,t,y,u,z,v):
        if min(t-x,u-y,v-z)>.00001:m.box(.5*(x+t),.5*(y+u),.5*(z+v),t-x,u-y,v-z,c)
    block(x0+depth,x1,y0,y1,0,h)
    curr=y0
    for u,w,s,t in sorted(openings,reverse=True):
        lo=-u-w/2;hi=-u+w/2
        block(x0,x0+depth,curr,lo,0,h)
        block(x0,x0+depth,lo,hi,0,s)
        block(x0,x0+depth,lo,hi,t,h)
        curr=hi
    block(x0,x0+depth,curr,y1,0,h)
def hall(w,u,dz,width,height,depth,mode,front=.0):
    m=w.mesh
    def b(x,y,z,a,d,h,c):w(u+x,front+y,dz+z,a,d,h,c)
    def p(x,y,z):return w.point(u+x,front+y,dz+z)
    b(0,-depth/2,.012,width,depth,.024,'#b0a28f')
    b(0,-depth/2,height-.063,width,depth,.111,'#d3ccbb')
    b(0,-depth+.076,height/2,width,.125,height,'#c1b7a7')
    b(0,-depth+.144,.27,width,.033,.52,'#645d54')
    for s in (-1,1):
        b(s*(width/2-.049),-depth/2,height/2,.103,depth,height,'#c6bcad')
        b(s*(width/2-.105),-depth/2,.178,.038,depth,.331,'#69584b')
    # Reveal the rear plane through the doors. Narrow gridded clerestory.
    n=max(2,int(width/2.47))
    for k in range(n):
        x=(k-.5*(n-1))*2.02
        b(x,-depth+.19,1.18,1.92,.093,2.365,umber)
        for s in (-1,1):
            b(x+s*.448,-depth+.251,1.144,.823,.084,2.209,'#6d4734')
            b(x+s*.448,-depth+.303,1.507,.625,.038,1.01,'#52696b')
            b(x+s*.082,-depth+.345,1.01,.032,.072,.39,gold)
    # A second-level return, railing and upper wall panels inside the refectory.
    if height>5:
        b(0,-depth/2-.445,3.47,width,depth-.91,.32,stone)
        b(0,-depth+.226,5.21,width-.22,.24,2.05,'#647477')
        for j in range(13):
            x=(j-6)*(width-.45)/12
            b(x,-depth+.376,5.21,.086,.116,2.18,steel)
        for j in range(47):
            b((j-23)*(width-.24)/46,-1,4.078,.025,.045,1.012,steel)
        b(0,-1,4.601,width,.087,.078,umber)
        for x in (-4.05,0,4.05):b(x,-depth*.54,height/2,.375,.38,height,stone)
    # Gridded soffit with recessed trim and non-emissive diffuser panels.
    for i in range(1,int(depth/.6)+1):b(0,-i*.6,height-.12,width,.021,.018,steel)
    for i in range(-int(width/1.2),int(width/1.2)+1):
        b(i*.6,-depth/2,height-.12,.017,depth,.021,steel)
    for i in range(max(1,int(width/1.81))):
        x=(i-.5*(max(1,int(width/1.81))-1))*1.8
        for y in [-1.04,-2.71]:
            b(x,y,height-.138,.595,.55,.074,steel)
            b(x,y,height-.181,.512,.48,.021,'#ecdfbf')
    if mode=='sgy':
        # Foreground door frame and gasket.
        for s in (-1,1):
            b(s*1.783,.048,1.263,.108,.116,2.531,'#49524f')
            for z in [.198,2.07]:
                b(s*.819,.078,z,.184,.108,.074,trim)
                b(s*.819,.14,z,.047,.019,.054,steel)
            b(s*.54,.074,2.154,.389,.07,.059,steel)
            m.beam(p(s*.58,.116,2.15),p(s*.707,.21,2.21),.014,steel,6)
        # Suspended gilt cylinders above the vestibule, visible through the transom.
        for i in range(5):
            x=(i-2)*.132;y=-1.49+.091*abs(i-2)
            z=height-.312-.018*abs(i-2)
            m.cyl(*p(x,y,z),.051,.296,'#c59a56',10)
            for j in (-1,1):m.cyl(*p(x,y,z+j*.123),.059,.02,umber,12)
        b(0,-depth+.255,2.314,1.86,.078,.154,'#9f4231')
        b(-1.348,-1.74,1.36,.53,.18,.87,'#436e8c')
        for j in (0,1):b(-1.348,-1.64,1.26+j*.23,.421,.028,.191,'#e2dbd1')
        b(1.272,-1.9,.403,.71,.772,.766,umber)
        b(1.272,-1.9,.829,.793,.822,.104,stone)
    else:
        # Bench and reception cabinet, strictly behind the exterior envelope.
        for s in (-1,1):
            a=s*width*.325
            b(a,-2.43,.38,1.67,.563,.096,umber)
            b(a,-2.69,.622,1.665,.06,.45,'#8f6044')
            for j in (-.7,.7):b(a+j,-2.44,.214,.083,.409,.404,dark)
            b(a,-2.785,1.953,1.101,.12,1.282,'#89523b')
            b(a,-2.711,1.976,.97,.042,1.146,'#d6c7a4')
            for j in range(3):b(a,-2.674,1.748+j*.22,.712,.036,.13,['#8e4d33','#987343','#47777b'][j])
        for i in range(round(width/1.01)):
            x=(i+.5)*width/round(width/1.01)-width*.5
            b(x,-.574,.037,width/round(width/1.01)-.01,1.04,.026,'#554f47')
        for j in range(16):b(0,-.1-.062*j,.053,width-.04,.023,.008,'#8c8170')
    # Headrail, hinges and threshold strip. Kept outside the walking cylinder.
    b(0,.029,.042,width,.155,.086,steel)
    b(0,.037,.091,width,.105,.012,trim)
def palm(m,x,y,h,seed):
    r=Random(seed)
    m.cyl(x,y,h*.5,.167,h,'#5b4131',13,.122)
    for j in range(int(h/.106)):
        m.cyl(x,y,j*.106+.081,.163+.024*r.random(),.087,r.choice(['#604533','#574338','#76533a']),10,.122)
    for i in range(23):
        a=i*2.39996323
        tilt=-.89+i*.102
        length=r.uniform(.8,1.15);stem=r.uniform(.46,.89)
        z=h-.476+.023*i
        ax=x+cos(a)*stem*cos(tilt);ay=y+sin(a)*stem*cos(tilt);az=z+sin(tilt)*stem
        c=r.choice(['#617e34','#375f26','#3e722a','#628337','#538433','#668f38'])
        m.beam((x,y,z),(ax,ay,az),.024,'#667534',5)
        # Each fan has its own folded central vein and individually drooping fingers.
        for j in range(21):
            spread=(j-10)*.087
            scale=length*(1-.24*abs(spread)+r.uniform(-.1,.065))
            def p(t,k):
                v=spread+k
                u=scale*t
                side=u*sin(v)
                ahead=u*cos(v)*cos(tilt)
                d=az+u*cos(v)*sin(tilt)+.127*sin(t*3.14159)-.365*t*t*t-.061*t*abs(v)
                return (ax+ahead*cos(a)-side*sin(a),ay+ahead*sin(a)+side*cos(a),d)
            m.face([(ax,ay,az),p(.48,-.048),p(.48,.048)],c)
            m.face([p(.48,-.048),p(.86,-.023),p(.86,.023),p(.48,.048)],c)
            m.face([p(.86,-.023),p(1.,0),p(.86,.023)],c)
