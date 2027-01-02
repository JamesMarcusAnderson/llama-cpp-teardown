#!/usr/bin/env python3
import os
import re
import sys

ROOT = os.environ.get("AUTONOMY_ROOT") or os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))
LIVE = "c11-gpu-inference-runtime"
SKIP_DIRS = {".git", "autonomy", "__pycache__"}
SKIP_FILES = {"AUTONOMY.md"}


def main():
    fails = []
    path = os.path.join(ROOT, "README.md")
    if not os.path.isfile(path):
        print("CHECK FAIL: README.md missing")
        return 1
    with open(path) as fh:
        text = fh.read()
    repos = re.findall(
        r"https://github\.com/JamesMarcusAnderson/([A-Za-z0-9_.-]+)", text)
    for repo in repos:
        if repo != LIVE:
            fails.append("dead or non-live repo link: " + repo)
    if LIVE not in repos:
        fails.append("live repo link missing: " + LIVE)
    for line in text.splitlines():
        for token in re.findall(r"`([^`]+)`", line):
            if re.search(r"\.(md|html|txt|json|py)$", token):
                if "Not yet written" in line or "To be" in line:
                    continue
                if not os.path.isfile(os.path.join(ROOT, token)):
                    fails.append("referenced file does not exist: " + token)
    extra = []
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            rel = os.path.relpath(os.path.join(dirpath, name), ROOT)
            if rel not in SKIP_FILES and rel != "README.md":
                extra.append(rel)
    if extra:
        fails.append("plan-only tree has extra files: " + ", ".join(extra))
    if "currently holds only this plan" not in text:
        fails.append("plan framing statement missing")
    if fails:
        for f in fails:
            print("CHECK FAIL: " + f)
        return 1
    print("CHECK PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
