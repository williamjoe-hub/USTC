"""Emit the 校史馆 plaque lettering traced from USTC's 2025 front-view photograph.

The 3.9:1 text bounds exclude the small seal. The aligned photograph, secondary
check and trace provenance are recorded in references/historyletter.json.
"""
import json
from functools import lru_cache
from math import sin, cos
from pathlib import Path

@lru_cache(maxsize=1)
def _outline():
    path = Path(__file__).resolve().parents[1] / 'references' / 'historyletter.json'
    return json.loads(path.read_text(encoding='utf8'))

def draw(m, s, x, y, z, w, h, color, a=0):
    """Extruded, closed relief. The plaque faces local -Y, with +Z upward."""
    if ''.join(s.split()) != '校史馆' or w <= 0 or h <= 0:
        return False
    data = _outline()
    left, bottom, right, top = data['bounds']
    u0, v0 = (left + right)/2, (bottom + top)/2
    scale_u, scale_v = w/(right-left), h/(top-bottom)
    c, t = cos(a), sin(a)
    def point(u, v, d):
        du = (u-u0)*scale_u
        return (x+c*du+t*d, y+t*du-c*d, z+(v-v0)*scale_v)
    depth = .035*h
    verts = [point(u, v, d) for d in (depth, 0) for u,v in data['vertices']]
    n = len(data['vertices'])
    fs = list(data['front'])
    fs.extend((k+n, j+n, i+n) for i,j,k in data['front'])
    for ring in data['rings']:
        fs.extend((i, i+n, j+n, j) for i,j in zip(ring,ring[1:]+ring[:1]))
    m.add(verts,fs,color)
    # Only the seal's silhouette can be read at the source's resolution.
    u,v,sw,sh = data['stamp']
    m.box(*point(u,v,depth*.26), sw*scale_u, depth*.52, sh*scale_v, '#7f332e', a)
    return True
