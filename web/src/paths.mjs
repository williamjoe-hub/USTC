// Compact, north-up plan for the walking inset. The same source identifiers are
// used by the terrain builder. Coordinates are the local east/north metre grid.
import fs from 'node:fs'
export function planData(){
  const path='../references/ways.json'
  if(!fs.existsSync(path))return null
  const source=JSON.parse(fs.readFileSync(path,'utf8').replace(/^\uFEFF/,''))
  const absent=new Set(JSON.parse(fs.readFileSync('../output/retired.json','utf8')).map(String))
  const rings=new Map(source.map(w=>[String(w.id),w.q]))
  const get=i=>rings.get(String(i))
  const ground=get(262614785)
  if(!ground)return null
  const lakes=[290098995,290098996,306373626].map(get).filter(Boolean)
  const works=JSON.parse(fs.readFileSync('../references/works5.json','utf8')).boundary
  const islands=[840391562].map(get).filter(Boolean)
  const bridges=[],roads=[],buildings=[]
  for(const {id,q,t} of source){
    if(['308701268','365518967'].includes(String(id)))continue
    if(t.bridge)bridges.push(q)
    if(t.highway&&!t.tunnel&&!['primary','secondary','footway','steps','path'].includes(t.highway))roads.push(q)
    if(t.building&&t.building!=='no'&&!absent.has(String(id)))buildings.push(q)
  }
  const obstacles=JSON.parse(fs.readFileSync('../output/street-collision.json','utf8'))
  for(const [x,y,h] of JSON.parse(fs.readFileSync('../output/planting.json','utf8'))){
    obstacles.push([x,y,x,y,Math.min(.31,h*.020),3.8,'tree'])
  }
  return {ground,lakes,islands,bridges,roads,buildings,works,obstacles}
}
