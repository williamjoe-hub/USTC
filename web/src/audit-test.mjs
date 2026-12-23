import {chromium} from 'playwright'
import {fileURLToPath} from 'node:url'
import {mkdirSync} from 'node:fs'
import assert from 'node:assert/strict'
const root=new URL('../../',import.meta.url)
const test=fileURLToPath(new URL('web/.test/',root))
mkdirSync(test,{recursive:true})
const browser=await chromium.launch({args:process.argv.includes('--gpu') && process.platform==='win32'?['--use-angle=d3d11']:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
try {
  const page=await browser.newPage({viewport:{width:1400,height:945},reducedMotion:'reduce'})
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  await page.goto(new URL('output/实景核查.html',root).href)
  const items=page.locator('article')
  assert.equal(await items.count(),146)
  assert.equal(await page.locator('.fig').count(),136)
  await page.screenshot({path:test+'audit.png'})
  await page.selectOption('#state',{value:'暂不展示'})
  assert.equal(await items.count(),10)
  await page.selectOption('#state',{value:''})
  await page.selectOption('#level',{value:'组团实景'})
  assert.equal(await items.count(),19)
  await page.selectOption('#level',{value:''})
  await page.fill('input','东活')
  assert.equal(await items.count(),1)
  assert.equal(await page.locator('article h2').innerText(),'东区活动中心')
  await page.setViewportSize({width:390,height:844})
  assert(await page.evaluate(()=>document.body.scrollWidth<=innerWidth))
  const link=await page.locator('article a').first().getAttribute('href')
  assert(link.endsWith('index.html?place=267624861'))
  await page.goto(new URL(link,page.url()).href)
  await page.waitForSelector('#loading',{state:'detached',timeout:60000})
  assert.equal(await page.locator('#title').textContent(),'东区活动中心')
  await page.screenshot({path:test+'mobile-activity.png'})
  assert.deepEqual(errors,[])
  console.log('Audit verified (146 rows, 136 renders, filters, mobile, campus link)')
} finally {await browser.close()}
