"""Illustrative September 2026 works. No elevations inferred from a site plan."""
from layout import *
info=json.loads((ROOT/'references/works5.json').read_text('utf8'))
zone=Polygon(info['boundary'])
safe=zone.buffer(1.65)
assert not zone.intersects(footprints) and not zone.intersects(roads) and not zone.intersects(field)

def build(item,place):
    m=item('works',info['name'],'05 · 校园设施')
    m.meta={'use':'Construction area, approximate','date':'2026-09-19'}
    fill(m,zone,.17,'#b79e7f')
    stone='#888e90'; tin='#ebece5';blue='#346577';flat='#a2b4b0'
    steel='#68737a';red='#bb5533'
    # Model each panel in its own tangent plane. Concrete feet, pressed seams,
    # top rails, toe boards and retroreflectors face the public sidewalk.
    points=info['boundary']
    for k,((x,y),(u,v)) in enumerate(zip(points,points[1:]+points[:1])):
        l=hypot(u-x,v-y);a=atan2(v-y,u-x);c=cos(a);s=sin(a)
        def b(i,j,z,w,d,h,col):m.box(x+i*c-j*s,y+i*s+j*c,z,w,d,h,col,a)
        b(l/2,0,.24,l,.29,.33,stone)
        b(l/2,0,1.37,l,.085,2.1,tin)
        b(l/2,0,2.45,l,.164,.12,blue)
        b(l/2,.055,.55,l,.055,.27,flat)
        n=round(l/3.7); w=l/n
        for i in range(n):
            b(w*i,0,1.41,.112,.19,2.09,blue)
            b(w*i,.12,1.14,.087,.056,.28,'#df9f44')
            b(w*i,-.47,.38,.23,1.03,.18,stone)
            if k==2 and i in (7,8,9):
                b((i+.5)*w,.093,1.43,w-.12,.102,2.036,blue)
                for t in range(14):
                    b((i+(t+.5)/14)*w,.162,1.45,.044,.044,1.95,steel)
                b((i+.5)*w,.172,.91,w,.027,.14,'#f0d198')
            else:
                for t in range(1,6):b((i+t/6)*w,.054,1.51,.027,.026,1.65,'#c7d1ce')
    # Temporary ground protection, earth stockpiles and stacked components,
    # deliberately no assumed excavation depth or completed superstructure.
    rng=random.Random(966)
    for i in range(2):
        m.box(-139+17*i,63,.187,6.65,71,.028,stone,.074)
        m.box(-137+17*i,63,.207,.435,70,.017,'#968973',.074)
    for i in range(6):
        x=-203+i*8.44;y=76+rng.uniform(-4,4)
        m.ell(x,y,.22,rng.uniform(6.2,9),rng.uniform(4.1,9),rng.uniform(1.1,2.9),['#718d63','#6e9469','#72986e'][i%3],14,8)
    for i in range(8):
        for j in range(5):
            m.box(-174+3.1*i,48+1.87*j,.31,2.9,1.72,.28,'#979a89',.035)
    for x in (-113,-105):
        for j in range(9):
            for k in range(4):
                u=x+j*.41
                m.beam((u,48,.39+.4*k),(u-.91,60,.39+.4*k),.175,steel if k%2 else stone,10)
    for x in (-165,-156,-147):
        m.box(x,94,1.63,8.92,4.32,2.91,'#d3d6cf',.072)
        m.box(x,94,3.18,9.02,4.52,.17,blue,.072)
        for i in range(17):m.box(x-4+i*.5,94+(.5*i-4)*.072,3.289,.043,4.54,.08,steel,.072)
        for i in (-2.5,0,2.5):
            m.box(x+i,91.8+i*.072,1.86,1.84,.12,1.32,steel,.072)
            m.box(x+i,91.72+i*.072,1.86,.073,.096,1.32,tin,.072)
    place('works',info['name'],-164,63,3.4,154,92,'校园地标',pi)
