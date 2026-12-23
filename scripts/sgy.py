"""Tianshi Road, Building 204 and campus coffee shop. Local +X south, -Y west.
Facade registration, photo landmarks and limitations in references/sgy-204.md.
The entrance centres on the LEFT pair of curtain bays, not on the wing seam.
"""
from math import sin,cos,pi
from random import Random
import lettering
from vestibule6 import hall,glazing,palm
from featured import _wall
white='#e6e6dd';silver='#b6bdc0';shade='#526067';glass='#25404b';dark='#1c3338'
tile='#cd7255';brick='#a65c51';stone='#b8a398';rail='#798588'
clad='#d1d4d1'; joint='#9ea6a7'; slate='#4c565c'
C=-3.18
rise=.16
run=.33
landing=15*rise
lip=-9.14

def _facade(m,x,y,side,length,count,bottom=0,warm=False):
    """Inset windows, thin fins, recessed grilles and articulated piers."""
    wall=_wall(m,x,y,side)
    step=(length-.6)/count
    for k in range(count+1):
        u=step*(k-count*.5)
        width=.56 if k in (0,count) else (.38 if k%2 else .65)
        wall(u,.211,(17.82+bottom)/2,width,.47,17.82-bottom,tile if warm else clad)
        if not warm:
            for j in range(1,18):
                if j>bottom:wall(u,.452,j,width,.018,.022,joint)
    for k in range(count):
        u=step*(k-count*.5+.5)
        for j in range(5):
            z=2.03+3.41*j
            if z-1<bottom:continue
            w=step-.71
            wall(u,.037,z,w+.19,.121,2.26,slate)
            wall(u,.106,z,w,.057,2.08,('#3b535e','#56727a','#324959','#60787b')[(j*3+k)%4])
            for i in (-1,1):
                wall(u+i*w/6,.149,z-.22,.048,.056,1.62,dark)
            wall(u,.167,z+.59,w,.072,.065,dark)
            if (k+j)%4==2:
                for i in range(5):
                    wall(u+w*(.266+i*.023),.153,z-.19,.038,.07,1.50,'#a09a88')
            if j and not warm:
                # Grey horizontal plant screens on the side facing the second teaching block.
                wall(u,.229,z-.58,step-.52,.58,.094,clad)
                wall(u,.36,z-.18,step-.53,.12,.85,slate)
                for s in (-1,0,1):
                    wall(u+s*(step-.58)*.477,.47,z-.16,.051,.09,.88,rail)
                for i in range(6):
                    wall(u,.48,z-.513+i*.134,step-.59,.047,.064,'#778284')
            else:
                wall(u,.163,z-1.13,w+.35,.37,.10,white)
    wall(0,.218,18.56,length,.49,1.52,tile if warm else clad)
    wall(0,.471,18.56,length,.03,.028,joint)
    for i in range(1,count*3):
        wall((i/(count*3)-.5)*length,.472,18.56,.021,.034,1.52,joint)
    wall(0,.238,19.36,length+.12,.56,.103,white)

def _dish(m,x,y,z,angle):
    # Two fixed satellite antennae, each with rim, pedestal and focus arm.
    for i in (-1,1):
        m.box(x+i*.89,y,z+.085,.096,1.78,.16,brick)
        m.box(x,y+i*.89,z+.085,1.88,.096,.16,brick)
        m.beam((x+i*.81,y,z+.115),(x,y,z+.35),.036,shade)
        m.beam((x,y+i*.81,z+.115),(x,y,z+.35),.036,shade)
    m.cyl(x,y,z+.72,.094,1.44,silver)
    def pt(u,v,t):
        a=v*cos(angle)+t*sin(angle)
        return (x+a*.84+u*.54,y+a*.54-u*.84,z+1.45+t*cos(angle)-v*sin(angle))
    n=18
    def ring(i,r):
        a=2*pi*i/n
        return pt(r*cos(a),r*sin(a),.21*r*r)
    for i in range(n):
        a,b=ring(i,.59),ring(i+1,.59)
        c,e=ring(i,1.14),ring(i+1,1.14)
        m.face([pt(0,0,0),a,b],white)
        m.face([a,c,e,b],clad)
        m.beam(c,e,.031,silver)
        if i%6==0:m.beam(c,pt(0,0,.96),.016,rail)
    m.beam(pt(0,0,.87),pt(0,0,1.05),.078,shade)

