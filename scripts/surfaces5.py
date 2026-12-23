"""Generate repeatable local surface and alpha textures. No photos or baked light."""
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates,gaussian_filter
from PIL import Image,ImageDraw
import math,random
out=Path(__file__).resolve().parents[1]/'assets/materials'
out.mkdir(exist_ok=True,parents=True)
N=1024
rng=np.random.default_rng(5385)
y,x=(np.indices((N,N),dtype=np.float32)+.5)/N
def noise(n,m=None):
    m=m or n
    g=rng.normal(0,1,(m,n)).astype('f')
    if n==m==N:return g
    return map_coordinates(g,[y*m,x*n],order=1,mode='grid-wrap')
dust=noise(N);cloud=noise(9);pits=noise(192)
def write(tag,val,height,power=1.,rgb=None):
    arr=val[...,None]*(np.asarray(rgb) if rgb is not None else np.ones(3))
    im=Image.fromarray(np.clip(arr,0,255).astype('uint8'))
    im.save(out/(tag+'.jpg'),quality=89,subsampling=0)
    height=gaussian_filter(height,.55,mode='wrap')
    a=(np.roll(height,1,1)-np.roll(height,-1,1))*power
    b=(np.roll(height,-1,0)-np.roll(height,1,0))*power
    normal=np.stack([a,b,np.ones_like(a)],axis=-1)
    normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
    Image.fromarray(np.clip(128+normal*127,0,255).astype('uint8')).save(out/(tag+'-n.jpg'),quality=89,subsampling=0)
def masonry(tag,w,h,g,shade,stagger,variation,amp,rough):
    v=y*h
    u=x*w+stagger*(np.floor(v)%2)
    idx=rng.normal(0,variation,(h,w))[np.floor(v).astype(int),np.floor(u).astype(int)%w]
    d=np.minimum(np.abs(u-np.round(u))/w,np.abs(v-np.round(v))/h)*N+rough*.13*pits
    face=np.clip((d-g*.62)/1.45,0,1)
    grain=dust*rough+pits*.53*rough+3*cloud+2*noise(66)
    col=231+grain+idx+(1-face)*(shade-231-idx)
    write(tag,col,face+grain*.006+idx*.006,amp)
masonry('kiln',10,30,1.01,177,.5,9.8,.68,6)
masonry('granite',5,10,1.45,168,0,4,.49,7)
masonry('pavers',12,24,1.6,135,.5,7,.74,7)
masonry('panels',4,4,1,144,0,3,.44,2)
masonry('roof',16,10,1.42,138,.5,4,.88,4)
grit=noise(448)+.74*dust
write('asphalt',221+15*grit+4*cloud-22*(grit<-1.75)+4*noise(44),grit*.126+cloud*.03,.94)
write('render',236+dust*5+cloud*1.9+noise(183,8)*1.68+pits*2,dust*.061+pits*.027,.84)
grain=noise(138,19)+noise(318,40)*.6+noise(39,5)
write('bark',197+20*grain+13*dust,grain*.32+dust*.11,.92)
turf=noise(13)+noise(67)*.83+noise(252,196)+noise(N)*.68
write('grass',201+13*turf+cloud*8,.25*turf,.73,np.stack([1+cloud*.033,np.ones_like(x),.91-.037*cloud],axis=2))
# Directional rolled glass. Pane boundaries come from geometry.
streak=noise(164,6)
write('glass',227+noise(7,5)*5.5+streak*1.88+.67*dust,noise(18)*.052,.42)
def leaves(cherry=False,pine=False):
    # A twig silhouette used on bent quads along modeled branches.
    r=random.Random(455 if cherry else 456 if not pine else 457)
    image=Image.new('RGBA',(1536,1536),(188,205,160,0))
    pen=ImageDraw.Draw(image)
    def blade(x,y,t,size):
        c=r.randrange(134,251)
        rgb=(c,min(c+6,255),max(0,c-r.randint(0,38)),255)
        if cherry:
            rgb=(min(255,c+26),c,min(255,c+10),255)
            for i in range(5):
                u=x+size*.21*math.cos(1.257*i+t);v=y+size*.21*math.sin(1.257*i+t)
                pen.ellipse([u-size*.175,v-size*.175,u+size*.175,v+size*.175],rgb)
            pen.ellipse((x-4,y-4,x+4,y+4),(199,139,85,255))
        else:
            a=size*math.cos(t);b=size*math.sin(t)
            pts=[(x+i*a-j*b,y+i*b+j*a) for i,j in [(0,0),(.31,.146),(.67,.155),(1,0),(.64,-.142),(.38,-.153)]]
            pen.polygon(pts,rgb)
            pen.line([(x,y),(x+.81*a,y+.81*b)],(min(255,c+26),min(255,c+23),c,255),2)
    def twig(x,y,t,L,k):
        count=7 if k else 10
        for j in range(count):
            t+=r.uniform(-.14,.14)
            u=x+math.cos(t)*L/count;v=y+math.sin(t)*L/count
            pen.line([(x,y),(u,v)],(94,79,54,255),[4,8,13][k])
            for s in [-1,1]:
                a=t+s*r.uniform(.43,1.21)
                if k and (j>0 or k==1):twig(u,v,a,L*r.uniform(.26,.46),k-1)
                elif not k:
                    blade(u,v,a,r.uniform(69,121))
                    if cherry:blade(x,y,t,r.uniform(55,89))
            x,y=u,v
    twig(773,1519,-math.pi*.5,1075,2)
    for i in [-1,1]:twig(782,1194,-math.pi*.5+i*.83,691,1)
    image.resize((512,512),Image.Resampling.LANCZOS).save(out/('petals.png' if cherry else 'leaves.png'))
leaves();leaves(True)
print('Surface set',len(list(out.glob('*'))),sum(f.stat().st_size for f in out.glob('*')))
