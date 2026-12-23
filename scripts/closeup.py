"""Walk-scale exterior parts. Dimensions in metres. Unmeasured fittings are approximations."""
from math import pi
metal='#67767b'
satin='#b4b9b5'
bronze='#805746'
dark='#48585e'
ivory='#e1ddd1'

def handles(face,u,v,ground):
    for sign in (-1,1):
        x=u+.112*sign
        face(x,v+.107,ground+1.114,.043,.047,.814,satin)
        for z in (.775,1.457):
            face(x,v+.058,ground+z,.047,.127,.055,metal)
            face(x,v,ground+z,.088,.038,.088,satin)

def ceiling(m,x,y,w,d,z):
    b=m.box
    b(x,y,z-.016,w,d,.047,'#d8c7b6')
    ny=max(2,round(d/1.16));nx=max(1,round(w/1.34))
    for i in range(ny+1):b(x,y+d*(i/ny-.5),z-.045,w,.026,.026,'#a39990')
    for i in range(nx+1):b(x+w*(i/nx-.5),y,z-.045,.025,d,.026,'#a39990')
    for i in range(1,ny,3):
        for j in range(0,nx,3):
            a=x+w*((j+.5)/nx-.5);c=y+d*((i+.5)/ny-.5)
            b(a,c,z-.07,.345,.93,.097,metal)
            b(a,c,z-.112,.29,.832,.043,'#fff3d0')

def stairs(m):
    # All the stairs and landings connect without collider-only assistance.
    # Common pitch keeps the walking direction and rail alignment consistent.
    b=m.box
    tread='#b4afa4';edge='#e0d7c4'
    def rail(a,c):
        m.beam(a,c,.041,bronze,10)
        for dz in (.29,.60):
            m.beam((*a[:2],a[2]-dz),(*c[:2],c[2]-dz),.019,metal,6)
    # End columns and edge beams carry the half-landings, leaving both
    # stair lanes and the crossover paths unobstructed.
    for x in [-25.76,-21.78]:
        for y in [.42,7.83]:
            b(x,y,4.408,.236,.238,8.448,'#b9927e')
            b(x,y,.627,.304,.321,.351,'#866252')
            for z in (2.24,4.28,6.32,8.36):b(x,y,z,.261,.277,.13,bronze)
    for i in range(4):
        b(-23.77,7.72 if i%2==0 else .476,2.157+2.04*i,4.12,.243,.24,'#b9927e')
    for flight in range(4):
        sign=1 if flight%2==0 else -1
        x=-24.68+1.82*(flight%2)
        z0=.46+flight*2.04
        y0=4.1-sign*1.90
        run=3.8/12
        for k in range(12):
            y=y0+sign*(k+.5)*run
            z=z0+.17*(k+1)
            b(x,y,z-.142,1.82,run+.004,.284,tread)
            b(x,y-sign*(.5*run-.019),z-.017,1.82,.059,.036,edge)
            for shift in (.069,.095):b(x,y-sign*(.5*run-shift),z,1.62,.014,.004,metal)
        for dx in (-.876,.876):
            def at(t,h):return (x+dx,y0+sign*t*3.8,z0+2.04*t+h)
            for j in range(13):
                t=j/12
                m.beam(at(t,.05),at(t,1.09),.024,metal,6)
            rail(at(0,1.09),at(1,1.09))
            # continuous inclined cheeks
            pts=[at(u,z) for u,z in [(0,-.275),(1,-.275),(1,.19),(0,.19)]]
            m.add([(x0+t,y,z) for t in (-.06,.06) for x0,y,z in pts],
              [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'#c29278')
        end=z0+2.04
        y=4.1+sign*2.775
        # Upper landing extends all the way to a door. Lower landings turn back on themselves.
        width=5.12 if flight==3 else 3.78
        b(-25.66+width/2,y,end-.13,width,1.752,.26,tread)
        if flight==3:
            b(-20.5,y,end-.14,.10,1.75,.261,tread)
        for xx in (-25.59,-21.96):
            if flight==3 and xx>-22:continue
            for i in range(6):b(xx,y-.78+i*.312,end+.53,.048,.048,1.06,metal)
            rail((xx,y-.872,end+1.089),(xx,y+.872,end+1.089))
        if flight==3:
            for start,stop in [(-25.6,-25.16),(-22.34,-20.72)]:
                rail((start,.49,end+1.065),(stop,.49,end+1.065))
                for k in range(5):b(start+k*(stop-start)/4,.49,end+.51,.04,.04,1.07,metal)
            continue
        yy=y+sign*.807
        for j in range(14):b(-25.56+(width-.18)*j/13,yy,end+.51,.04,.04,1.07,metal)
        rail((-25.59,yy,end+1.065),(-25.72+width,yy,end+1.065))
    from featured import _wall,_curtain
    # Access from the upper landing into the hall, door remains closed.
    b(-23.75,.154,8.49,3.813,.624,.26,tread)
    b(-23.75,.074,10.184,4.72,.468,3.125,'#bd937a')
    _curtain(_wall(m,0,.298,2),23.75,9.94,2.73,2.64,2,1,metal,'#354c56')
    handles(_wall(m,0,.298,2),23.75,.199,8.62)
    b(-20.44,1.34,10.17,.34,2.27,3.13,'#cda48f')
    b(-21.26,2.148,9.16,1.59,.115,1.08,metal)
    ceiling(m,-23.41,4.21,5.47,7.72,11.74)