def _wings(m):
    # The path OSM 1135725450 passes beneath the north wing. Leave its
    # entire width open, including the continuation into the east courtyard.
    for l,r,b,t,base,h,c in [(-23.46,-11.87,-3.02,8.79,-.08,3.59,tile),
                             (-7.71,-2.23,-3.02,8.79,-.08,3.59,tile),
                             (-23.46,-2.23,-3.02,8.79,3.59,18.83,'#c76d53'),
                             (-2.23,25.23,-4.13,4.98,-.08,18.79,'#8b918f')]:
        m.box((l+r)/2,(b+t)/2,(base+h)/2,r-l,t-b,h-base,c)
    _facade(m,11.5,4.98,2,27.46,8)
    _facade(m,15.92,-4.13,0,18.62,5)
    _facade(m,-12.845,8.79,2,21.23,6,3.61)
    _facade(m,-23.46,2.885,3,11.81,3,warm=True)
    _facade(m,-17.65,-3.02,0,11.62,3,warm=True)
    _facade(m,-9.80,-3.02,0,4.07,1,3.61,True)
    _facade(m,-6.65,-3.02,0,2.23,1,3.61,True)
    for l,r in [(-23.46,-11.87),(-7.71,-2.23)]:
        n=3 if l<-20 else 1
        for k in range(n):
            x=l+(r-l)*(.5+k)/n
            m.box(x,8.845,1.99,2.44,.14,1.93,glass)
            m.box(x,8.93,1.99,.076,.07,1.93,rail)
        m.box((l+r)/2,8.86,.34,r-l,.21,.71,slate)
    for x in [-11.87,-7.71]:
        m.box(x,2.886,.35,.11,11.9,.79,shade)
        for y in [-3,8.79]:
            m.box(x,y,1.79,.36,.62,3.63,clad)
        for j in range(4):
            m.box(x,j*2.65-1.12,2.68,.119,1.79,.21,clad)
    for y in [-3.27,-.45,2.8,6.08,9.01]:
        m.box(-9.79,y,3.49,4.19,.38,.24,clad)
        m.box(-9.79,y,3.34,1.33,.18,.063,'#fff0cf')
    m.box(-9.79,1.1,-.005,3.93,16,.05,'#afa99b')
    # Red-tiled end walls and the short return at the right of the vestibule.
    for x,y,side,w in ((25.23,.435,1,9.11),(4.71,-4.13,0,3.78),(-2.23,6.89,1,3.82)):
        wall=_wall(m,x,y,side)
        wall(0,.25,9.66,w,.55,19.32,tile)
        for j in range(1,7):
            wall(0,.529,j*2.76,w,.031,.12,clad)
        for j in range(1,round(w/.7)):
            wall(j*w/round(w/.7)-w*.5,.528,9.67,.015,.018,19.29,brick)
        for i in range(1,76):
            wall(0,.527,.254*i,w,.018,.02,'#b65e48')
    # Capped, low parapets, separate roof levels, NO centred penthouses.
    for l,r,b,t,roof,col in [(-23.46,-2.23,-3.02,8.79,18.83,tile),
                            (-2.23,25.23,-4.13,4.98,18.79,clad)]:
        x=(l+r)/2;y=(b+t)/2
        m.box(x,y,roof,r-l,t-b,.102,'#595958')
        for j in range(1,round((r-l)/1.83)):
            m.box(l+1.83*j,y,roof+.06,.027,t-b,.018,slate)
        for a in [b,t]:
            m.box(x,a,19.057,r-l,.22,.59,col)
        for a in [l,r]:
            m.box(a,y,19.057,.24,t-b,.59,col)
    m.box(-2.29,2.54,19.39,.42,12.57,.51,tile)
    m.box(-15.54,6.74,19.20,5.64,.67,.73,clad)
    m.box(-15.54,6.74,19.59,5.74,.78,.07,white)
    for i in range(4):
        m.box(-1.37+i*.7,6.78,19.06,.53,1.81,.71,tile)
    _dish(m,15.32,-.51,18.85,.52)
    _dish(m,20.63,1.47,18.85,.81)
    for x in [23.00,24.79]:m.box(x,.62,19.57,.23,4.85,1.35,tile)
    m.box(23.9,.62,20.29,2.09,4.92,.19,tile)

