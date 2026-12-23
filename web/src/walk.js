import * as T from 'three'
import {locator} from './locator.js'
import {buildWalls,eye} from './walls.js'
import {gateClear} from './gate.js'
import {$,$$,show,pressed} from './ui.js'

const rad=Math.PI/180, clamp=T.MathUtils.clamp
const pace=[1.45,2.25,4.2]
// East, north, clockwise bearing from north, vertical angle (degrees).
// Start on an open approach rather than above the geometric centre of the POI.
const starts={
  '周光召楼（在建示意）':[-131,115,176.8,0],
  '校医院综合楼':[-294.72,-429.05,3.27,10], '校医院门诊楼':[-255.59,-429,3.67,5],
  '急诊部':[-232,-396.05,273.67,5],
  '北门':[80.9,477,0,1.5], '老北门':[-30.74,429,175.8,3.4], '樱花大道':[-26.4,386,175.8,0],
  '眼镜湖':[-21.4,317,64,0], '一鉴亭':[2.1,350.45,105.09,1.5],
  '第一教学楼':[-17.4,265,175.7,9], '郭沫若像':[-10.3,161.5,356,5],
  '东区图书馆':[13.25,-46.57,356.33,9], '老图书馆':[-2.2,81,176,7],
  '东区活动中心':[107.42,-63.05,86.55,12], '东区学生食堂':[104.11,-.26,86.04,10],
  '第五教学楼':[144.31,411.36,29.21,11], '人文与社会科学学院':[-272.7,-117.3,265.76,9],
  '少年班学院':[68.6,105.30,85.24,12], '第二教学楼':[127.98,84.99,356.45,17],
  '东区大礼堂':[-44.5,-306.1,267.6,10], '1958咖啡馆':[-40.5,151.4,311,3],
  '水上报告厅':[63,152.6,91,12], '校史馆':[65,-84,176,7],
  '田径场看台':[-246.96,-37.1,266.28,5], '西门':[-199,127,269,2], '郭沫若广场':[-9,164,176,1]
}

