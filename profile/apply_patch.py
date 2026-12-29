#!/usr/bin/env python3
"""Temporary CI helper: adds the Kaggle connect link to render.py."""
from pathlib import Path

p = Path(__file__).with_name("render.py")
s = p.read_text(encoding="utf-8")

OLD_ICONS = 'ICONS = json.loads((ROOT / "icons.json").read_text())\n'
NEW_ICONS = OLD_ICONS + 'ICONS.update(json.loads((ROOT / "icons-extra.json").read_text()))\n'

OLD_LINKS = '''LINKS = [("gmail", "Email"), ("linkedin", "LinkedIn"), ("github", "GitHub"), ("leetcode", "LeetCode"),
         ("codechef", "CodeChef"), ("geeksforgeeks", "GFG"), ("hackerrank", "HackerRank"),
         ("portfolio", "Portfolio")]


def connect():
    for i, (slug, lab) in enumerate(LINKS):
'''
NEW_LINKS = '''LINKS = [("gmail", "Email"), ("linkedin", "LinkedIn"), ("github", "GitHub"), ("leetcode", "LeetCode"),
         ("codechef", "CodeChef"), ("geeksforgeeks", "GFG"), ("hackerrank", "HackerRank"),
         ("kaggle", "Kaggle"), ("portfolio", "Portfolio")]


def connect():
    keep = {f"12-link-{i + 1}-{lab.lower()}.svg" for i, (_, lab) in enumerate(LINKS)}
    for p in OUT.glob("12-link-*.svg"):
        if p.name not in keep:
            p.unlink()
    for i, (slug, lab) in enumerate(LINKS):
'''

assert s.count(OLD_ICONS) == 1, "icons marker not found"
assert s.count(OLD_LINKS) == 1, "links block not found"
s = s.replace(OLD_ICONS, NEW_ICONS).replace(OLD_LINKS, NEW_LINKS)
p.write_text(s, encoding="utf-8")
print("render.py patched")
