#!/usr/bin/env python3
"""Add (or refresh) a lesson in data/lessons.json from a folder of mp3 files.

Usage (run from the repo root, the folder that contains index.html):
    python3 tools/add_lesson.py 18 "Lesson title here"
    python3 tools/add_lesson.py 18 "Lesson title here" --folder "Lesson 18"

It looks inside the folder "Lesson 18/" for the five audio files and works out which is which
from the file name:
    preview  -> Preview        (name contains "preview")
    s1/2/3   -> Scenario 1/2/3 (name contains "scenario1", "scenario2", "scenario3", or ends -S1/-S2/-S3)
    review   -> Review         (name contains "review")
If an image  images/L18S1.jpg  exists it is used as the lesson picture; otherwise a neutral placeholder is shown.
Existing richer entries (word-synced text, slideshows, worksheets) for the same lesson number are kept:
only the audio paths / title are updated.
"""
import argparse, json, os, re, sys

LABELS = ["Preview", "Scenario 1", "Scenario 2", "Scenario 3", "Review"]

def slot(name):
    n = name.lower()
    if "preview" in n: return 0
    if "review" in n: return 4
    m = re.search(r"scenario\s*_?([123])", n) or re.search(r"[-_]s([123])\b", n) or re.search(r"[-_]s([123])\.", n)
    if m: return int(m.group(1))
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("title")
    ap.add_argument("--folder", default=None)
    a = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    folder = a.folder or f"Lesson {a.n}"
    path = os.path.join(root, folder)
    if not os.path.isdir(path):
        sys.exit(f"Folder not found: {path}")
    found = {}
    for f in sorted(os.listdir(path)):
        if f.lower().endswith(".mp3"):
            s = slot(f)
            if s is None:
                print("  ? skipped (can't tell which track):", f)
            elif s in found:
                print("  ? duplicate for", LABELS[s], "- keeping", found[s], "ignoring", f)
            else:
                found[s] = f
    if not found:
        sys.exit("No usable .mp3 files found.")
    dpath = os.path.join(root, "data", "lessons.json")
    data = json.load(open(dpath, encoding="utf-8"))
    lessons = data["lessons"]
    lesson = next((l for l in lessons if l["n"] == a.n), None)
    if lesson is None:
        lesson = {"n": a.n, "title": a.title, "tracks": [], "groups": [], "vocab": []}
        lessons.append(lesson)
        print("Creating lesson", a.n)
    else:
        lesson["title"] = a.title
        print("Updating lesson", a.n)
    img = f"images/L{a.n}S1.jpg"
    if os.path.exists(os.path.join(root, img)):
        lesson["img"] = img
    tracks = lesson.get("tracks") or []
    tracks = (tracks + [None] * 5)[:5]
    for s, f in found.items():
        t = tracks[s] or {"name": LABELS[s], "sub": ""}
        t["audio"] = f"{folder}/{f}"
        tracks[s] = t
    lesson["tracks"] = tracks  # the app accepts empty (null) slots and hides them
    lessons.sort(key=lambda l: l["n"])
    json.dump(data, open(dpath, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for i, t in enumerate(tracks):
        print(f"  {LABELS[i]:11s}", t["audio"] if t else "(missing)")
    print("Done. Commit and push, then refresh the app (give GitHub ~1 minute).")

if __name__ == "__main__":
    main()
