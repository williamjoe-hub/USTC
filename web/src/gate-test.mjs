// Exercise the real GLB positions, animated poses and the combined walking index.
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {AnimationMixer,Vector3} from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {createGates,gateClear} from './gate.js'
import {buildWalls} from './walls.js'
import {geometryBytes} from './geometry-test.mjs'
import {planData} from './paths.mjs'
import {fileURLToPath} from 'node:url'

process.chdir(fileURLToPath(new URL('..',import.meta.url)))
const bytes=readFileSync('../output/USTC-East.glb')
const {scene,animations}=await new GLTFLoader().parseAsync(
  geometryBytes(bytes),'')
const pickables=[]
scene.updateMatrixWorld(true)
scene.traverse(m=>{
  if(!m.isMesh||!/^GEO-(298813543|1135310350|north)-/.test(m.name+' '+m.parent.name)&&!/^GEO-(298813543|1135310350|north)-/.test(m.parent.name))return
  if(!m.geometry.boundingBox)m.geometry.computeBoundingBox()
  m.userData.bounds=m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld)
  pickables.push(m)
})
const motors=pickables.filter(m=>m.userData.gateMover)
const head=motors.find(m=>m.userData.gateMover==='Motor')
assert.equal(motors.length,52)
assert.equal(animations.length,1)
const mixer=new AnimationMixer(scene)
mixer.clipAction(animations[0]).play()
const frames=[0,2,3.5,6.5,8,9.5]
const samples=frames.map(t=>{
  mixer.setTime(t)
  return motors.map(m=>[m.position.clone(),m.quaternion.clone()])
})
mixer.stopAllAction()
const camera={position:new Vector3(-199,1.78,-127)}
const pos=camera.position
const update=createGates({pickables,camera})
const ground=planData().ground
function allowed(x,z){
  let inside=false
  for(let i=0,j=ground.length-1;i<ground.length;j=i++){
    const [a,b]=ground[i],[c,d]=ground[j]
    if((b>-z)!==(d>-z)&&x<a+(c-a)*(-z-b)/(d-b))inside=!inside
  }
  return inside
}
const walls=buildWalls(pickables,allowed,gateClear)
function run(n,dx=0,dz=0,hz=60){
  for(let i=0;i<n;i++){
    walls.move(pos,dx/hz,dz/hz)
    update(1/hz,'walk')
    assert(walls.clear(pos.x,pos.z),'Walker intersects gate or building '+pos.toArray())
  }
}
function compare(j){
  for(const [k,m] of motors.entries()){
    const [p,q]=samples[j][k]
    assert(m.position.distanceTo(p)<.001,'Location '+j+' '+m.name)
    assert(1-Math.abs(m.quaternion.dot(q))<.000001,'Rotation '+j+' '+m.name)
  }
}
compare(0)
assert(!gateClear(-212.57,-127),'Closed gate must stop the walker')
walls.move(pos,-18,0)
assert(pos.x>-212,'Closed gate tunnelled through')
run(90)
compare(1)
run(90)
compare(2)
run(1000)
compare(3)
assert(gateClear(-212.57,-127),'Opening not clear')
run(35,-2.1)
assert(pos.x<-212.7&&pos.x>-214,'Did not enter opening')
run(600)
compare(3)
run(168,2.25)
pos.x=-199
run(40)
for(let i=0;i<90;i++)update(1/60,'walk')
compare(4)
run(96)
compare(5)
for(const hz of [15,24,60,120]){
  pos.set(-199,1.78,-127)
  const speed=hz===15?1.45:hz===24?7.2:2.25
  run(Math.ceil(22*hz/speed+hz*3),-speed,-.017*speed,hz)
  assert(pos.x<-217.5,'Did not get through gate '+pos.toArray())
  run(6*hz,0,0,hz)
  compare(5)
  run(Math.ceil(22*hz/speed+hz*3),speed,.017*speed,hz)
  assert(pos.x>-204,'Did not get back inside '+pos.toArray())
  run(6*hz,0,0,hz)
  compare(5)
}
let ticks=0
while(update(1/60,'focus',{id:'298813543'})&&ticks++<720){}
assert(ticks>500&&ticks<600,'Focus animation did not settle')
compare(5)
const arm=pickables.find(m=>m.userData.northBoom)
assert(arm)
for(const hz of [15,24,60,120]){
  pos.set(80.9,1.78,-477)
  run(5*hz,0,0,hz)
  assert(!gateClear(80.9,-497.58))
  walls.move(pos,0,-26)
  assert(pos.z>-497.35)
  run(2*hz,0,0,hz)
  const tip=new Vector3(4.56,0,0).applyMatrix4(arm.matrixWorld)
  assert(tip.y>5.7)
  run(hz,0,-.69,hz)
  run(6*hz,0,0,hz)
  assert(gateClear(80.9,-497.58))
  run(3*hz,0,-2.25,hz)
  console.log('North gate at',hz,'fps',pos.toArray())
  assert(pos.z< -498.45)
  run(6*hz,0,3.8,hz)
  assert(pos.z> -486)
  run(3*hz,0,0,hz)
  assert(!gateClear(80.9,-497.58))
}
console.log('North gate, closed, raised, occupied and returned: OK')
console.log('52 animated west gate parts, portable clip, idle, anti-crush, walk out and back at 15/24/60/120 fps, focus: OK')
