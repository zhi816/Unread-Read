"""選片後，把「看過但沒選」的圖移到 pic/archive/tests-09/rejected/未選/，不再和新圖混在一起（2026-12-04 使用者決定）。

用法：python3 prompts/tools/reject_unpicked.py <選中清單> <看過清單> [--dry-run]
- 兩個清單每行一個路徑，相對於 pic/archive/tests-09；看過清單＝當次選片網頁上出現過的圖（之後才生成的新圖不受影響）。
- 看過但不在選中清單的圖，連同同名的 .prompt.txt，搬到 rejected/未選/<版型>/<書>/<版本>/，保留原資料夾結構。
- 母圖、範本-*（系統參考用）不搬。已進 git 的檔案用 git mv。
- rejected/ 根目錄下的平放檔案是文字錯誤的圖（檔名寫出錯處）。
"""
import os, sys, glob, shutil, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PIC = os.path.join(ROOT, 'pic'); T = os.path.join(PIC, 'archive', 'tests-09')
KEEP = ('母圖', '範本')
DRY = '--dry-run' in sys.argv

def lines(p):
    return {l.strip() for l in open(p, encoding='utf-8') if l.strip()}

def tracked(p):
    return subprocess.run(['git', '-C', PIC, 'ls-files', '--error-unmatch', os.path.relpath(p, PIC)], capture_output=True).returncode == 0

def move(src, dst):
    base, ext = os.path.splitext(dst); k = 2
    while os.path.exists(dst): dst = f'{base}-第{k}次{ext}'; k += 1   # 同名舊圖已在未選（重新生成的圖）
    if DRY: print(os.path.relpath(src, T), '->', os.path.relpath(dst, T)); return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if tracked(src): subprocess.run(['git', '-C', PIC, 'mv', os.path.relpath(src, PIC), os.path.relpath(dst, PIC)], check=True)
    else: shutil.move(src, dst)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    picked, seen, n = lines(args[0]), lines(args[1]), 0
    for rel in sorted(seen - picked):
        if rel.split('/')[2].startswith(KEEP): continue
        src = os.path.join(T, rel)
        if not os.path.exists(src): print('找不到，略過：', rel); continue
        stem = os.path.splitext(src)[0]
        for f in [src] + glob.glob(stem.rsplit('-', 1)[0] + '.prompt.txt'):
            if os.path.exists(f): move(f, os.path.join(T, 'rejected', '未選', os.path.relpath(f, T)))
        n += 1
    for d in glob.glob(os.path.join(T, '*', '*', '*')):
        if not DRY and os.path.isdir(d) and not os.listdir(d): os.rmdir(d)
    print(n, 'images', '(dry run)' if DRY else 'moved to rejected/未選')

if __name__ == '__main__':
    main()
