"""Walk-scale microstructure, tileable base colour and relief. No shadow or lighting passes."""
import numpy as np,math,random
from pathlib import Path
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image,ImageDraw
out=Path(__file__).resolve().parents[1]/'assets/materials'
N=1536
rng=np.random.default_rng(2112)
v,u=(np.indices((N,N),dtype='f')+.5)/N
def layer(n,m=None):
    m=m or n
    a=rng.standard_normal((m,n),dtype=np.float32)
    if m==n==N:return a
    return map_coordinates(a,[v*m,u*n],mode='grid-wrap',order=1)
def save(key,p):
    Image.fromarray(np.clip(p,0,255).astype(np.uint8)).save(out/(key+'.jpg'),quality=91,subsampling=0)
def surface(key,z,h,s=1.,warm=None,cool=None):
    print(key,flush=True)
    rgb=np.stack([z,z,z],axis=2)
    if warm is not None:
        rgb[:,:,0]+=warm;rgb[:,:,2]-=warm*1.33
    if cool is not None:rgb[:,:,1]+=cool
    save(key,rgb)
    h=gaussian_filter(h,.56,mode='wrap')
    n=np.stack([(np.roll(h,1,1)-np.roll(h,-1,1))*s,(np.roll(h,-1,0)-np.roll(h,1,0))*s,np.ones_like(u)],axis=2)
    n/=np.linalg.norm(n,axis=2,keepdims=True)
    save(key+'-n',127.5+n*127.45)
grain=layer(N);sand=layer(716);pepper=layer(390);a=layer(4)+layer(9)*.68+layer(32)*.45
b=layer(177)+.55*layer(76)
def smooth(z):return np.clip(z,0.,1.)
mottle=layer(221,9)+.54*layer(801,73)
grit=grain*.67+sand+pepper*.46
def stone():
    chips=grit*.7+layer(478)*.85
    spots=smooth((-chips-1.57)*2.5)
    pale=smooth((chips-1.14)*2)
    surface('bushhammer',228+chips*13-spots*63+pale*23+a*3,b*.039+chips*.087-spots*.26,.86,pepper*3)
    chips=grit+layer(520)*.86
    pits=smooth((-chips-1.68)*1.35)
    agg=smooth((chips-1.26)*2)
    blem=smooth(-.6*a-.24*b+.28*layer(90))
    surface('asphalt',213+chips*13+a*5+agg*15-pits*46-blem*13,.152*chips+agg*.21-pits*.28+b*.045,.95,a*1.8+blem*5)
    surface('render',232+grain*5+mottle*2.84+pepper*3+3*a-10*smooth(mottle*.38+a*.45-.34),grit*.063+pepper*.041,.74,2.45*a)
    surface('glass',225+mottle*3.2+layer(7)*7.5+a*2+grain*1.46,mottle*.004+layer(32)*.157,.46,-5+1.4*a)
    fibre=layer(71,6)*.95+layer(195,22)+.86*layer(510,55)+.38*layer(123,32)
    rinds=smooth((-fibre-1.02)*1.8)
    surface('bark',214+14*fibre-39*rinds+grain*10+5*a,.23*fibre-rinds*.53+grain*.14,.79,fibre*2)
    weeds=layer(189,116)+layer(459)*.9+layer(733,974)*.82+.5*grain
    brown=smooth(.46*a+.15*b-.22)
    surface('grass',202+9*a+weeds*17-brown*6, .21*weeds+.038*a,.92,27*brown+weeds*4,4-11*brown)
