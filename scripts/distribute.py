"""Release artifacts. Only package source directories and validated build outputs."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED
import shutil,hashlib
out=Path('dist')
out.mkdir(exist_ok=True)
for f in ['USTC-East_v006.blend','USTC-East.glb']:
    shutil.copyfile(Path('output')/f,out/f)
def archive(name,files):
    with ZipFile(out/name,'x') as z:
        for f in sorted(files):
            if not f.is_file() or {'node_modules','__pycache__','.test','.git'}.intersection(f.parts):continue
            compress=ZIP_STORED if f.suffix in ('.jpg','.png','.webp','.blend') else ZIP_DEFLATED
            z.write(f,'USTCCampus/'+f.as_posix(),compress_type=compress,compresslevel=3)
    with ZipFile(out/name) as z:
        assert z.testzip() is None
        assert 'USTCCampus/web/index.html' in z.namelist()
        if 'project' in name:assert sum(f.endswith('.blend') for f in z.namelist())==32
archive('USTC-East-v6-web.zip',[Path('web')/f for f in ['index.html','map.css','atlas.js','campus.js','THREE-LICENSE.txt']]+[Path('README.md')])
archive('USTC-East-v6-project.zip',[Path('README.md')]+[f for top in ['scripts','references','assets','output','web'] for f in Path(top).rglob('*')])
lines=[]
for p in sorted(out.iterdir()):
    with p.open('rb') as f:lines.append(hashlib.file_digest(f,'sha256').hexdigest()+'  '+p.name)
(out/'SHA256SUMS.txt').write_text('\n'.join(lines)+'\n',encoding='utf8')
print(*lines,sep='\n')
