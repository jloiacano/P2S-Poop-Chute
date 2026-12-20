#!/usr/bin/env python3
"""Rebuild previews.html and previews_stamp.js from tools/previews.json and the archive/ folder.
Run after every preview change (add a line to "changes" first).
Order on the page: Current, Latest changes, Archived (every archive/<part>_<version>/ folder;
optional one-line descriptions per folder in "archive_desc")."""
import datetime, hashlib, html, json, os, re, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, 'tools', 'previews.json')))
esc = html.escape

def when(s):
    d = datetime.datetime.fromisoformat(s)
    return d.strftime('%b %d, %H:%M').replace(' 0', ' ')

def size(p):
    n = os.path.getsize(p)
    return f'{n/1048576:.1f} MB' if n > 1048576 else f'{n/1024:.0f} KB'

def mtime(p):
    return datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime('%b %d, %H:%M').replace(' 0', ' ')

def folder_link(pc):
    """Link that opens the folder in File Explorer via the open-folder: link type
    (Desktop\\Claude\\project-kit\\open_folder.vbs, registered once by setup_project.ps1).
    Set "protocol": "" in previews.json to fall back to plain text."""
    proto = cfg.get('protocol', 'open-folder')
    if not proto:
        return f'<span class="fl">{esc(pc)}</span>'
    href = proto + ':' + urllib.parse.quote(pc.replace('\\', '/'), safe='/:')
    return f'<a class="fl" href="{esc(href)}" title="Open in File Explorer">{esc(pc)}</a>'

def folder_rows(folders):
    out = []
    for grp, cls, rel in folders:
        full = os.path.join(ROOT, rel)
        files = [f for f in os.listdir(full) if os.path.isfile(os.path.join(full, f))] if os.path.isdir(full) else []
        latest = max((os.path.getmtime(os.path.join(full, f)) for f in files), default=None)
        stamp = datetime.datetime.fromtimestamp(latest).strftime('%b %d, %H:%M').replace(' 0', ' ') if latest else ''
        pc = cfg['pc_root'] + '\\' + rel.replace('/', '\\')
        out.append(f'<div class="grp {cls}">{esc(grp)}</div><div class="frow">{folder_link(pc)}'
                   f'<button class="cp" data-p="{esc(pc)}" title="Copy {esc(pc)}">Copy path</button>'
                   f'<span>{len(files)} file{"s" if len(files) != 1 else ""} &middot; {stamp}</span></div>')
    return ''.join(out)

def rows(items):
    r = []
    for it in items:
        p = os.path.join(ROOT, it['file'])
        fold = (f'<details class="fold"><summary>Folders ({len(it["folders"])})</summary>{folder_rows(it["folders"])}</details>'
                if it['folders'] else '')
        r.append(f'<tr><td><a href="{esc(it["file"])}">{esc(it["title"])}</a><div class="desc">{esc(it["desc"])}</div>'
                 f'<div class="file">{esc(os.path.basename(it["file"]))}</div>{fold}</td><td>{mtime(p)}</td><td>{size(p)}</td></tr>')
    return ''.join(r)

def archived():
    """Every archive/<part>_<version>/ folder, newest first, read from disk (archive.py fills them)."""
    base = os.path.join(ROOT, 'archive')
    items = []
    for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        full = os.path.join(base, d)
        pages = [f for f in os.listdir(full) if f.endswith('_3d.html')] if os.path.isdir(full) else []
        for f in pages:
            m = re.search(r'<title>(.*?)</title>', open(os.path.join(full, f), encoding='utf-8').read(4096), re.S)
            items.append(dict(file=f'archive/{d}/{f}', title=html.unescape(m.group(1)) if m else f, desc=cfg.get('archive_desc', {}).get(d, ''),
                              folders=[['Archived files', 'ks', f'archive/{d}']]))
    items.sort(key=lambda it: os.path.getmtime(os.path.join(ROOT, it['file'])), reverse=True)
    return items

arch = archived()
stamp = hashlib.sha1(json.dumps(cfg).encode() + json.dumps([a['file'] for a in arch]).encode()
                     + b''.join(open(os.path.join(ROOT, i['file']), 'rb').read() for i in cfg['current'])).hexdigest()[:12]
latest = cfg['changes'][0]
changes = ''.join(f'<li><span>{when(w)}</span> {esc(n)}</li>' for w, n in cfg['changes'][:8])
archived_html = (f'<table class="arch"><tr><th>Preview</th><th>Last built</th><th>Size</th></tr>{rows(arch)}</table>' if arch else
                 '<p class="note">Nothing archived yet. When a part gets a new version, the previous preview, STL and .scad '
                 'move to <code>archive/&lt;part&gt;_&lt;version&gt;/</code> and show up here.</p>')

page = open(os.path.join(ROOT, 'tools', 'previews_template.html')).read()
for k, v in {'__TITLE__': esc(cfg['title']), '__CHANGES__': changes, '__ROWS__': rows(cfg['current']), '__ARCHIVED__': archived_html, '__STAMP__': stamp}.items():
    page = page.replace(k, v)
open(os.path.join(ROOT, 'previews.html'), 'w').write(page)
open(os.path.join(ROOT, 'previews_stamp.js'), 'w').write(
    'window.__previewStamp && window.__previewStamp(' + json.dumps({'stamp': stamp, 'when': when(latest[0]), 'note': latest[1]}) + ');\n')
print('previews.html stamp', stamp)
