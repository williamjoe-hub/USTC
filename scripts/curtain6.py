"""Original window-dressing atlas. 16 upright 512px tiles, no baked lighting."""
from pathlib import Path
import math
from random import Random
import numpy as np
from PIL import Image,ImageDraw,ImageFilter

ROOT=Path(__file__).resolve().parents[1]
N=496
Y,X=np.indices((N,N),dtype='f')/(N-1)
rng=Random(620471)
noise=np.random.default_rng(620471)
def tile(k):
    # Furniture at small apparent scale. Vary usage and position between cells.
    room=Image.new('RGB',(N,N),rng.choice(['#394a53','#445057','#4a5458','#3e484d']))
    d=ImageDraw.Draw(room)
    R=rng.uniform
    def box(x,y,w,h,c):d.rectangle((x,y,x+w,y+h),c)
    if k in (0,2,4,7,10,11,14):
        x=([-65,0,315,377,119,-29,76,15,-7,268,67,342,134,0,410,101][k]+R(-9,9))
        box(x,205,138,299,'#28333a')
        for j in range(4):
            u=x+6
            while u<x+122:
                w=R(4,12);h=R(21,43)
                y=250+j*53-h
                colour=rng.choice(['#847767','#8d7865','#8a8c7d','#866250','#504b41','#426170','#717478'])
                box(u,y,w,h,colour)
                if rng.random()<.4:box(u,y+3,w,2,'#a4a493')
                u+=w+R(.5,4)
            box(x+2,250+j*53,136,6,'#626466')
    if k%3!=0:
        u=R(-80,400)
        box(u,340,168,98,'#1f2f36')
        box(u+67,435,29,19,'#22353d')
        box(u-37,452,269,25,'#4f4539')
    if k in (0,2,3,4,6,8,11,12):
        x=R(70,430)
        dark='#303e36'
        d.polygon([(x-29,439),(x+29,439),(x+23,493),(x-23,493)],'#645147')
        for j in range(17):
            xx=x+R(-76,76);yy=R(329,445);width=R(9,16)
            d.line((x,441,xx,yy),fill=dark,width=3)
            d.polygon([(xx+width,yy+7),(xx+width*1.25,yy-13),(xx+width*.22,yy-25),(xx-width*.49,yy-14),(xx-width*.21,yy+9),(xx,yy+16)],rng.choice([dark,'#394d3b','#4a5741']))
        box(x-30,438,60,6,'#786352')
    box(0,0,496,15,'#35454c')
    if k%4==0:box(R(62,89),143,246,4,'#7a8180')
    scene=np.asarray(room.filter(ImageFilter.GaussianBlur(1.86)),dtype='f')
    scene=(scene-65)*.78+65
    if 2<=k<10:
        # Side curtains, some cinched or drawn asymmetrically. Weft and folds
        # follow the sill with the curtain body widening below its gathering.
        cloth=[(151,163,158),(142,154,158),(169,159,134),(181,174,157),
           (158,166,169),(185,177,150),(145,152,157),(172,172,159)][k-2]
        lo,hi=[(.13,.06),(.04,.31),(.32,.35),(.13,.62),(.43,.13),(.51,.49),(.27,.25),(.51,.18)][k-2]
        for sign,u,b in ((1,X,lo),(-1,1-X,hi)):
            k0=R(.84,1.18)
            pinch=np.sin(np.pi*Y*.85)**3
            v=u/b*(1+pinch*(.54 if k in (2,4,8) else -.09))
            t=(v+.021*np.cos(6*Y)+.041*np.sin(13*v+4*Y+sign))*b*k0*94
            t+=.3*np.sin(2*t+10*v)+.037*Y
            edge=.023*np.sin(t)+.013*np.cos(t*1.7)
            depth=.82+.108*np.cos(t)+.055*np.cos(t*2.1+.96)+.024*np.sin(.5*t+Y)+.021*np.sin(732*u)
            depth-=.063*((Y>.935+edge*.25)|(v>.96))
            F=np.array(cloth,'f')*depth[:,:,None]
            mask=((v<1+.006*np.sin(11*Y))&(Y<.972+edge*.25))[:,:,None]
            scene=np.where(mask,F,scene)
    elif 10<=k<=13:
        height=(.331,.633,.868,.481)[k-10]
        colour=[(147,160,160),(157,165,153),(154,151,134),(132,153,161)][k-10]
        pitch=(.027,.029,.025,.03)[k-10]
        phase=(Y+.00091*np.sin(np.pi*X))%pitch/pitch
        val=.737+.146*phase
        val+=np.where(phase>.9,.17,0)
        val+=np.where((X%.341>.164)&(X%.341<.168),.081,0)
        scene=np.where(((Y<=height)&(phase>.085))[:,:,None],np.array(colour,'f')*val[:,:,None],scene)
        scene[(Y>height-.011)&(Y<height)]=(103,116,114)
        scene[(X>.955)&(X<.959)&(Y<.791)]=(161,163,154)
    elif k in (14,15):
        height=(.428,.817)[k-14]
        sheet=(.97+.01*np.sin(X*791)+.019*np.sin(Y*572))[:,:,None]
        scene=np.where((Y<=height)[:,:,None],np.array([140,145,139],'f')*sheet,scene)
        scene[(Y>height-.012)&(Y<height)]=(95,99,95)
    # Blue-grey glazing, visible through the pane or in front of the fabric.
    hue=np.array([[80,132,165],[81,135,170],[105,150,175],[57,99,129]][k%4],'f')
    strength=.34+.128*np.cos(Y*np.pi)+.034*np.sin(X*6)
    scene=scene*(1-strength[:,:,None])+hue*strength[:,:,None]
    scene+=noise.normal(0,1.48,(N,N,1))
    return np.pad(scene.clip(0,255).astype('uint8'),((8,8),(8,8),(0,0)),mode='edge')

if __name__=='__main__':
    canvas=Image.new('RGB',(2048,2048))
    for i in range(16):
        canvas.paste(Image.fromarray(tile(i)),((i%4)*512,(i//4)*512))
    canvas.save(ROOT/'assets/materials/panes.jpg',quality=95,subsampling=0)
