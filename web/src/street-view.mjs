// Repeatable ground-level views. Same GPU, perspective, meshes, renderer and materials as walk mode.
import {chromium} from 'playwright'
import {build} from 'esbuild'
import fs from 'node:fs'
import {fileURLToPath} from 'node:url'
process.chdir(fileURLToPath(new URL('..',import.meta.url)))
const group=process.argv[2]||'v6'
if(!/^[a-z0-9_-]+$/i.test(group))throw Error(group)
const dest='../work/'+group
fs.mkdirSync(dest,{recursive:true})
const wide=process.argv.includes('--hd')
const poses={
  coffeedoor:[-54.17,151.30,344,2],
  north:[-30.74,429,175.8,3],cherry:[-26.4,386,175.8,0], grove:[-26.15,363,192,2],
  lake:[-21.4,317,64,0],first:[-17.4,265,175.7,9],east:[18,138,94,0],
  sgy:[68.6,105.3,85.24,12],landing:[78.9,106.25,85.24,19,1.3],
  avenue:[69.9,130,164,2],school:[72,95,60,6],second:[127.98,84.99,356.45,17],
  bikes:[100.42,43.92,59.83,-7],food:[104.11,-.26,86.04,10],center:[107.42,-63.05,86.55,12],
  plaza:[122,-62,70,9],library:[13.25,-46.57,356.33,9],west:[-199,127,269,2],
  physics:[144.31,411.36,29.21,11],block:[-60,-57,255,8],cafe:[-40.5,151.4,311,3],
  lab:[90.54,-285.79,356.84,8],hall:[-44.5,-306.1,267.6,10],walk:[101,21,186,0],
  lost:[-114,-29,160,2], gate:[84,466,192,0],lobby:[135.3,-69.45,86.55,7,.46],
  book:[8.1,-24,8,14],stairs:[131.83,-62.8,4,16,.46]
}
const src=await build({bundle:true,write:false,stdin:{resolveDir:process.cwd(),contents:`
import * as T from 'three'
import {readCampus,prepare} from './src/scene.js'
async function start(){
const canvas=document.querySelector('canvas')
const {scene,camera,renderer,detail}=prepare(canvas,await readCampus(campusData),campusData.places)
camera.near=.055;camera.far=760;camera.fov=62;camera.updateProjectionMatrix()
scene.fog.near=120;scene.fog.far=368
function draw(p){
 const [x,y,a,h,r=0]=p
 camera.position.set(x,1.78+r,-y)
 camera.rotation.set(h*Math.PI/180,-a*Math.PI/180,0,'YXZ')
 detail('walk');renderer.render(scene,camera)
}
draw([-30.74,429,175,0])
window.pose=p=>{draw(p);return [canvas.toDataURL('image/jpeg',.96).split(',')[1],renderer.info.render.triangles,renderer.info.render.calls]}
}
window.go=start`}})
const browser=await chromium.launch({args:process.platform==='win32'?['--use-angle=d3d11']:[]})
try{
 const page=await browser.newPage({viewport:wide?{width:1920,height:1080}:{width:1024,height:576}})
 page.on('pageerror',e=>console.log(e.message))
 await page.setContent('<canvas style="background:linear-gradient(#84bce9,#e7f1f5 56%)"></canvas><style>body{margin:0}</style>')
 await page.addScriptTag({content:fs.readFileSync(process.argv.includes('--prior')?'../work/previous6.js':'campus.js','utf8')})
 await page.addScriptTag({content:src.outputFiles[0].text})
 await page.evaluate(()=>window.go())
 const keys=process.argv.slice(3).filter(k=>k in poses)
 for(const k of keys.length?keys:Object.keys(poses)){
  const [b,t,n]=await page.evaluate(p=>window.pose(p),poses[k])
  await page.screenshot({path:dest+'/'+k+'.jpg',quality:94})
  console.log(k,t,n)
 }
}finally{await browser.close()}