def _entrance(m):
    # Facing west, four glazed bays. The door and lettering are aligned
    # with the two bays to the left. Glass to the right is recessed.
    m.box(-1.355,-4.92,12.56,8.59,4.58,13.77,'#243a3b')
    m.box(-1.355,-5.23,19.508,8.78,4.66,.23,clad)
    for s in [-1,1]:
        m.box(-1.355+4.185*s,-5.25,12.48,.29,4.44,13.97,tile)
        for j in range(4):
            x=-1.355+s*4.34
            m.box(x,-5.23,7.82+j*3.28,.052,4.37,.096,white)
    axes=(-5.34,-3.09,-.97,.98,2.80)
    for k in range(4):
        x=(axes[k]+axes[k+1])/2;w=axes[k+1]-axes[k]
        for j in range(4):
            z=7.48+j*3.314
            m.box(x,-7.233,z,w-.22,.078,3.292,
                  ('#223f46','#355050','#294549','#243437')[(k+2*j)%4])
            m.box(x,-7.29,z-.83,w-.23,.058,.61,'#1b2c2c')
            m.box(x,-7.31,z,w*.021,.053,3.32,'#142927')
            for dz in [-1.16,-.49,1.57]:
                m.box(x,-7.323,z+dz,w-.23,.067,.049,'#142827')
            if (j+k)%2:
                m.box(x-.386,-7.289,z+.886,.697,.036,.71,'#3c555d')
    for i,x in enumerate(axes):
        width=(.65,.51,.48,.45,.3)[i]
        m.box(x,-7.369,12.48,width,.36,13.94,clad)
        for j in range(16):
            m.box(x,-7.554,5.97+.841*j,width,.018,.016,joint)
    m.box(-1.37,-7.37,19.15,8.71,.49,.53,clad)
    # Part of the canopy overhangs open space, with exposed white rafters.
    m.box(-1.33,-7.421,5.421,8.93,.61,.907,'#d6dbd9')
    for i in range(1,8):
        m.box(-5.795+i*1.116,-7.734,5.421,.012,.022,.91,joint)
    m.box(C,-6.59,5.405,4.71,1.82,.88,clad)
    m.box(C,-6.6,4.969,4.71,1.82,.094,shade)
    for j in range(5):
        m.box(-.932+j*.955,-5.868,5.565,.185,3.19,.56,'#e3e5df')
    lettering.draw(m,'少年班',C-.856,-7.753,5.44,1.946,.741,'#c41c2f')
    m.text('School of',C+.762,-7.762,5.593,.879,.196,'#236ca1')
    m.text('the Gifted Young',C+1.138,-7.762,5.289,1.623,.196,'#236ca1')
    for x in (-5.28,-1.041):
        m.box(x,-5.489,2.47,.533,3.24,5.005,clad)
        for i in range(1,7):
            m.box(x,-7.115,.713*i,.539,.014,.018,joint)
    m.box(-3.167,-4.95,1.196,4.194,3.82,2.392,dark)
    panel=_wall(m,C,-7.016,0)
    hall(panel,0,2.4,3.668,2.548,2.798,'sgy')
    # Pair of doors, sidelights and upper fanlight.
    for j in range(4):
        x=C+(j-1.5)*.879
        active=j in (1,2)
        glazing(panel,x-C,.002,3.526,.877,2.244)
        m.box(x,-7.023,3.48,.879,.023,.112,'#ba3041')
        m.box(x,-7.047,2.49,.886,.034,.138,rail)
        glazing(panel,x-C,.002,4.797,.877,.317)
    for j in range(5):
        m.box(C+(j-2)*.879,-7.029,3.679,.034,.058,2.547,'#283639')
    for z in [4.617,4.937]:m.box(C,-7.039,z,3.686,.083,.064,rail)
    for sign in [-1,1]:
        x=C+sign*.13
        m.beam((x,-7.15,3.056),(x,-7.15,3.94),.025,silver,8)
        for z in (3.105,3.85):m.beam((x,-7.15,z),(x,-7.044,z),.019,silver)
    # Panes below the open canopy and the smooth red-tile return.
    m.box(1.08,-4.31,2.5,3.69,.36,5.01,glass)
    for x in [-.44,.269,1.061,1.817,2.571]:m.box(x,-4.517,2.5,.051,.12,5,shade)
    m.box(1.08,-4.535,3.15,3.69,.118,.095,shade)
    m.box(.943,-4.755,2.501,.316,.735,5.002,clad)
    # Recessed side light, lintel sensor and panel reveals.
    for j in range(-3,4):
        m.box(C+j*.537,-7.723,5.419,.007,.014,.872,'#b3b9b8')
    m.box(C,-7.104,4.654,.326,.104,.065,dark)
    m.box(C,-7.161,4.643,.092,.018,.022,'#77b6af')
    for x in (-.37,.41,1.59,2.16):
        m.box(x,-4.602,3.336,.071,.035,2.51,'#344e56')
    for x in (C-1.319,C+1.319):
        m.box(x,-7.022,4.091,.772,.015,.369,'#34494e')
        m.box(x,-7.025,4.321,.776,.021,.046,'#557071')
    # A narrow paved strip below the canopy alongside the stair.
    m.box(1.326,-8.181,.002,2.625,7.43,.046,'#b7ad9f')
    for j in range(8):
        m.box(1.326,-4.976-j*.921,.028,2.623,.016,.012,joint)

