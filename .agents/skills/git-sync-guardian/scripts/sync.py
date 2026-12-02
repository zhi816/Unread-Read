#!/usr/bin/env python3
"""sync.py: Safe pre-flight synchronization for Unread-Read (main repo + private pic/ repo).

The private image repo is cloned into pic/ automatically when it is missing.

Uses `git merge --autostash` to preserve uncommitted local edits from other agents,
and auto-merges append-only conflicts in docs/log.md via merge_log.py.
"""
import os
import subprocess
import sys
from datetime import datetime

from repos import PIC_ROOT, PIC_URL, REPOS, SCRIPT_DIR


def run_git(cwd, *args):
    return subprocess.run(
        ['git', '-C', cwd, *args],
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='replace',
    )


def git_out(cwd, *args, default=''):
    r = run_git(cwd, *args)
    return r.stdout.strip() if r.returncode == 0 else default


def only_log_conflict(cwd):
    return git_out(cwd, 'diff', '--name-only', '--diff-filter=U') == 'docs/log.md'


def has_unmerged(cwd):
    return bool(git_out(cwd, 'diff', '--name-only', '--diff-filter=U'))


def top_stash_is_autostash(cwd):
    stash_list = git_out(cwd, 'stash', 'list')
    first_line = stash_list.splitlines()[0] if stash_list else ''
    return 'autostash' in first_line


def run_merge_log(cwd):
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    r = subprocess.run(
        [sys.executable, os.path.join(SCRIPT_DIR, 'merge_log.py')],
        cwd=cwd,
        env=env,
    )
    return r.returncode == 0


def merge_remote(cwd, ff_only=False):
    args = ['merge']
    if ff_only:
        args.append('--ff-only')
    args.extend(['--autostash', '--no-edit', 'origin/main'])

    res = subprocess.run(['git', '-C', cwd, *args])
    if res.returncode != 0:
        if only_log_conflict(cwd):
            if not run_merge_log(cwd):
                return False
            if run_git(cwd, 'add', 'docs/log.md').returncode != 0:
                return False
            commit_res = run_git(cwd, 'commit', '-q', '--no-edit')
            if commit_res.returncode != 0:
                if commit_res.stderr:
                    sys.stderr.write(commit_res.stderr)
                print('    ERROR: 日誌衝突已整理，但合併提交失敗；請保留現況並人工處理。', file=sys.stderr)
                return False
        else:
            return False

    if has_unmerged(cwd):
        if only_log_conflict(cwd) and top_stash_is_autostash(cwd):
            if not run_merge_log(cwd):
                return False
            if run_git(cwd, 'reset', '-q').returncode != 0:
                print('    ERROR: 無法清除合併索引中的暫存狀態。', file=sys.stderr)
                return False
            if run_git(cwd, 'stash', 'drop', '-q').returncode != 0:
                print('    ERROR: 已合併日誌，但無法刪除 autostash；請檢查 git stash list。', file=sys.stderr)
                return False
        else:
            print('    ERROR: 放回未提交修改時發生衝突，修改仍保存在 git stash 中，請人工處理。', file=sys.stderr)
            return False

    if run_git(cwd, 'reset', '-q').returncode != 0:
        print('    ERROR: 合流後無法清除暫存狀態。', file=sys.stderr)
        return False
    return True


def clone_pic():
    print(f'>>> Unread-Read-pic not found at {PIC_ROOT}; cloning {PIC_URL} ...')
    res = subprocess.run(['git', 'clone', PIC_URL, PIC_ROOT])
    if res.returncode != 0:
        print('    ERROR: 無法 clone 私有圖片倉庫（確認已登入可讀取 zhi816/Unread-Read-pic 的 GitHub 帳號）。', file=sys.stderr)
        return False
    print('    Cloned private image repo into pic/.')
    return True


def sync_repo(label, repo_path):
    print(f'>>> Checking {label} ({repo_path})...')
    if not os.path.isdir(os.path.join(repo_path, '.git')):
        print(f'    ERROR: Git directory not found at {repo_path}.', file=sys.stderr)
        return False

    fetch_res = subprocess.run(['git', '-C', repo_path, 'fetch', 'origin', 'main', '--tags'])
    if fetch_res.returncode != 0:
        print('    ERROR: git fetch failed (check network or .git write permissions).', file=sys.stderr)
        return False

    ahead = int(git_out(repo_path, 'rev-list', '--count', 'origin/main..HEAD', default='0') or '0')
    behind = int(git_out(repo_path, 'rev-list', '--count', 'HEAD..origin/main', default='0') or '0')

    print(f'    Current state -> Ahead: {ahead}, Behind: {behind}')

    if behind == 0 and ahead == 0:
        print('    Status: Already up to date with origin/main.')
    elif behind > 0 and ahead == 0:
        print(f'    Status: Fast-forward pull available. Pulling {behind} incoming commit(s)...')
        if not merge_remote(repo_path, ff_only=True):
            return False
        print('    Successfully updated to latest remote commit.')
    elif behind > 0 and ahead > 0:
        print(f'    Status: Divergent branches detected (Local ahead by {ahead}, Remote ahead by {behind}).')
        print('    Attempting automatic merge...')
        if merge_remote(repo_path, ff_only=False):
            print('    Merge completed successfully.')
        else:
            print('    ERROR: Merge conflict detected. Resolve manually and commit.', file=sys.stderr)
            return False
    else:
        print(f'    Status: Local branch is ahead by {ahead} commit(s). Ready for push.')

    return True


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')
        except Exception:
            pass

    print('==================================================')
    print('Starting Unread-Read Sync Operation')
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print('==================================================')

    ok = True
    for label, path in REPOS:
        if path == PIC_ROOT and not os.path.isdir(os.path.join(path, '.git')):
            if os.path.exists(path) and os.listdir(path):
                print(f'    ERROR: {path} 已存在但不是 Git 倉庫；請先移走該資料夾再重跑。', file=sys.stderr)
                ok = False
                continue
            if not clone_pic():
                ok = False
            continue
        ok = sync_repo(label, path) and ok
    if not ok:
        sys.exit(1)

    print('==================================================')
    print('Sync Operation Finished')
    print('==================================================')


if __name__ == '__main__':
    main()
