export const $ = s => document.querySelector(s)
export const $$ = s => Array.from(document.querySelectorAll(s))
export const show = (s,value) => $(s).hidden = !value
export const pressed = (s,value) => $(s).setAttribute('aria-pressed',String(value))
export const on = (id,fn) => $(id).onclick = fn
export const icon = (el,name,label) => {
  const paths = {
    search:'M16 16l5 5M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0',
    list:'M8 6h13M8 12h13M8 18h13M3 6h.4M3 12h.4M3 18h.4',
    plus:'M5 12h14M12 5v14', minus:'M5 12h14',
    pin:'M19.5 10c0 5-7.5 12-7.5 12S4.5 15 4.5 10a7.5 7.5 0 0 1 15 0M14.6 10a2.6 2.6 0 1 1-5.2 0 2.6 2.6 0 1 1 5.2 0',
    tree:'M12 2l-7 9h3l-5 7h18l-5-7h3ZM12 18v4',
    sun:'M16.4 12a4.4 4.4 0 1 1-8.8 0 4.4 4.4 0 1 1 8.8 0M12 2v2M2 12h2M12 20v2M20 12h2M5 5l1.4 1.4M17.6 17.6L19 19M19 5l-1.4 1.4M6.4 17.6L5 19',
    moon:'M21 14a9.2 9.2 0 1 1-11-11 9.2 9.2 0 0 0 11 11Z',
    full:'M3 8V3h5M16 3h5v5M21 16v5h-5M8 21H3v-5',
    shrink:'M8 3v5H3M21 8h-5V3M16 21v-5h5M3 16h5v5',
    help:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M9.6 9a2.5 2.5 0 1 1 4.1 2.5c-1 .8-1.7 1.1-1.7 2.4M12 17h.1',
    overview:'M12 2l9 5v10l-9 5-9-5V7ZM3 7l9 5 9-5M12 12v10',
    plan:'M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2ZM9 3v16M15 5v16',
    tour:'M3 7q0-2 2-2h10q2 0 2 2v10q0 2-2 2H5q-2 0-2-2ZM17 10L22 7v10l-5-3',
    walk:'M16 4a2 2 0 1 1-4 0 2 2 0 1 1 4 0M7 13l1-3 4-2 3 4 4 1M12 8l-1 7 4 2 1 5M10 16l-2 4-4 1',
    close:'M6 6l12 12M6 18 18 6',
    left:'M15 5l-7 7 7 7',right:'M9 5l7 7-7 7',up:'M5 15l7-7 7 7',down:'M5 9l7 7 7-7',
    pause:'M9 6v12M15 6v12',play:'M7 4l12 8-12 8Z'
  }
  el.innerHTML = '<svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+paths[name]+'"/></svg>'
  if (label) {el.title = label;el.setAttribute('aria-label',label)}
}
export function setupUI() {
  $$('[data-icon]').forEach(el=>icon(el,el.dataset.icon))
  on('#help',()=>$('#guide').showModal())
  on('#close',()=>$('#guide').close())
  on('#guide',e=>{if(e.target===$('#guide') && e.offsetX<0)$('#guide').close()})
  show('#full',document.fullscreenEnabled)
  on('#full',async()=>{
    if(document.fullscreenElement) await document.exitFullscreen()
    else await document.documentElement.requestFullscreen()
  })
  document.onfullscreenchange=()=>document.fullscreenElement ?
    icon($('#full'),'shrink','退出全屏') : icon($('#full'),'full','全屏')
}
const aliases = [['北门','黄山路北门','黄山路校门'],['西门','金寨路西门','伸缩门'],['东区活动中心','东活','东区学生活动中心','东区师生活动中心','学生活动中心','师生活动中心','校博物馆'],['东区学生食堂','东区食堂','208','东食堂'],['人文与社会科学学院','人文楼','人文学院'],['少年班学院','少年班','少院','204','SGY'],['第一教学楼','一教','1教','201'],['第五教学楼','王璞楼','五教','5教'],['第二教学楼','二教','2教','205'],['第三教学楼','三教','3教'],['图书馆','图书楼'],['田径场','操场'],['郭沫若','郭老'],['眼镜湖','眼睛湖']]
export function searchUI(places,focus) {
  const input=$('#query'), menu=$('#menu'), box=$('#search'), results=$('#results')
  const groups=['全部',...new Set(places.map(p=>p.group))]
  let group=groups[0], highlight=-1, list=[]
  const close=()=>{
    menu.hidden=true; box.classList.remove('open'); input.setAttribute('aria-expanded','false')
    input.blur(); input.value=''; group=groups[0]; input.removeAttribute('aria-activedescendant')
  }
  const update=()=>{
    const term=input.value.trim().toLowerCase()
    highlight=-1;input.removeAttribute('aria-activedescendant')
    $$('#filters button').forEach(b=>b.setAttribute('aria-pressed',String(b.textContent===group)))
    // Building numbers and names take precedence over a substring of an OSM id.
    const exact=[], matches=[], ids=[]
    for(const p of places){
      if(group!==groups[0]&&p.group!==group)continue
      const words=[p.name,p.group,...(p.aliases||[]),...aliases.filter(a=>a[0]==='北门'?p.name===a[0]:p.name.includes(a[0])).flat()]
      if(term&&(String(p.id)===term||words.some(w=>w.toLowerCase()===term)))exact.push(p)
      else if(words.some(w=>w.toLowerCase().includes(term)))matches.push(p)
      else if(String(p.id).includes(term))ids.push(p)
    }
    list=exact.concat(matches,ids)
    results.replaceChildren()
    if(!list.length) {const p=document.createElement('p');p.textContent='没有找到相关地点';results.append(p)}
    list.forEach((p,i)=>{
      const el=document.createElement('button')
      el.setAttribute('role','option');el.id='option-'+i
      icon(el,'pin');el.append(p.name)
      const tag=document.createElement('small');tag.textContent=p.group;el.append(tag)
      el.onclick=()=>{close();focus(p)}
      results.append(el)
    })
    results.scrollTop=0
  }
  groups.forEach(g=>{
    const el=document.createElement('button');el.textContent=g
    el.onclick=()=>{group=g;update()};$('#filters').append(el)
  })
  const open=()=>{
    if(!menu.hidden)return
    box.classList.add('open');menu.hidden=false;input.setAttribute('aria-expanded','true');update()
  }
  input.onfocus=open;input.onclick=open;input.oninput=()=>{group=groups[0];update()}
  on('#browse',()=>menu.hidden?input.focus():close())
  document.addEventListener('pointerdown',e=>{if(!menu.hidden&&!box.contains(e.target))close()})
  document.addEventListener('keydown',e=>{
    if(e.key==='/'&&menu.hidden&&!$('#guide').open){e.preventDefault();input.focus()}
    if(menu.hidden)return
    if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();close();return}
    if(document.activeElement!==input||e.isComposing||!list.length)return
    if(e.key==='Enter'){e.preventDefault();results.children[Math.max(highlight,0)].click()}
    if(!['ArrowDown','ArrowUp'].includes(e.key))return
    e.preventDefault()
    highlight=e.key==='ArrowDown'?(highlight+1)%list.length:(highlight>0?highlight-1:list.length-1)
    Array.from(results.children).forEach((el,i)=>el.setAttribute('aria-selected',String(i===highlight)))
    const el=results.children[highlight];input.setAttribute('aria-activedescendant',el.id)
    el.scrollIntoView({block:'nearest'})
  })
}
