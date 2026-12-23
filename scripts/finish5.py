"""Per-face material routing and metre-locked local UVs. Blender 5.2."""
from pathlib import Path
import bpy, numpy as np
from math import pi
base=Path(__file__).resolve().parents[1]/'assets/materials'
# Tile side length in metres, roughness, metallic, linear tint compensation
library={
 'plain':(1.,.75,0.,1.),
 'metal':(1.,.34,.43,1.07),
 'kiln':(2.40,.82,.0,1.14),
 'granite':(3.,.65,0.,1.14),
 'pavers':(3.60,.84,0.,1.10),
 'asphalt':(4.8,.96,0.,.84),
 'panels':(4.8,.51,.12,1.10),
 'roof':(3.2,.84,0.,1.1),
 'glass':(4.,.23,.21,1.27),
 'grass':(4.5,.94,0.,.94),
 'bark':(2.2,.91,0.,1.05),
 'render':(3.5,.79,0.,1.12),
 'bushhammer':(2.7,.89,0.,1.1),
 'ceramic':(3.,.52,.03,1.14),
 'terracotta':(2.44,.82,0.,1.15),
 'basecourse':(3.2,.79,0.,1.05),
 'stucco':(2.04,.78,0.,1.14),
 'foyer':(2.,.21,.14,.88),
 'panes':(1.,.32,.16,1.),
 'tuft':(1.,.93,0.,1.08),
 'bush':(1.,.86,0.,1.09),
 'leaves':(1.,.83,0.,1.04),
 'petals':(1.,.71,0.,1.04),
}
names=list(library);lengths=np.array([v[0] for v in library.values()],dtype='f')
cutouts=('tuft','bush','leaves','petals')
def route(obj,c):
    c=c.lower()
    if c.startswith('#cad0d'):return 'panes'
    if c=='#507b7e':return 'foyer'
    if c in ('#688838','#729145','#90a151'):return 'tuft'
    if c in ('#698a42','#466437','#67844a','#99535d','#823b48'):return 'bush'
    if c in ('#b5b3b0','#b7b5b2','#bcbab7','#aba9a6','#afada9','#b9b8b4','#aaa8a6','#c2bfbb','#d1c9bc','#d7cfc4','#c8c0b3','#d8d1c3','#afaea9','#af9a83','#9b7566','#bdb6a7','#b8aa9d','#bdafa4','#d1c4b4'):return 'bushhammer'
    if c in ('#bfb3a7','#c6bbae','#ccbead'):return 'pavers'
    if c in ('#374b57','#466677','#25404b','#2c4453','#394247','#354b52','#29464d'):return 'glass'
    if c in ('#d0ad99','#cba993','#c29981','#d9b8a2'):return 'stucco'
    if c in ('#cd7255','#a65c51','#bc705c','#d78267','#c9866e','#c76d53'):return 'terracotta'
    if c in ('#b9b2a5','#bdb5a9','#b9b2a8','#b4ac9d'):return 'bushhammer'
    if c in ('#754536','#754938','#773e36','#817263'):return 'basecourse'
    if c=='#729f4b':return 'leaves'
    r,g,b=bytes.fromhex(c[1:])
    key=obj.split('-')[1]
    if key=='works':
        if c=='#b79e7f':return 'asphalt'
        if c in ('#ebece5','#d3d6cf'):return 'panels'
        return 'plain'
    if key=='Tree' and c in ('#d7d7c8','#deded2','#c9cbb9','#4c3a2f','#5b4131','#604533'):return 'bark'
    if key=='Tree' and 'V5' in obj:
        if c in ('#74533e','#846044','#684d39'):return 'bark'
        return 'petals' if r>169 and r>g else 'leaves'
    if key in ('Land','Paths','Plinth','Deck','Ground','Street','Paving','Pave'):
        if g>r and g>b+6:return 'grass'
        if c in ('#969d9b','#8e9290','#929994','#bbc0b9'):return 'asphalt'
        if c in ('#d4ccbd','#b99882','#ddd5c4','#b4aea1','#d5cdbf','#cbc6b7','#dbcabd','#d9d0be','#d5c9b2','#d2c8b9','#d8d1c5'):return 'pavers'
        return 'plain'
    if key in ('Water','lake','Parking','Lamps','Tree','Detail','guo') or '-Door-' in obj or obj.endswith('-Boom') or '旗面' in obj:return 'plain'
    if not key.isdigit() and key not in ('plaza','pavilion','north'):return 'plain'
    if c in ('#b95e48','#539c8a') or key in ('1502386122','1502386124','1135310343','1135310344','271959064','264871515','1135310356'):return 'plain'
    if key=='1135310337' and c in ('#d6dbd9','#d1d4d1','#e3e5df','#e6e6dd'):return 'render'
    if key in ('271958257','267624863','285860077') and r>184 and abs(g-r)<10 and abs(r-b)<21:return 'ceramic'
    if (g>r+3 and g>b+5) or max(r,g,b)<38 or (r>180 and (b<67 or g<75)):return 'plain'
    if g>=r+8 and b>=r+12 and b>=g-6 and r<145:return 'glass'
    if c in ('#9f4336','#b85948','#bf7458','#b3634c','#c88163','#bb6447','#906049','#ad6048'):return 'roof'
    if key in ('1135310350','298813543','north') and r>=126 and b<r:return 'granite'
    if r>g+26 and g<166 and b<g+12 and r>124:return 'kiln'
    if max(r,g,b)-min(r,g,b)<=23 and 70<r<160:return 'metal'
    if g>146 and b>138 and r-b>11:return 'granite'
    if r>190 and abs(r-b)<28:return 'panels'
    if r>=110:return 'render'
    return 'plain'
