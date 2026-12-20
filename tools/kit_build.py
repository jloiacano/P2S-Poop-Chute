#!/usr/bin/env python3
"""Shared build steps for this project's parts: .scad -> STL -> mesh JSON -> tools/part_template.html.

Each tools/build_<part>.py sets VERSION, CHANGE and the page text, then calls build(...).
The STL in stl/ and the preview in preview/ always come from the same openscad run.
"""
import html, json, math, os, re, struct, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'tools', 'part_template.html')
THREE = os.path.join(ROOT, 'tools', 'vendor', 'three.min.js')


def scad_vars(text):
    """Top-level `name = number;` assignments from a .scad file."""
    return {m[0]: float(m[1]) for m in re.findall(r'^(\w+)\s*=\s*(-?[\d.]+)\s*;', text, re.M)}


def read_stl(path):
    """Triangles [(x,y,z)*3, ...] from a binary or ASCII STL."""
    data = open(path, 'rb').read()
    n = struct.unpack('<I', data[80:84])[0] if len(data) >= 84 else 0
    if len(data) == 84 + 50 * n:
        tri = []
        for i in range(n):
            vals = struct.unpack('<12f', data[84 + 50 * i: 84 + 50 * i + 48])
            tri += [tuple(vals[3:6]), tuple(vals[6:9]), tuple(vals[9:12])]
        return tri
    return [tuple(map(float, l.split()[1:])) for l in data.decode().splitlines() if l.strip().startswith('vertex')]


def write_stl(path, tri, header):
    with open(path, 'wb') as f:
        f.write(header.encode()[:80].ljust(80, b' ')); f.write(struct.pack('<I', len(tri) // 3))
        for i in range(0, len(tri), 3):
            a, b, c = tri[i:i + 3]
            u = [b[j] - a[j] for j in range(3)]; w = [c[j] - a[j] for j in range(3)]
            n = [u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]]
            L = math.sqrt(sum(x*x for x in n)) or 1
            f.write(struct.pack('<12fH', *[x / L for x in n], *a, *b, *c, 0))


def run_scad(scad):
    """openscad -> triangles. Returns (triangles, openscad stderr)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = os.path.join(td, 'm.stl')
        r = subprocess.run(['openscad', '--export-format', 'asciistl', '-o', tmp, scad], check=True, capture_output=True, text=True)
        return read_stl(tmp), r.stderr


def mesh(tri):
    idx, verts, faces = {}, [], []
    for p in tri:
        k = tuple(round(c, 4) for c in p)
        if k not in idx:
            idx[k] = len(verts); verts.append(k)
        faces.append(idx[k])
    return verts, faces


def bounds(tri):
    return [min(p[i] for p in tri) for i in range(3)], [max(p[i] for p in tri) for i in range(3)]


def overall_dims(lo, hi, src='worked out'):
    """Three callouts for the bounding box, drawn just outside the part."""
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    g = max(hi[i] - lo[i] for i in range(3)) * 0.06
    return [
        dict(name='Overall X', short='X', v=x1 - x0, src=src, a=[x0, y0 - g, z0], b=[x1, y0 - g, z0],
             ext=[[[x0, y0, z0], [x0, y0 - g * 1.2, z0]], [[x1, y0, z0], [x1, y0 - g * 1.2, z0]]]),
        dict(name='Overall Y', short='Y', v=y1 - y0, src=src, a=[x1 + g, y0, z0], b=[x1 + g, y1, z0],
             ext=[[[x1, y0, z0], [x1 + g * 1.2, y0, z0]], [[x1, y1, z0], [x1 + g * 1.2, y1, z0]]]),
        dict(name='Overall Z', short='Z', v=z1 - z0, src=src, a=[x1 + g, y0, z0], b=[x1 + g, y0, z1],
             ext=[[[x1, y0, z1], [x1 + g * 1.2, y0, z1]]]),
    ]


def render(out, tri, version, title, search, parts_meta, dims, labels, about, notes, printing, views=None, show_lo_hi=None):
    """Write a preview page. parts_meta: [(id, name, colour)] for one mesh; tri is that mesh."""
    verts, faces = mesh(tri)
    lo, hi = show_lo_hi or bounds(tri)
    c = [(lo[i] + hi[i]) / 2 for i in range(3)]
    c[2] = (lo[2] + hi[2]) / 2
    size = max(hi[i] - lo[i] for i in range(3))
    pid, pname, col = parts_meta
    data = dict(parts=[dict(id=pid, name=pname, color=col, v=[round(x, 3) for p in verts for x in p], f=faces)],
                dims=[{k: (round(v, 3) if isinstance(v, float) else v) for k, v in d.items()} for d in dims],
                labels=labels, views=views or [],
                view=dict(c=[round(x, 2) for x in c], size=round(size, 2), grid=int(math.ceil(size * 1.6 / 10) * 10)))
    show = f'    <label class="chk"><input type="checkbox" id="{pid}" checked> <span class="sw" style="background:{col}"></span> {html.escape(pname)}</label>'
    page = open(TEMPLATE, encoding='utf-8').read()
    nest = sum(1 for d in dims if d.get('est'))
    for k, v in {'__VERSION__': version, '__TITLE__': html.escape(title), '__SEARCH__': html.escape(search),
                 '__SHOW__': show, '__NEST__': str(nest), '__ABOUT__': about, '__NOTES__': notes, '__PRINT__': printing}.items():
        page = page.replace(k, v)
    page = page.replace('__DATA__', json.dumps(data, separators=(',', ':')))
    page = page.replace('<script>__THREE__</script>', '<script>' + open(THREE, encoding='utf-8').read() + '</script>')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    return len(faces) // 3


def build(part, version, header, page):
    """cad/<part>.scad -> stl/<part>.stl + preview/<part>_3d.html. page(V, lo, hi) returns render() kwargs."""
    scad = os.path.join(ROOT, 'cad', f'{part}.scad')
    tri, _ = run_scad(scad)
    write_stl(os.path.join(ROOT, 'stl', f'{part}.stl'), tri, header)
    V = scad_vars(open(scad, encoding='utf-8').read())
    lo, hi = bounds(tri)
    n = render(os.path.join(ROOT, 'preview', f'{part}_3d.html'), tri, version, **page(V, lo, hi))
    print('wrote', f'stl/{part}.stl', f'preview/{part}_3d.html', n, 'triangles', [round(hi[i] - lo[i], 2) for i in range(3)])
