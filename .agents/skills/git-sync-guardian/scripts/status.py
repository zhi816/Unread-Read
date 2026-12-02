#!/usr/bin/env python3
"""status.py: Repository status inspector for Unread-Read (main repo + private pic/ repo).

Does not silently swallow `git fetch` errors: if fetching remote state fails,
prints a clear warning and exits with code 1 so agents never mistake stale refs for fresh ones.
"""
import argparse
import os
import subprocess
import sys
from datetime import datetime

from repos import PIC_ROOT, PIC_URL, REPOS


def run_git(cwd, *args):
    return subprocess.run(
        ['git', '-C', cwd, *args],
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='replace',
    )


def checked_git_out(cwd, description, *args, default='unknown'):
    r = run_git(cwd, *args)
    if r.returncode == 0:
        return r.stdout.strip(), True
    err_msg = (r.stderr or r.stdout or '').strip()
    print(f'    ERROR: {description} failed (exit code {r.returncode}).')
    if err_msg:
        for line in err_msg.splitlines():
            print(f'      {line}')
    return default, False


def inspect_repo(label, repo_path, allow_offline=False):
    print(f'[{label}] {repo_path}')
    if not os.path.isdir(os.path.join(repo_path, '.git')):
        print(f'    ERROR: Git directory not detected at {repo_path}')
        return False

    fetch_ok = True
    fetch_res = run_git(repo_path, 'fetch', 'origin', 'main', '--quiet')
    if fetch_res.returncode != 0:
        fetch_ok = False
        err_msg = (fetch_res.stderr or fetch_res.stdout or '').strip()
        print(f'    WARNING: git fetch origin main failed (exit code {fetch_res.returncode})!')
        if err_msg:
            for line in err_msg.splitlines():
                print(f'      {line}')
        print('    WARNING: Remote commit and Ahead/Behind counts below are STALE.')

    inspection_ok = True
    branch, ok = checked_git_out(repo_path, 'current branch query', 'rev-parse', '--abbrev-ref', 'HEAD')
    inspection_ok = inspection_ok and ok
    local_rev, ok = checked_git_out(repo_path, 'local commit query', 'rev-parse', 'HEAD')
    inspection_ok = inspection_ok and ok
    remote_rev, ok = checked_git_out(repo_path, 'origin/main query', 'rev-parse', 'origin/main')
    inspection_ok = inspection_ok and ok
    ahead, ok = checked_git_out(repo_path, 'ahead count query', 'rev-list', '--count', 'origin/main..HEAD')
    inspection_ok = inspection_ok and ok
    behind, ok = checked_git_out(repo_path, 'behind count query', 'rev-list', '--count', 'HEAD..origin/main')
    inspection_ok = inspection_ok and ok
    status_res = run_git(repo_path, 'status', '--porcelain')
    if status_res.returncode == 0:
        status_text = status_res.stdout.rstrip('\r\n')
    else:
        inspection_ok = False
        status_text = None
        err_msg = (status_res.stderr or status_res.stdout or '').strip()
        print(f'    ERROR: git status failed (exit code {status_res.returncode}).')
        if err_msg:
            for line in err_msg.splitlines():
                print(f'      {line}')

    print(f'    Branch: {branch}')
    print(f'    Local commit:  {local_rev}')
    print(f'    Remote commit: {remote_rev}' + ('' if fetch_ok else ' (STALE - fetch failed)'))
    print(f'    Ahead: {ahead} | Behind: {behind}' + ('' if fetch_ok else ' (STALE - fetch failed)'))
    if status_text is None:
        print('    Working tree: UNKNOWN (git status failed)')
    elif status_text:
        print('    Uncommitted changes:')
        for line in status_text.splitlines():
            print(f'      {line}')
    else:
        print('    Working tree: Clean')

    return inspection_ok and (fetch_ok or allow_offline)


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')
        except Exception:
            pass

    ap = argparse.ArgumentParser(description='Repository status inspector for Unread-Read')
    ap.add_argument('--allow-offline', action='store_true',
                    help='Return exit code 0 even if git fetch fails (warnings are still printed)')
    args = ap.parse_args()

    print('==================================================')
    print('Unread-Read Status Check')
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print('==================================================')

    ok = True
    for label, path in REPOS:
        if path == PIC_ROOT and not os.path.isdir(os.path.join(path, '.git')):
            print(f'[{label}] {path}')
            print('    WARNING: 私有圖片倉庫尚未 clone（參考圖、候選圖與實測輸出不在本機）。')
            print('    執行 sync.py 會自動 clone；或手動執行：')
            print(f'      git clone {PIC_URL} pic')
            continue
        ok = inspect_repo(label, path, args.allow_offline) and ok

    print('==================================================')
    if not ok:
        print('ERROR: Repository check failed; see warnings above.', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
