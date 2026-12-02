#!/usr/bin/env python3
"""repos.py: Shared repository locations for the Unread-Read dual-repo layout.

Main repo (public):   zhi816/Unread-Read       -> REPO_ROOT
Image repo (private): zhi816/Unread-Read-pic   -> REPO_ROOT/pic (ignored by the main repo)
"""
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..', '..'))

PIC_DIRNAME = 'pic'
PIC_ROOT = os.path.join(REPO_ROOT, PIC_DIRNAME)
PIC_URL = 'https://github.com/zhi816/Unread-Read-pic.git'

# (label, path) pairs inspected by status.py and sync.py, main repo first.
REPOS = [
    ('Unread-Read', REPO_ROOT),
    ('Unread-Read-pic', PIC_ROOT),
]
