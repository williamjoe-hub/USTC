import * as T from 'three'

// Only the lake material uses this shader. All phase inputs are in metres or
// seconds, independent of camera zoom. Reuse Three's lighting, fog and shadows.
export function createBreeze(stage,reduced){
  const flags=[],water=[],camera=stage.camera
  const clock={value:0}
  stage.scene.traverse(o=>{
    if(!o.isMesh)return
    if(o.userData.banner)flags.push(o)
    if(!o.name.startsWith('GEO-Water-'))return
    const m=o.material=o.material.clone()
    m.customProgramCacheKey=()=>'lake-ripples-v1'
    m.onBeforeCompile=s=>{
      s.uniforms.lakeTime=clock
      s.vertexShader='varying vec2 pool;\n'+s.vertexShader.replace('#include <begin_vertex>',
        '#include <begin_vertex>\npool=position.xz;')
      s.fragmentShader='varying vec2 pool; uniform float lakeTime;\n'+s.fragmentShader.replace('#include <color_fragment>',`
        #include <color_fragment>
        float t=lakeTime;
        float longwave=sin(dot(pool,vec2(.73,1.2))+t*1.07);
        float wave=sin(pool.y*5.21+pool.x*.84+longwave*1.83+t*1.67)
                    +.62*sin(pool.x*2.45-pool.y*7.48-t*1.23+longwave)
                    +.4*sin(dot(pool,vec2(2.3,13.6))+t*2.24);
        float fresnel=pow(max(0.,1.-abs(dot(normalize(vViewPosition),viewMatrix[1].xyz))),3.);
        float glint=smoothstep(1.35,2.02,wave);
        float fade=1.-smoothstep(100.,340.,length(vViewPosition));
        diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.33,.52,.61),.44*fresnel);
        diffuseColor.rgb+=fade*(glint*vec3(.17,.19,.18)+.021*wave+.015*longwave);`)
    }
    water.push(o)
  })
  const near=[new T.Vector3(-8,11,-136),new T.Vector3(-22,0,-319),new T.Vector3(76,0,-155)]
  const view=new T.Frustum(),clip=new T.Matrix4(),scope=new T.Sphere()
  let timer=0
  return (dt,request)=>{
    if(reduced||document.hidden)return
    clearTimeout(timer)
    const distance=Math.min(...near.map(p=>camera.position.distanceTo(p)))
    if(distance>290)return
    camera.updateMatrixWorld()
    view.setFromProjectionMatrix(clip.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse))
    if(!near.some((p,i)=>view.intersectsSphere(scope.set(p,[14,93,89][i]))))return
    clock.value+=dt
    const a=clock.value*Math.PI*2*.4, b=clock.value*Math.PI*2*.7
    for(const o of flags){
      const p=o.userData.phase
      const w=o.morphTargetInfluences
      w[0]=Math.cos(a+p);w[1]=Math.sin(a+p);w[2]=Math.cos(b+p*2);w[3]=Math.sin(b+p*2)
    }
    // Idle orbit views have a lower refresh rate. While walking or touring the
    // app already requests every necessary frame, so no second loop is needed.
    if(flags.length||water.length)timer=setTimeout(request,40)
  }
}
