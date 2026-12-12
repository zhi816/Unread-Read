#!/usr/bin/env python3
"""Unread-Read 生圖：排任務、組提示詞、送 AI 模式 / Flow / ChatGPT，圖存進 pic/<平台>/。

用法：
  gen.py plan <NN-key> [<NN-key> ...] [--posters 2] [--banners 1] [--bookmarks 3] > jobs.tsv
  gen.py run <aimode|flow|chatgpt> <jobs.tsv> [--only 子字串] [--redo] [--dry-run]   # --dry-run 只把提示詞寫到 ~/.cache/unread-read-scripts/runs/dry/
  gen.py refs <NN-key> <poster|card|banner|bookmark> [--plat aimode]   # 只列參考圖

jobs.tsv 每行：書（NN-key）<TAB>標籤<TAB>本次任務（一句）。可手改後再跑。
同一書、同標籤、同平台已有圖就跳過（移到 rejected/ 的不算，重跑會補），--redo 才另存 -r2、-r3。
"""
import argparse, glob, json, os, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SI = ROOT / 'prompts/system-instructions.md'
BOOKS = ROOT / 'books'
PIC = ROOT / 'pic'
RUNS = Path.home() / '.cache/unread-read-scripts/runs'
HERE = Path(__file__).resolve().parent
DISPATCH = Path.home() / '.claude/skills/subagent-dispatch/scripts'

KINDS = {  # 標籤開頭 → (中文, 參考圖資料夾, 比例)
    'poster': ('海報', 'posters', '2:3'),
    'card': ('學習圖卡', 'cards', '3:4'),
    'banner': ('橫幅', 'covers', '16:9'),
    'bookmark': ('書籤', 'bookmarks', '1:3'),
}
# 每個平台最多附幾張參考圖（超過時輪流從各書挑）
CAP = {'aimode': 9, 'flow': 99, 'chatgpt': 6}
CDP = {'aimode': os.environ.get('AM_CDP', 'http://127.0.0.1:9336')}


# ---------- 讀資料 ----------
def book_md(key):
    p = BOOKS / f'{key}.md'
    if not p.exists():
        sys.exit(f'找不到 {p}')
    return p.read_text()


def yaml_of(text):
    m = re.search(r'```yaml\n(.*?)\n```', text, re.S)
    out = {}
    for line in (m.group(1) if m else '').splitlines():
        line = re.sub(r'\s+#.*$', '', line)
        if ':' in line:
            k, v = line.split(':', 1)
            out[k.strip()] = v.strip().strip('"')
    return out


def materials(text):
    return re.findall(r'^\| (M\d+) ([^|]+?) \|', text, re.M)


def cards(text):
    return re.findall(r'^### (知識 (\d+)｜.+)$', text, re.M)


def instructions():
    t = SI.read_text()
    m = re.search(r'^## 指示\n.*?^```markdown\n(.*?)^```$', t, re.S | re.M)
    return m.group(1).rstrip()


def library():
    """{學科: {kind: [assets 相對路徑]}}，讀通用提示詞文末參考圖庫。"""
    t = SI.read_text().split('## 參考圖庫', 1)[1]
    lib, subj = {}, None
    names = {v[0]: k for k, v in KINDS.items()}
    for line in t.splitlines():
        m = re.match(r'^### (\S+)', line)
        if m:
            subj = m.group(1); lib[subj] = {}; continue
        m = re.match(r'^- \*\*(\S+?)\*\*（\d+ 張，`([^`]+)`）：(.*)$', line)
        if m and subj:
            kind = names[m.group(1)]
            lib[subj][kind] = [m.group(2).rstrip('/') + '/' + f for f in re.findall(r'`([^`]+\.jpg)`', m.group(3))]
    return lib


def kind_of(tag):
    return next(k for k in KINDS if tag.startswith(k))


