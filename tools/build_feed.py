import json, os, sys, subprocess, email.utils, datetime, html
site, base = sys.argv[1], sys.argv[2].rstrip("/")
eps = json.load(open(os.path.join(site, "episodes.json")))
def dur(p):
    out = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout
    s = int(float(out)); return f"{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}"
items = []
for i, e in enumerate(eps):
    p = os.path.join(site, "episodes", e["file"]); size = os.path.getsize(p)
    d = datetime.datetime.fromisoformat(e["date"]) + datetime.timedelta(minutes=i)
    url = f"{base}/episodes/{e['file']}"
    items.append(f"""<item><title>{html.escape(e['title'])}</title><description>{html.escape(e['description'])}</description>
<enclosure url="{url}" length="{size}" type="audio/mpeg"/><guid isPermaLink="false">{html.escape(e['file'])}</guid>
<pubDate>{email.utils.format_datetime(d.replace(tzinfo=datetime.timezone.utc))}</pubDate><itunes:duration>{dur(p)}</itunes:duration><itunes:episode>{i+1}</itunes:episode></item>""")
rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"><channel>
<title>Rhythm Rounds</title><link>{base}/</link><language>en-us</language>
<description>Private audio briefings on arrhythmia literature.</description>
<itunes:author>Rhythm Rounds</itunes:author><itunes:block>Yes</itunes:block><itunes:explicit>false</itunes:explicit>
<itunes:category text="Science"/><itunes:image href="{base}/cover.png"/>
{chr(10).join(reversed(items))}
</channel></rss>"""
open(os.path.join(site, "feed.xml"), "w").write(rss); print("feed.xml with", len(items), "episodes")
