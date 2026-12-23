"""Local landmarks for USTC East, dimensions in metres. Front is -Y.
Photo guide (architectural study, no textures sampled or embedded):
https://faculty.ustc.edu.cn/wangchengwei/zh_CN/img/317023/content/2521.htm
https://news.ustc.edu.cn/__local/0/CD/4F/E8E94692E92DE65AE1AA68F93DB_FB8671D1_F83F93.jpg
https://news.ustc.edu.cn/__local/5/10/78/AE134EBA9430D234E3D9F72C101_F4FDBCEA_7E6E61.jpg
https://welcome.ustc.edu.cn/upload/ustcedu_/campus_album/2e0534b8d31dbc2488c583fb7030a2aa.jpg
https://ef.ustc.edu.cn/info/1061/2167.htm
https://news.ustc.edu.cn/info/1013/26013.htm
https://zgkdb.ustc.edu.cn/ndetail/4877 (old gate is a landmark inside campus)
https://vr.shouxi360.com/index.php?m=content&c=index&a=show&catid=26&id=pNiHHxiHjPg
East panoramas 2 and 4: west concertina shutter and historic north gate.
Heights and hidden profiles are estimated. Gate and pedestal lettering use traced outlines.
"""
from math import cos, sin, pi
from random import Random

from gateletter import draw as _sign
from gate_motion import BAYS, EXTENDED, PARKED, LINK, HINGE, TRACK_X, TRACK_Y, gate_pose
from meshlib import Mesh

def _lamps(m, width, z, columns, y):
    for x in range(columns):
        a=width*(x/(columns-1)-.5)
        m.cyl(a,y,z-.02,.142,.054,'#716a60',12)
        m.cyl(a,y,z-.05,.109,.016,'#fff9dd',12)

def _vine(m,points,seed,radius):
    r=Random(seed)
    for i,(p,q) in enumerate(zip(points,points[1:])):
        m.beam(p,q,.034 if i<3 else .019,'#574731',6)
        length=sum((x-y)**2 for x,y in zip(p,q))**.5
        count=int(5.2*length)+2
        for j in range(count):
            t=j/count
            s=radius*r.uniform(.5,1.1)*(1-.62*(i+t)/(len(points)-1))
            x,y,z=[a+(b-a)*t+r.uniform(-.46,.46)*s for a,b in zip(p,q)]
            col=r.choice(['#678344','#3f683e','#557733','#486a35','#718d3f'])
            # Leaf sprays follow each individual climbing leader. Blossom
            # racemes hang vertically with a taper, free of the stone face.
            g=Random(431*seed+i*31+j)
            for k in range(12):
                a=k*2.3999;h=g.uniform(-.66,.83)
                t=g.uniform(.54,1.21)
                def sprig(side,end):
                    return (x+s*((.1+.62*end)*cos(a)+side*sin(a)),y+s*(.1+.47*end)*sin(a)-side*s*cos(a)*.78,z+s*(h+end*.72*t))
                m.face([sprig(-.45,-.41),sprig(.45,-.41),sprig(.45,.61),sprig(-.45,.61)],g.choice(['#466437','#698a42','#67844a']))
            if j%3==0 and z>2:
                tint=r.choice(['#a799c4','#c8bbdb'])
                for n in range(9):
                    f=n/9;a=2.4*n
                    xx=x+(.24+.095*cos(a))*s;yy=y+(-.56+.082*sin(a))*s;zz=z-(.24+.89*f)*s
                    m.ell(xx,yy,zz,s*(.122-.062*f),s*.117,s*.137,tint if n%2 else '#aa98bf',5,3)

