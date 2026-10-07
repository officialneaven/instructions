#!/usr/bin/env python3
"""
sync-md-html.py — Đồng bộ .md → .html liên tục cho thư mục instruction.

Quy tắc (theo yêu cầu của Danny):
  .md là source of truth. Mỗi khi đọc/sửa .md, file .html tương ứng
  phải được cập nhật theo. Script này render mọi .md thành .html
  với style thống nhất.

Cách dùng:
  python3 sync-md-html.py              # render 1 lần toàn bộ
  python3 sync-md-html.py --watch      # theo dõi liên tục, .md đổi → render lại
  python3 sync-md-html.py <file.md>    # render 1 file
"""
import sys, os, time, hashlib
from datetime import datetime, timedelta, timezone
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """
:root{--bg:#f8fafc;--card:#fff;--border:#e2e8f0;--text:#0f172a;--muted:#64748b;--accent:#2563eb}
*{box-sizing:border-box}
body{font-family:-apple-system,'Segoe UI',Roboto,Arial,sans-serif;background:var(--bg);color:var(--text);margin:0;line-height:1.7;overflow-wrap:anywhere}
.wrap{max-width:960px;margin:0 auto;padding:32px 24px 80px}
a{color:var(--accent)}
h1{font-size:26px;letter-spacing:-.02em;border-bottom:2px solid var(--border);padding-bottom:12px}
h2{font-size:20px;margin-top:36px;border-bottom:1px solid var(--border);padding-bottom:8px}
h3{font-size:16px;margin-top:28px}
code{background:#f1f5f9;border:1px solid var(--border);border-radius:5px;padding:1px 6px;font-size:.88em;font-family:ui-monospace,Menlo,monospace;overflow-wrap:anywhere}
pre{background:#0f172a;color:#e2e8f0;border-radius:10px;padding:16px 20px;overflow-x:auto}
pre code{background:none;border:0;color:inherit;padding:0}
table{border-collapse:collapse;width:100%;font-size:14px;margin:16px 0}
.table-scroll{overflow-x:auto;margin:16px 0}
.table-scroll table{min-width:640px;margin:0}
th,td{border:1px solid var(--border);padding:9px 13px;text-align:left;vertical-align:top}
td code{overflow-wrap:anywhere}
th{background:#f1f5f9;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
blockquote{border-left:4px solid var(--accent);background:#eff6ff;margin:16px 0;padding:12px 18px;border-radius:0 8px 8px 0}
.meta{color:var(--muted);font-size:12.5px;margin-bottom:24px}
.nav{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:10px 18px;font-size:13px;margin-bottom:24px}
"""

HTML_SHELL = """<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{css}</style></head>
<body><div class="wrap">
<div class="nav">📁 <a href="{home_link}">instruction</a> · {crumb}</div>
<div class="meta">Tự động render từ <code>{src}</code> · {stamp} · .md là bản chuẩn</div>
{body}
</div></body></html>"""

def render_one(md_path):
    with open(md_path, encoding='utf-8') as f:
        src = f.read()
    body = markdown.markdown(src, extensions=['tables', 'fenced_code', 'toc'])
    body = body.replace('<table>', '<div class="table-scroll"><table>').replace('</table>', '</table></div>')
    title = src.lstrip('#').split('\n', 1)[0].strip('# \n')[:80] or os.path.basename(md_path)
    rel = os.path.relpath(md_path, ROOT)
    crumb = ' / '.join(rel.split(os.sep)[:-1]) or 'gốc'
    stamp = datetime.now(timezone(timedelta(hours=7))).strftime('%Y-%m-%d %H:%M') + ' (Asia/Saigon)'
    home_link = os.path.relpath(os.path.join(ROOT, 'README.html'), os.path.dirname(os.path.abspath(md_path))).replace(os.sep, '/')
    html = HTML_SHELL.format(title=title, css=CSS, crumb=crumb, src=rel, stamp=stamp, body=body, home_link=home_link)
    out = os.path.splitext(md_path)[0] + '.html'
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    return out

def all_md():
    out = []
    for dp, dirs, fns in os.walk(ROOT):
        dirs[:] = [name for name in dirs if name not in {'scripts', '-old', '.git', 'node_modules', '.venv'}]
        for fn in fns:
            if fn.endswith('.md'):
                out.append(os.path.join(dp, fn))
    return sorted(out)

def sync_once(files=None):
    files = files or all_md()
    for p in files:
        out = render_one(p)
        print('render:', os.path.relpath(out, ROOT))

def watch():
    print('Theo dõi', ROOT, '— sửa .md bất kỳ, .html sẽ tự cập nhật. Ctrl+C để dừng.')
    mtimes = {}
    while True:
        for p in all_md():
            mt = os.path.getmtime(p)
            if mtimes.get(p) != mt:
                mtimes[p] = mt
                out = render_one(p)
                print(time.strftime('%H:%M:%S'), 'cập nhật:', os.path.relpath(out, ROOT))
        time.sleep(2)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--watch':
        watch()
    elif len(sys.argv) > 1:
        sync_once([os.path.abspath(path) for path in sys.argv[1:]])
    else:
        sync_once()
