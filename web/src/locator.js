import {$} from './ui.js'
const unit=.409
const xpx=x=>171+x*unit
const ypx=y=>225-y*unit

export function locator(plan){
  $('#locator').hidden=!plan
  if(!plan)return {permitted:()=>true,update:()=>{}}
  const c=$('#plan-base').getContext('2d'), marker=$('#marker')
  function shape(rings,fill,width=0){
    const path=new Path2D()
    for(const ring of rings){
      for(const [i,p] of ring.entries())path[i?'lineTo':'moveTo'](xpx(p[0]),ypx(p[1]))
      if(!width)path.closePath()
    }
    if(!width){c.fillStyle=fill;c.fill(path,'evenodd')}
    else{c.strokeStyle=fill;c.lineWidth=width;c.stroke(path)}
    return path
  }
  const ground=shape([plan.ground],'#cadfbd')
  c.save()
  c.clip(ground)
  shape(plan.roads,'#fff',4)
  shape(plan.buildings,'#a1adba')
  if(plan.works)shape([plan.works],'#be976f')
  const water=shape(plan.lakes,'#68b4d4')
  const islands=shape(plan.islands,'#cadfbd')
  const bridges=shape(plan.bridges,'#fff',2)
  c.restore()
  c.lineWidth=2
  const permitted=(x,z)=>{
    const px=xpx(x), py=ypx(-z)
    if(!c.isPointInPath(ground,px,py))return false
    if(!c.isPointInPath(water,px,py))return true
    return c.isPointInPath(islands,px,py)||c.isPointInStroke(bridges,px,py)
  }
  const update=(position,yaw)=>{
    marker.style.left=(xpx(position.x)/342*100)+'%'
    marker.style.top=(ypx(-position.z)/450*100)+'%'
    marker.style.transform='translate(-50%, -50%) rotate('+(-yaw)+'rad)'
  }
  return {permitted,update}
}
