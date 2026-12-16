"""產生「選圖與封面」網頁（固定網址的 artifact）要發布的檔案。

讀 site/data.js 與 site/img/{t,l}/*.webp（先跑 prompts/tools/build_site.py），
在輸出資料夾寫出：
  data.json        書目（編號、書名、學科色、目前封面）與全部圖片清單
  t-NN.json        第 NN 本書的縮圖包（{id: base64 webp}，640px）
  l-NN.json        第 NN 本書的大圖包（1400px）
內容沒變的包不重寫；最後印出這次有變動、需要重新發布的檔案。

網頁本身（index.html）放在同一個 Skill 的 review/index.html，第一次會複製過去。
網址與資料庫見 SKILL.md「選圖與封面網頁」。

用法：
    python3 .agents/skills/image-gen/scripts/build_review.py .review-build
"""
import base64
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SITE = ROOT / 'site'
HERE = Path(__file__).resolve().parent


def load_site():
    text = (SITE / 'data.js').read_text(encoding='utf-8')
    m = re.search(r'window\.UR = (\{.*\});\s*$', text, re.S)
    return json.loads(m.group(1))


def write_if_changed(path: Path, content: str, changed: list):
    old = path.read_text(encoding='utf-8') if path.exists() else None
    if old != content:
        path.write_text(content, encoding='utf-8')
        changed.append(path.name)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    ur = load_site()
    changed = []

    books = [{'no': b['no'], 'zh': b['zh'], 'en': b['en'], 'subject': b['subject'],
              'color': b['color'], 'status': b['status'], 'cover': b['cover']}
             for b in ur['books']]
    images = [{k: i[k] for k in ('id', 'book', 'type', 'platform', 'w', 'h')}
              for i in ur['images']]
    write_if_changed(out / 'data.json',
                     json.dumps({'books': books, 'images': images},
                                ensure_ascii=False, separators=(',', ':')), changed)

    by_book = {}
    for i in images:
        by_book.setdefault(i['book'], []).append(i['id'])
    for no, ids in by_book.items():
        for size in ('t', 'l'):
            pack = {}
            for iid in ids:
                f = SITE / 'img' / size / f'{iid}.webp'
                pack[iid] = base64.b64encode(f.read_bytes()).decode('ascii')
            write_if_changed(out / f'{size}-{no}.json',
                             json.dumps(pack, separators=(',', ':')), changed)
    keep = {f'{s}-{no}.json' for no in by_book for s in ('t', 'l')}
    for f in out.glob('[tl]-*.json'):
        if f.name not in keep:
            f.unlink()
            print('removed', f.name)

    src = HERE / 'review' / 'index.html'
    dst = out / 'index.html'
    if not dst.exists() or dst.read_bytes() != src.read_bytes():
        shutil.copyfile(src, dst)
        changed.append('index.html')

    print(f'books={len(books)} images={len(images)} changed={len(changed)}')
    for name in changed:
        print('CHANGED', name)


if __name__ == '__main__':
    main()
