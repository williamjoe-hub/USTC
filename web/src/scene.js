import * as T from "three"
import {forest} from './forest.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'

// A single gzipped data script avoids fetch() restrictions for file: URLs.
export async function readCampus(data) {
  const bytes = data.model instanceof Uint8Array ? data.model : Uint8Array.fromBase64 ? Uint8Array.fromBase64(data.model) :
    Uint8Array.from(atob(data.model),c=>c.charCodeAt(0))
  delete data.model
  const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))
  const glb=await new Response(stream).arrayBuffer()
  const {scene}=await new GLTFLoader().parseAsync(glb,'')
  return scene
}

export function prepare(canvas,campus,places) {
  const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'high-performance'})
  const scene=new T.Scene(), camera=new T.PerspectiveCamera(40,1,1,6400)
  renderer.shadowMap.enabled=true
  renderer.shadowMap.type=T.PCFSoftShadowMap
  renderer.shadowMap.autoUpdate=false
  const width=()=>Math.min(devicePixelRatio,innerWidth<750?1.6:1.35)
  const resize=()=>{
    camera.aspect=innerWidth/innerHeight
    camera.updateProjectionMatrix()
    renderer.setPixelRatio(width())
    renderer.setSize(innerWidth,innerHeight,false)
  }
  resize()
  const bounds=new T.Box3().setFromObject(campus)
  const center=bounds.getCenter(new T.Vector3());center.y=0
  const size=bounds.getSize(new T.Vector3())
  const span=Math.max(size.x,size.z)
  const floor=new T.Mesh(new T.PlaneGeometry(span*4,span*4),new T.ShaderMaterial({
    uniforms:{range:{value:span}},
    vertexShader:`varying vec3 world;
    void main(){world=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(world,1.);}`,
    fragmentShader:`varying vec3 world; uniform float range;
    void main(){
      vec2 coord=world.xz/50.;
      vec2 line=abs(fract(coord-.5)-.5)/fwidth(coord);
      float grid=1.-min(min(line.x,line.y),1.);
      float fade=1.-smoothstep(.42,1.16,length(world.xz)/range);
      gl_FragColor=vec4(.25,.44,.56,fade*(grid*.11+.035));
    }`,
    transparent:true,depthWrite:false
  }))
  floor.rotation.x=-Math.PI/2;floor.position.y=bounds.min.y-.3;scene.add(floor)
  const base=new T.Mesh(floor.geometry,new T.ShadowMaterial({color:0x26384d,opacity:.24}))
  base.rotation.x=floor.rotation.x;base.position.y=floor.position.y;base.receiveShadow=true;scene.add(base)
  const hemi=new T.HemisphereLight(0xe7f3ff,0xf6e5d2,2)
  const sun=new T.DirectionalLight(0xfff1d5,2.6)
  const fill=new T.DirectionalLight(0xd2e7ff,.54);fill.position.set(3,1,-4)
  scene.add(sun,hemi,fill,sun.target)
  sun.castShadow=true
  const mapSize=Math.min(renderer.capabilities.maxTextureSize,matchMedia('(pointer: coarse)').matches?2048:4096)
  sun.shadow.mapSize.set(mapSize,mapSize)
  const r=.68*span
  Object.assign(sun.shadow.camera,{left:-r,right:r,top:r,bottom:-r,near:10,far:span*3.2})
  sun.shadow.camera.updateProjectionMatrix()
  sun.shadow.bias=-.000055;sun.shadow.normalBias=.12
  sun.target.position.copy(center)
  function light(dusk) {
    document.body.classList.toggle('dusk',dusk)
    sun.position.set(dusk?-1.3:-.75,dusk?.54:1.3,.65).multiplyScalar(span).add(center)
    sun.color.set(dusk?0xffb469:0xffefd5);sun.intensity=dusk?3.1:2.4
    hemi.color.set(dusk?0xc1d4ff:0xf0f6ff); hemi.intensity=dusk?1.5:1.87
    fill.intensity=dusk?.25:.43
    scene.fog=new T.Fog(dusk?0xf1d1c3:0xe0edf3,span*2.4,span*4.2)
    renderer.shadowMap.needsUpdate=true
  }
  light(false)
  const pickables=[],trees=new T.Group(),solids=new T.Group()
  const ids=places.slice().sort((a,b)=>String(b.id).length-String(a.id).length)
  const packets=new Map(),species=[],fine=[]
  let count=0
  campus.updateMatrixWorld(true)
  campus.traverse(m=>{
    if(m.userData.treeSpecies){species.push(m);return}
    if(!m.isMesh||m.parent?.userData.treeSpecies)return
    let place=null,tree=false
    for(let o=m;o;o=o.parent) {
      if(o.name.startsWith('GEO-Tree-'))tree=true
      if(!place&&o.name.startsWith('GEO-')) place=ids.find(p=>o.name.startsWith('GEO-'+p.id+'-')||o.name==='GEO-'+p.id)
    }
    const tile=m.userData.detail_tile?m.userData:(m.parent?.userData.detail_tile?m.parent.userData:null)
    if(tile){
      m.userData.detail_tile=tile.detail_tile
      m.userData.visibility_m=tile.visibility_m
      m.geometry.computeBoundingSphere()
      fine.push({mesh:m,ball:m.geometry.boundingSphere.clone().applyMatrix4(m.matrixWorld)})
    }
    if(place&&!tree){pickables.push(m);m.userData.place=place}
    m.castShadow=!m.name.startsWith("GEO-Land-") && !m.userData.gateMover && !m.userData.northBoom && !m.userData.banner && !m.name.startsWith("GEO-Water-")
    m.receiveShadow=true
    m.material.shadowSide=T.BackSide
    const g=m.geometry
    if(m.material.map)m.material.map.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy())
    if(m.material.transparent)m.material.depthWrite=false
    if(!g.attributes.normal){g.computeVertexNormals();m.material.flatShading=true}
    const sector=[Math.floor(m.matrixWorld.elements[12]/132),Math.floor(m.matrixWorld.elements[14]/132)]
    const solo=m.userData.gateMover||m.userData.northBoom||m.userData.banner||m.userData.detail_tile||m.name.startsWith('GEO-Water-')
    const key=[solo?m.uuid:sector,tree,m.castShadow,m.material.uuid,!!g.index,Object.keys(g.attributes).join(','),m.isInstancedMesh||m.isSkinnedMesh?m.uuid:''].join('|')
    if(!packets.has(key)) packets.set(key,{tree,parts:[]})
    packets.get(key).parts.push(m)
    count++
  })
  // Flatten material batches only for drawing. The source meshes keep their exact
  // world transforms so the raycaster can still identify each individual building.
  for(const {tree,parts} of packets.values()){
    const group=tree?trees:solids
    if(count>470 && parts.length>2 && !parts.some(m=>m.userData.gateMover || m.userData.northBoom || m.userData.banner || m.name.startsWith("GEO-Water-"))){
      const geom=mergeGeometries(parts.map(m=>m.geometry.clone().applyMatrix4(m.matrixWorld)))
      if(geom){
        const mesh=new T.Mesh(geom,parts[0].material)
        mesh.receiveShadow=true;mesh.castShadow=parts[0].castShadow;group.add(mesh)
        continue
      }
    }
    for(const m of parts)group.attach(m)
  }
  const updateTrees=forest(trees,species)
  function detail(mode){
    updateTrees(camera,mode,renderer.shadowMap.needsUpdate)
    for(const {mesh,ball} of fine)mesh.visible=ball.distanceToPoint(camera.position)<(mesh.userData.visibility_m||165)
  }
  scene.add(trees,solids)
  scene.updateMatrixWorld(true)
  for(const m of pickables) {
    if(!m.geometry.boundingBox)m.geometry.computeBoundingBox()
    m.userData.bounds=m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld)
  }
  const ray=new T.Raycaster(),hits=[]
  function pick(x,y){
    ray.setFromCamera({x:x/innerWidth*2-1,y:1-y/innerHeight*2},camera)
    hits.length=0
    for(const m of pickables) if(ray.ray.intersectsBox(m.userData.bounds)) m.raycast(ray,hits)
    if(!hits.length)return
    return hits.reduce((a,b)=>a.distance<b.distance?a:b).object.userData.place
  }
  return {scene,camera,renderer,resize,bounds,center,size,span,light,trees,pick,pickables,detail}
}



