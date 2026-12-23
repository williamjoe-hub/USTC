import {Vector3} from 'three'

// Coordinates are in metres. Campus buildings sit on the .13 m pavement datum.
// Keep the old 1.78 m world-space eye on the flat and add actual tread heights.
export const eye=1.78
const datum=.13, radius=.34, step=.245, head=1.91
const upper=11.4 // includes the head above the upper east activity centre landing
const clamp=t=>Math.max(0,Math.min(1,t))

// Build independent grids of horizontal supports and vertical barriers. Index
// the GLB at its actual world transformations, including overpasses, interior
// voids, and multiple stair flights with the same footprint on different floors.
export function buildWalls(meshes,permitted,gateClear=()=>true,obstacles=[],showTrees=()=>true){
  const grid=new Map(), point=new Vector3()
  const cell=x=>Math.floor(x/3), key=(u,v)=>u*4096+v
  const at=(x,z)=>grid.get(key(cell(x),cell(z)))
  function put(kind,item,x,z,x1,z1,x2,z2,pad){
    const u=cell(Math.max(x,x1,x2)+pad),v=cell(Math.max(z,z1,z2)+pad)
    for(let i=cell(Math.min(x,x1,x2)-pad);i<=u;i++){
      for(let j=cell(Math.min(z,z1,z2)-pad);j<=v;j++){
        const k=key(i,j)
        let bucket=grid.get(k)
        if(!bucket)grid.set(k,bucket={sides:[],floors:[]})
        bucket[kind].push(item)
      }
    }
  }
  for(const m of meshes){
    if(m.userData.gateMover||m.userData.northBoom)continue
    const {bounds}=m.userData
    if(bounds.max.y<=datum||bounds.min.y>upper)continue
    const g=m.geometry,pos=g.attributes.position,tri=g.index?.array
    const v=new Float64Array(3*pos.count),count=tri?.length??pos.count
    for(let i=0;i<pos.count;i++){
      point.fromBufferAttribute(pos,i).applyMatrix4(m.matrixWorld)
      v[3*i]=point.x;v[3*i+1]=point.y;v[3*i+2]=point.z
    }
    for(let i=0;i<count;i+=3){
      let a=3*(tri?tri[i]:i),b=3*(tri?tri[i+1]:i+1),c=3*(tri?tri[i+2]:i+2)
      const min=Math.min(v[a+1],v[b+1],v[c+1]),max=Math.max(v[a+1],v[b+1],v[c+1])
      if(max<datum+.012||min>upper)continue
      const ax=v[a],az=v[a+2],bx=v[b],bz=v[b+2],cx=v[c],cz=v[c+2]
      const ux=bx-ax,uz=bz-az,vx=cx-ax,vz=cz-az
      const area=ux*vz-uz*vx
      if(max-min<.0001){
        // The normal points up for negative signed area in the XZ plane.
        if(area<-.0005){
          put('floors',{x:ax,z:az,ux,uz,vx,vz,area,y:max},ax,az,bx,bz,cx,cz,.001)
        }
        continue
      }
      if(max<datum+step)continue
      // Vertical triangles project to an edge. Retain the third vertex's
      // position and height so a sloping stringer cannot block the next flight.
      const ab=ux*ux+uz*uz,ac=vx*vx+vz*vz,bc=(bx-cx)**2+(bz-cz)**2
      const d=Math.max(ab,ac,bc)
      if(d<1e-8)continue
      // Thin inclined handrails, rounded bollards and sloping balustrades.
      // Only approximate faces narrower than the collision radius by a chord.
      if(area*area>.0625*d)continue
      if(d===ac){let t=b;b=c;c=t}
      else if(d===bc){let t=a;a=c;c=t}
      const x=v[a],z=v[a+2],dx=v[b]-x,dz=v[b+2]-z
      const t=clamp(((v[c]-x)*dx+(v[c+2]-z)*dz)/d)
      put('sides',{x,z,dx,dz,inv:1/d,min,max,t,a:v[a+1],b:v[b+1],c:v[c+1]},
        ax,az,bx,bz,cx,cz,radius)
    }
  }

  for(const [x,n,x1,n1,extra,max,type] of obstacles){
    const z=-n,dz=n-n1,dx=x1-x
    put('sides',{x,z,dx,dz,inv:1/(dx*dx+dz*dz||1),min:0,max,extra,tree:type==='tree'},
      x,z,x1,-n1,x,z,radius+extra)
  }
  function surface(x,z,foot){
    const floors=at(x,z)?.floors
    let y=datum
    if(floors)for(const f of floors){
      if(f.y<=y||f.y>foot+step)continue
      const dx=x-f.x,dz=z-f.z
      const u=dx*f.vz-dz*f.vx,v=f.ux*dz-f.uz*dx
      if(u<=.00001&&v<=.00001&&u+v>=f.area-.00001)y=f.y
    }
    return y
  }

  const result={x:0,z:0}
  function resolve(x,z,foot){
    const high=foot+head,low=foot+step
    for(let round=0;round<6;round++){
      const walls=at(x,z)?.sides
      if(!walls)break
      // Resolve the deepest overlap first. The feet have a shorter radius
      // than the torso so the next two risers never form an invisible wall.
      let best=1,nx=0,nz=0
      for(const s of walls){
        if(s.min>=high||s.max<=low)continue
        const u=x-s.x,v=z-s.z
        const t=clamp((u*s.dx+v*s.dz)*s.inv)
        const a=u-t*s.dx,b=v-t*s.dz,d=a*a+b*b
        if(s.extra){
          if(s.tree&&!showTrees())continue
          const reach=radius+s.extra
          if(d>=best*reach*reach)continue
          if(d<1e-14){x+=.00001;best=.00001*.00001/(reach*reach);nx=.00001;nz=0;break}
          best=d/(reach*reach);nx=a;nz=b
          continue
        }
        if(d>=best*radius*radius)continue
        const y0=s.a+(s.b-s.a)*t
        const y1=(t<s.t)?s.a+(s.c-s.a)*t/s.t:
          s.t===1?s.c:s.c+(s.b-s.c)*(t-s.t)/(1-s.t)
        const top=Math.max(y0,y1)
        if(top<=low||Math.min(y0,y1)>=high)continue
        const r=top<foot+.44?.086:radius
        const ratio=d/(r*r)
        if(ratio<best){best=ratio;nx=a;nz=b}
      }
      if(best>=1||best<1e-14)break
      const k=1.00003/Math.sqrt(best)-1
      x+=nx*k;z+=nz*k
    }
    result.x=x;result.z=z
    return result
  }

  function tryMove(position,x,z,foot){
    const q=resolve(x,z,foot)
    x=q.x;z=q.z
    const next=surface(x,z,foot)
    if(foot-next>step+.035||!gateClear(x,z,radius)||!permitted(x,z))return false
    // A new elevation can expose a different wall, e.g. the lip of a landing.
    if(next!==foot){
      resolve(x,z,next)
      if(Math.hypot(q.x-x,q.z-z)>.001)return false
    }
    position.x=x;position.z=z;position.y=eye+(next-datum)
    return true
  }
  function move(position,dx,dz){
    const n=Math.ceil(Math.hypot(dx,dz)/.076)
    for(let i=0;i<n;i++){
      const {x,y,z}=position,foot=y-eye+datum
      if(tryMove(position,x+dx/n,z+dz/n,foot))continue
      if(dx&&dz&&!tryMove(position,x+dx/n,z,foot))tryMove(position,x,z+dz/n,foot)
    }
  }
  function clear(x,z,y=eye){
    const q=resolve(x,z,y-eye+datum)
    return q.x===x&&q.z===z&&gateClear(x,z,radius)&&permitted(x,z)
  }
  return {move,clear}
}
