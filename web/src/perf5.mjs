// Measure the in-browser animation callbacks while the walk key is held.
// Excludes page load and shader preparation. This is not a GPU timer.
import {chromium} from 'playwright'
import assert from 'node:assert/strict'
const browser=await chromium.launch({args:process.platform==='win32'?['--use-angle=d3d11']:[]})
try{
 const page=await browser.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1})
 page.setDefaultTimeout(60000)
 for (const [name,path] of [['老北门','index.html?view=walk'],['少年班学院','少年班学院步行.html'],['东活折梯','东活折梯步行.html']]){
  await page.goto(new URL('../'+path,import.meta.url).href)
  await page.waitForSelector('#loading',{state:'detached'})
  await page.locator('#marker').waitFor({state:'visible'})
  await page.keyboard.down('w')
  const info=await page.evaluate(async()=>{
   const gl=document.querySelector('#world').getContext('webgl2')
   const renderer=gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)
   const next=()=>new Promise(res=>requestAnimationFrame(res))
   let t=await next(),end=t+900
   while(t<end)t=await next()
   const start=t,intervals=[]
   let left=document.querySelector('#marker').style.left,top=document.querySelector('#marker').style.top
   while(t-start<3000){
    const n=await next()
    intervals.push(n-t);t=n
   }
   const moving=left!==document.querySelector('#marker').style.left||top!==document.querySelector('#marker').style.top
   const meanHz=1000*intervals.length/(t-start)
   const p95=intervals.sort((x,y)=>x-y)[Math.floor(intervals.length*.95)]
   return {renderer,moving,meanHz:+meanHz.toFixed(1),p95ms:+p95.toFixed(1)}
  })
  await page.keyboard.up('w')
  console.log(name,info)
  assert(info.moving)
 }
}finally{await browser.close()}
