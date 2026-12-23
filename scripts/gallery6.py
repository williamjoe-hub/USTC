"""Assemble the offline viewer from matching street-view.mjs prev6 and final6 captures."""
from pathlib import Path
import shutil,json
base=Path(__file__).resolve().parents[1]
page=Path(__file__).with_suffix('.html').read_text('utf8')
rows=json.loads(page.split('const sites=')[1].split('const refs=')[0])
out=base/'output'
(out/'street6').mkdir(parents=True,exist_ok=True)
for key,*rest in rows:
    for v,folder in ((5,'prev6'),(6,'final6')):
        shutil.copyfile(base/'work'/folder/(key+'.jpg'),out/'street6'/f'{key}-{v}.jpg')
(out/'步行对照.html').write_text(page,'utf8')
print('Pairs',len(rows))
