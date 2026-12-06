"""把使用者在選片網頁勾選的圖，從 pic/ 複製成主倉庫 assets/ 的定稿（2026-12-04 使用者決定）。

用法：python3 prompts/tools/export_picks.py <清單檔>
- 清單檔每行一個路徑，相對於 pic/archive/tests-09（例：海報/05-自由意志/舊版/poster-3-1.png）。
- 輸出 assets/<posters|cards|covers|bookmarks>/NN-<key>-<圖名>-<版本>.jpg（macOS sips 轉 JPEG 品質 90，原圖留在 pic）。
  版本：舊版 v1、新版 v2、其餘（範本、母圖）不加版本字尾。
- 已存在的檔案略過，可重複執行。
"""
import os, re, sys, subprocess

# 與 sort_images.py 相同（該檔匯入即執行搬移，故不匯入）
BOOKS = {'chaos': '01-渾沌', 'nietzsche': '02-當尼采哭泣', 'time': '03-時間的秩序', 'paradox': '04-悖論',
         'freewill': '05-自由意志', 'webb': '06-韋伯太空望遠鏡', 'grief': '07-悲傷幾何學', 'gravity': '08-重力簡史', 'eternity': '09-從永恆到此刻', 'bigpicture': '10-大圖景', 'calculus': '11-微積分的力量', 'shape': '12-幾何學的力量',
         'executioner': '13-愛情劊子手', 'reasons': '14-活下去的理由', 'profundis': '15-自深深處', 'dorian': '16-道林格雷的畫像', 'hat': '17-錯把妻子當帽子', 'lessons': '18-七堂極簡物理課', 'evolution': '19-物理學的進化', 'infinity': '20-從一到無窮大', 'poincare': '21-龐加萊猜想', 'friendship': '22-微積分的人生哲學', 'beauty': '23-數學之美'}
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = os.path.join(ROOT, 'pic', 'archive', 'tests-09')
OUT = {'海報': 'posters', '學習圖卡': 'cards', '橫幅': 'covers', '書籤': 'bookmarks'}
VER = {'舊版': '-v1', '新版': '-v2'}
KEY = {v: k for k, v in BOOKS.items()}

def target(rel):
    typ, book, ver, name = rel.split('/')
    stem = re.sub(r'-1$', '', os.path.splitext(name)[0])     # poster-3-1 -> poster-3（-1 是同一次生成的第 1 張）
    stem = re.sub(r'-c$', '', stem)                          # 範本 k2-steps-c -> k2-steps
    if typ == '學習圖卡' and not stem.startswith('card'): stem = 'card-' + stem
    return os.path.join(ROOT, 'assets', OUT[typ], f'{book[:2]}-{KEY[book]}-{stem}{VER.get(ver, "")}.jpg')

def main():
    n = 0
    for rel in [l.strip() for l in open(sys.argv[1], encoding='utf-8') if l.strip()]:
        src, dst = os.path.join(T, rel), target(rel)
        if os.path.exists(dst): print('已存在，略過：', os.path.relpath(dst, ROOT)); continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', src, '--out', dst], check=True, capture_output=True)
        print(os.path.relpath(dst, ROOT)); n += 1
    print(n, 'files exported')

if __name__ == '__main__':
    main()