export function walker(canvas,{camera,bounds,pickables,trees},invalidate,plan){
  const map=locator(plan)
  const walkerPosition=new T.Vector3()
  let liftSpeed=0
  const keys=new Set(),pad=$('#pad'),knob=$('#knob'),paceButtons=$$('#pace button')
  const down=new T.Vector3(0,-1,0), ray=new T.Raycaster(), origin=new T.Vector3()
  let yaw=0,pitch=0,yawGoal=0,pitchGoal=0,turn=0,drag,stick,active=false
  let vx=0,vy=0,sx=0,sy=0,speed=1,walls,clockRunning=false,goalFov=62
  let following=false,lastMouse=null
  const locked=()=>document.pointerLockElement===canvas
  const blocked=()=>$('#guide').open||!$('#menu').hidden||document.hidden
  const status=$('#walktip span'),look=$('#mouseLook')
  function hint(){
    if(!following)document.body.classList.remove('clearview')
    status.textContent=following?'WASD 移动 · 中键释放鼠标 · H 隐藏界面':'按中键恢复转向 · Q / E 左右转'
    look.textContent=following?'鼠标转向':'自由光标'
    pressed('#mouseLook',following)
    document.body.classList.toggle('locked',locked()&&following)
  }
  function choose(n){
    speed=n
    paceButtons.forEach((el,i)=>el.setAttribute('aria-pressed',String(i===speed)))
    try{localStorage.setItem('ustc.foot.pace',String(n))}catch{}
  }
  let saved
  try{saved=localStorage.getItem('ustc.foot.pace')}catch{}
  choose(['0','1','2'].includes(saved)?Number(saved):1)
  paceButtons.forEach((el,i)=>el.onclick=()=>choose(i))
  function spawn(p){
    function valid(x,z){
      if(!walls.clear(x,z))return false
      origin.set(x,bounds.max.y+3,z)
      ray.set(origin,down); ray.far=origin.y-1.42
      const hits=[]
      for(const ob of pickables){
        if(!ray.ray.intersectsBox(ob.userData.bounds))continue
        ob.raycast(ray,hits)
        if(hits.length)return false
      }
      return true
    }
    const spot=starts[p.name]
    if(spot&&valid(spot[0],-spot[1]))return spot
    const a=(p.azimuth??0)*rad
    const base=Math.max(14,Math.max(p.d,p.w)*.65+9)
    for(const v of [1,.74,1.3,1.8,.55,2.5,3.3]){
      for(const angle of [0,.27,-.27,.64,-.64,1.57,-1.57,Math.PI]){
        const t=a+angle,x=p.x+Math.sin(t)*base*v,z=-p.y+Math.cos(t)*base*v
        if(valid(x,z))return [x,-z,-t/rad,2]
      }
    }
    return starts['老北门']
  }
  function startingPoint(p,at){
    const views={
      'coffee':['268207470',-54.17,151.30,344,2],
      'avenue':['1135310337',69.9,130,164,2],
      'bikes':['284161542',100.42,43.92,59.83,-7],
      'foyer':['267624861',122,-62,70,9],
      'grove':['cherry',-26.15,363,192,2],
      'books':['284161541',8.1,-24,8,14],
      'research':['686068242',90.54,-285.79,356.84,8]
    }
    const v=Object.hasOwn(views,at)?views[at]:null
    if(v&&String(p.id)===v[0]&&walls.clear(v[1],-v[2],eye))return v.slice(1)
    // Direct stair link starts on the west platform, already below the roof.
    if(at==='stairs' && String(p.id)==='267624861'){
      const a=.0603,u=-24.68,v=-.45
      const x=p.x+u*Math.cos(a)-v*Math.sin(a),y=p.y+u*Math.sin(a)+v*Math.cos(a)
      if(walls.clear(x,-y,eye+.46))return [x,y,-a/rad,7,.46]
    }
    return spawn(p)
  }
  function enter(p,at){
    walls??=buildWalls(pickables,map.permitted,gateClear,plan?.obstacles,()=>trees.visible)
    const [x,y,b,tilt,height=0]=startingPoint(p,at)
    active=true
    walkerPosition.set(x,eye+height,-y)
    liftSpeed=0
    camera.position.copy(walkerPosition)
    yaw=yawGoal=-b*rad;pitch=pitchGoal=tilt*rad
    camera.near=.1;camera.far=380;camera.fov=goalFov=62;camera.updateProjectionMatrix()
    document.body.classList.add('onfoot')
    show('#walk',true);show('#scale',false)
    // A direct file link has no user gesture. Use ordinary mouse movement
    // until a gesture allows the browser to capture relative motion.
    setFollow(true,matchMedia('(pointer:fine)').matches&&navigator.userActivation?.isActive)
    update(0)
  }
  function releasePad(){
    stick=null;sx=sy=0
    knob.style.transform='translate(-50%,-50%)'
    pad.classList.remove('engaged')
  }
  function stop(){
    keys.clear();drag=null;releasePad()
    vx=vy=turn=0;yawGoal=yaw;pitchGoal=pitch
    clockRunning=false
    if(active)invalidate()
  }
  function exit(){
    active=false;stop()
    setFollow(false)
    camera.fov=40;camera.near=.6;camera.far=6400;camera.updateProjectionMatrix()
    document.body.classList.remove('onfoot','locked')
    show('#walk',false);show('#scale',true)
  }
  const held=(a,b)=>Number(keys.has(a)||keys.has(b))
  function update(elapsed){
    if(blocked()&&(keys.size||drag||stick||vx||vy||turn))stop()
    // The renderer sleeps between inputs. Never apply time spent idle to the first step.
    const dt=clockRunning?Math.min(elapsed,.075):Math.min(elapsed,1/60)
    const x=held('KeyD')-held('KeyA')+sx
    const y=held('KeyW','ArrowUp')-held('KeyS','ArrowDown')+sy
    const targetTurn=(held('KeyQ','ArrowLeft')-held('KeyE','ArrowRight'))*1.52
    const speedNow=held('ShiftLeft','ShiftRight')?6.2:pace[speed]
    const k=speedNow/Math.max(1,Math.hypot(x,y))
    const ease=(a,b,rate)=>Math.abs(a-b)<.001?b:T.MathUtils.damp(a,b,rate,dt)
    // Smooth local input, then rotate it by the current heading. Turning does
    // not produce lateral drift, head bob, camera roll, or a change of FOV.
    vx=ease(vx,x*k,x?11:23);vy=ease(vy,y*k,y?11:23)
    turn=ease(turn,targetTurn,targetTurn?14:28)
    yawGoal+=turn*dt
    yaw=ease(yaw,yawGoal,36);pitch=ease(pitch,pitchGoal,36)
    const c=Math.cos(yaw),s=Math.sin(yaw)
    if(vx||vy)walls.move(walkerPosition,(c*vx-s*vy)*dt,(-s*vx-c*vy)*dt)
    // Contacts follow individual steps. Only the view is sprung, so a change
    // in frame rate or the player's speed cannot influence floor selection.
    const delta=camera.position.y-walkerPosition.y
    const rate=20, falloff=Math.exp(-rate*dt),driver=liftSpeed+rate*delta
    liftSpeed=(liftSpeed-rate*driver*dt)*falloff
    const lift=clamp((delta+driver*dt)*falloff,-.29,.19)
    const lifting=Math.abs(lift)>.001||Math.abs(liftSpeed)>.01
    camera.position.copy(walkerPosition)
    if(lifting)camera.position.y+=lift
    else liftSpeed=0
    if(camera.fov!==goalFov){camera.fov=ease(camera.fov,goalFov,14);camera.updateProjectionMatrix()}
    camera.rotation.set(pitch,yaw,0,'YXZ')
    map.update(camera.position,yaw)
    clockRunning=!!(lifting||x||y||vx||vy||turn||targetTurn||yaw!==yawGoal||pitch!==pitchGoal||camera.fov!==goalFov)
    if(clockRunning)invalidate()
  }
  function rotate(dx,dy,gain){
    yawGoal-=dx*gain
    pitchGoal=clamp(pitchGoal-dy*gain*.78,-1.13,1.20)
    invalidate()
  }
  canvas.addEventListener('pointerdown',e=>{
    if(!active||drag||locked()||e.button!==0||e.pointerType==='mouse')return
    canvas.setPointerCapture(e.pointerId)
    drag={id:e.pointerId,x:e.clientX,y:e.clientY}
  })
  canvas.addEventListener('pointermove',e=>{
    if(!active||drag?.id!==e.pointerId||locked())return
    rotate(e.clientX-drag.x,e.clientY-drag.y,(e.pointerType==='touch'?.0042:.00255)*camera.fov/62)
    drag.x=e.clientX;drag.y=e.clientY
  })
  const endDrag=e=>{if(drag?.id===e.pointerId)drag=null}
  for(const event of ['lostpointercapture','pointerup','pointercancel'])canvas.addEventListener(event,endDrag)
  document.addEventListener('mousemove',e=>{
    if(!active||!following||blocked()||e.sourceCapabilities?.firesTouchEvents)return
    if(locked()){
      rotate(e.movementX,e.movementY,.00225*camera.fov/62)
      return
    }
    if(e.target!==canvas){lastMouse=null;return}
    if(lastMouse)rotate(e.clientX-lastMouse.x,e.clientY-lastMouse.y,.00225*camera.fov/62)
    lastMouse={x:e.clientX,y:e.clientY}
  })
  canvas.addEventListener('mouseleave',()=>{lastMouse=null})
  function setFollow(value,capture=true){
    following=value;lastMouse=null;drag=null
    yawGoal=yaw;pitchGoal=pitch
    if(!value&&locked())document.exitPointerLock()
    hint()
    if(value&&capture&&canvas.requestPointerLock&&!locked()){
      try{canvas.requestPointerLock()?.catch(()=>{})}catch{}
    }
  }
  const follow=()=>setFollow(!following)
  look.onclick=follow
  document.addEventListener('mousedown',e=>{
    if(!active||e.button!==1||blocked())return
    e.preventDefault()
    follow()
  },true)
  document.addEventListener('auxclick',e=>{if(active&&e.button===1)e.preventDefault()},true)
  document.addEventListener('pointerlockchange',()=>{
    if((!active||!following)&&locked()){document.exitPointerLock();return}
    if(!locked()&&following){following=false;stop()}
    lastMouse=null;hint()
  })
  function pause(){
    if(!active)return
    stop()
    setFollow(false)
  }
  addEventListener('blur',pause)
  document.addEventListener('visibilitychange',pause)
  $('#query').addEventListener('focus',pause)
  $('#guide').addEventListener('focusin',pause)
  addEventListener('keydown',e=>{
    if(!active||blocked()||e.defaultPrevented||e.isComposing||e.ctrlKey||e.metaKey||e.altKey)return
    if(e.code==='KeyH'&&!e.repeat){
      if(!following)setFollow(true)
      document.body.classList.toggle('clearview');e.preventDefault();invalidate();return
    }
    if(e.code==='KeyF'&&!e.repeat){follow();return}
    if(/^Digit[123]$/.test(e.code)){choose(Number(e.code.slice(-1))-1);return}
    if(/^Key[WASDQE]$|^Arrow|^Shift/.test(e.code)){
      if(!e.repeat){keys.add(e.code);invalidate()}
      e.preventDefault()
    }
  })
  addEventListener('keyup',e=>{if(keys.delete(e.code))invalidate()})
  function padMove(e){
    if(stick?.id!==e.pointerId)return
    const u=e.clientX-stick.x,v=e.clientY-stick.y
    const len=Math.hypot(u,v),d=Math.max(1,len),r=Math.min(len,stick.r)
    const t=clamp((r/stick.r-.12)/.88,0,1)
    sx=u/d*t;sy=-v/d*t
    knob.style.transform='translate(-50%,-50%) translate('+u/d*r+'px,'+v/d*r+'px)'
    invalidate()
  }
  pad.onpointerdown=e=>{
    if(!active||stick||e.button!==0)return
    const b=pad.getBoundingClientRect()
    stick={id:e.pointerId,x:b.left+b.width/2,y:b.top+b.height/2,r:b.width*.31}
    pad.setPointerCapture(e.pointerId);pad.classList.add('engaged')
    padMove(e)
  }
  pad.onpointermove=padMove
  pad.onlostpointercapture=pad.onpointercancel=pad.onpointerup=e=>{
    if(stick?.id===e.pointerId){releasePad();invalidate()}
  }
  return {enter,exit,update,get yaw(){return yaw},get following(){return following},
    north(){yawGoal=yaw-T.MathUtils.euclideanModulo(yaw+Math.PI,2*Math.PI)+Math.PI;pitchGoal=0;invalidate()},
    zoom(factor){goalFov=clamp(goalFov*(factor<1?.89:1/.89),44,76);invalidate()}}
}

