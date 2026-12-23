"""Pedestrian-scale fenestration for the East Campus. See references/front6.md.
Work directly from known glazing quadrilaterals; never assume a solid facade
behind a door, arcade, entrance or terrace. Local z is positive upwards.
"""
from math import sin, cos, atan2, hypot, pi
from random import Random

# Actual glazing pigments in each modelling module. No wall-colour inference.
dorms={'#49616d','#3e525e','#596f76','#708288','#3e4b4e','#52646b'}
school1={'#495661','#526573','#587082'}
sgy={'#3b535e','#56727a','#324959','#60787b'}
school2={'#52626a','#748183','#9d9c84','#7a827c'}
labs={'#496372','#385265','#587485','#5e777f','#4d6871',
      '#597886','#537384','#46616d','#5d7883','#73909a',
      '#43595e','#394f5a','#5a7178','#456574','#445655',
      '#637982','#4e636b','#405660'}
ribbon={'#2c4453','#354b52','#466677','#62858d','#65958b','#628481'}
colors=dorms|school1|sgy|school2|labs|ribbon
atlas=['#cad0d'+hex(k)[-1] for k in range(16)]
trim='#bec4bd'; charcoal='#394445'; gasket='#273334'; steel='#79858a';bronze='#675044'
# Extruded and folded profiles use only exposed faces.
cycle=[(j,(j+1)%4,(j+1)%4+4,j+4) for j in range(4)]
def rect(P,u,v,z,w,h):
    return [P(u+su*w*.5,v,z+sz*h*.5) for su,sz in ((-1,-1),(1,-1),(1,1),(-1,1))]
def margin(m,P,u,z,w,h,depth,pitch,border,finish):
    m.add(rect(P,u,depth,z,w,h)+rect(P,u,depth+pitch,z,w-2*border,h-2*border),cycle,finish)
def rail(m,P,u,v,z,w,h,depth,finish):
    m.add(rect(P,u,v,z,w,h)+rect(P,u,v+depth,z,w,h),cycle+[(4,5,6,7)],finish)

def sill(m,P,w,metal):
    # The fall and hem are separate, measurable surfaces, not painted lines.
    left=w/2+.063
    section=[(-.012,-.033),(.169,-.054),(.17,-.101),(.111,-.107),(.102,-.083),(-.012,-.069)]
    m.add([P(k,d,z) for k in (-left,left) for d,z in section],
          [(j,j+6,j+7,j+1) for j in range(5)]+[(0,1,2,3,4,5),(11,10,9,8,7,6)],metal)

def awning(m,P,left,right,bottom,top,metal,opening):
    # An outward-pivoting fanlight. Splayed stay rods connect to both jambs.
    w=right-left;h=top-bottom
    if w<.29 or h<.243 or w>1.85:return
    def tip(du,d,lower):
        return P((left+right)/2+du,d+.042+(opening if lower else 0),
                 (bottom+.022 if lower else top))
    frame=[tip(du,.041,j<2) for j,du in enumerate((-w/2,w/2,w/2,-w/2))]
    under=[tip(du,-.008,j<2) for j,du in enumerate((-w/2,w/2,w/2,-w/2))]
    m.add(under+frame,cycle,metal)
    def outer(u,v,z):
        lo=(top-z)/(top-bottom-.022)
        return P(u,v+.084+opening*lo,z)
    z=(top+bottom+.022)*.5;u=(left+right)*.5
    margin(m,outer,u,z,w,h-.022,0,.003,.041,metal)
    margin(m,outer,u,z,w-.081,h-.103,.003,-.026,.014,gasket)
    m.face(rect(outer,u,-.021,z,w-.106,h-.128),'#465c67')
    for sign in (-1,1):
        a=sign*(w/2-.033)+u
        m.beam(P(a,.037,bottom+.054),P(a,.048+opening*.57,z-.045),.008,steel,4)
        m.face(rect(outer,a-sign*.023,.014,top-.021,.102,.026),'#929991')