def gate(m,w=21,d=4,h=6.4):
    """Old north gate & wisteria. Span excludes the lateral fences."""
    stone='#e6dfcf'
    joints='#978e7c'
    metal='#596261'
    head=h*.75
    depth=d*.67
    inner=3.47
    outer=6.68
    for sign in [-1,1]:
        for x in [sign*inner,sign*outer]:
            m.box(x,0,head/2,1.02,depth-.04,head,joints)
            for j in range(7):
                z=(j+.5)*head/7
                m.box(x,0,z,1.09,depth-.17,head/7-.018,stone)
                m.box(x,0,z,.92,depth,head/7-.018,stone)
        def grille(x0,x1):
            x=sign*(x1+x0)*.5
            for z in [.12,1.62,1.69]:
                m.box(x,.14,z,x1-x0,.045,.049,metal)
            n=round((x1-x0)/.135)
            for j in range(n+1):
                s=.04 if j in [0,n//2,n] else .016
                m.box(sign*(x0+(x1-x0)*j/n),.14,.87,s,s,1.65,metal)
        # The photographed side bays have tall perforated steel panels. The
        # historic central opening remains clear except for four stone stops.
        x=sign*(inner+outer)*.5
        for side in (-1,1):
            cx=x+.513*side
            for dx in (-.494,.494):
                m.box(cx+dx,-.05,1.524,.054,.075,3.033,'#737575')
            for z in (.09,.46,1.53,3.011):
                m.box(cx,-.05,z,1.01,.078,.059,'#747776')
            # Open diamond mesh cut off at the frame, visible from both sides.
            for slope in (-1,1):
                for j in range(-3,22):
                    a=.09+j*.162
                    low,high=max(.09,a-.46),min(3.01,a+.46)
                    if high-low>.01:
                        m.beam((cx+slope*(low-a),-.049,low),
                               (cx+slope*(high-a),-.049,high),.0053,'#7c7e79',4)
            for z in (.34,2.73):
                m.cyl(cx+side*.495,-.114,z,.031,.164,'#585f60',8)
            m.box(cx-side*.433,-.117,1.34,.04,.063,.177,'#4e5554')
        if w>14.55:grille(outer+.51,w/2)
    m.box(0,0,head+h*.084,14.61,depth+.05,h*.168,stone)
    for j in range(-19,20):
        m.box(j*.142,0,head-.006,.013,depth-.12,.018,'#b6ab92')
    _lamps(m,2.42,head,2,0)
    m.box(0,0,h*.919,14.85,depth+.31,.114,'#c9c2b4')
    m.box(0,0,h*.944,15.94,d,.236,stone)
    m.box(0,0,h*.966,15.85,d-.07,.078,'#c0b7a8')
    m.box(0,0,h*.985,16.01,d,.03*h,stone)
    _sign(m,-depth/2-.058,head+.424,.989,.49,'#922e28')
    m.box(inner,-depth/2-.014,1.70,.63,.04,.334,'#b1b1a3')
    m.text('历史建筑',inner,-depth/2-.044,1.734,.41,.076,'#494942')
    for z in [1.618,1.653]:
        m.box(inner,-depth/2-.038,z,.49,.013,.011,'#6d6a5a')
    f=-depth/2-.05
    _vine(m,[(-6.73,f,.57),(-6.46,f,1.82),(-6.63,f,3.36),(-6.14,f,4.89),(-5.62,-d/2,6.31),(-4.22,-d/2,6.4),(-1.35,-d/2,6.39)],16,.72)
    _vine(m,[(-6.64,f,2.34),(-6.01,f,2.94),(-4.27,f,3.25),(-3.93,f,2.38)],93,.39)
    _vine(m,[(6.69,f,.49),(6.58,f,2.24),(5.91,f,3.25),(5.69,f,4.27),(5.41,-d/2,6.08),(5.28,-d/2,6.45),(3.42,-d/2,6.4),(.77,-d/2,6.37)],19,.58)
    for s in [-1,1]:
        _vine(m,[(s*5.9,-d/2,6.38),(s*6.0,-.45,6.39),(s*5.2,.87,6.4),(s*5,1.88,6.35),(s*3.97,1.88,6.31)],113+s,.42)
        _vine(m,[(s*7.24,1.21,1.3),(s*6.9,1.36,3.3),(s*6.66,1.36,5.52),(s*5.08,1.96,6.31)],21+s,.52)
        for x in (1.05,2.189):
            m.cyl(s*x,-.1,.012,.228,.116,'#ada797',16,.193)
            m.cyl(s*x,-.1,.096,.191,.075,'#bfb9a7',16,.133)
            m.ell(s*x,-.1,.303,.211,.211,.211,'#cec8b7',16,9)
        _vine(m,[(s*7.04,-1.38,2.12),(s*6.68,-1.53,4.02),(s*6.72,-1.94,5.68),
                 (s*6.21,-2.14,6.06),(s*5.41,-2,6.53),(s*4.45,-1.67,6.42)],246+s,.52)
    m.box(0,.46,-.035,.102,11.9,.016,'#deb150')

def _lion(m,x,y,s):
    """Paired seated stone guardians. The inner forepaw rests on a ball."""
    stone='#ccc5b6';light='#e1daca';dark='#a39988';shade='#746f66'
    for z,u,v,t,c in [(.073,1.31,1.42,.146,dark),(.439,1.12,1.23,.59,stone),(.76,1.28,1.39,.12,light)]:
        m.box(x,y,z,u,v,t,c)
    m.face([(x-.4,y-.62,.68),(x,y-.62,.19),(x+.4,y-.62,.68)],dark)
    def e(a,b,z,r,t,k,c=stone,n=9):
        m.ell(x+a,y+b,z,r,t,k,c,n,5)
    e(0,.08,1.44,.43,.48,.59)
    e(0,-.06,1.74,.465,.44,.45,light)
    e(0,-.091,2.16,.44,.42,.44)
    for k in [-1,1]:
        e(k*.314,.21,1.11,.24,.385,.31)
        e(k*.326,.29,.91,.156,.25,.118)
        dz=.18 if k==-s else 0
        if dz:e(k*.275,-.44,.975,.171,.171,.171,dark)
        m.beam((x+k*.27,y-.266,1.67),(x+k*.27,y-.43,.981+dz),.126,stone,9)
        e(k*.27,-.455,.923+dz,.184,.216,.117,light)
        for j in [-1,0,1]:
            e(k*.27+.085*j,-.61,.9+dz,.057,.084,.071,stone,7)
        e(k*.36,-.22,2.28,.103,.136,.131,light)
        e(k*.143,-.46,2.239,.061,.06,.062,shade)
        m.beam((x+.04*k,y-.506,2.266),(x+.222*k,y-.49,2.336),.056,light,7)
        e(k*.067,-.51,2.126,.109,.111,.084,light)
        e(k*.137,-.475,2.048,.086,.113,.1)
    for row in range(3):
        for j in range(10):
            a=pi*(j/9*1.43-.215)
            e(.397*cos(a),.365*sin(a)-.04,2.007+row*.195,.103,.105,.108,light,7)
    e(0,-.408,2.353,.289,.142,.173)
    e(0,-.544,2.191,.091,.076,.06,dark)
    e(0,-.51,2.034,.157,.084,.058,shade)
    e(0,-.493,1.977,.162,.096,.052,light)
    e(0,-.521,1.651,.07,.068,.111,dark)
    for k in [-1,1]:
        m.beam((x,y-.507,1.69),(x+.39*k,y-.318,1.83),.03,dark,6)

def west(m,w=24,d=5,h=9.5):
    """Jinzhai Rd gate. Two setback reveals, staggered stone facing, jamb panels."""
    rng=Random(58)
    rock=('#d3c8b4','#dccfb9','#d9cdbd','#cfc3b1')
    frame='#815047'
    gap='#8c8477'
    h=max(h,.4375*w)
    row=h/17
    tile=w/23
    clear=11*row
    edge=6.75*tile
    side=w/2-edge
    center=w/2-side/2
    # Thin individual stones only on the public elevation. A solid core closes the joints.
    m.box(0,0,(h+clear)/2,w,d,h-clear,gap)
    for s in [-1,1]:
        m.box(s*center,0,clear/2,side,d,clear,gap)
        for z,u,t,c in [(.089,.85,.178,'#9c8e7b'),(.61,.64,.88,'#ad9f8d'),(1.14,.58,.18,rock[0]),(1.575,.25,.69,'#b7ab96'),(2.016,.53,.212,'#a4967e'),(2.168,.22,.111,rock[0])]:
            m.box(s*center,0,z,side+.04,d+u,t,c)
        for i in range(9):
            m.box(s*(edge+(i+.5)*side/9),-d/2-.324,.629,side/9-.038,.071,.806,rng.choice(rock))
        _lion(m,s*(edge+1.7),-d/2-1.33,s)
    for i in range(3,17):
        for j in range(-1,24):
            left=-w/2+tile*(j+(i%2)*.5)
            right=left+tile
            regions=[(-w/2,-edge),(edge,w/2)] if i<11 else [(-w/2,w/2)]
            for a,b in regions:
                l=max(a,left);r=min(b,right)
                if r-l<.06:continue
                bottom=max(2.211,i*row)
                top=(i+1)*row
                m.box((l+r)/2,-d/2-.023,(top+bottom)/2,r-l-.022,.063,top-bottom-.018,rng.choice(rock))
    reveal=.76
    m.box(0,0,clear-.35,edge*2+.014,d-.67,.705,frame)
    for sign in [-1,1]:
        x=sign*(edge-reveal*.5)
        m.box(x,0,(clear-.70)*.5,reveal,d-.67,clear-.70,frame)
        panel=sign*(edge-reveal)
        # Amber reflective glazing, with a glazed return onto the public face.
        for i in range(3):
            for j in range(4):
                c=(('#51402f','#573e30','#4a382e'),('#946743','#9f7543','#7f6442'),
                   ('#b28246','#a57847','#b48140'),('#9b7049','#b88943','#896640'))[j][i]
                m.box(panel,(i-1)*1.235,1.218+(j+.5)*(clear-2)/4,.068,1.189,(clear-2)/4-.055,c)
                if not j:
                    m.box(panel-.04*sign,(i-1)*1.235,1.61,.026,.033,.81,'#453631')
                if i==0:
                    m.box(panel+.325*sign,-(d-.67)/2-.011,1.218+(j+.5)*(clear-2)/4,
                          .597,.035,(clear-2)/4-.055,c)
        m.box(panel,0,.597,.092,3.62,1.194,'#714640')
        for j in range(5):
            m.box(panel-.036*sign,0,1.203+j*(clear-2)/4,.08,d-.71,.064,'#473431')
        for j in range(4):
            m.box(panel-.034*sign,(j-1.5)*1.235,(clear+.4)*.5,.085,.064,clear-1.944,'#483833')
        for j in range(5):
            m.box(panel-.048*sign,(j-2)*.713,.61,.035,.697,1.175,'#75463f')
    m.box(0,0,clear-.704,2*(edge-reveal),d-1.41,.035,'#aca995')
    for y in [-.91,.91]:_lamps(m,10.42,clear-.728,7,y)
    m.box(0,0,h+.08,w+.11,d+.07,.16,'#b6a995')
    m.cyl(0,0,h+1.72,.045,3.44,'#acacaa')
    _sign(m,-d/2-.102,(h+clear)/2,1.87,1.05,'#ebbd47')
    m.box(edge+.56,-d/2-.067,2.67,.674,.079,.361,'#21578d')
    m.text('96',edge+.56,-d/2-.119,2.66,.32,.201,'#f1f0e9')
    # Fixed motor end, rubber receiver and pedestrian island at the opposite jamb.
    m.box(-6.186,TRACK_Y,.79,.16,.582,1.565,'#555754')
    m.box(-6.182,TRACK_Y,1.594,.194,.612,.055,'#a3a6a1')
    m.box(5.827,TRACK_Y,.83,.564,.724,1.616,'#676965')
    m.box(5.798,TRACK_Y,1.655,.642,.794,.06,'#a4a39a')
    for z in (.4,1.06):
        m.box(5.535,TRACK_Y,z,.034,.361,.20,'#292c29')
    for s in (-1,1):
        y=TRACK_Y+s*.404
        m.box(5.825,y,.905,.5,.084,1.397,'#d3cdc1')
        for i in range(4):
            m.box(5.825,y+s*.045,.43+.30*i,.492,.012,.144,'#9a3a37')
    # Chevron kerb and an entry post, at right in the Jinzhai Road panorama.
    for i in range(11):
        m.box(5.458+i*.099,-.76,.132,.098,1.49,.257,'#a33b3b' if i%2 else '#f3eee3')
    m.box(5.951,-.76,.272,1.088,1.49,.033,'#a09380')
    m.cyl(5.78,-.819,.717,.249,.854,'#433d34',12,.344)
    for j in range(10):
        a=2*pi*j/10
        m.ell(5.78+.272*cos(a),-.819+.259*sin(a),1.246+.102*(j%2),.219,.18,.146,
              '#49713b' if j%2 else '#385c36',7,4)
    m.cyl(5.78,-.819,1.342,.403,.213,'#456839',10,.305)
    # The mapped street only covers the central 8 m. Bring the full threshold
    # to the wheel tracks rather than leaving the outer wheels above soft verge.
    m.poly([(-6.51,-4.16),(6.51,-4.16),(6.51,2.61),(4.53,4.48),
            (-3.51,4.48),(-6.51,2.61)],-.104,.079,'#969d9b')
    for s in (-1,1):
        m.box(s*.098,.098,-.022,.079,8.507,.011,'#dfa953')
        m.box(-.28,TRACK_Y+s*.255,-.019,11.78,.140,.014,'#767974')
    for j in range(9):
        for x in (-4.1,4.1):
            m.box(x,-1.7+.43*j,clear-.725,2.22,.012,.014,'#877c6b')

def movers(gate):
    """Separate motors, uprights and twin rigid scissors for the west gate."""
    if not gate.name.startswith('GEO-298813543-'):
        return []
    parts=[]
    gx,gy,gz=gate.loc
    c,s=cos(gate.a),sin(gate.a)
    def piece(kind,k,slot,sense=0):
        m=Mesh(f'GEO-298813543-Door-{kind}-{k:02d}',gate.group)
        m.meta=dict(gateMover=kind,gateSlot=slot,gateSense=sense,
                    gateX=gx+c*TRACK_X-s*TRACK_Y,gateY=gy+s*TRACK_X+c*TRACK_Y,
                    gateZ=gz,gateAzimuth=gate.a,gateHinge=HINGE if sense else 0.,
                    gateBays=BAYS,gateExtended=EXTENDED,gateParked=PARKED,gateLink=LINK)
        m.loc,rot=gate_pose(m.meta,1)
        m.a=rot[2]
        parts.append(m)
        return m
    def wheel(m,x,y,r):
        m.beam((x,y-.046,r-.012),(x,y+.046,r-.012),r,'#25292b',12)
        m.beam((x,y-.049,r-.012),(x,y+.049,r-.012),r*.586,'#757b7c',10)
        m.beam((x,y-.055,r-.012),(x,y+.055,r-.012),r*.219,'#d2d4cf',8)
    for j in range(BAYS):
        m=piece('Rib',j,j+1)
        for side in (-1,1):
            y=.257*side
            m.box(0,y,.827,.058,.073,1.33,'#b2babd')
            m.box(0,y+side*.039,.753,.017,.011,1.023,'#e7e8e3')
            m.box(0,y,.154,.079,.089,.105,'#585f63')
            m.box(0,y,1.464,.063,.08,.045,'#606468')
            m.box(0,y,1.398,.063,.08,.071,'#a43c31')
            if j%2==0:wheel(m,0,y,.066)
        m.box(0,0,.181,.067,.528,.057,'#717676')
        m.box(0,0,1.516,.076,.599,.063,'#c4cbcd')
        for sense in (-1,1):
            m=piece('Up' if sense<0 else 'Down',j,j+.5,sense)
            for side in (-1,1):
                y=(.17+.021*sense)*side
                m.box(0,y,0,LINK+.048,.028,.061,'#a6b1b5' if sense<0 else '#808c93')
                m.box(0,y+side*.015,.017,LINK,.007,.012,'#e5e8e3')
                if sense==1:
                    m.beam((0,side*.126,0),(0,side*.217,0),.033,'#595b5d',8)
                    m.beam((0,side*.217,0),(0,side*.223,0),.018,'#e9eae5',8)
                for a in (-1,1):
                    # Each meeting pair shares a single sliding pin.
                    if sense<0 or (j==0 and a==-1) or (j==BAYS-1 and a==1):
                        x=a*.5*LINK
                        m.beam((x,y-.066*side,0),(x,.265*side,0),.019,'#5e6466',6)
    m=piece('Motor',0,BAYS)
    m.box(.168,0,.841,.274,.678,1.367,'#686f70')
    m.box(.169,0,1.52,.31,.711,.057,'#c4c9c8')
    m.box(.168,0,.183,.312,.69,.086,'#45494a')
    m.box(.311,0,.839,.026,.512,1.171,'#899293')
    for side in (-1,1):
        y=side*.348
        wheel(m,.162,side*.252,.104)
        m.box(.167,y,.835,.234,.021,1.282,'#e3e3d9')
        m.box(.165,y+side*.018,1.285,.199,.02,.233,'#262d33')
        for i in range(3):
            m.box(.113+i*.052,y+side*.032,1.302,.031,.009,.061,'#fba840')
        for i in range(6):
            z=.242+.149*i
            for a in (-1,1):
                x=.166+.106*a
                ys=y+.015*side
                q=[(.166,ys,z),(x,ys,z+.068),(x,ys,z+.139),(.166,ys,z+.071)]
                m.face(q if side*a<0 else q[::-1],'#af3831')
    return parts

def _lathe(m, layers, color, n=14, method=None):
    """Bridge horizontal cross-sections (z, x, y, lateral radius, depth radius)."""
    verts=[]
    faces=[list(reversed(range(n)))]
    for j,(z,x,y,u,v) in enumerate(layers):
        for i in range(n):
            a=i*2*pi/n
            p=(x+u*cos(a),y+v*sin(a),z)
            verts.append(method(p,i,j) if method else p)
            if j:
                k=(j-1)*n+i
                r=(j-1)*n+(i+1)%n
                faces.append((k,r,r+n,k+n))
    faces.append(range((len(layers)-1)*n,len(layers)*n))
    m.add(verts,faces,color)

def _sleeve(m, profiles, color):
    # Increasing X. Sections lie in planes parallel to YZ.
    vs=[]
    n=12
    fs=[list(reversed(range(n)))]
    for j,(x,y,z,radius,d) in enumerate(profiles):
        for i in range(n):
            a=2*pi*i/n
            w=.007 if i in [4,8] else 0
            vs.append((x,y+(d+w)*cos(a),z+(radius+w)*sin(a)))
            if j:
                k=(j-1)*n+i
                r=(j-1)*n+(i+1)%n
                fs.append((k,r,r+n,k+n))
    fs.append(range((len(profiles)-1)*n,len(profiles)*n))
    m.add(vs,fs,color)

def statue(m,w=14,d=8,h=5.1):
    """Low-relief faceted study of the Guo Moruo bronze, oriented to the pool."""
    bronze='#655f51'
    edge='#837867'
    patina='#6c6a5b'
    deep='#464840'
    shadow='#383a34'
    brass='#f8dfad'
    for i in range(5):
        top=(i+1)*.148
        m.box(0,0,top-.077,w-i*.735,d-i*.735,.154,'#a99f8f' if i!=4 else '#b9ad9b')
        m.box(0,0,top-.026,w-i*.735+.022,d-i*.735+.022,.038,'#c3bba8')
    m.box(0,0,1.34,1.425,1.379,1.20,'#393638')
    m.box(0,0,2.016,1.035,.895,.154,'#645f54')
    m.text('郭沫若像',0,-.704,1.601,1.066,.339,brass)
    m.text('邓小平题',.311,-.704,1.186,.389,.091,brass)
    # Broad-sole leather shoes, a forward right leg and faceted trouser creases.
    for side in [-1,1]:
        x=-.229 if side<0 else .177
        y=-.107 if side<0 else .032
        _lathe(m,[(2.09,x,y-.033,.144,.243),(2.124,x,y-.033,.146,.239),
                  (2.178,x,y-.042,.134,.208),(2.231,x-.013*side,y+.015,.106,.153),
                  (2.28,x-.026*side,y+.067,.091,.101)],deep)
        def crease(p,i,j):
            u,v,z=p
            if i in [8,12] and 0<j<6:v+=.024
            if i==10:v-=.018
            if j==0 and i>7:z-=.028
            return u,v,z
        _lathe(m,[(2.225,x,y+.05,.119,.143),(2.303,x,y+.052,.125,.147),
                  (2.324,x+.008,y+.045,.135,.159),
                  (2.409,x+.017,y+.051,.132,.147),
                  (2.862,.158*side-.02,y+.055,.151,.178),
                  (2.928,.158*side-.008,y+.02,.161,.197),
                  (3.212,.145*side,y*.5+.037,.169,.217),
                  (3.528,.148*side,.001,.182,.22),
                  (3.751,.15*side,.002,.174,.201)],patina,16,crease)
    # Jacket hem, central placket, sloping shoulders and standing collar.
    def darts(p,i,j):
        x,y,z=p
        if i in [12,17] and j<5:y+=.033
        if j==0 and i in [13,14,15,16]:z+=.041
        if j in [0,1,2] and i==15:y+=.026
        return x,y,z
    _lathe(m,[(3.44,-.019,.004,.393,.252),(3.496,-.019,.003,.387,.25),
              (3.68,-.019,-.008,.364,.238),(3.846,-.007,-.017,.345,.239),
              (4.043,-.006,-.018,.331,.234),(4.34,-.002,-.022,.353,.218),
              (4.483,-.019,-.011,.355,.195),(4.545,-.025,-.012,.315,.177),
              (4.614,-.008,-.026,.139,.116)],bronze,20,darts)
    for i in [-1,1]:
        m.beam((.039*i,-.214,4.495),(.044*i,-.224,4.229),.009,patina,6)
        m.beam((.044*i,-.23,3.979),(.041*i,-.245,3.511),.008,edge,6)
        m.beam((.118*i,-.237,3.91),(.139*i,-.231,3.475),.006,deep,6)
        m.beam((.193*i,-.222,4.446),(.302*i,-.143,4.418),.013,patina,7)
        m.beam((.223*i,-.19,3.818),(.339*i,-.094,3.784),.014,patina,7)
        m.beam((.216*i,-.191,3.814),(.242*i,-.193,3.58),.006,edge,6)
        _lathe(m,[(4.516,.052*i,-.144,.042,.049),
                  (4.564,.088*i,-.123,.072,.079),(4.607,.077*i,-.061,.065,.112),
                  (4.62,.045*i,-.044,.067,.091)],patina,10)
    for z in [3.661,3.839,4.36,4.506]:
        m.ell(0,-.249 if z<4 else -.237,z,.017,.014,.019,edge,8,4)
    _lathe(m,[(4.564,0,-.043,.109,.109),(4.75,-.004,-.062,.107,.125)],deep,12)
    # Folded arms: lower cuff under the elbow, upper hand resting on the opposite arm.
    _lathe(m,[(4.006,-.264,-.179,.07,.078),(4.087,-.299,-.174,.097,.117),
              (4.152,-.318,-.158,.116,.125),(4.28,-.337,-.116,.108,.124),
              (4.428,-.353,-.072,.105,.12),(4.515,-.344,-.038,.098,.129),
              (4.551,-.324,-.017,.057,.092)],patina,12)
    _lathe(m,[(4.046,.351,-.201,.062,.08),(4.128,.36,-.196,.115,.12),
              (4.195,.355,-.174,.121,.126),(4.34,.33,-.097,.111,.129),
              (4.453,.31,-.052,.105,.126),(4.514,.282,-.037,.06,.095)],bronze,12)
    _sleeve(m,[(-.352,-.241,4.102,.069,.063),(-.289,-.26,4.106,.12,.124),
               (-.134,-.281,4.067,.108,.119),(.142,-.275,4.003,.115,.116),
               (.165,-.269,3.992,.129,.118),(.183,-.265,3.993,.128,.116)],bronze)
    m.ell(.259,-.228,3.989,.116,.093,.074,patina)
    _sleeve(m,[(-.126,-.299,4.339,.115,.109),(-.088,-.308,4.337,.114,.111),
               (-.075,-.309,4.324,.109,.106),(.204,-.317,4.221,.105,.115),
               (.323,-.29,4.178,.111,.108),(.393,-.25,4.16,.081,.082)],patina)
    for j in range(3):
        m.ell(.177-.023*j,-.379,3.991+.013*j,.011,.012,.013,edge,7,4)
        m.ell(-.091+.021*j,-.391,4.275-.01*j,.011,.012,.013,edge,7,4)
    m.ell(-.191,-.298,4.328,.123,.079,.076,bronze)
    for i in range(4):
        x=-.249-.009*i
        z=4.377-.032*i
        p=(x,-.334,z)
        q=(x-.065,-.277,z-.023)
        r=(x-.116,-.226,z-.077)
        m.beam(p,q,.024,patina,7)
        m.beam(q,r,.021,bronze,7)
        m.ell(*r,.022,.021,.024,bronze,7,4)
    # Sculpted head profile. The recessed eye-line is part of the section geometry.
    def headplane(p,i,j):
        x,y,z=p
        if i in (16,20) and j in (5,6):y+=.019
        if i==18 and 3<j<8:y-=.014
        if i in (15,21) and j in (3,4):y-=.012
        return x,y,z
    _lathe(m,[(4.61,.004,-.139,.064,.069),(4.636,.01,-.123,.107,.099),
              (4.674,.013,-.092,.13,.135),(4.748,.014,-.074,.14,.16),
              (4.813,.017,-.064,.166,.167),(4.847,.019,-.057,.163,.16),
              (4.864,.019,-.056,.162,.164),(4.891,.018,-.063,.166,.175),
              (4.936,.015,-.054,.164,.173),(4.999,.012,-.042,.154,.158),
              (5.052,.009,-.036,.124,.139),(5.082,.007,-.033,.078,.112),
              (5.095,.005,-.033,.046,.074)],bronze,24,headplane)
    _lathe(m,[(4.743,.018,-.231,.045,.026),(4.779,.02,-.257,.039,.036),
              (4.805,.02,-.24,.029,.041),(4.882,.019,-.208,.018,.036)],patina,12)
    for s in (-1,1):
        m.ell(.017+.159*s,-.043,4.799,.029,.034,.056,patina,8,5)
        m.ell(.018+.067*s,-.196,4.845,.04,.009,.009,deep,9,4)
        m.beam((.018+.024*s,-.245,4.873),(.018+.101*s,-.192,4.881),.015,patina,7)
        m.beam((.018+.029*s,-.239,4.761),(.018+.076*s,-.2,4.709),.009,patina,7)
        m.beam((.017,-.235,4.704),(.017+.065*s,-.22,4.712),.007,deep,6)
        m.beam((.017,-.231,4.693),(.017+.05*s,-.217,4.7),.006,edge,6)
    _lathe(m,[(4.846,.011,.037,.164,.11),(4.947,.008,.007,.17,.135),
              (5.014,.008,-.034,.159,.164),(5.06,.004,-.041,.139,.157),
              (5.098,0,-.042,.091,.12),(5.109,-.004,-.05,.044,.073)],deep,18)

