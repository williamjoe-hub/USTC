"""Small right-handed mesh builder. Positions, dimensions and radii in metres."""
from math import sin, cos, pi, sqrt
TAU=2*pi
def sub(a,b):return tuple(i-j for i,j in zip(a,b))
def cross(a,b):return (a[1]*b[2]-b[1]*a[2],a[2]*b[0]-b[2]*a[0],a[0]*b[1]-b[0]*a[1])
def unit(a):
    l=sqrt(sum(x*x for x in a))
    return tuple(x/(l or 1) for x in a)

class Mesh:
    def __init__(self,name='',group='',x=0,y=0,z=0,a=0):
        self.name=name
        self.group=group
        self.loc=(x,y,z)
        self.a=a
        self.v=[];self.f=[];self.c=[];self.texts=[]
    def add(self,vs,fs,color):
        b=len(self.v)
        self.v.extend(vs)
        self.f.extend(tuple(b+i for i in f) for f in fs)
        self.c.extend([color]*len(fs))
    def face(self,vertices,color):
        self.add(vertices,[range(len(vertices))],color)
    def box(self,x,y,z,sx,sy,sz,color,a=0):
        # Small corner arrises on architectural piers, reveals, seats and low plinths.
        if (self.name.startswith('GEO-') and self.name[4:5].isdigit()
            and .15<min(sx,sy)<2.6 and max(sx,sy)<12 and sz>.23 and z-sz*.5<5.2):
            u,v=sx*.5,sy*.5
            e=min(.024,min(sx,sy)*.074,sz*.05)
            co,si=cos(a),sin(a)
            q=[(-u+e,-v),(u-e,-v),(u,-v+e),(u,v-e),(u-e,v),(-u+e,v),(-u,v-e),(-u,-v+e)]
            return self.poly([(x+i*co-j*si,y+i*si+j*co) for i,j in q],z-sz*.5,sz,color)
        ca,sa=cos(a)*sx/2,sin(a)*sx/2
        cb,sb=cos(a)*sy/2,sin(a)*sy/2
        vs=[(x+i*ca-j*sb,y+i*sa+j*cb,z+k*sz/2) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        self.add(vs,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],color)
    def poly(self,points,z,h,color):
        q=list(points)
        if q[0]==q[-1]:q.pop()
        if len(q)<3:return
        if sum(a*d-b*c for (a,b),(c,d) in zip(q,q[1:]+q[:1]))<0:q.reverse()
        if not h:return self.face([(x,y,z) for x,y in q],color)
        n=len(q)
        vs=[(x,y,t) for t in [z,z+h] for x,y in q]
        self.add(vs,[range(n-1,-1,-1),range(n,2*n)]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],color)
    def cyl(self,x,y,z,r,h,color,n=16,r2=None):
        if r2 is None:r2=r
        vs=[(x+rad*cos(TAU*i/n),y+rad*sin(TAU*i/n),zz) for zz,rad in [(z-h/2,r),(z+h/2,max(.0001,r2))] for i in range(n)]
        self.add(vs,[range(n-1,-1,-1),range(n,2*n)]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],color)
    def beam(self,p,q,r,color,n=8):
        u=unit(sub(q,p))
        if not any(u):return
        v=unit(cross(u,(0,0,1) if abs(u[2])<.95 else (1,0,0)))
        w=cross(u,v)
        vs=[tuple(t[j]+r*(cos(TAU*i/n)*v[j]+sin(TAU*i/n)*w[j]) for j in range(3)) for t in (p,q) for i in range(n)]
        self.add(vs,[range(n-1,-1,-1),range(n,2*n)]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],color)
    def ell(self,x,y,z,rx,ry,rz,color,n=12,rings=6):
        if ('绿篱与花灌木' in self.name or (self.name.startswith('GEO-1135310337-') and z<4.2 and color.startswith('#') and int(color[3:5],16)>int(color[1:3],16))):
            # Radial twig cards over a denser core. Stable phase in local metres.
            count=22 if '绿篱' in self.name else 50
            for j in range(count):
                a=(j*2.39996+x+y);t=(j+.5)/count*1.64-.65
                ca,sa=cos(a),sin(a);k=sqrt(1-t*t)
                w=.51 if count==22 else .39
                self.face([(x+rx*(ca*k*r-sa*i-ca*t*b),y+ry*(sa*k*r+ca*i-sa*t*b),z+rz*(t*r+k*b)) for i,b,r in ((-w,-w,.70),(w,-w,.70),(w,w,1.05),(-w,w,1.05))],'#729f4b')
            rx*=.84;ry*=.84;rz*=.84
            n=max(n,10);rings=max(rings,5)
        vs=[(x,y,z-rz)]
        for j in range(1,rings):
            a=j*pi/rings-pi/2
            vs.extend((x+rx*cos(TAU*i/n)*cos(a),y+ry*sin(TAU*i/n)*cos(a),z+rz*sin(a)) for i in range(n))
        end=len(vs)
        vs.append((x,y,z+rz))
        fs=[]
        for i in range(n):
            j=(i+1)%n
            fs.extend([(0,1+j,1+i),(end,end-n+i,end-n+j)])
            for a in range(1,end-n,n):fs.append((a+i,a+j,a+n+j,a+n+i))
        self.add(vs,fs,color)
    def text(self,s,x,y,z,w,h,color,a=0):
        self.texts.append((s,x,y,z,w,h,color,a))

