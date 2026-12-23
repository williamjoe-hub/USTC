import { chromium } from 'playwright'
import assert from 'node:assert/strict'
import {existsSync,mkdirSync} from 'node:fs'
const browser=await chromium.launch()
const out=new URL('../.test/',import.meta.url)
mkdirSync(out,{recursive:true})
try{
 const page=await browser.newPage({viewport:{width:1360,height:835}})
 const errs=[]
 page.on('pageerror',err=>errs.push(err.message))
 const gallery=new URL('../../output/步行对照.html',import.meta.url)
 await page.goto(gallery.href)
 const items=page.locator('#rail button')
 assert.equal(await items.count(),18)
 const shot=async tag=>{
  await page.evaluate(()=>Promise.all([...document.images].map(el=>el.decode())))
  await page.screenshot({path:new URL('gallery-'+tag+'.png',out).pathname.slice(process.platform==='win32'?1:0)})
  assert(await page.evaluate(()=>document.body.scrollWidth<=innerWidth))
 }
 await shot('desktop')
 await page.keyboard.press('ArrowRight')
 assert.equal(await page.locator('h2').innerText(),'樱花大道')
 await page.locator('#split').focus()
 await page.keyboard.press('End')
 assert.equal(await page.locator('#split').inputValue(),'100')
 await page.keyboard.press('Home')
 assert.equal(await page.locator('#split').inputValue(),'0')
 await page.locator('#split').fill('43')
 for(let i=0;i<18;i++){
    await items.nth(i).click()
    assert.equal(await items.nth(i).innerText(),await page.locator('h2').innerText())
    assert(await page.evaluate(async()=>{
     for(const id of ['#older','#newer']){const im=document.querySelector(id);await im.decode();if(im.naturalWidth!==1920||im.naturalHeight!==1080)return false}
     return true
    }))
    assert(existsSync(new URL(await page.locator('.go').getAttribute('href'),gallery)))
 }
 await page.setViewportSize({width:390,height:844})
 await items.nth(5).click()
 await shot('mobile')
 assert.deepEqual(errs,[])
 console.log('All 18 pairs at 1920x1080, slider, keyboard, and mobile passed.')
}finally{await browser.close()}
