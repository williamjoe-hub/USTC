// Run with node src/walls-test.mjs from web. Exercise real building meshes
// separately from the browser's canvas-based campus/water mask.
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {Vector3} from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {buildWalls} from './walls.js'

import {geometryBytes} from './geometry-test.mjs'
const output=new URL('../../output/',import.meta.url)
const bytes=readFileSync(new URL('USTC-East.glb',output))
const {scene}=await new GLTFLoader().parseAsync(
  geometryBytes(bytes),'')
const ids=JSON.parse(readFileSync(new URL('places.json',output),'utf8').replace(/^\uFEFF/,''))
  .sort((a,b)=>String(b.id).length-String(a.id).length)
const pickables=[]
scene.updateMatrixWorld(true)
scene.traverse(m=>{
  if(!m.isMesh)return
  let place
  for(let o=m;o;o=o.parent){
    if(o.name.startsWith('GEO-Tree-'))return
    if(!place&&o.name.startsWith('GEO-'))
      place=ids.find(p=>o.name.startsWith('GEO-'+p.id+'-')||o.name==='GEO-'+p.id)
  }
  if(!place)return
  m.userData.place=place
  if(!m.geometry.boundingBox)m.geometry.computeBoundingBox()
  m.userData.bounds=m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld)
  pickables.push(m)
})
assert(pickables.some(m=>m.userData.place.name==='老北门'),'Missing old north gate')
assert(pickables.some(m=>String(m.userData.place.id)==='271958257'),'Missing teaching building 2')
const barriers=JSON.parse(readFileSync(new URL('street-collision.json',output),'utf8'))
for(const [x,y,h] of JSON.parse(readFileSync(new URL('planting.json',output),'utf8')))
  barriers.push([x,y,x,y,Math.min(.31,h*.020),3.8,'tree'])
const walls=buildWalls(pickables,()=>true,undefined,barriers)
for(const [x,y,u,v,r,h,type] of barriers){
  assert(!walls.clear((x+u)/2,-(y+v)/2),'Missing collision: '+type)
}
console.log('Street and tree colliders:',barriers.length)
console.log('Collision meshes:',pickables.length)

function walk(p,dx,dz,n){
  assert(walls.clear(p.x,p.z,p.y),'Start inside wall: '+p.toArray())
  for(let i=0;i<n;i++){
    walls.move(p,dx/n,dz/n)
    assert(walls.clear(p.x,p.z,p.y),'Unresolved overlap at step '+i+': '+p.toArray())
  }
  return p
}

// Match the old north gate spawn and bearing in walk.js. Check that the
// opening allows the full distance without pushing the walker sideways.
const bearing=175.8*Math.PI/180
const start=new Vector3(-30.74,1.78,-429)
const delta=new Vector3(Math.sin(bearing),0,-Math.cos(bearing)).multiplyScalar(60)
const finish=walk(start.clone(),delta.x,delta.z,1600)
console.log('Old north gate distance (m):',finish.distanceTo(start).toFixed(3))
assert(finish.distanceTo(start.clone().add(delta))<.02,'Gate passage obstructed')

// Project area is off limits. Check approach from the north across 中直路.
const perimeter=walk(new Vector3(-131,1.78,-115),0,26,100)
assert(-perimeter.z>106 && -perimeter.z<107.2,'Construction fence or access path misaligned')
console.log('Worksite perimeter',-perimeter.z)
// The updated south screen at the entrance is ahead of the classroom wall.
// Stop at its leading edge, then test a diagonal slide along a solid facade.
const c=Math.cos(.062),s=Math.sin(.062)
function approach(du,dv,n){
  const p=new Vector3(135.86-5*c,1.78,-100.51+5*s)
  walk(p,c*du-s*dv,-s*du-c*dv,n)
  const x=p.x-135.86,y=-p.z-100.51
  return {u:x*c+y*s,v:y*c-x*s}
}
for(const steps of [400,1]){
  const {u,v}=approach(0,15,steps)
  console.log('Head-on, '+steps+' steps, local u/v (m):',u.toFixed(3),v.toFixed(3))
  assert(Math.abs(u+5)<.05&&v>4.33&&v<4.46,'Failed to stop at solid wall')
}
// Use the plain west wall of the activities centre's northern terrace.
function activity(u,v,du,dv){
  const co=Math.cos(.0603),si=Math.sin(.0603)
  const p=new Vector3(156.41+u*co-v*si,1.78,61.34-u*si-v*co)
  walk(p,co*du-si*dv,-si*du-co*dv,450)
  const x=p.x-156.41,y=-p.z+61.34
  return {u:x*co+y*si,v:y*co-x*si}
}
const slide=activity(-32,11,21,11)
console.log('Activity centre slide',slide)
assert(slide.u<-23.7&&slide.u>-24.7&&slide.v>21,'Failed to slide along the west facade')
const arcade=activity(-35,-6,19,0)
console.log('Under the west hall',arcade)
assert(arcade.u>-19.8&&arcade.u<-18.3&&Math.abs(arcade.v+6)<.05,'Cannot enter undercroft or passed through closed doors')

