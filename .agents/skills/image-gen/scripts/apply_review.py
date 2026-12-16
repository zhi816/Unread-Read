"""把「選圖與封面」網頁的選擇套用到專案。

輸入是從網頁資料庫讀出的 JSON（Claude 用 db_list 讀 rejects、covers 兩個 collection 後存檔）：
    {"rejects": ["<圖片 id>", ...], "covers": {"24": "<圖片 id>", ...}}

做三件事：
1. 否決的圖移出網站：
   - pic/<平台>/<id>.<ext> 連同同名的 -prompt.md / -refs.txt / -reply.md 移到
     pic/<平台>/rejected/，檔名加「-使用者否決」；
   - 參考圖庫的圖（id 以 a- 開頭，來自 assets/）移到 pic/archive/assets-rejected/。
2. 封面寫進 prompts/tools/cover_pick.json（build_site.py 讀它決定首頁封面）。
3. 印出移動清單，之後重跑 build_site.py、build_review.py 並重新發布。

用法：
    python3 .agents/skills/image-gen/scripts/apply_review.py <choices.json> [--dry-run]
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PIC = ROOT / 'pic'
ASSET_DIRS = ['posters', 'cards', 'covers', 'bookmarks']
PLATFORMS = ['aimode', 'flow', 'chatgpt', 'jimeng']
EXTS = ['.png', '.jpg', '.jpeg', '.webp']


def unique(p: Path) -> Path:
    if not p.exists():
        return p
    i = 2
    while True:
        q = p.with_name(f'{p.stem}-{i}{p.suffix}')
        if not q.exists():
            return q
        i += 1


def find(iid: str):
    if iid.startswith('a-'):
        stem = iid[2:]
        for d in ASSET_DIRS:
            for e in EXTS:
                f = ROOT / 'assets' / d / f'{stem}{e}'
                if f.exists():
                    return 'archive', f
        return 'archive', None
    for plat in PLATFORMS:
        for e in EXTS:
            f = PIC / plat / f'{iid}{e}'
            if f.exists():
                return plat, f
    return None, None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    dry = '--dry-run' in sys.argv
    if not args:
        sys.exit(__doc__)
    choices = json.loads(Path(args[0]).read_text(encoding='utf-8'))
    moved, missing = [], []
    for iid in choices.get('rejects', []):
        plat, f = find(iid)
        if not f:
            missing.append(iid)
            continue
        if plat == 'archive':
            dst = unique(PIC / 'archive' / 'assets-rejected' / f.name)
            pairs = [(f, dst)]
        else:
            dst = unique(f.parent / 'rejected' / f'{f.stem}-使用者否決{f.suffix}')
            pairs = [(f, dst)]
            base = re.sub(r'-1$', '', f.stem)
            for sfx in ('-prompt.md', '-refs.txt', '-reply.md'):
                s = f.parent / f'{base}{sfx}'
                if s.exists():
                    pairs.append((s, unique(f.parent / 'rejected' / s.name)))
        for s, d in pairs:
            moved.append((s, d))
            if not dry:
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(s), str(d))
    covers = {k: v for k, v in sorted(choices.get('covers', {}).items())}
    out = ROOT / 'prompts/tools/cover_pick.json'
    if not dry:
        out.write_text(json.dumps(covers, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    for s, d in moved:
        print('MOVED', s.relative_to(ROOT), '->', d.relative_to(ROOT))
    for iid in missing:
        print('MISSING', iid)
    print(f'rejected={len(choices.get("rejects", []))} moved_files={len(moved)} '
          f'missing={len(missing)} covers={len(covers)}{" (dry run)" if dry else ""}')


if __name__ == '__main__':
    main()
