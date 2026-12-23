"""South district. See references/south.json for each source and assumptions."""
from math import pi,cos,sin
from facade5 import frame,entry,drain,louvre,lamp
from featured import _wall,_window,_curtain,_line,_mechanical,_rim
IDS={271959067,285860077,285860078,285860079,290097998,290097999,290098001,
     298742273,298766164,298766431,686072850,1135310336,1135310341,
     1135310342,1135310347,1135310348,1135310349,1135360068}

def construct(m,i,v):
    light='#dfdfd8';grey='#a8b2b5';brick='#ad7062';steel='#515b63';sand='#cec2aa'
    def block(x1,x2,y1,y2,n,col=light,sides='02',fh=3.72,mode=0):
        x,y,w,d=(x1+x2)/2,(y1+y2)/2,x2-x1,y2-y1
        h=n*fh+.3
        m.box(x,y,h/2-.07,w,d,h+.14,col)
        _rim(m,x,y,w,d,h,col)
        m.box(x,y,.26,w+.13,d+.13,.6,grey)
        for k in map(int,sides):
            wall=_wall(m,[x,x2,x,x1][k],[y1,y,y2,y][k],k)
            L=w if k%2==0 else d
            if L>12 and k in [0,2]:
                for edge in (-1,1):drain(m,wall,edge*(L/2-.242),.171,h-.082,.148,.054,grey)
            b=max(1,round((L-.6)/(2.85 if mode==2 else 3.68)))
            pitch=(L-.64)/b
            for f in range(n):
                z=.31+fh*(f+.52)
                if mode==1:wall(0,.04,z-fh*.46,L,.22,.25,light)
                for u in _line(-L/2+.32,L-.64,b):
                    if mode==2:
                        wall(u,.04,z,pitch*.6,.14,fh*.75,steel)
                        wall(u,.132,z+.1,pitch*.49,.055,fh*.64,'#405660')
                        frame(m,wall.point,u,z+.1,pitch*.49,fh*.64,.159,steel,.11,.057,z<7)
                        wall(u,.195,z+.099,.067,.093,fh*.64,steel)
                        wall(u,.204,z+.723,pitch*.494,.096,.056,steel)
                    else:
                        _window(wall,u,z,pitch*(.89 if mode==1 else .61),fh*.55,light)
        return h
    def door(x,y,k,w=5):
        a=_wall(m,x,y,k)
        _curtain(a,0,2.995,w,.877,6,1,grey,steel,.32)
        entry(a,0,.285,w,.313,2.394,6)
        for dx in (-w*.333,w*.333):
            a(dx,1.91,3.521,.83,.342,.073,steel)
            a(dx,1.91,3.483,.755,.295,.032,'#ede6d2')
        a(0,3.223,3.644,w+1.36,.116,.089,steel)
        for dx in range(-2,3):a(dx*w/5,1.577,3.49,.052,3.154,.094,grey)
        a(0,1.53,3.65,w+1.3,3.37,.23,light)
        for s in [-1,1]:a(s*w*.49,2.65,1.75,.27,.28,3.56,grey)
        for j in range(3):a(0,1,.05+j*.09,w+1.5-j*.23,3-j*.36,.11,grey)
    def shed(x,y,w,d,h,col,rise=1.9):
        block(x-w/2,x+w/2,y-d/2,y+d/2,1,col,'',h-.3)
        for s in (-1,1):
            a=_wall(m,x,y+s*d/2,1+s)
            _curtain(a,0,h*.74,w-.84,h*.29,round(w/2.3),1)
            for u in _line(-w/2,w,round(w/5)):a(u,.13,h*.5,.35,.31,h,light)
            r=-s*.5*d
            m.face([(x-w/2,y+r,h),(x+w/2,y+r,h),(x+w/2,y,h+rise),(x-w/2,y,h+rise)][::s],steel)
            X=x+s*w/2
            m.face([(X,y-d/2,h),(X,y+d/2,h),(X,y,h+rise)][::s],col)
    m.a=.065
    facing=0
    if i==1135360068:
        m.a=.074
        h=block(-18,18,-16,0,4,brick,'013',3.88,2)
        block(9,18,0,11,4,brick,'13',3.88,2)
        m.cyl(13,11,h/2,5.72,h,brick,32)
        m.cyl(13,11,h+.1,5.79,.26,grey,32)
        for t in _line(-.19,pi+.36,7):
            for f in range(4):
                m.box(13+5.72*cos(t),11+5.72*sin(t),2.2+3.88*f,1.48,.16,2.67,steel,t-pi/2)
        shed(-13,3.9,9,7.8,3.83,brick,1.24)
        _curtain(_wall(m,18,-8,1),0,8,4.6,14,4,8,steel,'#748890',.35)
        door(18,1.4,1,8)
        m.box(19.2,-9.65,4.15,3.3,11.8,.26,light)
        _mechanical(m,-5,-10,h,4)
        facing=1
    elif i==1135310336:
        m.a=.082
        block(-27,26,2,12,3,sand,'0123')
        block(-28,-7,-9,2,2,sand,'013')
        block(22,26,-11,2,1,light,'01')
        block(-7,22,-2,2,1,grey,'0')
        door(26,6,1)
        facing=1
    elif i==271959067:
        m.a=.097
        shed(0,0,59.6,19.5,8.4,'#baa789',2.24)
        door(29.8,0,1)
        facing=1
    elif i==1135310341:
        m.a=.069
        for s in (-1,1):
            x=27.8*s
            block(x-13,x+13,-6,31.5,3,light,'0123',4.16,1)
            m.box(x,13,12.89,24.5,34,.28,'#bcc8cc')
            a=_wall(m,x,31.5,2)
            _curtain(a,0,8.46,23.5,7.76,15,2,steel)
            for j in range(16):a(0,.24,4.78+j*.48,23.7,.4,.084,steel)
        h=block(-25,25,-31,-6,8,'#d1ccc1','013',4.06,1)
        block(-14,14,-6,16,5,light,'13')
        a=_wall(m,0,-6,2)
        for u in [-19,19]:_curtain(a,u,h*.5,10,h-1,6,8)
        for s in (-1,1):
            x=29*s
            block(x-4.6,x+4.6,-14,-6,8,light,'13',4.06)
            _curtain(_wall(m,x,-6,2),0,h*.5,5,h-.5,4,16,steel)
            # The low north wings occupy y=-6..31.5. Put the estimated
            # entrance stairs on the exposed facade below their sunshades.
            door(27.8*s,31.5,2,6)
        _mechanical(m,8,-19,h,5)
        m.cyl(-14,-23,h+1.5,5,3,grey,32)
        m.ell(-14,-23,h+3,5,5,4.95,light,32,14)
        m.box(-14,-23,h+7.9,.89,3,.39,steel)
        facing=2
    elif i==298766164:
        h=block(-23,23,-6.3,8.2,5,'#eae8e2','02',3.93)
        for x in [-32,32]:
            block(x-9,x+9,-8.4,6.73,5,light,'0123',3.93)
        a=_wall(m,0,8.2,2)
        _curtain(a,0,5.5,45.7,7.8,32,2,steel,'#627889',.29)
        a(0,.52,1.87,45,.23,3.7,brick)
        door(0,8.7,2,9)
        _mechanical(m,0,2,h,7)
        facing=2
    elif i==298742273:
        m.a=.072
        bars=[(-57,-42,-4,23,'123'),(-57,9,-25,-4,'013'),(-1,57,-1,23,'012'),
              (38,57,-25,-1,'013'),(-20,-1,8,25,'023'),(-2,9,-4,-1,'')]
        for x,X,y,Y,k in bars:
            h=block(x,X,y,Y,6,'#d5d2c5',k,4.02,1)
            if Y-y<5:continue
            for j in (-1,1):
                t=(x+X)/2+j*(X-x)/4
                _mechanical(m,t,(y+Y)/2,h,3)
                for r in (-1,1):
                    m.cyl(t+1.6*r,(y+Y)/2+4,h+1.34,.51,2.67,steel,8)
        door(26,23,2,9)
        facing=2
    elif i==285860077:
        m.a=-.057
        # Six floor white hospital and paired open roof screens. Elevation:
        # https://employment.ustc.edu.cn/cn/indexinfo.aspx?sign=172
        white='#e1e4d8'; green='#65958b'; mullion='#8ba8a0'
        h=block(-23,34,-22,9,6,white,'123',3.55,1)
        block(-34,-23,-22,9,3,white,'023',3.55,1)
        block(-34,-14,9,26,1,grey,'123',4.1)
        block(5,24,-26,-22,2,white,'13',4.1)
        f=_wall(m,0,-22)
        for x,w,rows in [(-18.65,7.84,6),(-3.66,6.97,5),(31.84,3.39,5)]:
            _curtain(f,x,.49+1.775*rows,w,3.55*rows,round(w/1.23),rows*4,mullion,green,.115,.071)
            for k in range(rows):f(x,.239,.78+3.55*k,w,.083,.442,'#79958b')
        for k in range(6):
            z=2.13+3.55*k
            for x,w in [(-10.91,7.1),(17.61,24.19)]:
                if k<2 and x>10:x,w=27.04,5.45
                _curtain(f,x,z,w,1.89,round(w/1.1),1,white,'#628481',.065,.078)
                f(x,.197,z+.546,w,.124,.066,white)
                f(x,.105,z-1.073,w+.28,.428,.189,white)
        f(2.62,.56,11.53,5.46,1.25,23.13,white)
        f(2.62,1.18,22.99,5.54,.197,.113,grey)
        # Hospital emblem on the crown, no substitute typeface for inscription.
        for j in range(4):
            p=lambda t:f.point(2.62+.973*cos(t*pi/2),1.226,21.46+.973*sin(t*pi/2))
            m.beam(p(j),p(j+1),.097,'#ab6f56',6)
        for w,t in [(1.128,.312),(.312,1.128)]:f(2.62,1.216,21.46,w,.156,t,'#61998d')
        a=_wall(m,15,-26)
        _curtain(a,-.39,4.3,17.94,8,14,5,mullion,green)
        door(15,-26,0,11)
        a(0,3.08,4.04,15,.52,.67,'#397c89')
        for j in (-1,1):
            _mechanical(m,24*j if j>0 else -18,0,h,4)
            x=5.37+11*j
            for sy in (-20.7,-11.05):m.box(x,sy,h+1.38,14,.33,.39,white)
            for sx in (-6.74,6.74):
                for sy in (-20.7,-11.05):m.box(x+sx,sy,h+.68,.35,.36,1.39,white)
            for t in _line(x-7,14,9):m.box(t,-15.875,h+1.39,.27,9.68,.29,white)
    elif i in (285860078,1135310349):
        # The red clinic and north annexe meet on the same rotated local grid.
        m.a=-.064
        roof='#bc7159'
        if i==1135310349:
            block(-11.7,10,-7.48,-1.46,1,'#c0b2a4','123',4.36)
            m.box(-.85,-4.47,4.85,21.14,5.47,.39,roof)
            door(10,-4,1)
            facing=1
        else:
            x=-6.78;y=9.6
            block(x-10,x+10,-1.9,21.1,1,'#c0b2a4','013',4.36)
            for sign in (-1,1):
                m.box(x+sign*5.77,y,4.85,7.98,22.45,.39,roof)
                m.box(x,y+sign*8.45,4.85,3.56,5.55,.39,roof)
                m.box(x+sign*1.78,y,5.1,.17,11.55,.28,grey)
                for j in range(16):m.box(x+sign*(2.06+.49*j),y,5.07,.045,22.4,.055,'#9c5448')
            m.box(x,y,4.89,3.43,11.34,.16,'#678792')
            for j in range(11):m.box(x,y+1.13*(j-5),5.01,3.51,.078,.119,steel)
            door(x,-1.9,0,6)
    elif i==285860079:
        shed(0,0,24.8,15,4.19,grey,1)
        for u in (-7,0,7):m.box(u,-7.56,1.55,3.76,.14,3.12,steel)
    elif i==290097998:
        block(-7,3,-10,24,2,sand,'123')
        block(-7,7,-24,-10,2,sand,'013')
        for s in (-1,1):
            x=-2+5.4*s
            m.face([(-2,-24,9.04),(x,-24,8.3),(x,24,8.3),(-2,24,9.04)][::s],'#d7dbd4')
            y=24*s
            m.face([(-7.4,y,8.3),(-2,y,9.04),(3.4,y,8.3)][::s],sand)
        door(7,-17,1)
        facing=1
    elif i==290097999:
        m.a=.048
        for y in (-17,17):
            h=block(-21,21,y-6.2,y+6.2,3,sand,'0123')
            m.box(-7,y,h+.24,27.7,12.63,.32,'#e8e8e5')
            _mechanical(m,12,y,h)
        block(5.6,14,-10.8,10.8,2,light,'13')
        door(14,0,1)
        facing=1
    elif i==290098001:
        m.a=.044
        block(-24,26,6,15,3,sand,'0123')
        block(-26,-5,-15,6,2,sand,'013')
        block(7,26,2.6,6,3,sand,'01')
        door(-15,-15,0)
    elif i==298766431:
        m.a=.053
        h=block(-12,9,-28,9,4,light,'013')
        block(-17,9,9,24,3,light,'23')
        block(9,26,18,24,2,grey,'02')
        block(19,26,11,18,2,sand,'013')
        m.cyl(-14,17,5.77,10.19,11.54,light,32)
        m.cyl(-14,17,11.64,10.41,.21,grey,32)
        for j in range(3):
            for t in _line(1.35,2.71,10):
                m.box(-14+10.16*cos(t),17+10.16*sin(t),2.23+3.68*j,1.78,.16,2,steel,t+pi/2)
        for y in _line(-21,22,4):_mechanical(m,-2,y,h,3)
        door(9,-5,1)
        facing=1
    elif i==686072850:
        m.a=.074
        block(-15,15,-5,5,2,sand,'0123')
        door(0,-5,0,3)
    elif i==1135310342:
        m.a=.045
        block(-17.8,-2,-15,15,2,sand,'0123')
        block(6,17.8,-15,14,2,light,'0123')
        block(-2,6,-15,-12,1,grey,'02')
        door(-10,15,2)
        facing=2
    elif i==1135310347:
        m.a=.049
        h=block(-27,27,-13,13,3,'#c1b3a6','013',4.24)
        a=_wall(m,0,13,2)
        for f in range(3):
            _curtain(a,0,2.69+f*4.24,52.7,2.3,29,1,grey,'#758184')
            for j in range(7):a(-26+8.68*j,.22,2.3+f*4.24,.81,.49,4.22,'#c1b3a6')
        door(17,13,2)
        facing=2
    elif i==1135310348:
        m.a=.008
        h=block(-17,17,-9,5,2,grey,'013')
        block(-4,11,5,9,2,light,'12')
        for x in (-9,9):_mechanical(m,x,0,h,3)
        door(0,-9,0)
    return m.a+facing*pi/2