// Local walking coordinates match the modelling scripts, with positive v
// pointing into the entrance. Traverse each route in both directions.
function walkRoute(id,route,pass=.037,a){
  const place={...ids.find(p=>p.id===String(id))}
  if(place.origin)[place.x,place.y]=place.origin
  a??=place.azimuth*Math.PI/180
  const c=Math.cos(a),s=Math.sin(a)
  const world=([u,v,h])=>new Vector3(place.x+c*u-s*v,1.78+h,-place.y-s*u-c*v)
  const start=world(route[0]),p=start.clone()
  for(const [u,v,h] of [...route.slice(1),...route.slice(0,-1).reverse()]){
    const to=world([u,v,h])
    const dx=to.x-p.x,dz=to.z-p.z
    walk(p,dx,dz,Math.ceil(Math.hypot(dx,dz)/pass))
    const x=p.x-place.x,y=-p.z-place.y
    const result=[(x*c+y*s).toFixed(3),(y*c-x*s).toFixed(3),(p.y-1.78).toFixed(3)]
    assert(p.distanceTo(to)<.022,place.name+' expected '+[u,v,h]+', got '+result)
  }
  passed++
}
// Entrance centers and approach bearings in each mesh's local plan.
// The earth sciences entrance uses its own oblique rotation.
const stops=[
  [270334649,.07547,-1.487,-12.4,0,1.022],[270334648,.073508,0,-17.423,0,.438],
  [271958264,.06317,0,-4.989,0,.438],[1135360046,.07051,-.039,-8.24,0,.438],
  [271365631,.0839,.21,-5.869,0,.6225],[1135310338,0,-40.11,-14.24,Math.atan2(-38.32,6.6),.63],
  [1135310336,.082,26,6,1],[271959067,.097,29.8,0,1],
  [1135310341,.069,27.8,31.5,2],[1135310341,.069,-27.8,31.5,2],
  [298766164,.065,0,8.7,2],[298742273,.072,26,23,2],[285860077,-.057,15,-26,0],
  [1135310349,-.064,10,-4,1],[285860078,-.064,-6.78,-1.9,0],[290097998,.065,7,-17,1],
  [290097999,.048,14,0,1],[290098001,.044,-15,-15,0],[298766431,.053,9,-5,1],
  [686072850,.074,0,-5,0],[1135310342,.045,-10,15,2],[1135310347,.049,17,13,2],[1135310348,.008,0,-9,0]
]

let passed=0
// Normal walking at 60 fps, then sprinting at the maximum frame step.
for(const pass of [.037,.465]){
  for(const [id,a,x,y,k,h=.285] of stops){
    const angle=Number.isInteger(k)?k*Math.PI/2:k
    const at=(s,z)=>[x+Math.sin(angle)*s,y-Math.cos(angle)*s,z]
    walkRoute(id,[at(5.5,0),at(1.41,h)],pass,a)
  }
  walkRoute(265575551,[[-3.26,44.76,0],[-2.07,28.53,.61]],pass,0)
  walkRoute(265575547,[[-49.69,-26.53,0],[-38.96,-7.33,.419]],pass,0)
  walkRoute(1135310337,[[-3.18,-20,0],[-3.18,-11.3,1.28],[-3.18,-8.01,2.4]],pass,-1.4877)
  walkRoute(1135310337,[[-9.79,-18,0],[-9.79,11,0]],pass,-1.4877)
  for(const u of [-25.56,25.56])walkRoute(267624862,[[u,-12,0],[u,-3.5,2.096],[u,2.54,4.04]],pass,Math.PI/2+.06484)
  for(const x of [-5.06,5.06])walkRoute(284161541,[[x,-29,0],[x,-19.2,2.02],[x,-10,4.04]],pass,.064)
  walkRoute(284161540,[[0,-20,0],[0,-12,.7]],pass,3.2224)
  walkRoute(267646980,[[4.68,-22,0],[4.68,-14.5,.56]],pass,-1.5338)
  walkRoute(271958271,[[0,-47,0],[0,-37.36,1.84]],pass,Math.PI/2+.042)
  walkRoute(271365634,[[.31,-13,0],[.31,-4.8,.48]],pass,Math.PI+.074)
  walkRoute(271958257,[[-8.83,1,0],[-8.83,5,.211]],pass,.062)
  walkRoute(284161542,[[-29,-8.18,0],[-20.5,-8.18,1.036]],pass,.0692)
  walkRoute(1135360068,[[24,1.4,0],[19.4,1.4,.285]],pass,.074)
  walkRoute(686068242,[[3.52,-18,0],[3.52,-12.74,.49]],pass,.055)
  walkRoute(1135360053,[[3,-11,0],[3,-4.43,1.02]],pass,-1.488)
  walkRoute(267624861,[[-35,1.25,0],[-24.68,1.25,.46],[-24.68,6.81,2.5],
    [-22.86,6.81,2.5],[-22.86,1.30,4.54],[-24.68,1.30,4.54],[-24.68,6.81,6.58],
    [-22.86,6.81,6.58],[-22.86,1.3,8.62],[-23.75,1.3,8.62]],pass,.0603)
}

assert.equal(passed,82)
console.log(passed,'stair and passage round trips passed')

// Centre passage below the library's upper landing. Stepping under it must not
// snap up to the second floor. Test lateral impact against its stair parapet.
{
  const a=.064,c=Math.cos(a),s=Math.sin(a)
  const point=(x,y,h)=>new Vector3(4.99+c*x-s*y,1.78+h,-3.35-s*x-c*y)
  const lower=walk(point(0,-26,0),-s*15,-c*15,66)
  assert(lower.distanceTo(point(0,-11,0))<.01)
  const middle=point(5.06,-19.2,2.02)
  const impact=walk(middle,c*4,-s*4,28)
  const u=(impact.x-4.99)*c-(impact.z+3.35)*s
  assert(u>6.9&&u<7.4&&Math.abs(impact.y-3.8)<.01,'Missed the library parapet')
}
