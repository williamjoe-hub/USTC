import * as T from 'three'

// Keep the source GLB ordinary, with one shared mesh per tree species.
// Group real-time draws by growth habit. Near fields retain all leaf clusters,
// distant trees use a lighter crown generated once at load time.
export function forest(group,models){
  const kinds=new Map(), batches=[]
  for(const o of models){
    const key=o.userData.treeSpecies
    if(!kinds.has(key))kinds.set(key,{source:o,instances:[]})
    kinds.get(key).instances.push(o.matrixWorld.clone())
  }
  function inst(geom,mat,count){
    const batch=new T.InstancedMesh(geom,mat,count)
    batch.castShadow=true;batch.receiveShadow=true;batch.frustumCulled=false
    batch.instanceMatrix.setUsage(T.DynamicDrawUsage);group.add(batch)
    return batch
  }
  for(const [key,{source,instances}] of kinds){
    const near=[],far=[]
    source.traverse(o=>{
      if(!o.isMesh)return
      const g=o.geometry
      if(!g.attributes.normal){g.computeVertexNormals();o.material.flatShading=true}
      o.material.shadowSide=T.BackSide
      near.push(inst(g,o.material,instances.length))
      if(o.material.alphaTest>0){
        // Match the footprint, breadth and individual hue of the full crown.
        // Draw an opaque irregular hull beyond the visible range of twigs.
        const geo=new T.IcosahedronGeometry(1,1)
        const r=geo.attributes.position
        const foliage=new T.Color().fromBufferAttribute(g.attributes.color,0).multiplyScalar(.70)
        const colors=[]
        for(let i=0;i<r.count;i++){
          let x=r.getX(i),y=r.getY(i),z=r.getZ(i)
          let d=1+.112*Math.sin(6*x+2*z+4*y+key*3)*Math.cos(7*z-4*x)
          const w=key===8?2.36-y*1.62:key>8?5.27:4.06
          r.setXYZ(i,d*w*x,d*3.52*y+6.79,d*w*z)
          const c=foliage.clone().multiplyScalar(.89+.18*y+.1*Math.sin(i-i%3))
          colors.push(c.r,c.g,c.b)
        }
        geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
        geo.computeVertexNormals()
        far.push(inst(geo,new T.MeshStandardMaterial({flatShading:true,vertexColors:true,roughness:.83}),instances.length))
      }else{
        const trunk=new T.CylinderGeometry(.12,.23,4.6,5)
        trunk.translate(0,2.30,0)
        far.push(inst(trunk,new T.MeshStandardMaterial({color:0x795744,flatShading:true}),instances.length))
      }
    })
    batches.push({instances,near,far})
  }
  let prev=new T.Vector3(1e8,1e8,1e8),last=''
  const clip=new T.Frustum(), matrixPV=new T.Matrix4(), bbox=new T.Sphere()
  const lastRotation=new T.Quaternion()
  let oldAspect=0,oldFov=0
  function update(camera,mode,refreshShadow=false){
    // Do not reuse a restricted visibility set while refreshing the shadow map.
    if(!refreshShadow && last===mode && oldAspect===camera.aspect && oldFov===camera.fov &&
       prev.distanceToSquared(camera.position)<1 && lastRotation.angleTo(camera.quaternion)<.012)return
    prev.copy(camera.position);last=refreshShadow?'':mode
    lastRotation.copy(camera.quaternion)
    oldAspect=camera.aspect;oldFov=camera.fov
    camera.updateMatrixWorld()
    clip.setFromProjectionMatrix(matrixPV.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse))
    const close=mode==='walk'?146:194
    const end=mode==='walk'?384:1e6
    const here=new T.Vector3()
    for(const {instances,near,far} of batches){
      let a=0,b=0
      for(const matrix of instances){
        const distance=here.setFromMatrixPosition(matrix).distanceTo(camera.position)
        if(distance>=end)continue
        if(!refreshShadow){
          bbox.center.copy(here);bbox.center.y+=6
          bbox.radius=12*matrix.getMaxScaleOnAxis()+2+distance*.018
          if(!clip.intersectsSphere(bbox))continue
        }
        if(distance<close){
          for(const part of near)part.setMatrixAt(a,matrix)
          a++
        }else if(distance<end){
          for(const part of far)part.setMatrixAt(b,matrix)
          b++
        }
      }
      for(const list of [near,far])for(const obj of list){
        obj.count=list===near?a:b
        obj.visible=obj.count>0;obj.instanceMatrix.needsUpdate=true
      }
    }
  }
  return update
}
