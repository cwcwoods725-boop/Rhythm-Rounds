"""Render every episode listed in a batch file, add them to episodes.json, rebuild the feed.
Batch file: JSON list of {"script": path, "file": "name.mp3", "title":..., "description":..., "album":...}
usage: python3 -I tools/produce.py batch.json   (run from the repo root; then git add/commit/push)
Renders two at a time. Skips any episode whose mp3 already exists."""
import json, sys, os, subprocess, datetime
from concurrent.futures import ThreadPoolExecutor
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
batch = json.load(open(sys.argv[1]))
def run(e):
    out = os.path.join(root, "episodes", e["file"])
    if os.path.exists(out): return out
    subprocess.run(["python3", "-I", os.path.join(root, "tools", "render.py"), e["script"], out,
                    e["title"], e.get("album", "Rhythm Rounds")], check=True)
    return out
with ThreadPoolExecutor(2) as ex: list(ex.map(run, batch))
idx_p = os.path.join(root, "episodes.json"); idx = json.load(open(idx_p)); have = {x["file"] for x in idx}
now = datetime.datetime.utcnow().replace(microsecond=0)
for i, e in enumerate(batch):
    if e["file"] not in have:
        idx.append({"file": e["file"], "title": e["title"], "description": e["description"],
                    "date": (now + datetime.timedelta(minutes=i)).isoformat()})
json.dump(idx, open(idx_p, "w"), indent=0)
subprocess.run(["python3", "-I", os.path.join(root, "tools", "build_feed.py"), root,
                "https://raw.githubusercontent.com/cwcwoods725-boop/Rhythm-Rounds/main"], check=True)
