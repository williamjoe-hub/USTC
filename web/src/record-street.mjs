// Capture fixed-step first-person runs. Keyboard, gate logic, collision and floor tracking are the live viewer's.
import {chromium} from 'playwright'
import {build} from 'esbuild'
import {readFileSync,mkdirSync,writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {execFileSync} from 'node:child_process'
import assert from 'node:assert/strict'
process.chdir(fileURLToPath(new URL('..',import.meta.url)))
const dst='../work/walk6film'
mkdirSync(dst,{recursive:true})
const boot=await build({write:false,bundle:true,stdin:{resolveDir:process.cwd(),contents:`
import {prepare,readCampus} from './src/scene.js'
import {walker} from './src/walk.js'
import {createGates} from './src/gate.js'
import {createBreeze} from './src/breeze.js'
window.go=async()=>{
 const el=document.querySelector('#world')
 const stage=prepare(el,await readCampus(campusData),campusData.places)
 const {camera,renderer,scene,detail}=stage
 // This test sends keyboard events only. Avoid a pointerlockchange after each cut.
 el.requestPointerLock=undefined
 const walking=walker(el,stage,()=>{},campusData.plan),gates=createGates(stage),breeze=createBreeze(stage,false)
 const surface=document.createElement('canvas')
 surface.width=el.width;surface.height=el.height
 const ctx=surface.getContext('2d')
 const sky=ctx.createLinearGradient(0,0,0,el.height)
 sky.addColorStop(0,'#87bce9');sky.addColorStop(.45,'#d4ecf6');sky.addColorStop(.60,'#dbe6de')
 detail('focus');renderer.render(scene,camera)
 scene.fog.near=120;scene.fog.far=368
 let place,orig
 const key=(code,down)=>dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code}))
 window.spawn=([id,at])=>{
    if(place)walking.exit()
    place=campusData.places.find(p=>String(p.id)===id)
    walking.enter(place,at);orig=camera.position.clone()
    key('Digit2',true);key('Digit2',false);key('KeyW',true)
    return [place.name,...orig]
 }
 window.check=([id,at,s])=>{
    for(let k=0;k<(s*24-10)*3;k++) {walking.update(1/72);gates(1/72,'walk',place)}
    key('KeyW',false)
    return [camera.position.distanceTo(orig),...camera.position]
 }
 window.step=stop=>{
    if(stop)key('KeyW',false)
    for(let k=0;k<3;k++){
      walking.update(1/72);gates(1/72,'walk',place);breeze(1/72,()=>{})
    }
    detail('walk');renderer.render(scene,camera)
    ctx.fillStyle=sky;ctx.fillRect(0,0,el.width,el.height);ctx.drawImage(el,0,0)
    return [camera.position.distanceTo(orig),surface.toDataURL('image/jpeg',.957).split(',')[1]]
 }
}`}})
const browser=await chromium.launch({args:process.platform==='win32'?['--use-angle=d3d11']:[]})
let index=0
try{
 const page=await browser.newPage({viewport:{width:1440,height:810}})
 await page.setContent(readFileSync('index.html','utf8').replace(/<script[^>]*><\/script>|<link[^>]*>/g,''))
 await page.addScriptTag({content:readFileSync('campus.js','utf8')})
 await page.addScriptTag({content:boot.outputFiles[0].text})
 await page.evaluate(()=>window.go())
 for(const clip of [['1135310350',null,5],['cherry',null,5],['265575551',null,4],['1135310337','avenue',6],['1135310337',null,6],['268207470','coffee',3],['267624861','foyer',4],['284161541','books',2]]){
   console.log('Start',await page.evaluate(c=>window.spawn(c),clip))
   if(process.argv.includes('--check')){console.log('check',await page.evaluate(c=>window.check(c),clip));continue}
   let dist=0
   for(let k=0;k<24*clip[2];k++){
     const [d,b]=await page.evaluate(t=>window.step(t),k===24*clip[2]-10)
     writeFileSync(dst+'/'+String(index++).padStart(4,'0')+'.jpg',Buffer.from(b,'base64'))
     dist=d
   }
   console.log('Travel',dist.toFixed(2))
   assert(dist>1.35)
 }
}finally{await browser.close()}
if(index)execFileSync('ffmpeg',['-v','error','-y','-framerate','24','-i',dst+'/%04d.jpg','-frames:v',String(index),'-an','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','../output/第一人称步行.mp4'])
