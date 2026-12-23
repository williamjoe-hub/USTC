// node src/walk-smoke.mjs [--mouse]. Observe the public map and compass, not app state.
import {chromium} from 'playwright'
import {mkdirSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'

const root=new URL('../',import.meta.url)
const out=fileURLToPath(new URL('.test/',root))
mkdirSync(out,{recursive:true})
const browser=await chromium.launch({args:process.argv.includes('--gpu') && process.platform==='win32'?['--use-angle=d3d11']:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
const errors=[]
try {
  const page=await browser.newPage({viewport:{width:960,height:600}})
  page.setDefaultTimeout(45000)
  page.on('pageerror',e=>errors.push(e.message))
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
  page.on('request',r=>{if(!/^(file:|blob:|data:)/.test(r.url()))errors.push(r.url())})
  await page.goto(new URL('index.html?view=walk',root).href)
  await page.waitForSelector('#loading',{state:'detached',timeout:90000})
  await page.locator('#marker').waitFor({state:'visible'})
  const legacy=Boolean(await page.locator('#pad [data-key=KeyW]').count())
  const label=legacy?'legacy':'new'
  const shot=name=>page.screenshot({path:out+'walkqa-'+label+'-'+name+'.png'})
  const get=()=>page.evaluate(()=>{
    const marker=document.querySelector('#marker')
    const raster=document.querySelector('#plan-base')
    const angle=selector=>{
      const rotation=new DOMMatrixReadOnly(getComputedStyle(document.querySelector(selector)).transform)
      return Math.atan2(rotation.b,rotation.a)
    }
    return {
      x:(parseFloat(marker.style.left)/100-.5)*raster.width/.409,
      y:(.5-parseFloat(marker.style.top)/100)*raster.height/.409,
      bearing:angle('#marker'),north:angle('#north')
    }
  })
  const frames=(n=3,minMs=280)=>page.evaluate(([n,t])=>new Promise(resolve=>{
    const start=performance.now()
    function frame(now){
      if(--n<=0&&now-start>=t)return resolve()
      requestAnimationFrame(frame)
    }
    requestAnimationFrame(frame)
  }),[n,minMs])
  const dist=(a,b)=>Math.hypot(b.x-a.x,b.y-a.y)
  const wrap=d=>Math.atan2(Math.sin(d),Math.cos(d))
  const heading=(a,b)=>wrap(b.bearing-a.bearing)
  const deg=r=>(r*180/Math.PI).toFixed(1)
  const verify=(cond,message)=>{if(!cond)errors.push(message)}
  const expectStopped=async message=>{
    await frames(8,420)
    const a=await get()
    await frames(3,190)
    const b=await get()
    verify(dist(a,b)<.035,message+' drifted '+dist(a,b).toFixed(3)+' m')
    return b
  }
  const direction=(name,a,b,offset=0)=>{
    const angle=a.bearing+offset
    const along=(b.x-a.x)*Math.sin(angle)+(b.y-a.y)*Math.cos(angle)
    const lateral=(b.x-a.x)*Math.cos(angle)-(b.y-a.y)*Math.sin(angle)
    console.log(name,along.toFixed(3)+' m','sideways '+lateral.toFixed(3)+' m')
    verify(along>.075&&Math.abs(lateral)<.05+along*.12,name+' incorrect travel vector')
  }
  await shot('start')
  console.log(label,'initial',await get())
  if(!legacy){
    // The initial move establishes a reference point inside an unobstructed
    // piece of canvas. The following moves deliberately use no mouse button.
    const move=async(x,steps=4)=>{
      await page.mouse.move(x,382,{steps})
      await frames(6,250)
      return get()
    }
    const middle=async()=>{
      await page.mouse.down({button:'middle'})
      await page.mouse.up({button:'middle'})
      await frames(3,140)
    }
    const a=await move(405,1)
    const b=await move(525)
    const c=await move(405)
    console.log('mouse follow: right',deg(heading(a,b))+'°, left',deg(heading(b,c))+'°')
    verify(heading(a,b)>.05&&heading(b,c)<-.05,'mouse should turn both ways without dragging')
    verify(dist(a,c)<.04,'mouse moved the walker')
    verify(Math.abs(wrap(b.bearing+b.north))<.02,'compass and map disagree')
    await middle()
    const free=await get()
    const d=await move(525)
    console.log('released mouse',deg(heading(free,d))+'°')
    verify(Math.abs(heading(free,d))<.015,'free cursor still rotated the view')
    verify(await page.evaluate(()=>!document.pointerLockElement),'mouse release did not exit pointer lock')
    await middle()
    const resumed=await move(510,1)
    const e=await move(390)
    console.log('resumed mouse follow',deg(heading(resumed,e))+'°')
    verify(heading(resumed,e)<-.05,'second middle click did not resume follow')
    await middle()
    verify(await page.evaluate(()=>!document.pointerLockElement),'mouse stayed locked')
  }
  if(!process.argv.includes('--mouse')){
    for(const [key,offset] of [['w',0],['s',Math.PI],['d',Math.PI/2],['a',-Math.PI/2]]){
      const before=await get()
      await page.keyboard.down(key)
      await frames(4,390)
      await page.keyboard.up(key)
      const release=await get()
      const after=await expectStopped(key)
      direction(key,before,after,offset)
      verify(dist(release,after)<.55,key+' excessive coast')
    }
    if(!legacy){
      for(const [key,sign] of [['ArrowRight',1],['q',-1]]){
        const a=await get()
        await page.keyboard.down(key)
        await frames(4,320)
        await page.keyboard.up(key)
        await frames(6,320)
        const b=await get()
        console.log(key,deg(heading(a,b))+'°')
        verify(sign*heading(a,b)>.05&&dist(a,b)<.05,key+' turn')
      }
    }
    const initial=await get()
    await page.locator('#query').click()
    await page.keyboard.down('w')
    await frames(3,350)
    await page.keyboard.up('w')
    await page.keyboard.type('asd')
    assert.equal(await page.locator('#query').inputValue(),'wasd')
    verify(dist(initial,await get())<.03,'search moved the camera')
    await page.keyboard.press('Escape')
    assert(await page.locator('#marker').isVisible())
    await page.locator('[data-mode=overview]').click()
    assert(await page.locator('#marker').isHidden())
    await page.setViewportSize({width:390,height:844})
    const cdp=await page.context().newCDPSession(page)
    await cdp.send('Emulation.setTouchEmulationEnabled',{enabled:true,maxTouchPoints:2})
    await page.locator('[data-mode=walk]').click()
    await page.locator('#marker').waitFor({state:'visible'})
    await frames()
    await shot('mobile')
    const pad=await page.locator(legacy?'#pad [data-key=KeyW]':'#pad').boundingBox()
    const finger={x:pad.x+pad.width/2,y:pad.y+pad.height/2,id:1}
    const touch=(type,...touchPoints)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints})
    const a=await get()
    await touch('touchStart',finger)
    if(!legacy){
      await frames(3,220)
      verify(dist(a,await get())<.035,'joystick was not neutral at rest')
      finger.y-=36
      await touch('touchMove',finger)
    }
    await frames(4,360)
    await touch('touchEnd')
    const b=await expectStopped('touch')
    direction('touch forward',a,b)
    const look={x:168,y:424,id:2}
    await touch('touchStart',look)
    look.x+=90
    await touch('touchMove',look)
    await touch('touchEnd')
    await frames(6,350)
    const c=await get()
    console.log('rightward touch drag',deg(heading(b,c))+'°')
    verify(Math.abs(heading(b,c))>.04,'touch drag did not turn')
    verify(dist(b,c)<.05,'touch look translated the camera')
    await shot('touch')
    await page.keyboard.press('Escape')
    assert(await page.locator('#marker').isHidden())
  }
  assert.deepEqual(errors,[])
  console.log('Walking smoke checks passed')
} finally {
  await browser.close()
}
