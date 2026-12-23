// Network-only entry point. The offline edition reads campus.js instead.
const el=id=>document.getElementById(id)
const stops=[
 ['1135310350','老北门','old_gate','沿着樱花大道，走进南七。'],
 ['cherry','樱花大道','cherry','穿过两排樱树，往一教方向走。'],
 ['265575551','第一教学楼','first','从红砖墙下的台阶出发。'],
 ['1135310337','少年班学院','sgy','从天使路走上少年班的台阶。'],
 ['267624861','东区活动中心','center','沿西廊寻找通向楼上的折梯。'],
 ['268207470','1958 咖啡馆','cafe','在木平台和遮阳伞旁停一停。']
]
const query=window.startingView=new URLSearchParams(location.search)
const touch=matchMedia('(pointer:coarse)').matches
let chosen
function choose(place,clicked=false){
 const [id,title,pic,intro]=place
 el('placeName').textContent=title
 el('cover').src=pic+'.webp'
 el('welcome').textContent=intro
 chosen=id
 if(clicked){
  query.set('place',id);query.set('view','walk');query.delete('at')
  history.replaceState(null,'','?'+query.toString())
 }
 for(const b of el('choices').children)b.setAttribute('aria-pressed',String(b.dataset.place===id))
 if(touch)el('controls').textContent='左手推动摇杆行走　·　右手拖动画面环顾'
}
if(!query.has('view')&&!query.has('place'))query.set('view','walk')
for(const stop of stops){
 const b=document.createElement('button')
 b.type='button';b.textContent=stop[1];b.dataset.place=stop[0]
 b.onclick=()=>choose(stop,true)
 el('choices').append(b)
}
const current=stops.find(s=>s[0]===query.get('place'))
if(current&&query.get('view')==='walk'||!query.has('place')&&query.get('view')==='walk')choose(current||stops[0])
else{
 el('placeName').textContent=current?.[1]||'东区漫游'
 el('welcome').textContent='选择下方地点，也可以从这里开始步行。'
 el('controls').textContent='拖动旋转　·　滚轮缩放　·　搜索建筑和地标'
}
el('retry').querySelector('button').onclick=()=>location.reload()
const phase=s=>{el('phase').textContent=s}
function progress(p){
 el('download').value=p;el('percent').textContent=Math.floor(p)+'%'
}
window.campusLoaded=()=>{progress(100);phase('已就绪')}
window.campusFailed=err=>{
 console.error(err)
 phase(err.publicMessage||'场景未能载入，请检查网络和浏览器的硬件加速设置。')
 el('retry').hidden=false
 el('controls').hidden=true
}
function problem(publicMessage){return Object.assign(Error(publicMessage),{publicMessage})}
async function get(url,read){
 for(let attempt=0;attempt<3;attempt++){
  const ctrl=new AbortController()
  const timer=setTimeout(()=>ctrl.abort(),75000)
  try{
   const res=await fetch(url,{signal:ctrl.signal,cache:attempt?'reload':'default'})
   if(!res.ok)throw Error(String(res.status))
   return await read(res)
  }catch(err){
   if(attempt===2)throw problem('校园数据下载中断，请检查网络后重试。')
   await new Promise(r=>setTimeout(r,(attempt+1)*800))
  }finally{clearTimeout(timer)}
 }
}
async function launch(){
 if(!window.DecompressionStream||!window.WebGL2RenderingContext)throw problem('请用支持 WebGL 2 的新版浏览器打开。')
 const data=await get('manifest.json',r=>r.json())
 const list=data.chunks
 let size=0,consumed=0,idx=0
 for(const part of list){part.offset=size;size+=part.size}
 const bytes=new Uint8Array(size)
 function update(){
   phase('载入校园　'+(consumed/1e6).toFixed(1)+' / '+(size/1e6).toFixed(1)+' MB')
   progress(96*consumed/size)
 }
 update()
 let aborted=false
 async function worker(){
  while(!aborted&&idx<list.length){
    const part=list[idx++]
    const b=await get('data/'+part.hash.slice(0,16)+'.bin',async response=>{
      const a=await response.arrayBuffer()
      if(a.byteLength!==part.size)throw Error('Size mismatch')
      if(crypto.subtle){
       const digest=await crypto.subtle.digest('SHA-256',a)
       const hex=Array.from(new Uint8Array(digest),n=>n.toString(16).padStart(2,'0')).join('')
       if(hex!==part.hash)throw Error('Data mismatch')
      }
      return new Uint8Array(a)
    })
    if(aborted)return
    bytes.set(b,part.offset);consumed+=part.size;update()
  }
 }
 try{await Promise.all(Array.from({length:5},worker))}catch(e){aborted=true;throw e}
 phase('正在准备建筑、树木与步行路线')
 data.model=bytes
 window.campusData=data
 await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))
 await import('./main.js')
}
launch().catch(window.campusFailed)
