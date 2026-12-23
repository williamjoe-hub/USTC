// Build the GitHub Pages site. The original file:// viewer remains a separate target.
import fs from 'node:fs'
import {fileURLToPath} from 'node:url'
import {createHash} from 'node:crypto'
import {build} from 'esbuild'
process.chdir(fileURLToPath(new URL('../',import.meta.url)))
const dir='../docs/'
fs.mkdirSync(dir+'data',{recursive:true})
if(process.argv.includes('--data')){
 const input=process.argv[process.argv.indexOf('--data')+1]||'campus.js'
 const raw=fs.readFileSync(input,'utf8').trim()
 const data=JSON.parse(raw.slice('window.campusData='.length,-1))
 const bytes=Buffer.from(data.model,'base64')
 delete data.model
 const step=3*1024*1024
 data.chunks=[]
 for(let i=0;i<bytes.length;i+=step){
   const chunk=bytes.subarray(i,i+step)
   const hash=createHash('sha256').update(chunk).digest('hex')
   fs.writeFileSync(dir+'data/'+hash.slice(0,16)+'.bin',chunk)
   data.chunks.push({hash,size:chunk.length})
 }
 fs.writeFileSync(dir+'manifest.json',JSON.stringify(data))
 console.log(data.chunks.length,bytes.length)
}
if(!process.argv.includes('--data-only')){
 const template=fs.readFileSync('index.html','utf8')
 const loader=fs.readFileSync('splash/loader.html','utf8')
 const html=template.replace(/<section id="loading">.*?<\/section>/,loader)
  .replace('<script defer src="campus.js"></script>','')
  .replace('src="atlas.js"','src="viewer.js"')
  .replace('</head>','<meta name="description" content="在线步行探索中国科学技术大学东校区。走进老北门，穿过樱花大道，沿途参观一教、少年班和东活。非官方三维校园模型。">\n<link rel="preload" href="old_gate.webp" as="image">\n<link rel="stylesheet" href="splash.css">\n</head>')
 fs.writeFileSync(dir+'index.html',html)
 fs.writeFileSync(dir+'.nojekyll','')
 for(const name of ['map.css','THREE-LICENSE.txt'])fs.copyFileSync(name,dir+name)
 for(const name of fs.readdirSync('splash'))if(name!=='loader.html')fs.copyFileSync('splash/'+name,dir+name)
 await build({absWorkingDir:process.cwd(),entryPoints:['src/online.js'],bundle:true,minify:true,format:'iife',outfile:dir+'viewer.js',target:['chrome100','firefox113','safari16.4']})
}
