import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {prepare,readCampus} from './scene.js'
import {createGates} from './gate.js'
import {createBreeze} from './breeze.js'
import {walker} from './walk.js'
import {$,$$,show,pressed,on,icon,setupUI,searchUI} from './ui.js'

const deg=Math.PI/180
const vector=(...args)=>new T.Vector3(...args)
const clamp=T.MathUtils.clamp
const easing=t=>t*t*(3-2*t)
const priorities=['老北门','东区图书馆','眼镜湖','东区田径场','物质科学教研B楼','第五教学楼','东区活动中心','东区大礼堂','少年班学院','西门','第一教学楼','校史馆','第二教学楼','水上报告厅','郭沫若像','樱花大道','老图书馆','行政楼','理化大楼','近代物理楼']
const itinerary=['老北门','樱花大道','眼镜湖','一鉴亭','第五教学楼','第一教学楼','郭沫若像','少年班学院','水上报告厅','老图书馆','东区图书馆','东区学生食堂','东区活动中心','校史馆','东区大礼堂','物质科学教研B楼','理化大楼','人文与社会科学学院','东区田径场','西门']
// Each hero shot uses a compass bearing, elevation, distance and optional aim
// offset. This also keeps nearby facades out of the line of sight.
const views={
  '老北门':[184,10,32],
  '樱花大道':[184,10,68],
  '眼镜湖':[-18,46,179],
  '一鉴亭':[-16,10,23],
  '第一教学楼':[184,8,32,-1.58,26.26,-1],
  '第五教学楼':[-27,19,133,-3,0,3],
  '东区活动中心':[232,16,94,-2,1,0],
  '东区学生食堂':[293,15,75,-10,1,0],
  '人文与社会科学学院':[103,12,62],
  '羽毛球馆':[157,29,78],
  '理化大楼':[132,23,128],
  '行政楼':[5,14,52],
  '郭沫若像':[-9,6,16],
  '少年班学院':[274.76,5.3,18.4,-7.45,2.47,-4.4],
  '第二教学楼':[27,19,97,0,4,-1],
  '1958咖啡馆':[41,12,28],
  '水上报告厅':[272,7,24,-14.7,-1.64,-.85],
  '老图书馆':[194,15,161],
  '东区图书馆':[-6,16,165],
  '地球和空间科学前沿研究中心':[235,20,186],
  '校史馆':[184,8,28,-.5,6,-2.7],
  '东区大礼堂':[102,10,56,30,1,-.6],
  '物质科学教研B楼':[133,27,213],
  '物质科学教研A楼':[-35,28,161],
  '物质科学教研C楼':[31,26,179],
  '物质科研楼连廊':[255,56,119],
  '东区田径场':[55,53,305,1.7,-22],
  '北门':[183,7,32,-1.7,0,.74],
  '西门':[262,12,34,0,0,-1]
}
async function main(){
  setupUI()
  const canvas=$('#world')
  const data=window.campusData
  if(!data)throw Error('请将 campus.js 与 index.html 放在同一目录')
  const places=data.places
  for (const p of places){
    p.group=p.group||'其他'
    p.point=vector(p.x,Math.max(.5,p.z),-p.y)
    p.size=Math.max(p.w,p.d,p.z,10)
    const rank=priorities.indexOf(p.name)
    p.rank=rank<0?(p.group==='住宅'?1500:1000)-p.size:rank
  }
  places.sort((a,b)=>a.rank-b.rank||a.name.localeCompare(b.name,'zh-CN',{numeric:true}))
  const route=itinerary.map(name=>places.find(p=>p.name===name)).filter(Boolean)
  if(route.length<2)route.splice(0,route.length,...places.slice(0,12))
  const campus=await readCampus(data)
  const stage=prepare(canvas,campus,places)
  const {camera,scene,renderer,resize,bounds,span,center,trees,light,pick}=stage
  const orbit=new OrbitControls(camera,canvas)
  orbit.maxDistance=span*5;orbit.minDistance=7;orbit.maxPolarAngle=85*deg
  orbit.zoomToCursor=true;orbit.screenSpacePanning=false
  orbit.maxTargetRadius=span*.72
  orbit.zoomSpeed=1.22; orbit.rotateSpeed=.66;orbit.panSpeed=.9
  const reduced=matchMedia('(prefers-reduced-motion:reduce)').matches
  let frameId=0, mode='overview', selected, flight, paused=false, station=0, startAt=0
  let labels=true, dusk=false, lastTime=0, detached=false
  const walk=walker(canvas,stage,request,data.plan)
  const updateGates=createGates(stage)
  const breeze=createBreeze(stage,reduced)
  const query=window.startingView || new URLSearchParams(location.search)
  const clearTip=()=>{show('#tip',false);canvas.style.cursor=''}
  const offset=(a,h,r)=>vector().setFromSphericalCoords(r,(90-h)*deg,a*deg)
  const bearing=()=>orbit.getAzimuthalAngle()/deg

  // Fit the projected footprint, accounting for the closer edge in perspective.
  function overview(plan=false){
    const mobile=innerWidth<650
    const a=plan?0:(camera.aspect<.93?8:49),h=plan?89.99:camera.aspect<.93?65:38
    const front=offset(a,h,1),right=offset(a+90,0,1),up=front.clone().cross(right)
    const target=center.clone()
    const tan=Math.tan(camera.fov*deg/2)
    // The west campus boundary is diagonal. A bounding box would leave a large,
    // empty corner and shrink the model, so fit the simplified footprint.
    const corners=[]
    const hull=[[-358,-428],[-370,-349],[-334,-127],[-245,109],[-12,500],[332,512],[345,503],[371,-54],[299,-509]]
    for(const [x,y] of hull)for(const height of [0,28])corners.push(vector(x,height,-y).sub(center))
    const axis=(v,scale)=>{
      const hi=Math.max(...corners.map(p=>p.dot(v)+scale*p.dot(front)))
      const lo=Math.max(...corners.map(p=>-p.dot(v)+scale*p.dot(front)))
      target.addScaledVector(v,(hi-lo)/2)
      return (hi+lo)/(2*scale)
    }
    const r=Math.max(axis(right,tan*camera.aspect*(mobile?.80:.86)),axis(up,tan*(mobile?.76:.76)))
    if(mobile)target.addScaledVector(right,r*tan*camera.aspect*.115)
    const advance=(5-target.y)/front.y
    target.addScaledVector(front,advance)
    return {target,r:r-advance,a,h}
  }
  function closeup(p){
    if(views[p.name]){
      const [a,h,distance,dx=0,dy=0,dz=0]=views[p.name]
      const r=distance*Math.max(1,1.40/camera.aspect)
      const [x,y]=p.origin||[p.x,p.y]
      return {a,h,r,target:vector(x+dx,p.z*.45+dz,-y-dy)}
    }
    const a=p.azimuth??-18
    const h=p.z<5?35:Math.max(20,Math.min(35,18+12*p.z/p.size))
    const r=Math.max(31,p.size*(camera.aspect<1?1.49/camera.aspect:Math.max(1.31,1.78/camera.aspect)),p.z*2.55,(p.z+p.d*.44)*2.2)
    return {target:vector(p.x,p.z*.45,-p.y),r,a,h}
  }
  function move(view,ms=1060){
    const fromTarget=orbit.target.clone()
    const from= new T.Spherical().setFromVector3(camera.position.clone().sub(fromTarget))
    const arc=Math.min(span*.23,fromTarget.distanceTo(view.target)*.44)
    const endAngle=from.theta+T.MathUtils.euclideanModulo(view.a*deg-from.theta+Math.PI,2*Math.PI)-Math.PI
    const start=performance.now()
    flight=(now)=>{
      const f=ms&&!reduced?clamp((now-start)/ms,0,1):1, u=easing(f)
      orbit.target.lerpVectors(fromTarget,view.target,u)
      const a=T.MathUtils.lerp(from.theta,endAngle,u)
      const phi=T.MathUtils.lerp(from.phi,(90-view.h)*deg,u)
      const radius=T.MathUtils.lerp(from.radius,view.r,u)
      camera.position.setFromSphericalCoords(radius,phi,a).add(orbit.target)
      camera.position.y+=Math.sin(Math.PI*u)*arc
      if(f===1){flight=null;startAt=now}
    }
    if(!ms)flight(start)
    request()
  }
  function change(name,p){
    clearTip();detached=false
    if(mode==='walk')walk.exit()
    mode=name;selected=p;flight=null
    for (const b of $$('[data-mode]'))b.setAttribute('aria-pressed',String(b.dataset.mode===mode))
    const walking=name==='walk'
    orbit.enabled=!walking
    show('#info',!!p&&!walking)
    show('#tour',name==='tour')
    if(p){$('#category').textContent=p.group;$('#title').textContent=p.name}
    if(walking){
      walk.enter(p,query.get("at"))
      // Walking starts at the selected place. Maintain a valid orbit target for exit.
      orbit.target.copy(camera.position).add(camera.getWorldDirection(vector()).multiplyScalar(15));orbit.target.y=0
    }
    request()
  }
  function home(plan=false,ms=1100){
    const wasWalking=mode==='walk'
    change(plan?'plan':'overview')
    move(overview(plan),wasWalking?0:ms)
  }
  function focus(p){
    const wasWalking=mode==='walk'
    change('focus',p);move(closeup(p),wasWalking?0:1160)
  }
  function pause(value){
    paused=value
    icon($('#pause'),paused?'play':'pause',paused?'继续':'暂停')
    if(!paused){startAt=performance.now();request()}
  }
  function visit(index){
    const wasWalking=mode==='walk'
    station=T.MathUtils.euclideanModulo(index,route.length)
    const p=route[station]
    change('tour',p)
    $('#counter').textContent=(station+1)+' / '+route.length
    move(closeup(p),wasWalking?0:1850)
  }
  function control(){
    detached=true;clearTip();flight=null
    if(mode==='tour')pause(true)
    request()
  }
  function travelZoom(factor){
    control()
    if(mode==='walk'){walk.zoom(factor);return}
    move({target:orbit.target.clone(),r:clamp(orbit.getDistance()*factor,orbit.minDistance,orbit.maxDistance),a:bearing(),h:90-orbit.getPolarAngle()/deg},260)
  }
  function nearest(){
    if(selected&&!detached)return selected
    if(orbit.getDistance()>span*.65)return route[0]
    return places.reduce((a,b)=>a.point.distanceTo(orbit.target)<b.point.distanceTo(orbit.target)?a:b)
  }
  searchUI(places,focus)
  on('[data-mode="overview"]',()=>home())
  on('[data-mode="plan"]',()=>home(true))
  on('[data-mode="walk"]',()=>mode==='walk'?home():change('walk',nearest()))
  on('[data-mode="tour"]',()=>{pause(false);visit(0)})
  on('#dismiss',()=>home())
  on('#prev',()=>visit(station-1))
  on('#next',()=>visit(station+1))
  on('#pause',()=>pause(!paused))
  on('#plus',()=>travelZoom(.74))
  on('#minus',()=>travelZoom(1/.74))
  on('#compass',()=>{
    control()
    if(mode==='walk'){walk.north();return}
    move({target:orbit.target.clone(),r:orbit.getDistance(),a:0,h:90-orbit.getPolarAngle()/deg},650)
  })
  on('#tags',()=>{labels=!labels;pressed('#tags',labels);request()})
  on('#forest',()=>{
    trees.visible=!trees.visible;pressed('#forest',trees.visible)
    renderer.shadowMap.needsUpdate=true;request()
  })
  on('#sun',()=>{
    dusk=!dusk;light(dusk)
    icon($('#sun'),dusk?'moon':'sun',dusk?'切换至白天':'切换至傍晚')
    request()
  })
  addEventListener('resize',()=>{
    resize()
    if(!detached){
      if(mode==='overview'||mode==='plan')move(overview(mode==='plan'),0)
      else if(mode==='focus'||mode==='tour')move(closeup(selected),0)
    }
    request()
  })
  document.addEventListener('keydown',e=>{
    if($('#guide').open||e.target===$('#query'))return
    if(e.key==='Escape'&&!document.pointerLockElement)home()
    if(e.code==='Space'&&mode==='tour'&&e.target===canvas){e.preventDefault();pause(!paused)}
  })
  orbit.addEventListener('start',control)
  orbit.addEventListener('change',request)
  let press,hoverTimer,hover
  canvas.addEventListener('pointerdown',e=>{
    press=e.button===0?[e.clientX,e.clientY]:null
    clearTimeout(hoverTimer);hoverTimer=null;clearTip()
  })
  canvas.addEventListener('pointerup',e=>{
    if(press&&mode!=='walk'&&Math.hypot(e.clientX-press[0],e.clientY-press[1])<5){
      const p=pick(e.clientX,e.clientY)
      if(p)focus(p)
    }
    press=null
  })
  canvas.addEventListener('pointermove',e=>{
    if(e.buttons||e.pointerType==='touch'||mode==='walk'||flight||mode==='tour'&&!paused)return
    hover=e
    if(!hoverTimer)hoverTimer=setTimeout(()=>{
      hoverTimer=null
      const {clientX:x,clientY:y}=hover
      const p=pick(x,y)
      if(!p)return clearTip()
      const tip=$('#tip')
      tip.hidden=false;tip.textContent=p.name;canvas.style.cursor='pointer'
      tip.style.left=Math.min(innerWidth-tip.offsetWidth-6,x+12)+'px'
      tip.style.top=Math.max(4,y-40)+'px'
    },65)
  })
  canvas.addEventListener('pointerleave',()=>{clearTimeout(hoverTimer);hoverTimer=null;clearTip()})

  const pins=$('#pins'),projected=vector()
  for(const p of places){
    const el=document.createElement('button')
    el.textContent=p.name;el.className='pin';el.hidden=true
    el.onclick=()=>focus(p);pins.append(el);p.el=el
  }
  const sight=new T.Raycaster(),delta=vector(),hits=[]
  function blocked(p){
    delta.subVectors(p.point,camera.position)
    sight.far=delta.length()-.5
    sight.set(camera.position,delta.normalize())
    for(const m of stage.pickables){
      if(m.userData.place===p || !sight.ray.intersectsBox(m.userData.bounds))continue
      hits.length=0
      m.raycast(sight,hits)
      if(hits.length)return true
    }
    return false
  }
  function paintLabels(){
    pins.hidden=!labels
    if(pins.hidden)return
    const mobile=innerWidth<640
    const radius=mode==='walk'?1:orbit.getDistance()
    const count=mode==='walk'?1:radius>span*.7?(mobile?4:7):mobile?6:12
    const padding=mobile?11:19
    const occupied=['header','#tools','#modes','#info','#search',...(mode==='walk'?['#locator','#pad','#walktip']:[])].map(s=>$(s)).filter(el=>!el.hidden).map(el=>el.getBoundingClientRect())
    const active=[]
    for(const p of selected?[selected,...places]:places){
      if(active.length>=count)break
      if(active.includes(p))continue
      if(mode==='walk'){
        const distance=camera.position.distanceTo(p.point)
        if(distance>72||distance<8||p.z<2)continue
      } else if((mode==='tour'||radius<190)&&selected&&p!==selected)continue
      if(radius>span*.7&&p.rank>20&&p!==selected)continue
      projected.copy(p.point).project(camera)
      if(Math.abs(projected.z)>1)continue
      const x=Math.round((1+projected.x)*innerWidth/2)
      const y=Math.round((1-projected.y)*innerHeight/2-(p===selected?21:14))
      const half=Math.ceil(p.name.length*(mobile?6:6.6)+10)
      const left=x-half,right=x+half,top=y-26,bottom=y+16
      if(left<6||right>innerWidth-6||top<4||bottom>innerHeight-6)continue
      if(occupied.some(r=>!(left>r.right+padding||right<r.left-padding||top>r.bottom+padding||bottom<r.top-padding)))continue
      if(mode==='walk'&&blocked(p))continue
      active.push(p)
      occupied.push({left,right,top,bottom})
      p.el.hidden=false;p.el.classList.toggle('current',p===selected)
      p.el.style.transform='translate('+x+'px,'+y+'px) translate(-50%, -100%)'
    }
    for(const p of places)if(!active.includes(p)&&!p.el.hidden)p.el.hidden=true
  }
  function instruments(){
    const angle=(mode==='walk'?walk.yaw:orbit.getAzimuthalAngle())/deg
    $('#north').style.transform='rotate('+angle+'deg)'
    if(mode!=='walk'){
      const ratio=orbit.getDistance()*2*Math.tan(camera.fov*deg/2)/innerHeight
      const limit=(innerWidth<650?64:98)*ratio
      const step=Math.pow(10,Math.floor(Math.log10(limit)))
      const length=(limit/step>=5?5:limit/step>=2?2:1)*step
      $('#scale span').textContent=Number(length.toPrecision(3))+' m'
      $('#scale i').style.width=length/ratio+'px'
    }
  }
  function request(){
    if(!frameId)frameId=requestAnimationFrame(frame)
  }
  function frame(now){
    frameId=0
    const dt=clamp((now-lastTime)/1000,0,.08);lastTime=now
    if(mode==='walk') walk.update(dt)
    else{
      if(flight){flight(now);request()}
      else if(mode==='tour'&&!paused){
        if(!reduced)camera.position.sub(orbit.target).applyAxisAngle(camera.up,dt*.042).add(orbit.target)
        if(now-startAt>5800)visit(station+1)
        request()
      }
      orbit.update()
      camera.near=clamp(orbit.getDistance()*.024,.45,120)
      camera.updateProjectionMatrix()
    }
    scene.fog.near=mode==="walk"?120:orbit.getDistance()+span*.6
    scene.fog.far=mode==="walk"?368:scene.fog.near+span*1.15
    if(updateGates(dt,mode,selected))request()
    breeze(dt,request)
    stage.detail(mode)
    renderer.render(scene,camera)
    paintLabels()
    instruments()
  }
  home(query.get('view')==='plan',0)
  orbit.update();stage.detail(mode);renderer.render(scene,camera)
  console.info('校园场景',{...renderer.info.render,places:places.length,pickables:stage.pickables.length,trees:trees.children.length})
  window.campusLoaded?.()
  const load=$('#loading')
  load.style.opacity=0;load.style.pointerEvents='none'
  setTimeout(()=>load.remove(),320)
  const start=places.find(p=>String(p.id)===query.get('place'))
  if(start&&query.get('view')==='walk')change('walk',start)
  else if(start)focus(start)
  else if(query.get('view')==='tour')visit(0)
  else if(query.get('view')==='walk')change('walk',route[0])
}
main().catch(error=>{
  console.error(error)
  if(window.campusFailed){window.campusFailed(error);return}
  $('#loading small').textContent='载入失败，请使用支持 WebGL 2 的新版浏览器打开，并确认模型文件完整。'
  show('#loading i',false)
})