def pick_refs(key, kind, plat):
    subj = yaml_of(book_md(key))['subject']
    allrefs = library()[subj].get(kind, [])
    num = key[:2]
    rest = [r for r in allrefs if not Path(r).name.startswith(num + '-')]  # 不附本書自己的圖
    cap = CAP[plat]
    if plat == 'flow' and kind == 'bookmark':
        cap = 10  # Nano Banana 2.1 最多 10 張
    cap = min(cap, int(os.environ.get('MAXREF', '999')))
    if len(rest) <= cap:
        return rest, len(rest)
    by = {}
    for r in rest:
        by.setdefault(Path(r).name[:2], []).append(r)
    out, groups = [], list(by.values())
    while len(out) < cap:
        for g in groups:
            if g and len(out) < cap:
                out.append(g.pop(0))
    return sorted(out), len(rest)


# ---------- plan ----------
def plan(keys, posters, banners, bookmarks):
    rows = []
    for key in keys:
        t = book_md(key)
        ms = materials(t)
        if not ms:
            sys.exit(f'{key}: 第二節沒有素材表')
        n = len(ms)
        i = 0
        def nxt():
            nonlocal i
            m = ms[i % n]; i += 1
            return m
        for _ in range(posters):
            c, name = nxt()
            rows.append((key, f'poster-{c.lower()}', f'圖片類型：海報（直式 2:3）。主角用單書 md 第二節的素材 {c}（{name}）。'))
        for title, k in cards(t):
            rows.append((key, f'card-k{k}', f'圖片類型：學習圖卡（直式 3:4），用單書 md 第三節「{title}」。'))
        for _ in range(banners):
            c, name = nxt()
            rows.append((key, f'banner-{c.lower()}', f'圖片類型：橫幅（橫式 16:9）。主角用單書 md 第二節的素材 {c}（{name}）。'))
        for L in range(1, bookmarks + 1):
            c, name = nxt()
            rows.append((key, f'bookmark-L{L}-{c.lower()}', f'圖片類型：書籤，單張直長 1:3（寬 1、高 3），用第二節 D 的版式 {L}，主角用素材 {c}（{name}）。'))
    for r in rows:
        print('\t'.join(r))


# ---------- 組提示詞 ----------
def trim_md(text, tag):
    """ChatGPT 免費版：只留 yaml、第二節，學習圖卡另留該則知識。"""
    head = text.split('## 一、', 1)[0]
    sec2 = re.search(r'^## 二、.*?(?=^## 三、)', text, re.S | re.M)
    parts = [head.rstrip(), sec2.group(0).rstrip() if sec2 else '']
    m = re.match(r'card-k(\d+)', tag)
    if m:
        k = re.search(rf'^### 知識 {m.group(1)}｜.*?(?=^### |^## |\Z)', text, re.S | re.M)
        if k:
            parts.append('## 三、學習圖卡內文\n\n' + k.group(0).rstrip())
    return '\n\n'.join(p for p in parts if p)


def build_prompt(key, tag, task, plat, refs, total):
    kind = kind_of(tag)
    subj = yaml_of(book_md(key))['subject']
    n = len(refs)
    if plat == 'flow' and kind == 'bookmark':
        task = task.replace('單張直長 1:3（寬 1、高 3）', '單張直長 1:4（寬 1、高 4）')
    if n == 0:
        refline = '這次不附參考圖。'
    else:
        rw = '全部參考圖' if n == total else f'參考圖（從 {total} 張中選出）'
        extra = '（參考圖多數是三張書籤並排；你只畫一張書籤，畫布本身就是那一張）' if kind == 'bookmark' else ''
        refline = f'附上的 {n} 張圖是同學科（{subj}）、同圖片類型、其他書的{rw}{extra}，只學線條、字級對比與咬合，不可照抄主角、文字或版面。'
    md = book_md(key)
    if plat == 'chatgpt':
        intro, md = '以下是這本書的單書 md（只留這張圖需要的段落）：', trim_md(md, tag)
    else:
        intro = '以下是這本書的單書 md 全文：'
    p = f'{instructions()}\n\n---\n\n# 本次任務\n{task}\n{refline}\n{intro}\n\n{md.rstrip()}\n'
    if plat in ('flow', 'chatgpt'):
        ratio = '1:4' if (plat == 'flow' and kind == 'bookmark') else KINDS[kind][2]
        p += f'\n（請用 {ratio} 比例、生成 1 張圖像。）\n'
    return p


