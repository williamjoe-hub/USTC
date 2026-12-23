// Browser traversal through public key bindings and the real floor and water masks.
// Advance the same fixed paths with a deterministic clock at low/high frame rate.
import {chromium} from 'playwright'
import {build} from 'esbuild'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {gzipSync} from 'node:zlib'
import {planData} from './paths.mjs'

process.chdir(fileURLToPath(new URL('..',import.meta.url)))
const body=readFileSync('index.html','utf8').replace(/<script[^>]*><\/script>|<link[^>]*>/g,'')
const binary=readFileSync('../output/USTC-East.glb')
const boot=await build({write:false,bundle:true,stdin:{resolveDir:process.cwd(),contents:`
import {readCampus,prepare} from './src/scene.js'
import {walker} from './src/walk.js'
import {createGates} from './src/gate.js'
window.run=async function(data,names){
 const canvas=document.querySelector('#world')
 const stage=prepare(canvas,await readCampus(data),data.places)
 const walking=walker(canvas,stage,()=>{},data.plan)
 const {camera}=stage
 const gate=createGates(stage)
 const results=[]
 const key=(code,d)=>window.dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code}))
 for(const [name,min] of names){
   const place=data.places.find(p=>p.name===name)
   for(const fps of [15,60]){
     walking.enter(place)
     const origin=camera.position.clone(),y=origin.y
     function advance(n){
       for(let i=0;i<Math.ceil(n*fps);i++){
         walking.update(1/fps)
         gate(1/fps,'walk',place)
       }
     }
     key('ShiftLeft',fps===15)
     key('KeyW',true)
     advance(fps===15?8:21)
     key('KeyW',false)
     advance(1)
     const rise=camera.position.y-y
     const distance=Math.hypot(origin.x-camera.position.x,origin.z-camera.position.z)
     key('KeyS',true)
     advance(distance/(fps===15?6.2:2.25))
     key('KeyS',false)
     key('ShiftLeft',false)
     advance(1)
     const back=camera.position.y-y
     walking.exit()
     results.push({name,min,fps,rise,back})
   }
 }
 const east=data.places.find(p=>p.name==='东区活动中心')
 for(const hz of [15,60]){
   walking.enter(east,'stairs')
   const step=(letter,seconds)=>{
     key('Key'+letter,true)
     for(let j=0;j<Math.round(seconds*hz);j++)walking.update(1/hz)
     key('Key'+letter,false)
     for(let j=0;j<hz;j++)walking.update(1/hz)
   }
   const start=camera.position.y
   const height=[]
   for(const cmd of ['W','D','S','A','W','D','S','W','A','S','D','W','A','S']){
     step(cmd,(cmd==='A'||cmd==='D'?1.82:height.length===0||height.length===13?7.23:5.45)/2.25)
     height.push(+(camera.position.y-1.78).toFixed(3))
   }
   if(Math.abs(start-2.24)>.015||Math.abs(height[6]-8.62)>.02||Math.abs(height.at(-1)-.46)>.02)
     throw new Error('Switchback '+hz+' fps: '+JSON.stringify(height))
   walking.exit()
 }
 return results
}
`}})
const browser=await chromium.launch({args:process.argv.includes('--gpu') && process.platform==='win32'?['--use-angle=d3d11']:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
try{
  const page=await browser.newPage({viewport:{width:780,height:510}})
  await page.setContent(body)
  await page.addScriptTag({content:boot.outputFiles[0].text})
  const data={model:gzipSync(binary).toString('base64'),plan:planData(),
    places:JSON.parse(readFileSync('../output/places.json','utf8'))}
  const names=[['东区图书馆',4.04],['东区活动中心',.46],['东区学生食堂',1.036],
    ['第一教学楼',.61],['第二教学楼',.21],['第五教学楼',.419],['老图书馆',.70],
    ['东区大礼堂',1.84],['校史馆',.48],['水上报告厅',.56],['田径场看台',4.04],
    ['人文与社会科学学院',.285],['少年班学院',2.4]]
  const results=await page.evaluate(({data,names})=>window.run(data,names),{data,names})
  const errors=results.filter(p=>Math.abs(p.rise-p.min)>.025||Math.abs(p.back)>.04)
  console.log(results.map(p=>p.name+' '+p.fps+' '+p.rise.toFixed(3)+' → '+p.back.toFixed(3)).join('\n'))
  assert.deepEqual(errors,[])
}finally{await browser.close()}
