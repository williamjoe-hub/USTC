// Render the actual glTF animation offscreen from two fixed exterior cameras.
import {chromium} from 'playwright'
import {build} from 'esbuild'
import {readFileSync,mkdirSync,writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {execFileSync} from 'node:child_process'
import assert from 'node:assert/strict'
process.chdir(fileURLToPath(new URL('..',import.meta.url)))
const dir='../work/campus-frames'
mkdirSync(dir,{recursive:true})
const module=await build({bundle:true,write:false,stdin:{resolveDir:process.cwd(),contents:`
 import * as T from 'three'
 import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
 import {prepare} from './src/scene.js'
 window.load=async ()=>{
   const b=Uint8Array.fromBase64(campusData.model)
   const glb=await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
   const {scene:campus,animations}=await new GLTFLoader().parseAsync(glb,'')
   const canvas=document.querySelector('canvas')
   const {scene,camera,renderer,detail}=prepare(canvas,campus,campusData.places)
   const mixer=new T.AnimationMixer(scene)
   mixer.clipAction(animations[0]).play()
   scene.background=new T.Color(0xd4e5f0)
   scene.fog.near=95;scene.fog.far=228
   camera.near=.12;camera.far=265
   return window.frame=(which,s)=>{
     if(which===0){
       camera.fov=32
       camera.position.set(-229.6,2.54,-128)
       camera.lookAt(-213.6,1.72,-126.9)
     }else{
       camera.fov=32
       camera.position.set(78.8,4.31,-516.84)
       camera.lookAt(76.37,2.14,-497.48)
     }
     camera.updateProjectionMatrix()
     mixer.setTime(s)
     detail("focus");renderer.render(scene,camera)
     return canvas.toDataURL('image/jpeg',.96).split(',')[1]
   }
 }
`}})
const browser=await chromium.launch({args:process.argv.includes('--gpu') && process.platform==='win32'?['--use-angle=d3d11']:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
try{
 const page=await browser.newPage({viewport:{width:1152,height:648}})
 const errors=[]
 page.on('pageerror',e=>errors.push(String(e)))
 page.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 await page.setContent('<canvas></canvas>')
 await page.addScriptTag({content:readFileSync('campus.js','utf8')})
 await page.addScriptTag({content:module.outputFiles[0].text})
 await page.evaluate(async()=>{await window.load()})
 let index=0
 for(const gate of [0,1]){
   const frames=gate?144:240
   for(let i=0;i<frames;i++){
     // Omit four seconds of the fully open dwell for the shorter arm.
     const t=i/24+(gate&&i>=72?4:0)
     const file=dir+'/'+String(index++).padStart(4,'0')+'.jpg'
     const sample=gate?[0,32,66,125,143]:[0,48,89,192,239]
     if(process.argv.includes('--quick')&&!sample.includes(i))continue
     const jpeg=await page.evaluate(([gate,t])=>window.frame(gate,t),[gate,t])
     writeFileSync(file,Buffer.from(jpeg,'base64'))
     if(i%48===0)console.log(file)
   }
 }
 assert.deepEqual(errors,[])
}finally{await browser.close()}
if(!process.argv.includes('--quick'))execFileSync('ffmpeg',['-v','error','-y','-framerate','24','-i',dir+'/%04d.jpg','-frames:v','384','-an','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','../output/gates.mp4'])
