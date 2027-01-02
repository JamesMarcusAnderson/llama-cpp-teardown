#!/usr/bin/env python3
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE_URL = "https://github.com/JamesMarcusAnderson/c11-gpu-inference-runtime"
SKIP_DIRS = {".git", "autonomy", "__pycache__"}
SKIP_FILES = {"AUTONOMY.md"}


def derived():
    with open(os.path.join(ROOT, "README.md")) as fh:
        text = fh.read()
    repos = re.findall(
        r"https://github\.com/JamesMarcusAnderson/[A-Za-z0-9_.-]+", text)
    files = set()
    for dirpath, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            rel = os.path.relpath(os.path.join(dirpath, name), ROOT)
            if rel not in SKIP_FILES:
                files.add(rel)
    return {"urls": repos, "files": files, "text": text}


def drifts():
    d = derived()
    out = []
    bad = [u for u in d["urls"] if u != LIVE_URL]
    for u in bad:
        out.append({"path": "README.md", "old": u, "new": LIVE_URL,
                    "claim": "live_link"})
    if not bad and LIVE_URL not in d["urls"]:
        out.append({"path": "README.md", "old": "", "new": "",
                    "claim": "live_link"})
    if d["files"] != {"README.md"} or \
            "currently holds only this plan" not in d["text"]:
        out.append({"path": "README.md", "old": "", "new": "",
                    "claim": "plan_only_tree"})
    marker = re.search(r"`findings\.md`[^\n]*Not yet written", d["text"])
    if not marker or os.path.isfile(os.path.join(ROOT, "findings.md")):
        out.append({"path": "README.md", "old": "", "new": "",
                    "claim": "planned_file_state"})
    return out


def main():
    d = drifts()
    score = 1000 - 100 * len(d)
    if not os.path.isfile(os.path.join(ROOT, "AUTONOMY.md")):
        score -= 25
    if len(sys.argv) > 1 and sys.argv[1] == "--edits":
        print(json.dumps([e for e in d if e["old"]]))
    else:
        print(score)
    return 0


if __name__ == "__main__":
    sys.exit(main())

