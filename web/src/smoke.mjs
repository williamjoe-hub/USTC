import {chromium} from 'playwright'
import {pathToFileURL} from 'node:url'
import fs from 'node:fs'
import assert from 'node:assert/strict'

const mock=process.argv.includes('--mock'),quick=process.argv.includes('--quick')
const dir=mock?'.test/':''
if(!fs.existsSync('.test'))fs.mkdirSync('.test')
if(mock)for(const file of ['index.html','map.css','atlas.js'])fs.copyFileSync(file,dir+file)
const browser=await chromium.launch({args:process.argv.includes('--gpu') && process.platform==='win32'?['--use-angle=d3d11']:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
const errors=[]
try{
  const page=await browser.newPage({viewport:{width:1360,height:840},reducedMotion:'reduce'})
  page.setDefaultTimeout(50000)
  page.on('console',async c=>{
    if(c.type()==='error')errors.push(c.text())
    if(c.type()==='info')console.log(c.text(),await Promise.all(c.args().map(a=>a.jsonValue())))
  })
  page.on('pageerror',e=>{console.error(e.message);errors.push(e.message)})
  page.on('request',req=>{if(!req.url().startsWith('file:')&&!req.url().startsWith('data:')&&!req.url().startsWith('blob:'))errors.push(req.url())})
  const shot=async name=>{
    await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))))
    await page.screenshot({path:'.test/'+name+'.png'})
    console.log(name,await page.locator('.pin:visible').allTextContents())
  }
  await page.goto(pathToFileURL(dir+'index.html').href)
  await page.waitForSelector('#loading',{state:'detached',timeout:90000})
  await shot('overview')
  if(!quick){
    await page.locator('[data-mode=plan]').click();await shot('plan')
    await page.locator('#query').fill('图书馆');await shot('search')
    await page.locator('#query').press('Enter');await shot('focus')
    assert.match(await page.locator('#title').textContent(),/图书馆/)
    await page.locator('[data-mode=walk]').click()
    await page.keyboard.down('w');await page.waitForTimeout(350);await page.keyboard.up('w')
    await shot('walk')
    await page.mouse.click(660,410,{button:'middle'})
    await page.locator('#mouseLook[aria-pressed=false]').waitFor()
    await page.locator('[data-mode=tour]').click();await page.locator('#pause').click();await shot('tour')
    await page.locator('#next').click()
    await page.locator('#sun').click()
    await page.locator('#forest').click()
    await page.locator('#tags').click()
    await shot('dusk')
    assert.equal(await page.locator('.pin:visible').count(),0)
    await page.locator('#tags').click();await page.locator('#forest').click();await page.locator('#sun').click()
    await page.keyboard.press('Escape')
    await page.locator('#help').click()
    assert(await page.locator('#guide').isVisible())
    await page.locator('#close').click()
  }
  await page.setViewportSize({width:390,height:844})
  await shot('mobile')
  await page.locator('#query').click()
  await shot('mobile-menu')
  assert(await page.locator('#results').isVisible())
  await page.keyboard.press('Escape')
  await page.locator('.pin:visible').first().click()
  await shot('mobile-focus')
  assert.deepEqual(errors,[])
} finally {
  await browser.close()
}
