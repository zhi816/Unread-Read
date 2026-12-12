#!/usr/bin/env python3
"""重建選片網頁：掃 pic/<平台>/ 的圖，做 1100px 縮圖到 <工作資料夾>/img/，
把圖片資料寫回 <工作資料夾>/index.html 的 <script id="imgdata">，並列出要發布的檔案到 files.json。

用法：build_picker.py <工作資料夾> [--new <清單檔：本輪新圖的 pic 相對路徑，一行一個>]
沒給 --new 時沿用 index.html 原本標「新」的圖。
"""
import argparse, hashlib, json, os, re, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
PIC = ROOT / 'pic'
PLAT = {'aimode': 'AI 模式', 'flow': 'Flow', 'jimeng': '即夢', 'chatgpt': 'ChatGPT'}
SUBJ_VAR = {'物理': '--phy', '數學': '--math', '心理學': '--psy', '哲學': '--phi'}
RX = re.compile(r'<script id="imgdata" type="application/json">(.*?)</script>', re.S)


def books():
    out = {}
    for p in sorted((ROOT / 'books').glob('[0-9][0-9]-*.md')):
        t = p.read_text()
        zh = re.search(r'^zh:\s*(.+?)\s*(#.*)?$', t, re.M)
        sj = re.search(r'^subject:\s*(\S+)', t, re.M)
        out[p.name[:2]] = (f'{p.name[:2]} {zh.group(1).strip(chr(34))}' if zh else p.stem, SUBJ_VAR.get(sj.group(1) if sj else ''))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('work'); ap.add_argument('--new')
    a = ap.parse_args()
    work = Path(a.work); (work / 'img').mkdir(parents=True, exist_ok=True)
    html = (work / 'index.html').read_text()
    old = {i['path']: i for i in json.loads(RX.search(html).group(1))}
    new = set(Path(a.new).read_text().split()) if a.new else {p for p, i in old.items() if i.get('latest')}
    bk = books()
    items = []
    for plat, label in PLAT.items():
        d = PIC / plat
        if not d.is_dir():
            continue
        for f in sorted(os.listdir(d)):
            if not re.search(r'\.(png|jpe?g|webp)$', f, re.I):
                continue
            rel = f'{plat}/{f}'
            m = re.match(r'(\d\d)-([a-z]+)-(.+?)-' + plat + r'(?:-.*)?\.\w+$', f)
            tag = m.group(3) if m else os.path.splitext(f)[0]
            t = ('海報' if 'poster' in tag else '學習圖卡' if 'card' in tag else '橫幅' if 'banner' in tag
                 else '書籤' if 'bookmark' in tag else '其他')
            iid = 'p' + hashlib.md5(rel.encode()).hexdigest()[:10]
            thumb = work / 'img' / f'{iid}.jpg'
            im = Image.open(d / f); w, h = im.size
            if not thumb.exists():
                im = im.convert('RGB'); im.thumbnail((1100, 1100)); im.save(thumb, quality=80)
            items.append(dict(id=iid, path=rel, plat=label, type=t, book=bk.get(f[:2], (f[:2], None))[0],
                              tag=tag, name=f, w=w, h=h, latest=rel in new))
    data = json.dumps(items, ensure_ascii=False).replace('</', '<\\/')
    html = RX.sub(lambda _: f'<script id="imgdata" type="application/json">{data}</script>', html)
    colors = {k: v for k, (_, v) in bk.items() if v}
    html = re.sub(r"const COLOR=\{[^}]*\};", 'const COLOR=' + json.dumps(colors).replace('"', "'") + ';', html)
    (work / 'index.html').write_text(html)
    keep = {f'{i["id"]}.jpg' for i in items}
    for p in (work / 'img').glob('*.jpg'):
        if p.name not in keep:
            p.unlink()
    files = [{'as': 'index.html', 'path': str((work / 'index.html').resolve())}] + \
            [{'as': f'img/{n}', 'path': str((work / 'img' / n).resolve())} for n in sorted(keep)]
    (work / 'files.json').write_text(json.dumps(files, ensure_ascii=False))
    print(f'{len(items)} 張，新 {sum(i["latest"] for i in items)} 張；files.json {len(files)} 個檔')


if __name__ == '__main__':
    main()
