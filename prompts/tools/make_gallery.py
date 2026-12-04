"""產生 pic/tests/09 的圖片總覽，方便使用者挑選滿意的版本。

用法：python3 prompts/tools/make_gallery.py
輸出：
- pic/tests/09/index.html：在 Mac 上用瀏覽器開啟。按書、版本（新版／舊版 v1／rejected）、版型分組，
  點縮圖看原圖；每張可勾選「OK」，勾選存在瀏覽器裡，按「複製勾選清單」貼給 Claude。
- pic/tests/09/INDEX.md：同樣分組的 Markdown 版，在 GitHub（含手機 App）的私有倉庫頁面可直接看。
圖片新增或移動後重跑本腳本即可。
"""
import os, glob, html

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = os.path.join(ROOT, 'pic', 'tests', '09')
BOOKS = [('chaos', 'NO.01 渾沌'), ('nietzsche', 'NO.02 當尼采哭泣'), ('time', 'NO.03 時間的秩序'),
         ('paradox', 'NO.04 悖論'), ('freewill', 'NO.05 我們真的有自由意志嗎？'), ('webb', 'NO.06 詹姆斯·韋伯太空望遠鏡'),
         ('grief', 'NO.07 悲傷幾何學'), ('gravity', 'NO.08 重力簡史')]
TYPES = [('poster', '海報 2:3'), ('card', '學習圖卡 3:4'), ('k', '學習圖卡 3:4'), ('banner', '橫幅 16:9'),
         ('bookmarks', '書籤'), ('bookmark', '書籤'), ('bm', '書籤'), ('sheet', '實驗合輯')]
IMG = ('.png', '.jpg', '.jpeg', '.webp')

def imgs(pattern):
    return sorted(p for p in glob.glob(os.path.join(T, pattern)) if p.lower().endswith(IMG))

def type_of(name):
    n = name.split('/')[-1]
    for k in ['01-'] + [b + '-' for b, _ in BOOKS]:  # 渾沌母圖 01-poster-01.jpg；rejected 的 <書>-poster-…
        if n.startswith(k): n = n[len(k):]; break
    for t, label in TYPES:
        if n.startswith(t + '-') or n.startswith(t): return label
    return '其他'

def groups(key):
    g = []
    if key == 'chaos':
        g.append(('新版（依分析 md）', imgs('chaos/*')))
        g.append(('知識卡（2026-12-03，使用者指定的範本）', imgs('chaos-k/*')))
        g.append(('母圖與書籤（最早定稿）', imgs('01-*')))
        g.append(('早期實驗合輯', imgs('chaos-sheets/*')))
    else:
        g.append(('新版（依分析 md）', imgs(f'{key}/*')))
        g.append(('舊版 v1', imgs(f'{key}-v1/*')))
    g.append(('rejected（文字錯誤，檔名寫出錯處）', imgs(f'rejected/{key}-*')))
    return [(t, l) for t, l in g if l]

def by_type(files):
    out = {}
    for f in files: out.setdefault(type_of(os.path.relpath(f, T)), []).append(f)
    order = ['海報 2:3', '學習圖卡 3:4', '橫幅 16:9', '書籤', '實驗合輯', '其他']
    return [(k, out[k]) for k in order if k in out]

def main():
    H, M, total = [], ['# 方案九生圖總覽', '', '由 `prompts/tools/make_gallery.py` 產生；在 Mac 上開 `index.html` 可勾選。', ''], 0
    nav = ' '.join(f'<a href="#{k}">{html.escape(z)}</a>' for k, z in BOOKS)
    for key, zh in BOOKS:
        H.append(f'<h2 id="{key}">{html.escape(zh)}</h2>'); M.append(f'## {zh}')
        for title, files in groups(key):
            H.append(f'<h3>{html.escape(title)}（{len(files)}）</h3>'); M.append(f'### {title}（{len(files)}）')
            for tl, fs in by_type(files):
                H.append(f'<h4>{tl}</h4><div class="grid">'); M.append(f'**{tl}**'); M.append('')
                for f in fs:
                    r = os.path.relpath(f, T); e = html.escape(r); total += 1
                    H.append(f'<figure><a href="{e}" target="_blank"><img loading="lazy" src="{e}"></a>'
                             f'<figcaption><label><input type="checkbox" data-f="{e}"> OK</label> {html.escape(os.path.basename(r))}</figcaption></figure>')
                    M.append(f'<img src="{r}" width="180" title="{r}">')
                H.append('</div>'); M.append('')
    page = f'''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>生圖總覽</title><style>
:root{{--bg:#fff;--fg:#171717;--mute:#777;--line:#ddd}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151515;--fg:#eee;--mute:#999;--line:#333}}}}
body{{background:var(--bg);color:var(--fg);font:14px/1.5 -apple-system,"PingFang TC",sans-serif;margin:0 16px 80px}}
nav{{position:sticky;top:0;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--line);z-index:2;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center}}
nav a{{color:var(--fg)}} button{{font:inherit;padding:4px 10px}}
h2{{margin-top:40px;border-bottom:2px solid var(--fg)}} h3{{margin:24px 0 4px}} h4{{margin:12px 0 6px;color:var(--mute);font-weight:500}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}}
figure{{margin:0}} img{{width:100%;border:1px solid var(--line);background:#fff}} figcaption{{font-size:12px;color:var(--mute);word-break:break-all}}
figure:has(input:checked) img{{outline:3px solid #0FA05C}}
</style></head><body>
<nav>{nav} <span id="cnt"></span> <button id="copy">複製勾選清單</button> <button id="clear">清除勾選</button></nav>
<p>共 {total} 張。點縮圖看原圖；勾選 OK 會存在這個瀏覽器裡，挑完按「複製勾選清單」貼給 Claude。</p>
{''.join(H)}
<script>
const K='ur-gallery-ok';let S={{}};try{{S=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(e){{}}
const boxes=[...document.querySelectorAll('input[data-f]')];
const upd=()=>{{document.getElementById('cnt').textContent='已勾選 '+boxes.filter(b=>b.checked).length+' 張';try{{localStorage.setItem(K,JSON.stringify(S))}}catch(e){{}}}};
boxes.forEach(b=>{{b.checked=!!S[b.dataset.f];b.onchange=()=>{{if(b.checked)S[b.dataset.f]=1;else delete S[b.dataset.f];upd()}}}});
document.getElementById('copy').onclick=async()=>{{const t=boxes.filter(b=>b.checked).map(b=>b.dataset.f).join('\\n');
try{{await navigator.clipboard.writeText(t);alert('已複製 '+t.split('\\n').filter(Boolean).length+' 張')}}catch(e){{prompt('複製下面清單',t)}}}};
document.getElementById('clear').onclick=()=>{{if(confirm('清除全部勾選？')){{S={{}};boxes.forEach(b=>b.checked=false);upd()}}}};
upd();
</script></body></html>'''
    open(os.path.join(T, 'index.html'), 'w', encoding='utf-8').write(page)
    open(os.path.join(T, 'INDEX.md'), 'w', encoding='utf-8').write('\n'.join(M) + '\n')
    print(total, 'images')

if __name__ == '__main__':
    main()
