// Trace both curved lake crossings on the actual browser's map stencil and GLB.
import assert from 'node:assert/strict'
import {chromium} from 'playwright'
import {build} from 'esbuild'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
process.chdir(fileURLToPath(new URL('..',import.meta.url)))
const browser=await chromium.launch({args:process.argv.includes('--gpu') && process.platform==='win32'?['--use-angle=d3d11']:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
try {
 const page=await browser.newPage()
 await page.setContent('<div id="locator"><canvas id="plan-base" width="342" height="450"></canvas><div id="marker"></div></div>')
 const engine=await build({write:false,bundle:true,stdin:{resolveDir:process.cwd(),contents:`
 import * as T from 'three'
 import {readCampus} from './src/scene.js'
 import {locator} from './src/locator.js'
 import {buildWalls,eye} from './src/walls.js'
 window.traverse=async paths=>{
   const group=await readCampus(window.campusData)
   group.updateMatrixWorld(true)
   const map=locator(campusData.plan)
   const parts=[]
   group.traverse(m=>{ if(m.isMesh && [m,m.parent].some(n=>/^GEO-(lake|pavilion)-/.test(n.name)))parts.push(m) })
   if(!parts.length)throw new Error('Missing bridge meshes')
   for(const p of parts)p.userData.bounds=new T.Box3().setFromObject(p)
   const walls=buildWalls(parts,map.permitted)
   for(const path of paths){
     const start=path[0],p=new T.Vector3(start[0],eye,-start[1])
     for(const [x,y,h=.47] of [...path,...path.toReversed()]){
       walls.move(p,x-p.x,-y-p.z)
       if(Math.abs(p.y-eye-h)>.014||Math.hypot(p.x-x,p.z+y)>.07)
         return {expected:[x,y,h],actual:[p.x,-p.z,p.y-eye]}
     }
   }
   return true
 }
 `}})
 await page.addScriptTag({content:readFileSync('campus.js','utf8')})
 await page.addScriptTag({content:engine.outputFiles[0].text})
 const ways=new Map(JSON.parse(readFileSync('../references/ways.json','utf8')).map(i=>[String(i.id),i.q]))
 const a=ways.get('306372996'),b=ways.get('306372998'),c=ways.get('290098999')
 const paths=[
  [[2.1,350.45,0],...a,[19.86,340.19],[19.86,336.15,.56],[23.73,338.45],...b.toReversed(),[47.4,343.15,0]],
  [[-36.27,306.11,0],...c,[-60.10,275.94,0]],
  [[-36.27,306.11,0],...c.slice(0,5),[-64.55,300.23]]
 ]
 const result=await page.evaluate(paths=>window.traverse(paths),paths)
 assert.equal(result,true,JSON.stringify(result))
 console.log('Both bridge approaches, through the pavilion, and west branch: round trips passed')
}finally{await browser.close()}
