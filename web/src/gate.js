// Motorised west entrance. The historical north gate is no longer a perimeter
// gate: preserve its open centre. Mesh extras carry the Blender hinge layout.
import {Quaternion,Vector3} from 'three'

const up=new Vector3(0,1,0), alongZ=new Vector3(0,0,1)
const ease=t=>t*t*(3-2*t)
let west,north
function northLane(x,z){
  const dx=x-north.x,dz=z-north.z
  return [dx*north.c-dz*north.s,dx*north.s+dz*north.c]
}
function makeBoom(pickables,camera){
  const mesh=pickables.find(m=>m.userData.northBoom)
  north=null
  if(!mesh)return ()=>false
  const yaw=mesh.quaternion.clone(),axis=new Vector3(1,0,0).applyQuaternion(yaw)
  north={x:mesh.position.x,z:mesh.position.z,c:axis.x,s:-axis.z,reach:4.56}
  let t=0,preview=0,hold=0
  const reduced=globalThis.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  return function advance(dt,mode,selected){
    let open=false,keep=false
    if(mode==='walk'){
      preview=0
      const [u,v]=northLane(camera.position.x,camera.position.z)
      const occupied=u>-.85&&u<5.45&&Math.abs(v)<6.4
      hold=occupied ? .78 : Math.max(0,hold-dt)
      open=hold>0;keep=open&&!occupied
    }else if((mode==='tour'||mode==='focus')&&selected?.id==='north'){
      preview+=dt
      open=reduced||preview>=1.15&&preview<5.7
      keep=!reduced&&preview<5.7
    }else{hold=preview=0}
    const next=Math.max(0,Math.min(1,t+(open?1:-1)*dt*.6))
    if(next!==t){
      t=next
      const a=.49*Math.PI*ease(t)
      mesh.quaternion.setFromAxisAngle(alongZ,a).premultiply(yaw)
      mesh.updateMatrixWorld()
      mesh.userData.bounds.copy(mesh.geometry.boundingBox).applyMatrix4(mesh.matrixWorld)
      // Only the arm segment below head height blocks the walkway.
      north.reach=Math.min(4.56*Math.cos(a),.92/Math.max(.001,Math.tan(a)))
    }
    return keep||(open?t<1:t>0)
  }
}

function along(g,x,z){
  return (x-g.gateX)*g.c-(z+g.gateY)*g.s
}
function across(g,x,z){
  return -(x-g.gateX)*g.s-(z+g.gateY)*g.c
}

// Collision envelope follows the foremost edge of the moving carriage. The
// wall index only contains static architecture, including both abutments.
export function gateClear(x,z,radius=.34){
  if(north&&Math.abs(x-north.x)<7&&Math.abs(z-north.z)<7){
    const [u,v]=northLane(x,z)
    if(Math.hypot(Math.max(0,-u,u-north.reach),Math.max(0,Math.abs(v)-.046))<radius)return false
  }
  const g=west
  if(!g||Math.abs(x-g.gateX)>16||Math.abs(z+g.gateY)>16)return true
  const u=along(g,x,z),v=across(g,x,z)
  const dx=Math.max(-u,0,u-g.length)
  const dz=Math.max(0,Math.abs(v)-.382)
  return dx*dx+dz*dz>=radius*radius
}

export function createGates({pickables,camera}){
  const advance=makeBoom(pickables,camera)
  const parts=pickables.filter(m=>m.userData.gateMover)
  west=null
  if(!parts.length)return advance
  const g=west={...parts[0].userData}
  g.c=Math.cos(g.gateAzimuth)
  g.s=Math.sin(g.gateAzimuth)
  const yaw=new Quaternion().setFromAxisAngle(up,g.gateAzimuth)
  const hinge=new Quaternion()
  function pose(amount){
    const gap=g.gateExtended+(g.gateParked-g.gateExtended)*ease(amount)
    g.length=gap*g.gateBays+.324
    const phi=Math.acos(gap/g.gateLink)
    for(const m of parts){
      const p=m.userData
      const s=p.gateSlot*gap
      m.position.set(g.gateX+g.c*s,g.gateZ+p.gateHinge,-g.gateY-g.s*s)
      // Blender Z-up XYZ Euler (0,pitch,yaw) → glTF Y-up.
      m.quaternion.copy(yaw).multiply(hinge.setFromAxisAngle(alongZ,-p.gateSense*phi))
      m.updateMatrixWorld()
      p.bounds.copy(m.geometry.boundingBox).applyMatrix4(m.matrixWorld)
    }
  }
  let progress=0, hold=0, walkingNear=false, preview=0
  const reduced=globalThis.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  pose(0)
  return function updateGates(dt,mode,selected){
    const {x,z}=camera.position
    const u=along(g,x,z),v=across(g,x,z)
    let open=false, keepUpdating=false
    if(mode==='walk'){
      preview=0
      // The outer pavement is shorter than the inner driveway. Use separate
      // thresholds and hysteresis, so a stationary visitor never retriggers.
      const within=u>(walkingNear?-1.6:-.45)&&u<g.gateBays*g.gateExtended+(walkingNear?2:1)
      walkingNear=within&&v<(walkingNear?9.2:8)&&v>(walkingNear?-4.24:-3.55)
      const occupied=u>-.75&&u<g.gateBays*g.gateExtended+1.2&&Math.abs(v)<1.65
      if(walkingNear||occupied)hold=.68
      else hold=Math.max(0,hold-dt)
      open=hold>0
      keepUpdating=open&&!walkingNear&&!occupied
    }else{
      walkingNear=false
      hold=0
      // A single demonstration in the building view. No perpetual timer.
      if((mode==='tour'||mode==='focus')&&String(selected?.id)==='298813543'){
        preview+=dt
        open=preview>=1.15&&preview<6.1
        keepUpdating=preview<6.1
        if(reduced){open=true;keepUpdating=false}
      }else preview=0
    }
    const next=Math.max(0,Math.min(1,progress+(open?1:-1)*dt/3))
    if(next!==progress){
      progress=next
      pose(progress)
    }
    return advance(dt,mode,selected)||keepUpdating||(open?progress<1:progress>0)
  }
}