def external(m,P,x,z):
    # Details on the existing external air conditioner. Supply line, slab
    # bracket, circular slatted grille, fan motor, control-panel reveal.
    p=lambda u,d,t:P(x+u,d-.078,z+t)
    for dv in (0,.052):
        m.beam(p(.412,.343,.07+dv),p(.525,.284,.115+dv),.019,'#adac9c',5)
        m.beam(p(.525,.284,.115+dv),p(.544,.06,.371+dv),.02,'#adac9c',5)
    n=16
    def ring(radius,d):
        return [p(-.117+radius*cos(j*2*pi/n),d,radius*sin(j*2*pi/n)) for j in range(n)]
    circ=[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]
    m.face(ring(.221,.591),charcoal)
    m.add(ring(.239,.583)+ring(.215,.604),circ,'#ece9da')
    m.face(ring(.069,.606),'#adad9f')
    for j in range(-5,6):
        t=.036*j
        span=2*(.212**2-t*t)**.5
        m.face(rect(p,-.117,.61,t,span,.014),'#d2d1bd')
    m.face(rect(p,.286,.587,0,.245,.416),'#c6c5b2')
    for j in range(4):
        m.face(rect(p,.288,.59,.119-.034*j,.153,.011),'#7a7f74')
    m.face(rect(p,.276,.59,-.154,.097,.034),'#527b89')

def ribbon_hardware(m,P,c,w,h,z0,rng,i,idx):
    if c=='#62858d' and i==265575547 and 9.8<w<10.5 and h>16:
        # Wang Pu Hall panorama 7. Vertical pairs of open transoms on the
        # return of the central screen, with non-perforated glass at the lobby.
        for row,col in ((1,1),(2,6),(3,1),(3,6)):
            x=(col-3.5)*1.257
            awning(m,P,x-.572,x+.572,row*4.04+1.045,row*4.04+1.877,steel,.118)
        return
    # On the laboratory podium the sill is opaque and capped while the
    # panes above are divided, interrupted by the main doors and mullions.
    if i in (686068242,686068854,686069052,1135360053) and w>28 and z0<1 and 4.1<h<11.1:
        if idx+16>=len(m.v):return
        a,b=m.v[idx+8],m.v[idx+16]
        pitch=hypot(a[0]-b[0],a[1]-b[1])
        if not 1.5<pitch<2.5 or abs(w/pitch-round(w/pitch))>.01:return
        n=round(w/pitch)
        nz=5 if i==1135360053 else (3 if i==686068242 else 2)
        d=h/nz
        for k in range(n):
            x=(k+.5-n/2)*pitch
            # The entry bank in the link, as in panorama 24, has a separate
            # line of smaller square opening lights beneath its aluminium soffit.
            if i==1135360053:
                t=h-d*.43
                rail(m,P,x,.044,t,pitch-.094,.066,.059,charcoal)
                if rng.random()<.18:awning(m,P,x-pitch*.5+.075,x+pitch*.5-.075,t+.04,h-.066,charcoal,.186)
            for j in range(1,nz):
                u=j*d
                if i!=1135360053 and j==nz-1:
                    rail(m,P,x,.044,u+d*.62,pitch-.126,.052,.059,charcoal)
                    for side in (-.25,.25):
                        middle=x+pitch*side
                        if rng.random()<.123:
                            awning(m,P,middle-.25*pitch+.065,middle+.25*pitch-.065,u+d*.62+.03,u+d-.079,charcoal,.172)
                    rail(m,P,x,.04,u+d*.813,.059,d*.361,.071,charcoal)
                margin(m,P,x,u+d/2,pitch-.097,d-.092,.002,.024,.038,gasket)
            if k%3==1 and abs(x)>12:
                m.face(rect(P,x,.061,.518,pitch-.135,.067),'#375b8f')
        return
    if z0>9 or h<1.5 or h>3.24 or w<3.9:return
    # A modular screen produced by _curtain has the vertical structural
    # extrusions immediately after the source box. Read the pitch from those
    # exact vertices, never across a vestibule or doors.
    if idx+22>=len(m.v):return
    p,q=m.v[idx+8],m.v[idx+16]
    b=hypot(q[0]-p[0],q[1]-p[1])
    if not .74<b<1.95 or abs(w/b-round(w/b))>.004 or abs(q[2]-z0)>.01:return
    if i in (267624861,284161542):
        metal=steel
        at=h*.74
        if h>1.85:
            for k in range(1,round(w/b)-1):
                u=(k+.5)*b-w*.5
                if rng.random()<.24:awning(m,P,u-b/2+.043,u+b/2-.043,at+.027,h-.043,metal,rng.uniform(.083,.172))
        # Weatherstrip on the bottom edge and slender channel for the awning
        # windows. Keep metal contact at varying depths on the same grid.
        rail(m,P,0,.044,.133,w-.064,.028,.069,'#566160')
        rail(m,P,0,.026,.064,w-.037,.043,.119,'#94958c')
        for k in range(1,round(w/b)):
            x=k*b-w/2
            m.face(rect(P,x,.108,h*.37,.042,.096),charcoal)
    if i==284161541 and z0>1.8:
        rail(m,P,0,.02,h*.733,w,.073,.095,steel)
        for j in range(round(w/b)):
            if rng.random()<.19:
                x=(j+.5)*b-w/2
                awning(m,P,x-b/2+.075,x+b/2-.075,h*.733+.05,h-.071,steel,.149)
    if i==285860077 and c=='#628481':
        for j in range(round(w/b)):
            if rng.random()<.21:
                x=(j+.5)*b-w/2
                awning(m,P,x-b/2+.046,x+b/2-.046,h*.79+.049,h-.048,steel,.111)

