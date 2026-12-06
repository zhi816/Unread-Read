"""產生 pic/archive/tests-09 的圖片總覽，方便使用者挑選滿意的版本。

用法：python3 prompts/tools/make_gallery.py
輸出：
- pic/archive/tests-09/index.html：在 Mac 上用瀏覽器開啟。依「版型／書／版本」分組（與資料夾一致），另列 rejected，
  點縮圖看原圖；每張可勾選「OK」，勾選存在瀏覽器裡，按「複製勾選清單」貼給 Claude。
- pic/archive/tests-09/INDEX.md：同樣分組的 Markdown 版，在 GitHub（含手機 App）的私有倉庫頁面可直接看。
圖片新增或移動後重跑本腳本即可。
"""
import os, glob, html

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = os.path.join(ROOT, 'pic', 'archive', 'tests-09')
TYPES = ['海報', '學習圖卡', '橫幅', '書籤']
VORDER = ['新版', '母圖', '範本-2026-12-03', '舊版']
IMG = ('.png', '.jpg', '.jpeg', '.webp')

def imgs(d):
    return sorted(p for p in glob.glob(os.path.join(d, '*')) if p.lower().endswith(IMG))

def sections():
    """[(版型, [(書, [(版本, [檔])])])]，另附 rejected 與實驗合輯。"""
    out = []
    for t in TYPES:
        books = []
        for b in sorted(os.listdir(os.path.join(T, t))) if os.path.isdir(os.path.join(T, t)) else []:
            vs = [v for v in os.listdir(os.path.join(T, t, b)) if os.path.isdir(os.path.join(T, t, b, v))]
            vs.sort(key=lambda v: VORDER.index(v) if v in VORDER else 99)
            vl = [(v, imgs(os.path.join(T, t, b, v))) for v in vs]
            vl = [(v, f) for v, f in vl if f]
            if vl: books.append((b, vl))
        if books: out.append((t, books))
    # rejected/未選/ 不列入（使用者否決的圖不和新圖放一起）；只列根目錄的文字錯誤圖
    extra = [('rejected（文字錯誤，檔名寫出錯處）', [('', [('', imgs(os.path.join(T, 'rejected')))])]),
             ('實驗合輯', [(b, [('', imgs(os.path.join(T, '實驗合輯', b)))]) for b in sorted(os.listdir(os.path.join(T, '實驗合輯')))] if os.path.isdir(os.path.join(T, '實驗合輯')) else [])]
    return out + [(t, [(b, [(v, f) for v, f in vl if f]) for b, vl in bl]) for t, bl in extra if any(f for b, vl in bl for v, f in vl)]

def main():
    H, M, total = [], ['# 方案九生圖總覽', '', '由 `prompts/tools/make_gallery.py` 產生，依「版型／書／版本」分組；在 Mac 上開 `index.html` 可勾選。', ''], 0
    secs = sections()
    nav = ' '.join(f'<a href="#t{i}">{html.escape(t)}</a>' for i, (t, _) in enumerate(secs))
    for i, (t, books) in enumerate(secs):
        H.append(f'<h2 id="t{i}">{html.escape(t)}</h2>'); M.append(f'## {t}')
        for b, vl in books:
            if b: H.append(f'<h3>{html.escape(b)}</h3>'); M.append(f'### {b}')
            for v, fs in vl:
                if v: H.append(f'<h4>{html.escape(v)}（{len(fs)}）</h4>'); M.append(f'**{v}**（{len(fs)}）')
                H.append('<div class="grid">'); M.append('')
                for f in fs:
                    r = os.path.relpath(f, T); e = html.escape(r); total += 1
                    H.append(f'<figure><a href="{e}" target="_blank"><img loading="lazy" src="{e}"></a>'
                             f'<figcaption><label><input type="checkbox" data-f="{e}"> OK</label> {html.escape(os.path.basename(r))}</figcaption></figure>')
                    M.append(f'<img src="{r.replace(" ", "%20")}" width="180" title="{r}">')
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