def _steps(m):
    width=5.48
    front=lip-14*run
    granite='#b8aa9d'
    edge='#d1c4b4'
    m.box(C,(lip-6.16)/2,landing/2,width,-6.16-lip,landing,granite)
    m.box(C,lip+.056,landing-.028,width+.025,.141,.056,edge)
    for i in range(14):
        y=front+run*i
        z=(i+1)*rise
        m.box(C,y+run/2,z/2-.02,width,run,z+.04,granite)
        m.box(C,y+.051,z-.022,width+.016,.133,.044,edge)
        for off in (.034,.067):m.box(C,y+off,z+.003,width,.012,.006,'#81786b')
        for sign in (-1,1):
            m.box(C+sign*width/6,y+run*.5,z+.003,.013,run,.006,'#938575')
    for s in (-1,1):
        x=C+s*(width/2-.079)
        def post(j,z):
            return (x,front+run*j+.116,rise*(1+j)+z)
        for i in (0,4,8,11,14):
            m.box(x,post(i,0)[1],post(i,.528)[2],.072,.093,1.079,rail)
            m.box(x,post(i,0)[1],post(i,.052)[2],.143,.174,.101,silver)
        for i in range(7):
            top=i==6
            z=.148+i*.146
            m.beam(post(0,z),post(14,z),.057 if top else .021,rail if top else silver,8)
            m.beam(post(14,z),(x,-7.17,landing+z),.057 if top else .021,rail if top else silver,8)
        m.box(x,-7.173,landing+.516,.062,.061,1.058,rail)
        # Clipped shrubs in entrance pots.
        px=C+s*1.83
        m.cyl(px,-7.538,landing+.246,.236,.485,'#943f38',32,.322)
        for j in range(4):m.cyl(px,-7.538,landing+.09+.104*j,.252+.018*j,.021,'#843c35',32)
        m.cyl(px,-7.538,landing+.485,.345,.062,brick,32)
        m.ell(px,-7.538,landing+1.01,.565,.513,.589,'#637f36',10,6)
        for i in range(6):
            a=i*pi/3
            m.ell(px+.34*cos(a),-7.538+.34*sin(a),landing+1.146,.233,.229,.266,
                  ['#77943a','#527331','#66873d'][i%3],7,4)
        # The pair of garden lanterns flanks the foot of the stairs.
        x=C+s*3.611;y=-12.928
        color='#293436'
        m.cyl(x,y,1.278,.046,2.551,color,10)
        m.cyl(x,y,.189,.132,.378,color,10,.087)
        m.cyl(x,y,2.72,.146,.427,'#ece3ce',8,.204)
        m.cyl(x,y,2.94,.247,.136,color,8,.086)
        m.cyl(x,y,3.063,.051,.145,color,8)
        for j in range(4):
            a=j*pi/2+.7854
            m.beam((x+.139*cos(a),y+.139*sin(a),2.49),(x+.207*cos(a),y+.207*sin(a),2.905),.012,color,6)
        # Keep greenery clear of the pedestrian passage.
        for i in range(5):
            u=C+s*(4.43+i*.074)
            m.ell(u,-7.414-i*1.247,.589,.827,.91,.61+.111*(i%2),('#517a3a','#7a933e','#6d8538')[i%3],9,5)
    # The fan palms frame the steps, outside the walking surface.
    for x,y,h in [(.891,-10.06,3.63),(-7.04,-8.98,2.96)]:
        palm(m,x,y,h,204+int(y))
    m.box(C,(front-21.2)/2,-.012,5.72,21.2+front,.052,'#c6bbae')