# ---------- 平台 ----------
def run_aimode(base, prompt_file, refs, key, tag):
    cdp = CDP['aimode']
    s = RUNS / f'{key}-{tag}'; s.mkdir(parents=True, exist_ok=True)
    for f in s.glob('reply.*'):
        f.unlink()
    env = dict(os.environ, AIMODE_CDP=cdp, AM_CDP=cdp)
    # 關掉上一輪留下的 AI 模式分頁
    try:
        tabs = json.loads(subprocess.run(['curl', '-s', f'{cdp}/json/list'], capture_output=True, text=True).stdout)
        for t in tabs:
            if t.get('type') == 'page' and 'mtid=' in t.get('url', ''):
                subprocess.run(['curl', '-s', f"{cdp}/json/close/{t['id']}"], capture_output=True)
    except Exception:
        pass
    task = f'ur-gen-{key}-{tag}'
    cmd = ['node', str(DISPATCH / 'ai-mode/aimode.js'), '--prompt-file', str(prompt_file),
           '--out', str(s / 'reply.md'), '--done', str(s / 'reply.done'), '--keep-tab', '--no-board',
           '--tries', '2', '--timeout-min', '10', '--task', task]
    if refs:
        cmd += ['--attach', ','.join(str(ROOT / r) for r in refs)]
    subprocess.run(cmd, capture_output=True, text=True, env=env)
    for wait in (0, 30, 60):  # 回覆文字寫完時圖可能還在生成，抓不到就再等
        time.sleep(wait)
        r = subprocess.run(['node', str(HERE / 'aimode_grab.js'), str(base)], capture_output=True, text=True, env=env)
        print('   ', (r.stdout + r.stderr).strip().replace('\n', ' | ')[-300:], flush=True)
        if glob.glob(f'{base}-*.png'):
            break
    reply = (s / 'reply.md').read_text() if (s / 'reply.md').exists() else ''
    if '每日上限' in reply or '用量已達上限' in reply:
        print('    LIMIT', reply.strip().splitlines()[1:2], flush=True)
    # 用完即刪對話（使用者規則）
    subprocess.run(['node', str(DISPATCH / 'ai-mode/aimode-delete.js'), '--task', task, '--keep-missing'],
                   capture_output=True, text=True, env=env)
    return glob.glob(f'{base}-*.png')


def run_flow(base, prompt_file, refs, key, tag, new_project):
    kind = kind_of(tag)
    ratio = '1:4' if kind == 'bookmark' else KINDS[kind][2]
    model = 'Nano Banana 2.1' if kind == 'bookmark' else os.environ.get('MODEL', 'Nano Banana 3')  # 書籤 1:4 用 2.1（2026-12-12 Flow 已無 Pro，改 3）
    cmd = ['node', str(DISPATCH / 'flow/flow.js'), '--prompt-file', str(prompt_file), '--out', str(base),
           '--model', model, '--ratio', ratio, '--count', '1', '--timeout-min', '10']
    if refs:
        cmd += ['--attach', ','.join(str(ROOT / r) for r in refs)]
    if new_project:
        cmd.append('--new-project')
    for attempt in range(2):
        r = subprocess.run(cmd, capture_output=True, text=True)
        tail = (r.stdout.strip().splitlines() or [''])[-1]
        print('   ', (tail or r.stderr.strip())[-300:], flush=True)
        if r.returncode == 0:
            break
        rp = Path(f'{base}-reply.md')
        if rp.exists() and '剩餘額度為 0' in rp.read_text():
            print('    LIMIT', model, '額度用完', flush=True)
            return 'LIMIT'
        if '--new-project' not in cmd:
            cmd.append('--new-project')
    return glob.glob(f'{base}-*.jpg') + glob.glob(f'{base}-*.png')


def run_chatgpt(base, prompt_file, refs, key, tag):
    rf = RUNS / f'{key}-{tag}-chatgpt-refs.txt'
    rf.parent.mkdir(parents=True, exist_ok=True)
    rf.write_text('\n'.join(str(ROOT / r) for r in refs) + '\n')
    out = f'{base}-1.png'
    r = subprocess.run(['node', str(HERE / 'chatgpt_gen.js'), str(prompt_file), str(rf), out],
                       capture_output=True, text=True)
    print('   ', (r.stdout + r.stderr).strip().splitlines()[-1:] or '', flush=True)
    return [out] if os.path.exists(out) else []


