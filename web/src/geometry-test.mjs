// Collision tests run in Node, where there is no browser texture decoder.
// Remove only material texture links in a temporary copy. Preserve the same
// vertex buffers, index buffers, transforms, animation channels and masks.
// The full asset with all images is exercised in Chromium and Blender.
export function geometryBytes(file){
  const bytes=Buffer.from(file)
  const n=bytes.readUInt32LE(12)
  const g=JSON.parse(bytes.subarray(20,20+n).toString('utf8'))
  for(const m of g.materials){
    delete m.normalTexture
    delete m.pbrMetallicRoughness.baseColorTexture
  }
  delete g.images;delete g.textures
  const header=Buffer.from(JSON.stringify(g),'utf8')
  if(header.length>n)throw new Error('Unexpected glTF header size')
  bytes.fill(32,20,20+n)
  header.copy(bytes,20)
  return bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength)
}