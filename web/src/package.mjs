// Rebuild with Node.js. The viewer itself needs no server or network.
import fs from 'node:fs'
import {planData} from './paths.mjs'
import { fileURLToPath } from 'node:url'
import { gzipSync } from 'node:zlib'
process.chdir(fileURLToPath(new URL('..',import.meta.url)))
if (!process.argv.includes('--data')) {
  const {build} = await import('esbuild')
  await build({entryPoints:['src/main.js'],bundle:true,minify:true,format:'iife',
    outfile:'atlas.js',target:['chrome100','firefox113','safari16.4']})
  fs.copyFileSync('node_modules/three/LICENSE','THREE-LICENSE.txt')
}
if (!process.argv.includes('--app')) {
  const places = JSON.parse(fs.readFileSync('../output/places.json','utf8').replace(/^\uFEFF/,''))
  if (!Array.isArray(places) || !places.length) throw Error('No places')
  const model = fs.readFileSync('../output/USTC-East.glb')
  if(model.toString('ascii',0,4)!=='glTF'||model.readUInt32LE(8)!==model.length)throw Error('Incomplete GLB')
  const payload = gzipSync(model,{level:6}).toString('base64')
  fs.writeFileSync('campus.js','window.campusData='+JSON.stringify({places,model:payload,plan:planData()})+';\n')
  console.log(places.length,'places,',(model.length/1e6).toFixed(1),'MB GLB,',(payload.length/1e6).toFixed(1),'MB encoded')
}