def existing(plat, key, tag):
    pat = f'{key}-{tag}-{plat}-ref*-1.*'
    return glob.glob(str(PIC / plat / pat))  # 移到 rejected/ 的不算，重跑時會補一張


def run(plat, jobs_file, only, redo, dry):
    rows = [l.rstrip('\n').split('\t') for l in open(jobs_file) if l.strip() and not l.startswith('#')]
    out_dir = PIC / plat; out_dir.mkdir(exist_ok=True)
    fails, new_books, made = 0, set(), 0
    for key, tag, task in rows:
        if only and only not in f'{key}-{tag}':
            continue
        if existing(plat, key, tag):
            if not redo:
                print(f'-- skip {key}-{tag}（已有）', flush=True); continue
            k = 2
            while existing(plat, key, f'{tag}-r{k}'):
                k += 1
            tag = f'{tag}-r{k}'
        refs, total = pick_refs(key, kind_of(tag), plat)
        base = (RUNS / 'dry' if dry else out_dir) / f'{key}-{tag}-{plat}-ref{len(refs)}'
        base.parent.mkdir(parents=True, exist_ok=True)
        prompt_file = Path(f'{base}-prompt.md')
        prompt_file.write_text(build_prompt(key, tag, task, plat, refs, total))
        Path(f'{base}-refs.txt').write_text('\n'.join(Path(r).name for r in refs) + '\n')
        print(f'== {plat} {key}-{tag} refs={len(refs)}/{total} {time.strftime("%H:%M")}', flush=True)
        if dry:
            continue
        if plat == 'aimode':
            got = run_aimode(base, prompt_file, refs, key, tag)
        elif plat == 'flow':
            got = run_flow(base, prompt_file, refs, key, tag, key not in new_books)
            new_books.add(key)
            if got == 'LIMIT':
                print(f'STOP：flow 模型額度用完（可設 MODEL="Nano Banana 2.1" 改用其他模型）', flush=True); break
        else:
            got = run_chatgpt(base, prompt_file, refs, key, tag)
        if not got and plat == 'aimode' and '上限' in ((RUNS / f'{key}-{tag}' / 'reply.md').read_text() if (RUNS / f'{key}-{tag}' / 'reply.md').exists() else ''):
            print(f'STOP：{plat} 每日額度用完（換帳號：AM_CDP=http://127.0.0.1:9334）', flush=True); break
        if got:
            fails = 0; made += 1
            print('   OK', ' '.join(Path(g).name for g in got), flush=True)
        else:
            fails += 1
            print(f'   FAIL ({fails})', flush=True)
            if fails >= 3:
                print(f'STOP：{plat} 連續 3 次失敗（可能額度用完）', flush=True); break
    print(f'RUN-DONE {plat} made={made}', flush=True)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('plan'); a.add_argument('keys', nargs='+')
    a.add_argument('--posters', type=int, default=2); a.add_argument('--banners', type=int, default=1)
    a.add_argument('--bookmarks', type=int, default=3)
    b = sub.add_parser('run'); b.add_argument('plat', choices=['aimode', 'flow', 'chatgpt']); b.add_argument('jobs')
    b.add_argument('--only'); b.add_argument('--redo', action='store_true'); b.add_argument('--dry-run', action='store_true')
    c = sub.add_parser('refs'); c.add_argument('key'); c.add_argument('kind'); c.add_argument('--plat', default='aimode')
    x = ap.parse_args()
    if x.cmd == 'plan':
        plan(x.keys, x.posters, x.banners, x.bookmarks)
    elif x.cmd == 'run':
        run(x.plat, x.jobs, x.only, x.redo, x.dry_run)
    else:
        refs, total = pick_refs(x.key, x.kind, x.plat)
        print(f'{len(refs)}/{total}'); print('\n'.join(refs))


if __name__ == '__main__':
    main()
