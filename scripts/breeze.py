"""A small travelling wave, driven by four basis functions shared by the
keyframed Blender model, the portable clip, and the live campus viewer."""
from math import pi,cos,sin
from meshlib import TAU
def banner(m,x,y,h,c):
    m.meta={'banner':True,'hoist':x+.052,'phase':x*.39}
    def p(u,v,lift=0):return (x+.052+1.86*u,y+lift,h-.21-.19*u*u-1.24*v)
    cols,rows=32,12
    for i in range(cols):
        for j in range(rows):
            m.face([p((i+di)/cols,(j+dj)/rows) for di,dj in [(0,0),(0,1),(1,1),(1,0)]],c)
    if x==0:
        from math import atan2
        for cx,cy,r in [(5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)]:
            a=-pi/2 if cx==5 else atan2(5-cy,5-cx)
            for side in (-.007,.007):
                for j in range(10):
                    pts=[p(cx/30,cy/20,side)]
                    for k in [j,j+1]:
                        t=a+k*pi/5;d=r*(.382 if k%2 else 1.)
                        pts.append(p((cx+d*cos(t))/30,(cy+d*sin(t))/20,side))
                    m.face(pts,'#f5ce59')
def delta(x,y,z,start,i):
    u=max(0.,(x-start)/1.86)
    theta=7.4*u+.37*z
    mag=.19*u**.8
    if i>1:theta=theta*1.67;mag*=.31
    if i%2:theta-=pi/2
    return (0.,mag*sin(theta),mag*.24*cos(theta))

def factors(f,phase):
    a=TAU*(f-1)/60+phase;b=TAU*(f-1)*7/240+2*phase
    return [cos(a),sin(a),cos(b),sin(b)]

def animate_flags(scene,objects):
    for o in objects:
        if not o.get('banner'):continue
        o.shape_key_add(name='Basis')
        for i in range(4):
            key=o.shape_key_add(name='Wind '+str(i),from_mix=False)
            key.slider_min=-1.
            for v in key.data:
                dx,dy,dz=delta(*v.co,o['hoist'],i)
                v.co.y+=dy;v.co.z+=dz
            for f in range(1,242,4):
                key.value=factors(f,o['phase'])[i]
                key.keyframe_insert(data_path='value',frame=f)
    scene.frame_set(1)