def sgy(m,w,d,h):
    _wings(m)
    _entrance(m)
    _steps(m)

def avenue(m):
    C=-1.35
    rng=Random(204)
    for s in [-1,1]:
        x3=C+s*5.57
        m.cyl(x3,-11.96,5.11,.31,10.31,'#74563e',9,.15)
        for j in range(6):
            u=x3+rng.uniform(-2.35,2.35);v=-12+rng.uniform(-2,2);z=rng.uniform(8.3,13.7)
            m.beam((x3,-11.96,5.24),(u,v,z),.109,'#70513c',7)
            m.ell(u,v,z,2.6,2.56,2.29,rng.choice(['#478245','#598a42','#75964c']),8,5)

def coffee(m,w,d,h):
    # 1958 cafe: accordion roof, ribbed fascia, dark gable, serving windows.
    side='#4f6861';metal='#b7c4bd'
    import cafe6
    cafe6.counter(m)
    for t in [-1,1]:
        m.box(0,t*4.52,3.82,19.36,.68,.79,white)
        for j in range(95):m.box(-9.4+j*.2,t*4.89,3.82,.051,.075,.75,metal)
    for j in range(3):
        y=-4.5+j*3
        for s in (-1,1):
            m.box(0,y+1.5+s*.75,4.11,19.3,1.55,.14,metal)
            m.face([(-9.42,y,3.7),(-9.42,y+1.5,4.77),(-9.42,y+3,3.7)],side)
        m.poly([(-9.3,y), (9.3,y),(9.3,y+3),(-9.3,y+3)],3.71,.39,side)
        for x in [-9.4,9.4]:
            m.face([(x,y,3.68),(x,y+1.5,4.85),(x,y+3,3.68)],side)
        for a,b in [(0,1.5),(1.5,3)]:
            z1=4.86 if a else 3.96;z2=3.96 if a else 4.86
            m.face([(-9.49,y+a,z1),(9.49,y+a,z1),(9.49,y+b,z2),(-9.49,y+b,z2)],white)
    m.text('USTC',9.46,0,2.16,6.43,1.61,white,pi/2)
    m.text('1958',9.46,0,3.52,1.75,.46,white,pi/2)
    cafe6.deck(m)
