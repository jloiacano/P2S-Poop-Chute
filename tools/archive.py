#!/usr/bin/env python3
"""Archive the previous version of a part before a build overwrites it.

Each preview carries <meta name="kit:version" content="vX.Y">. When a build script is about to write a
different version, archive_previous() copies the outgoing preview, STL and .scad to
archive/<part>_<old version>/ (files renamed with the version), where build_index.py lists them
under ARCHIVED. The .scad comes from the last git commit when there is one, because the working copy
has usually been edited for the new version already.
"""
import os, re, shutil, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def preview_version(path):
    if not os.path.exists(path):
        return None
    m = re.search(r'<meta name="kit:version" content="([^"]+)"', open(path, encoding='utf-8').read(4096))
    return m.group(1) if m else None


def archive_previous(part, new_version, stls=None):
    """part: base name used in cad/<part>.scad and preview/<part>_3d.html. stls: STL base names (default [part])."""
    prev = os.path.join(ROOT, 'preview', f'{part}_3d.html')
    old = preview_version(prev)
    if not old or old == new_version:
        return None
    dest = os.path.join(ROOT, 'archive', f'{part}_{old}')
    os.makedirs(dest, exist_ok=True)
    shutil.copy2(prev, os.path.join(dest, f'{part}_{old}_3d.html'))
    for s in stls or [part]:
        src = os.path.join(ROOT, 'stl', f'{s}.stl')
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(dest, f'{s}_{old}.stl'))
    scad_rel = f'cad/{part}.scad'
    r = subprocess.run(['git', '-C', ROOT, 'show', f'HEAD:{scad_rel}'], capture_output=True)
    scad = r.stdout if r.returncode == 0 else open(os.path.join(ROOT, scad_rel), 'rb').read()
    open(os.path.join(dest, f'{part}_{old}.scad'), 'wb').write(scad)
    print('archived', part, old, '->', os.path.relpath(dest, ROOT))
    return dest