stone()
def tiles(tag,n,m,half,g,shade,sigma,wear,rock=False):
    x=u*n+(np.floor(v*m)%2)*half
    y=v*m
    ids=rng.normal(0,sigma,(m,n)).astype('f')[y.astype(int),x.astype(int)%n]
    joint=np.minimum(np.abs(x-np.round(x))/n,np.abs(y-np.round(y))/m)*N
    ragged=joint+wear*(.49*b+pepper*.39+.23*grain)
    face=smooth((ragged-g)*.72)
    dirt=smooth((6-ragged)*.15)*(.6+.35*layer(121,73))
    pits=smooth(-1.41*grit-1.94)
    g2=grit*(8 if rock else 5.1)+pepper*3-pits*(33 if rock else 12)
    stain=smooth(a*.41+mottle*.37-.18)
    z=(229+ids+g2+a*3.6+layer(63)*4-6*stain-28*dirt*wear)*face+(1-face)*(shade+g2*.95+5*a)
    surface(tag,z,face+g2*.009+ids*.006+b*.054-dirt*.125,.76,ids*.32+2*a+stain*4)
tiles('kiln',10,30,.5,1.37,174,11,.67)
tiles('granite',5,10,0,1.6,157,6,.52,True)
tiles('pavers',12,24,.5,2.03,117,9,1.68,True)
tiles('ceramic',20,20,0,2.35,135,4,.47)
tiles('terracotta',10,38,0,1.6,159,9,.47)
tiles('basecourse',4,8,0,1.67,121,7,1,True)
tiles('stucco',6,19,0,1.16,180,9,.51)
def plants():
    R=random.Random(34167)
    for shrub in [False,True]:
        size=1536
        im=Image.new('RGBA',(size,size),(180,188,165,0));d=ImageDraw.Draw(im)
        def p(x,y):return (int(x*size),int((1-y)*size))
        if not shrub:
            for i in range(65):
                x=R.uniform(.16,.84);h=R.uniform(.28,.99);lean=(x-.5)*.29+R.uniform(-.09,.09)
                w=R.uniform(.007,.021);v=R.randint(148,252);dir=R.uniform(-.066,.066)
                def pt(j,s):
                    t=j/7
                    return p(x+lean*t**2+dir*t+s*w*(1-t**1.9),.009+h*(t+.18*math.sin(math.pi*t))*(1-1.31*abs(lean)))
                for k in range(7):
                    c=int(v*(.71+.044*k))
                    d.polygon([pt(k,-1),pt(k,1),pt(k+1,1),pt(k+1,-1)],(c,min(255,c+8),max(10,c-27),255))
                    d.line([pt(k,.21),pt(k+1,.21)],(min(255,c+26),min(255,c+31),c,255),2)
        else:
            def leaf(x,y,a,len):
                c=R.randrange(136,252);rgb=(c,min(255,c+4),c-R.randint(1,33),255)
                def pt(t,k):
                    return p(x+len*(t*math.sin(a)+k*math.cos(a)),y+len*(t*math.cos(a)-k*math.sin(a)))
                d.polygon([pt(t,k) for t,k in [(0,0),(.16,.118),(.43,.22),(.77,.173),(1,0),(.73,-.17),(.43,-.22),(.16,-.143)]],rgb)
                d.line([pt(0,0),pt(.94,.02)],(min(c+34,255),min(c+40,255),c,255),3)
            for q in range(19):
                a=R.uniform(-.62,.62);x=.5+R.uniform(-.12,.12);y=0
                for j in range(10):
                    u0=x+.066*math.sin(a);v0=y+.078*math.cos(a)
                    d.line([p(x,y),p(u0,v0)],(128,106,81,255),12-j);x,y=u0,v0
                    for s in [-1,1]:
                        r=a+R.uniform(.51,1.12)*s
                        if j>=2:
                            xx=x+.083*math.sin(r);yy=y+.075*math.cos(r)
                            d.line([p(x,y),p(xx,yy)],(155,147,108,255),5)
                            for t in [-.69,0,.69]:leaf(xx,yy,r+t,R.uniform(.06,.12))
                    a+=R.uniform(-.17,.17)
        im.resize((512,512),Image.Resampling.LANCZOS).save(out/('bush.png' if shrub else 'tuft.png'))
plants()
