"""Verify the published chunks reproduce the exact GLB used by the offline edition."""
from pathlib import Path
import gzip,hashlib,json
docs=Path('docs')
info=json.loads((docs/'manifest.json').read_text(encoding='utf-8'))
blocks=[]
for item in info['chunks']:
    b=(docs/'data'/(item['hash'][:16]+'.bin')).read_bytes()
    assert len(b)==item['size'] and hashlib.sha256(b).hexdigest()==item['hash']
    blocks.append(b)
assert gzip.decompress(b''.join(blocks))==Path('output/USTC-East.glb').read_bytes()
assert len(info['places'])>=140 and len(info['plan']['obstacles'])>=2400
assert 'campus.js' not in (docs/'index.html').read_text(encoding='utf-8')
for f in ['viewer.js','map.css','splash.css','old_gate.webp','THREE-LICENSE.txt']:
    assert (docs/f).stat().st_size
print('Verified',len(info['places']),'destinations and',len(blocks),'model chunks')
