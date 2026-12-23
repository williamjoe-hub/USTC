"""Parametric exteriors on surveyed plan outlines. Heights and finishes are proxies."""
from layout import *
from facade5 import frame as jamb
cream='#e7dfce';trim='#f1ebdc';slate='#687477';glass='#405d6b'
def construct(m,i,v):
    rng=random.Random(i)
    p=translate(v['poly'],-v['x'],-v['y'])
    q=list(p.exterior.coords)
    name=v['name'];F=v['f'];H=v['h'];fh=(H-.55)/F
    home=v['group']=='住宅' or '公寓' in name
    old=i in (265575551,271365631,270334645,298766431)
    modern=not home and (H>=21 or i in (265575547,267624861))
    big=old or modern or i in (284161542,270537516)
    wall=rng.choice(['#d1b598','#dbbda5','#d8c9b5','#c98568','#cb9478','#d9cbbb'] if home else ['#e0d8ca','#ddd3bf','#d6c6b1','#d1b297','#e2ded3'])
    if modern:wall=rng.choice(['#deded9','#ded9d1','#d4cabc','#b7c3c5'])
    if old:wall='#c9866e' if i==265575551 else '#9f7f69'
    if i==271365631:wall='#938673'
    if i==1135310341:wall='#c99b75'
    if i==267624861:wall='#c67751'
    def slab(r,z,h,col):
        for a in polys(p.buffer(r,join_style='mitre',mitre_limit=2)):
            m.poly(list(a.exterior.coords),z,h,col)
    m.poly(q,-.14,H+.14,wall)
    slab(.09,-.14,.67,'#928c7e')
    slab(.36 if big else .22,H-.21,.33,trim)
    slab(.14,H+.12,.18,slate)
    roof=rng.choice(['#a4a8a4','#a6a49c','#b3afa5','#a19e93'])
    if old:roof='#767e81'
    slab(-.12,H+.30,.075,roof)
    # Local CCW wall tangent points right when viewed from the street.
    pairs=list(zip(q,q[1:]))
    def preference(pair):
        (x,y),(u,t)=pair;dx=u-x;dy=t-y
        a=atan2(dy,dx)
        return hypot(dx,dy)*(.6+.4*cos(a))
    entry=max(pairs,key=preference)
    refentry={265575551:(-15.74,246.9),271365631:(61.3,-42.9),1135310341:(35,-389.5),265575547:(194,425)}
    if i in refentry:
        x,y=refentry[i]
        options=[e for e in pairs if math.dist(*e)>7]
        entry=min(options,key=lambda pair:LineString(pair).distance(Point(x-v['x'],y-v['y'])))
    az=0
    for (x,y),(u,t) in pairs:
        dx=u-x;dy=t-y;L=hypot(dx,dy)
        if L<1.7:continue
        c,s=dx/L,dy/L
        a=atan2(dy,dx)
        def pt(k,j,z):return (x+c*k+s*j,y+s*k-c*j,z)
        def bar(k,j,z,w,d,h,col):m.box(*pt(k,j,z),w,d,h,col,a)
        def panel(k,j,z,w,h,col):
            l,r=k-w/2,k+w/2
            b,t=z-h/2,z+h/2
            m.face([pt(l,j,b),pt(r,j,b),pt(r,j,t),pt(l,j,t)],col)
        door=((x,y),(u,t))==entry
        if door:az=a
        if L<3.0:continue
        n=max(1,round((L-.6)/(3.33 if home else 3.72)))
        pitch=(L-.6)/n
        ww=pitch*(.86 if modern else .59 if old else .61)
        wh=fh*(.63 if modern else .55)
        if L<6.7 and not door:n=1;ww=min(ww,1.4);pitch=L-.6
        if i==265575551:
            n=15 if door else max(1,round((L-.6)/2.53))
            pitch=(L-.6)/n
            ww=min(pitch*.67,1.53);wh=2.41
        elif modern or old:
            for j in range(1,F):
                bar(L/2,.04,fh*j+.26,L,.16,.17,cream if j!=1 else trim)
        if home and L>22:
            for j in range(1,F):
                bar(L/2,.08,fh*j+.22,L,.24,.14,'#e5d4bc')
        if modern and L>8:
            for r in range(0,n+1,2):
                bar(r*pitch+.3,.13,H/2,.32,.31,H-.3,trim)
        for j in range(F):
            z=fh*(j+.54)+.27
            for b in range(n):
                k=.30+(b+.5)*pitch
                if door and not j and abs(k-L/2)<(4.1 if big else 1.85):continue
                if i==265575551:
                    # Slim dark-framed openings with a transom, pale stone
                    # sills and wall units visible in the south elevation.
                    if j==0 and door and abs(k-L/2)<6.82:continue
                    frame='#554e49'
                    panel(k,.025,z,ww+.16,wh+.17,'#aa6655')
                    panel(k,.055,z,ww+.07,wh+.094,frame)
                    panel(k,.078,z,ww-.08,wh-.081,rng.choice(['#495661','#526573','#587082']))
                    jamb(m,pt,k,z,ww-.08,wh-.081,.078,frame,.111,.061)
                    for a0 in [-.263,.22]:bar(k+a0*ww,.128,z,.051,.098,wh,frame)
                    panel(k,.126,z+.46,ww,.059,frame)
                    bar(k,.057,z-1.27,ww+.22,.26,.092,'#ae887b')
                    if j and ((not door and (b+2*j)%7==0) or (door and b in (1,3,11,13))):
                        bar(k,.27,z-1.04,.88,.52,.56,'#cdc5b4')
                        bar(k+.12,.55,z-1.03,.46,.045,.39,slate)
                        for l in range(-4,5):bar(k+.12,.579,z-1.03+.041*l,.443,.018,.013,trim)
                        for sign in (-1,1):
                            bar(k+sign*.32,.243,z-1.364,.059,.53,.09,slate)
                            m.beam(pt(k+sign*.32,.044,z-1.66),pt(k+sign*.32,.45,z-1.39),.026,slate,5)
                    continue
                if home and L>18 and b%5 in (0,1) and j>0:
                    panel(k,.06,z,ww+.32,wh+.42,glass)
                    bar(k,.42,j*fh+.34,pitch-.05,.93,.16,cream)
                    bar(k,.82,j*fh+.81,pitch-.12,.12,.88,wall if b%2 else '#d7c2aa')
                    bar(k,.84,j*fh+1.29,pitch-.04,.15,.09,trim)
                    bar(k-pitch/2+.04,.45,j*fh+.84,.12,.8,.92,cream)
                    continue
                pane=rng.choice(['#597886','#537384','#46616d','#5d7883','#73909a'] if not old else ['#43595e','#394f5a','#5a7178'])
                panel(k,.052,z,ww+.21,wh+.21,'#eae4d6' if not modern else '#657579')
                panel(k,.084,z,ww,wh,pane)
                jamb(m,pt,k,z,ww,wh,.084,'#d1d2c5',.129,.084,not big and j<2)
                panel(k,.114,z,.07,wh,'#c5d1cb')
                if big or rng.random()<.42:panel(k,.136,z+wh*.23,ww,.07,'#cfdbd6')
                if big:bar(k,.113,z-wh/2-.05,ww+.32,.32,.115,trim)
        if not door:continue
        w=min(9.4 if big else 3.8,L*.85);k=L/2
        if i==265575551:
            # USTC first teaching building, north portico. Pale stone, glazed
            # skylight over the stair, raised gilt lettering and paired piers.
            k=L/2
            for j in range(4):bar(k,2.34-j*.173,.076+j*.152,8.75,4.77-j*.346,.156,'#b9b2a5')
            # Replace only the entrance-side face of the footprint with three
            # surrounding faces. The foyer is a shell behind the glazed leaves.
            from vestibule6 import hall
            found=next(j for j,fce in enumerate(m.f[:len(q)+2]) if len(fce)==4 and
                m.v[fce[0]][:2]==(x,y) and m.v[fce[1]][:2]==(u,t))
            m.f.pop(found);m.c.pop(found)
            for low,high,baselevel in [(0,k-1.71,-.14),(k-1.71,k+1.71,3.226),(k+1.71,L,-.14)]:
                panel((low+high)/2,0,(H+baselevel)/2,high-low,H-baselevel,wall)
            for side in (-1,1):bar(k+side*2.499,.15,1.99,1.572,.52,2.82,'#aeaa9e')
            bar(k,.15,3.315,3.42,.52,.182,'#aeaa9e')
            bar.mesh=m;bar.point=pt
            hall(bar,k,.61,3.42,2.616,3.81,'class',.415)
            for sign in (-1,1):
                bar(k+sign*2.14,.533,2.065,.532,.038,.379,'#284f6d')
                for j in range(3):bar(k+sign*2.14,.557,1.986+j*.065,.376-.043*j,.016,.02,'#ced0c2')
            for j in range(12):
                u0=k+(j-5.5)*.638
                bar(u0,3.177,3.941,.01,.017,.784,'#878580')
            for s0 in (-1,1):
                x0=k+s0*3.78
                bar(x0,1.82,.51,1.05,3.66,.66,'#b2ab9d')
                bar(k+4.48*s0,2.28,.43,.28,4.78,.89,'#aaa593')
                bar(k+2.07*s0,.48,2.07,.48,.07,.32,'#3a4d6e')
                v0=pt(k+s0*3.2,3.27,.92)
                m.cyl(*v0,.24,.59,'#8e6d41',20,.305)
                m.cyl(*pt(k+s0*3.2,3.27,1.211),.326,.067,'#885534',20)
                m.cyl(*pt(k+s0*3.2,3.27,1.32),.095,.51,'#756044',8)
                for u0 in range(11):
                    t0=2*pi*u0/11
                    def leaf(r0,z0):return pt(k+s0*3.2+r0*cos(t0),3.27+r0*sin(t0),z0)
                    for q0 in range(3):
                        angle=t0+q0*.198
                        def fan(d0,t1):
                            rise=.48+.188*q0
                            return pt(k+s0*3.2+d0*cos(angle)+t1*sin(angle),3.27+d0*sin(angle)-t1*cos(angle),1.34+rise*sin(pi*d0*.971))
                        col=('#487443','#446a2e','#5a8040')[q0]
                        m.face([fan(.02,0),fan(.37,-.058),fan(.39,.066)],col)
                        m.face([fan(.37,-.058),fan(.75,-.038),fan(.75,.035),fan(.39,.066)],col)
                        m.face([fan(.75,-.038),fan(.918+.024*q0,0),fan(.75,.035)],col)
            panel(k,.433,1.92,3.41,2.61,'#507b7e')
            for j in range(-2,3):bar(k+j*.84,.476,1.96,.075,.14,2.61,'#c8c2af')
            bar(k,.47,3.21,3.44,.11,.12,cream)
            bar(k,.498,1.64,3.38,.047,.091,'#49628c')
            from closeup import handles
            for dx in [-.84,.84]:handles(bar,k+dx,.556,.61)
            bar(k,.511,.697,3.42,.114,.131,'#92866e')
            for j in range(4):
                y0=4.725-.346*j
                bar(k,y0-.031,.141+.152*j,8.741,.066,.031,trim)
                for t in range(-4,5):bar(k+t*.91,y0-.174,.156+.152*j,.011,.334,.003,'#978e7e')
            for sign in [-1,1]:
                bar(k+4.48*sign,2.28,.898,.334,4.92,.082,cream)
                for t in range(4):
                    bar(k+3.12*sign,2.44,1.06+t*.642,.597,.644,.023,'#988d7e')
                for j in (0,1):
                    bar(k+sign*1.66,.99+1.19*j,3.448,.344,.417,.131,cream)
            bar(k,1.22,.619,3.49,.73,.016,'#595952')
            for j in range(-12,13):bar(k+.135*j,1.22,.628,.023,.71,.007,'#83817b')
            for side in (-1,1):
                bar(k+3.12*side,2.44,2.12,.59,.63,2.92,'#c7c0ac')
                bar(k+3.68*side,1.51,3.55,1.09,3.17,.17,'#c7c0af')
                bar(k+2.91*side,.53,1.97,.47,.82,2.92,'#b4ac9d')
            m.face([pt(k+i,1.39+j,3.54) for i,j in [(-3.15,-1.315),(3.15,-1.315),(3.15,1.315),(-3.15,1.315)]],'#507b7e')
            for j in range(-2,3):bar(k+j*1.16,1.34,3.44,.071,2.7,.113,slate)
            bar(k,2.92,3.94,8.26,.51,.79,'#bdb9b2')
            for z0 in [3.52,4.36]:bar(k,2.94,z0,8.54,.74,.092,'#9e998f')
            m.text(name,*pt(k,3.179,3.94),5.57,.50,'#e5b35a',a)
            continue
        for j in range(4):bar(k,1,.07*j+.01,w+.6+(3-j)*.52,2.9-j*.32,.135,'#bdb9ae')
        bar(k,.12,1.73,w,.27,2.95,'#304957')
        for j in range(1,6):bar(k+w*(j/6-.5),.27,1.73,.085,.12,2.95,'#afb9bc')
        bar(k,.32,2.76,w,.1,.11,cream)
        from closeup import handles
        handles(bar,k,.356,.29)
        for g in (-1,1):
            bar(k+g*(w*.5-.032),.28,1.73,.091,.127,2.95,trim)
            bar(k+g*w*.273,1.35,3.279,.34,.54,.08,slate)
        bar(k,.351,.36,w,.075,.146,'#958e80')
        bar(k,.348,1.33,w,.025,.094,'#49617a')
        bar(k,1.15,3.48,w+.96,2.58,.38,trim)
        if big:
            for sign in (-1,1):
                bar(k+sign*(w/2-.18),1.94,1.86,.4,.42,3.22,cream)
        elif home and L>6:
            lab=name.split('区')[-1].replace('学生公寓','').replace('号楼','')
            if lab.isdigit():
                bar(k+2.11,.16,2.44,.88,.24,.58,'#295374')
                m.text(lab,*pt(k+2.11,.31,2.45),.69,.4,trim,a)
    if i==265575551:
        # The courtyard side (south) shows small, low windows at the base.
        for (x,y),(u,t) in pairs:
            L=hypot(u-x,t-y)
            if L<7 or (u-x)<.9*L:continue
            a=atan2(t-y,u-x)
            for j in range(int(L//3.52)):
                r=(j+.5)/int(L//3.52)
                m.box(x+(u-x)*r+.139*sin(a),y+(t-y)*r-.139*cos(a),.44,1.37,.11,.38,'#475258',a)
    # Roof lanterns and plant, fitted inside the actual footprint.
    inside=p.buffer(-3.75)
    for part in polys(inside):
        if part.area<22 or i==265575551:continue
        b=part.representative_point();x,y=b.x,b.y
        m.box(x,y,H+1.22,5.85,4.45,1.83,wall,.064)
        m.box(x,y,H+2.21,6.15,4.7,.21,trim,.064)
        for j in (-1,0,1):m.box(x+j*1.05,y-2.29+j*.066,H+1.32,.86,.13,.58,slate,.064)
        for _ in range(min(14,round(part.area/30))):
            l,b,r,t=part.bounds;xx=rng.uniform(l,r);yy=rng.uniform(b,t)
            if not part.contains(Point(xx,yy)) or hypot(xx-x,yy-y)<6:continue
            m.box(xx,yy,H+.92,1.86,1.48,1.08,'#d2cfc6',.064)
            m.cyl(xx,yy,H+1.5,.56,.1,'#687678',10)
    if i==1135310341:
        # OSM observatory 1135725449 is on the roof of 理化大楼.
        for j in (-20,20):
            x=34+j-v['x'];y=-436+j*.08-v['y']
            m.cyl(x,y,H+1.6,4.1,3.0,'#c6ccd1',24)
            m.ell(x,y,H+3,4.2,4.2,4.15,'#eee9dc',24,12)
            m.box(x,y,H+6.95,.76,2.7,.49,slate,.08)
    return az

