"""把 pic/archive/tests-09 的生圖整理成「版型／書／版本」資料夾（2026-12-04 使用者決定先分版型再分書）。

用法：python3 prompts/tools/sort_images.py [--dry-run]

結構：
  pic/archive/tests-09/海報/07-悲傷幾何學/新版/poster-1-1.png
  pic/archive/tests-09/學習圖卡/07-悲傷幾何學/新版/card-k1-1.png（提示詞 .prompt.txt 跟著圖）
  pic/archive/tests-09/橫幅/…、書籤/…；舊版放「舊版」，渾沌最早定稿放「母圖」，chaos-k 放「範本-2026-12-03」
  pic/archive/tests-09/rejected/（根目錄平放：文字錯誤，檔名含書與錯處；未選/：選片時沒選中的圖，見 reject_unpicked.py）
  學習圖卡的「新版／舊版」指版式（2026-12-04 使用者決定兩種並存）：新版＝三張多文字卡 card-k1..3，舊版＝單概念三格卡 card-N
  pic/archive/tests-09/實驗合輯/01-渾沌/（chaos-sheets）、總覽/（拼圖）

跑圖腳本仍輸出到 pic/archive/tests-09/<key>/（暫存），每批跑完重跑本腳本歸位；可重複執行。
已進 git 的檔案用 git mv 保留歷史，新檔用一般搬移。
"""
import os, sys, glob, shutil, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PIC = os.path.join(ROOT, 'pic'); T = os.path.join(PIC, 'archive', 'tests-09')
BOOKS = {'chaos': '01-渾沌', 'nietzsche': '02-當尼采哭泣', 'time': '03-時間的秩序', 'paradox': '04-悖論',
         'freewill': '05-自由意志', 'webb': '06-韋伯太空望遠鏡', 'grief': '07-悲傷幾何學', 'gravity': '08-重力簡史', 'eternity': '09-從永恆到此刻', 'bigpicture': '10-大圖景', 'calculus': '11-微積分的力量', 'shape': '12-幾何學的力量',
         'executioner': '13-愛情劊子手', 'reasons': '14-活下去的理由', 'profundis': '15-自深深處', 'dorian': '16-道林格雷的畫像', 'hat': '17-錯把妻子當帽子', 'lessons': '18-七堂極簡物理課', 'evolution': '19-物理學的進化', 'infinity': '20-從一到無窮大', 'poincare': '21-龐加萊猜想', 'friendship': '22-微積分的人生哲學', 'beauty': '23-數學之美'}
TYPES = {'poster': '海報', 'card': '學習圖卡', 'banner': '橫幅', 'bookmarks': '書籤', 'bookmark': '書籤'}
DRY = '--dry-run' in sys.argv
moved = 0

def tracked(p):
    return subprocess.run(['git', '-C', PIC, 'ls-files', '--error-unmatch', os.path.relpath(p, PIC)],
                          capture_output=True).returncode == 0

def move(src, dst):
    global moved
    if os.path.abspath(src) == os.path.abspath(dst): return
    if os.path.exists(dst):  # 同名重跑：加 -r2、-r3…，不覆蓋舊圖
        base, ext = os.path.splitext(dst); k = 2
        while os.path.exists(f'{base}-r{k}{ext}'): k += 1
        dst = f'{base}-r{k}{ext}'
    moved += 1
    if DRY: print(os.path.relpath(src, T), '->', os.path.relpath(dst, T)); return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if tracked(src): subprocess.run(['git', '-C', PIC, 'mv', os.path.relpath(src, PIC), os.path.relpath(dst, PIC)], check=True)
    else: shutil.move(src, dst)

def type_dir(name):
    return TYPES.get(name.split('-')[0])

def sort_dir(src_dir, book, version):
    for f in sorted(glob.glob(os.path.join(src_dir, '*'))):
        if os.path.isdir(f): continue
        t = type_dir(os.path.basename(f))
        if not t: print('無法判斷版型，留在原處：', os.path.relpath(f, T)); continue
        v = version
        if t == '學習圖卡':  # 圖卡的新版／舊版指版式：card-k* 是三張多文字卡（新版），card-N 是單概念三格卡（舊版）
            v = '新版' if os.path.basename(f).startswith('card-k') else '舊版'
        move(f, os.path.join(T, t, book, v, os.path.basename(f)))
    if not DRY and os.path.isdir(src_dir) and not os.listdir(src_dir): os.rmdir(src_dir)

for key, book in BOOKS.items():
    sort_dir(os.path.join(T, key), book, '新版')
    sort_dir(os.path.join(T, key + '-v1'), book, '舊版')

# 渾沌的特殊來源
for f in glob.glob(os.path.join(T, '01-*.jpg')):
    t = TYPES.get(os.path.basename(f).split('-')[1])
    if t: move(f, os.path.join(T, t, '01-渾沌', '母圖', os.path.basename(f)))
for f in glob.glob(os.path.join(T, 'chaos-k', '*')):
    move(f, os.path.join(T, '學習圖卡', '01-渾沌', '範本-2026-12-03', os.path.basename(f)))
for f in glob.glob(os.path.join(T, 'chaos-sheets', '*')):
    move(f, os.path.join(T, '實驗合輯', '01-渾沌', os.path.basename(f)))
for f in glob.glob(os.path.join(T, 'overview', '*')):
    move(f, os.path.join(T, '總覽', os.path.basename(f)))
if not DRY:
    for d in ('chaos-k', 'chaos-sheets', 'overview', 'app'):
        p = os.path.join(T, d)
        if os.path.isdir(p) and not os.listdir(p): os.rmdir(p)
print(moved, 'files', '(dry run)' if DRY else 'moved')