images={}; materials={}
def load(name):
    if name not in images:
        im=bpy.data.images.load(str(base/name))
        if '-n.' in name:im.colorspace_settings.name='Non-Color'
        im.pack();im.filepath='//../assets/materials/'+name
        images[name]=im
    return images[name]
def texfile(tag):
    return ('glass' if tag=='foyer' else tag)+('.png' if tag in cutouts else '.jpg')
def surface(m,tag):
    key=m.name,tag
    if key in materials:return materials[key]
    if tag=='plain':return m
    ratio,rough,metal,gain=library[tag]
    mat=m.copy();mat.name=m.name+'-'+tag;mat['finish']=tag
    bs=mat.node_tree.nodes['Principled BSDF']
    bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
    def new(name,x,y):
        node=mat.node_tree.nodes.new(name);node.location=(x,y);return node
    link=mat.node_tree.links.new
    if tag=='foyer':bs.inputs['Alpha'].default_value=.46
    if tag!='metal':
        tex=new('ShaderNodeTexImage',-1000,280);tex.image=load(texfile(tag))
        mix=new('ShaderNodeMixRGB',-600,220);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1
        mix.inputs[1].default_value=tuple(i*gain for i in m.diffuse_color[:3])+(1.,)
        link(tex.outputs['Color'],mix.inputs[2]);link(mix.outputs[0],bs.inputs['Base Color'])
        if tag=='panes':mix.inputs[1].default_value=(1.,1.,1.,1.)
        elif tag in cutouts:
            clip=new('ShaderNodeMath',-615,-116);clip.operation='GREATER_THAN'
            clip.inputs[1].default_value=.37;link(tex.outputs['Alpha'],clip.inputs[0]);link(clip.outputs[0],bs.inputs['Alpha'])
        else:
            bump=new('ShaderNodeTexImage',-1000,-155);bump.image=load(('glass' if tag=='foyer' else tag)+'-n.jpg')
            norm=new('ShaderNodeNormalMap',-597,-153);norm.inputs['Strength'].default_value=.64
            link(bump.outputs['Color'],norm.inputs['Color']);link(norm.outputs[0],bs.inputs['Normal'])
    materials[key]=mat
    return mat

def apply(me,m,pal,indices):
    n=len(me.polygons);count=len(me.loops)
    tags=np.asarray([names.index(route(m.name,c)) for c in pal],dtype=np.int16)
    if not tags.any():return
    modes=tags[indices]
    tree='GEO-Tree-V5' in m.name
    norm=np.empty(3*n,'f');me.polygons.foreach_get('normal',norm);norm=norm.reshape(-1,3)
    area=np.empty(n,'f');me.polygons.foreach_get('area',area)
    if not tree:
        if m.name.split('-')[1] not in ('Land','Paths','Plinth','Ground','Paving','Pave'):
            # Preserve fine trim, lettering, handles and metal joints.
            modes[(area<.13)&(modes!=1)&(modes<names.index('foyer'))&(modes!=names.index('bushhammer'))]=0
            horizontal=np.abs(norm[:,2])>.96
            modes[(modes==names.index('kiln'))&horizontal]=names.index('render')
            modes[(modes==names.index('granite'))&horizontal&(area>33)]=names.index('pavers')
            modes[(modes==names.index('glass'))&horizontal]=1
    mats=list(me.materials)
    pairs,material=np.unique(indices.astype('i')*32+modes,return_inverse=True)
    me.materials.clear()
    for value in pairs:me.materials.append(surface(mats[value//32],names[value%32]))
    me.polygons.foreach_set('material_index',np.asarray(material,dtype='i').ravel())
    if not np.any(modes>1):return
    sizes=np.empty(n,'i');me.polygons.foreach_get('loop_total',sizes)
    vi=np.empty(count,'i');me.loops.foreach_get('vertex_index',vi)
    pos=np.array(m.v,dtype='f')[vi]
    # Project each plane onto its tangent along horizontal contours, with true
    # pitch on angled planes. Horizontal faces share local XY coordinates.
    tangent=np.stack([-norm[:,1],norm[:,0],np.zeros(n,'f')],axis=1)
    ln=np.linalg.norm(tangent,axis=1)
    tangent[ln<.0001]=(1,0,0)
    tangent/=np.maximum(np.linalg.norm(tangent,axis=1)[:,None],1e-6)
    up=np.cross(norm,tangent)
    scale=lengths[modes,None]
    uv=np.empty((count,2),'f')
    for i,d in enumerate([tangent,up]):
        uv[:,i]=np.einsum('ij,ij->i',np.repeat(d/scale,sizes,axis=0),pos)
    if tree or np.any(modes>=names.index('tuft')):
        mask=np.repeat(modes>=names.index('tuft'),sizes)
        assert mask.sum()%4==0
        uv[mask]=np.tile([[0,0],[1,0],[1,1],[0,1]],(int(mask.sum()//4),1))
    selected=modes==names.index('panes')
    if np.any(selected):
        assert (sizes[selected]==4).all(),m.name
        palette=list(pal)
        tile=np.array([int(palette[k][-1],16) for k in indices[selected]],'i')
        low=np.stack([tile%4,3-tile//4],axis=1)
        quad=np.array([[.016,.016],[.984,.016],[.984,.984],[.016,.984]])
        uv[np.repeat(selected,sizes)]=((low[:,None,:]+quad[None,:,:])*.25).reshape(-1,2)
    assert np.isfinite(uv).all()
    layer=me.uv_layers.new(name='Surface',do_init=False)
    layer.data.foreach_set('uv',uv.ravel());me.update()
