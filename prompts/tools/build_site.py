"""產生展示網站（site/）用的縮圖與資料檔。

讀 books/NN-key.md 的 yaml 與第一節、books/all-books.md 的閱讀狀態，
掃 assets/（定稿參考圖庫）與 pic/<平台>/ 頂層（不含 rejected/），
把每張圖轉成兩種大小的 WebP（site/img/t/ 網格用、site/img/l/ 放大用），
再寫出 site/data.js（window.UR）。已轉過的圖會略過。

用法（系統 python3 沒有 Pillow）：
    uv run --quiet --with pillow python prompts/tools/build_site.py
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / 'site'
THUMB_BOX, LARGE_BOX = 640, 1400
EXTS = {'.png', '.jpg', '.jpeg', '.webp'}

ASSET_DIRS = {'posters': 'poster', 'cards': 'card', 'covers': 'banner', 'bookmarks': 'bookmark'}
PLATFORMS = ['aimode', 'flow', 'chatgpt', 'jimeng']
TYPE_ORDER = ['poster', 'card', 'banner', 'bookmark']
COVER_PICK = {  # 首頁書目封面的指定海報（2:3，2026-12-14 使用者在選封面網頁選定）；沒列或檔案不在的書自動取第一張 2:3 海報
    '01': '01-chaos-poster4b-jimeng-ref5-1',
    '02': '02-nietzsche-poster-m1-flow-ref11-1',
    '03': 'a-03-time-poster-7-v1',
    '04': 'a-04-paradox-poster-2-v2',
    '05': 'a-05-freewill-poster-7-v1',
    '07': '07-grief-poster-flow-ref8-1',
    '08': '08-gravity-poster-m1-flow-ref13-1',
    '09': 'a-09-eternity-poster-2-v2',
    '10': '10-bigpicture-poster-m1-flow-ref11-1',
    '11': 'a-11-calculus-poster-3-v2',
    '12': '12-shape-poster-m1-flow-ref6-1',
    '13': '13-executioner-poster-m2-flow-ref6-1',
    '14': '14-reasons-poster-m1-flow-ref6-1',
    '15': 'a-15-profundis-poster-1-v2',
    '16': '16-dorian-poster-m2-flow-ref7-1',
    '17': '17-hat-poster4c-flow-ref6-1',
    '18': 'a-18-lessons-poster-2-v2',
    '19': '19-evolution-poster-m1-flow-ref13-1',
    '20': 'a-20-infinity-poster-2-v2',
    '21': '21-poincare-poster-m1-flow-ref7-1',
    '22': '22-friendship-poster-m1-flow-ref7-1',
    '23': '23-beauty-poster-m1-flow-ref7-1',
}
BANNER_PICK = {  # 單書頁封面用的橫幅（2026-12-13 Claude Code 挑：巨字與線場張力夠、圖上狀態與現況一致）
    '01': '01-chaos-banner3a-aimode-ref9-1',
    '02': '02-nietzsche-banner-m3-aimode-ref4-1',
    '03': '03-time-banner-m3-flow-ref17-1',
    '04': 'a-04-paradox-banner-1-v1',
    '05': '05-freewill-banner-m3-aimode-ref5-1',
    '07': '07-grief-banner3a-chatgpt-ref6-1',
    '08': '08-gravity-banner-m3-aimode-ref9-1',
    '09': '09-eternity-banner-m3-flow-ref17-1',
    '10': '10-bigpicture-banner-m3-aimode-ref7-1',
    '11': 'a-11-calculus-banner-3-v2',
    '12': 'a-12-shape-banner-3-v2',
    '13': '13-executioner-banner-m3-flow-ref6-1',
    '14': '14-reasons-banner-m3-flow-ref6-1',
    '15': '15-profundis-banner2-aimode-ref8-1',
    '16': 'a-16-dorian-banner-2-v2',
    '17': '17-hat-banner2-aimode-ref8-1',
    '18': '18-lessons-banner-m3-aimode-ref9-1',
    '19': 'a-19-evolution-banner-1-v2',
    '20': '20-infinity-banner-m3-aimode-ref9-1',
    '21': '21-poincare-banner-m3-flow-ref9-1',
    '22': '22-friendship-banner-m3-flow-ref9-1',
    '23': '23-beauty-banner-m3-aimode-ref9-1',
}


# 「選圖與封面」網頁的封面選擇，由 .agents/skills/image-gen/scripts/apply_review.py 寫入
_cp = ROOT / 'prompts/tools/cover_pick.json'
USER_COVER = json.loads(_cp.read_text(encoding='utf-8')) if _cp.exists() else {}


def parse_book(md: Path) -> dict:
    text = md.read_text(encoding='utf-8')
    y = re.search(r'```yaml\n(.*?)```', text, re.S).group(1)
    meta = {}
    for line in y.splitlines():
        m = re.match(r'^(\w+):\s*("[^"]*"|\[[^\]]*\]|[^#]*?)\s*(?:#.*)?$', line)
        if not m:
            continue
        k, v = m.group(1), m.group(2).strip()
        if v.startswith('['):
            v = [s.strip().strip('"') for s in v.strip('[]').split(',') if s.strip()]
        else:
            v = v.strip('"')
        meta[k] = v
    sec = re.search(r'## 一、這本書在講什麼\n(.*?)\n---', text, re.S)
    body = sec.group(1) if sec else ''
    intro = ''
    for para in body.strip().split('\n\n'):
        if para.strip() and not re.match(r'^\d+\.', para.strip()):
            intro = para.strip()
            break
    ideas = re.findall(r'^\d+\.\s+\*\*(.+?)\*\*', body, re.M)
    num = meta['no'].replace('NO.', '')
    return {
        'no': num,
        'key': meta.get('key', ''),
        'slug': md.stem,
        'zh': meta.get('zh', ''),
        'en': meta.get('en', ''),
        'author': meta.get('author_en', ''),
        'year': meta.get('year', ''),
        'subject': meta.get('subject_en', ''),
        'color': meta.get('color', '#0A0A0A'),
        'status': meta.get('status', 'UNREAD'),
        'thesis': meta.get('thesis', ''),
        'question': meta.get('question', ''),
        'split': meta.get('split', []),
        'intro': re.sub(r'\*\*(.+?)\*\*', r'\1', intro),
        'ideas': ideas,
    }


def statuses() -> dict:
    out = {}
    for line in (ROOT / 'books/all-books.md').read_text(encoding='utf-8').splitlines():
        m = re.search(r'\|\s*NO\.(\d+)\s*\|\s*(READ|UNREAD)\s*\|', line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def collect(books: dict) -> list:
    items = []
    for d, typ in ASSET_DIRS.items():
        for f in sorted((ROOT / 'assets' / d).iterdir()):
            if f.suffix.lower() in EXTS:
                items.append((f, typ, 'archive'))
    for plat in PLATFORMS:
        folder = ROOT / 'pic' / plat
        if not folder.is_dir():
            continue
        for f in sorted(folder.iterdir()):
            if f.suffix.lower() not in EXTS:
                continue
            m = re.search(r'-(poster|card|banner|bookmark)', f.stem)
            if m:
                items.append((f, m.group(1), plat))
    out = []
    for f, typ, plat in items:
        num = f.name.split('-')[0]
        if num not in books:
            continue
        out.append({'src': f, 'book': num, 'type': typ, 'platform': plat})
    return out


def convert(src: Path, dst: Path, box: int, quality: int):
    with Image.open(src) as im:
        size = im.size
        if dst.exists():
            return size
        if im.mode in ('RGBA', 'LA', 'P'):
            im = im.convert('RGBA')
            bg = Image.new('RGB', im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[-1])
            im = bg
        else:
            im = im.convert('RGB')
        im.thumbnail((box, box), Image.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, 'WEBP', quality=quality, method=4)
        return size


def main():
    st = statuses()
    books = {}
    for md in sorted((ROOT / 'books').glob('[0-9][0-9]-*.md')):
        b = parse_book(md)
        b['status'] = st.get(b['no'], b['status'])
        books[b['no']] = b
    images = []
    items = collect(books)
    for i, it in enumerate(items, 1):
        stem = it['src'].stem
        if it['platform'] == 'archive':
            stem = 'a-' + stem
        t = SITE / 'img/t' / f'{stem}.webp'
        l = SITE / 'img/l' / f'{stem}.webp'
        w, h = convert(it['src'], l, LARGE_BOX, 78)
        convert(it['src'], t, THUMB_BOX, 74)
        images.append({'id': stem, 'book': it['book'], 'type': it['type'],
                       'platform': it['platform'], 'w': w, 'h': h})
        if i % 50 == 0:
            print(f'{i}/{len(items)}', flush=True)
    images.sort(key=lambda x: (x['book'], TYPE_ORDER.index(x['type']),
                               (['archive'] + PLATFORMS).index(x['platform']), x['id']))
    keep = {f"{x['id']}.webp" for x in images}
    for sub in ('t', 'l'):
        for f in (SITE / 'img' / sub).glob('*.webp'):
            if f.name not in keep:
                f.unlink()
    for b in books.values():
        posters = [x for x in images if x['book'] == b['no'] and x['type'] == 'poster']
        anyimg = [x['id'] for x in images if x['book'] == b['no']]
        # 首頁書目卡片框是 2:3：優先用 2:3 的海報當封面，避免 3:4 的海報顯得比較矮
        exact = [x['id'] for x in posters if abs(x['w'] / x['h'] - 2 / 3) < 0.01]
        b['cover'] = (exact or [x['id'] for x in posters] or anyimg or [''])[0]
        if COVER_PICK.get(b['no']) in exact:
            b['cover'] = COVER_PICK[b['no']]
        # 使用者在「選圖與封面」網頁選的封面優先（任何一張海報都可以，卡片框用 object-fit 裁切）
        if USER_COVER.get(b['no']) in [x['id'] for x in posters]:
            b['cover'] = USER_COVER[b['no']]
        banners = [x['id'] for x in images if x['book'] == b['no'] and x['type'] == 'banner']
        pick = BANNER_PICK.get(b['no'])
        b['banner'] = pick if pick in banners else (banners or [''])[0]
    data = {'books': list(books.values()), 'images': images}
    (SITE / 'data.js').write_text(
        '// 由 prompts/tools/build_site.py 產生，請勿手改\nwindow.UR = '
        + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n',
        encoding='utf-8')
    print(f'books={len(books)} images={len(images)}')


if __name__ == '__main__':
    sys.exit(main())
