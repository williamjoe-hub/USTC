"""Fine, freestanding school-name reliefs for USTC East. No font dependency.

Old North Gate: Chinese foreground path (zero-based #5) in USTC's official
https://www.ustc.edu.cn/news/images/logo.svg.  The eight individual characters
keep the two distinct handwritten 学 forms and internal counters.
West Gate: the gold relief has a different stroke cut. Its loops were extracted
from the USTC News gate photograph identified in references/gateletter.json,
with the masonry courses used to register the facade plane. Character spacing,
height and depth are estimates. See work/gateletters/ for the geometry study.

Each glyph consists of closed polygons in local X,Z. The first ring is CCW,
subsequent holes CW. Indexed constrained triangles retain their apertures.
"""
from functools import lru_cache
import json
from pathlib import Path


@lru_cache(maxsize=1)
def _outlines():
    source = Path(__file__).resolve().parents[1] / 'references' / 'gateletter.json'
    return json.loads(source.read_text(encoding='utf-8'))


def draw(m, y, z, step, size, c):
    """Drop-in sign generation for gates._sign. The viewer looks toward +Y."""
    data = _outlines()
    # The smaller engraved red letters and the larger gold letters stand
    # different distances in front of the masonry in gates.py.
    west = step > 1.4
    glyphs = data['west' if west else 'north']
    y_front = y - (.023 if west else .016)
    y_back = y + (.054 if west else .038)
    scale = size / data['unit']
    for k, glyph in enumerate(glyphs):
        centre = (k - 3.5) * step
        for rings, triangles in glyph:
            points, edges = [], []
            for ring in rings:
                start = len(points)
                points.extend((centre + u * scale, z + v * scale)
                              for u, v in zip(ring[::2], ring[1::2]))
                end = len(points)
                edges.extend((j, j + 1 if j + 1 < end else start)
                             for j in range(start, end))
            n = len(points)
            verts = [(x, d, h) for d in (y_front, y_back) for x, h in points]
            faces = []
            for a, b, d in zip(triangles[::3], triangles[1::3], triangles[2::3]):
                faces.extend(((a, b, d), (n + d, n + b, n + a)))
            faces.extend((a, a + n, b + n, b) for a, b in edges)
            m.add(verts, faces, c)