def refine(m,i,v):
    rng=Random(50623+i)
    residential=('住宅'==v.get('group'))
    # Only inspect the original, upright front surfaces. For box-generated
    # windows the outer face always goes from local -X to +X toward the right.
    original=len(m.f)
    for j in range(original):
        c=m.c[j]
        intl=i==270334649 and c in ('#3a5363','#364e5d','#4f6b7a','#334550')
        if not intl and c not in colors:continue
        f=m.f[j]
        if len(f)!=4:continue
        p,q,r,s=(m.v[t] for t in f)
        x,y,z0=p
        h=s[2]-z0
        if h<1.11 or z0>19 or abs(q[2]-z0)>.0001 or abs(s[2]-r[2])>.0001:continue
        if abs(x-s[0])+abs(y-s[1])>.0001 or abs(r[0]-q[0])+abs(r[1]-q[1])>.0001:continue
        w=hypot(q[0]-x,q[1]-y)
        if w<.71:continue
        idx=f[0]
        if tuple(f)!=(idx,idx+1,idx+2,idx+3):
            if j<2 or tuple(f)!=(idx,idx+1,idx+5,idx+4) or m.f[j-2]!=(idx+3,idx+2,idx+1,idx):continue
        co=(q[0]-x)/w;si=(q[1]-y)/w
        def P(u,d,t):return (x+(u+w*.5)*co+d*si,y+(u+w*.5)*si-d*co,z0+t)
        if intl:
            if rng.random()<.145:m.c[j]=rng.choice([atlas[k] for k in (10,11,13,14,15)])
            margin(m,P,0,h*.5,w-.006,h-.006,.006,.023,.022,charcoal)
            if h>1.7 and z0<12 and int((z0-4.22)/1.917)%2 and rng.random()<.152:
                awning(m,P,-w/2+.03,w/2-.03,.072,h-.038,charcoal,.178)
            continue
        if c in ribbon:
            ribbon_hardware(m,P,c,w,h,z0,rng,i,idx)
            continue
        if not (.91<w<4.4 and 1.29<h<2.74 and z0>.29):continue
        if c in dorms and abs(h-1.83)<.01:continue # central stairs
        if c in school2 and i!=271958257:continue
        # Clear panes are deliberately interleaved at varying densities.
        if c in dorms:
            choices=(2,3,4,5,6,7,8,9,13,14,15)
            chance=.38 if abs(h-2.22)<.01 else .54
        elif c in school1:
            choices=(0,1,2,3,10,11,13,14)
            chance=.30
        elif c in school2:
            choices=(4,5,6,7,7,7,9)
            chance=.95
        elif c in sgy:
            choices=(0,2,3,8,10,11,14)
            chance=.38
        elif c=='#445655':
            choices=(2,4,6,9,10,15)
            chance=.46
        else:
            choices=(1,2,3,4,5,6,9,10,11,12,13,14,15)
            chance=.48
        if rng.random()<chance:
            m.c[j]=rng.choice([atlas[k] for k in choices])
        if (z0>7.6 and c not in school1) or (residential and z0>3.2):continue
        metal=bronze if c in school1 or c=='#445655' else '#acb3af' if c in dorms else '#64777c' if c=='#405660' else '#717c7a'
        if z0<3.2 or c in school1|sgy|school2:
            margin(m,P,0,h*.5,w-.025,h-.028,.002,.029,.036,gasket)
            margin(m,P,0,h*.5,w-.015,h-.015,.021,.018,.026,metal)
        if c in school1:
            # Panorama 8 shows the lower two leaves and the shallow upper row.
            t=h*.5+.46
            rail(m,P,0,.039,t,w,.051,.052,metal)
            if z0>2 and rng.random()<.247:
                awning(m,P,-w*.242,w*.204,t+.04,h-.042,charcoal,rng.uniform(.094,.146))
            if z0<2.4:
                for x0 in (-.264*(w+.08),.22*(w+.08)):
                    rail(m,P,x0,.092,.84,.042,.138,.025,steel)
                sill(m,P,w,'#bb8e7c')
            # Real compressor positions in architecture.py follow the two
            # mullions, 2 rails, sill and box. Check for material and dimensions.
            if z0>2.4:
                for k in range(j+1,min(j+55,original)):
                    if m.c[k]!='#cdc5b4' or len(m.f[k])!=4:continue
                    p0=m.v[m.f[k][0]]
                    if abs(p0[2]-(z0+h*.5-1.04-.28))>.002:continue
                    mid=P(0,.192,h*.5-1.04)
                    if hypot(mid[0]-p0[0],mid[1]-p0[1])<.65:
                        external(m,P,0,h*.5-1.04);break
        elif c in dorms:
            if h>2.1:
                # Four real sliding tracks along the balcony ribbon.
                for dx in (-.247,.247):
                    if abs(h-2.39)>.01:rail(m,P,dx*w,.001,h*.48,.037,h*.94,.033,metal)
                rail(m,P,0,.007,.113,w,.043,.038,gasket)
            if z0<3.2:
                rail(m,P,0,.005,h*.48,.046,h*.944,.046,metal)
                if h<2 and w>1:sill(m,P,w,'#b7b5a9')
                if rng.random()<.38:
                    rail(m,P,.036,.032,.798,.035,.147,.041,steel)
        else:
            t=h*.77;uL=-w*.5+.073;uR=-.057
            if c in sgy:
                t=h*.5+.59;uR=-w/6-.033
                rail(m,P,0,.012,t,w,.075,.065,charcoal)
                rail(m,P,0,.007,.062,w,.049,.063,steel)
            elif c in school2:
                t=h*.5+.501
            elif i==265575547:
                t=h*.5+.687;uR=-w*.163-.042
            elif c=='#445655':t=h*.5+.463
            elif c=='#405660':t=h*.5+.623
            elif c in ('#597886','#537384','#46616d','#5d7883','#73909a','#43595e','#394f5a','#5a7178'):
                t=h*.73
            if c not in sgy:
                rail(m,P,0,.003,t,w-.04,.053,.079,metal)
                if z0<3.5 and i not in (265575547,):rail(m,P,0,.024,t*.48,.057,t*.933,.071,metal)
            if z0>1.2 and rng.random()<.135 and i!=271958257:
                awning(m,P,uL,uR,t+.048,h-.047,metal,rng.uniform(.098,.161))
            if z0<3.5 and i not in (271958257,265575547,1135310337):
                sill(m,P,w,'#c1bbae')
            if z0<3.4 and c not in sgy:
                du=w*.163 if i==265575547 else 0
                rail(m,P,du+.037,.059,t*.44,.033,.173,.068,charcoal)
                rail(m,P,du+.071,.116,t*.44,.083,.041,.031,steel)
