"""Actual entrance lettering traced from photographs. No font dependency.

Contours in the local x, z plane are paired with constrained triangulations.
The three-character library title excludes the small signature from its fit box.
For photo credits and the occluded parts of the auditorium sign, see the JSON.
"""
from functools import lru_cache
import json
from math import sin, cos
from pathlib import Path

@lru_cache(maxsize=1)
def _read():
    p = Path(__file__).resolve().parents[1] / "references" / "libraryletter.json"
    return json.loads(p.read_text(encoding="utf8"))

def draw(m, s, x, y, z, w, h, color, a=0):
    """Build a closed metal relief with the same anchor and rotation as Mesh.text."""
    key = "".join(s.split())
    if key not in ("图书馆", "水上报告厅", "H2OAuditorium") or w <= 0 or h <= 0:
        return False
    data = _read()[key]
    left,bottom,right,top = data["bounds"]
    u0,v0 = (left+right)*.5, (bottom+top)*.5
    sx,sz = w/(right-left),h/(top-bottom)
    ca,sa = cos(a),sin(a)
    front = .041 if key=="图书馆" else .023
    # Sink back into the cladding, including the clearance in featured.py.
    back = -.104 if key=="图书馆" else -.052
    def place(u,v,depth):
        du=(u-u0)*sx
        return (x+du*ca+depth*sa, y+du*sa-depth*ca, z+(v-v0)*sz)
    xy=data["vertices"]
    n=len(xy)
    verts=[place(u,v,d) for d in (back, front) for u,v in xy]
    faces=[(i+n,j+n,k+n) for i,j,k in data["front"]]
    faces.extend((k,j,i) for i,j,k in data["front"])
    for r in data["rings"]:
        faces.extend((i,j,j+n,i+n) for i,j in zip(r,r[1:]+r[:1]))
    m.add(verts,faces,color)
    return True
