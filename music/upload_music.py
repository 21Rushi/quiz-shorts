"""One-off: upload a music video from music/<name>/ and schedule it (YouTube publishes it itself).

Usage: python music/upload_music.py music/gaana-nahi-aata
Folder holds video.mp4, meta.json and (optional) thumbnail.jpg.
"""
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from youtube_upload import upload, get_service  # noqa: E402
from googleapiclient.http import MediaFileUpload  # noqa: E402

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))

folder = sys.argv[1]
meta = json.load(open(os.path.join(folder, "meta.json"), encoding="utf-8"))
when = dt.datetime.fromisoformat(meta["publish_at_ist"]).replace(tzinfo=IST)
publish_at = when if when > dt.datetime.now(IST) + dt.timedelta(minutes=5) else None

tags, total = [], 0
for t in dict.fromkeys(meta["tags"]):  # YouTube caps tags at 500 chars
    if total + len(t) + 2 > 480:
        break
    tags.append(t)
    total += len(t) + 2

vid = upload(os.path.join(folder, "video.mp4"), meta["title"], meta["description"], tags,
             privacy="public", category_id=meta.get("category_id", "10"), publish_at=publish_at,
             synthetic=meta.get("synthetic", False), language=meta.get("language", "hi"),
             audio_language=meta.get("audio_language"))
print(f"Uploaded: https://youtu.be/{vid}  (goes public {when.isoformat() if publish_at else 'now'})")

thumb = os.path.join(folder, "thumbnail.jpg")
if os.path.isfile(thumb):
    try:
        get_service().thumbnails().set(videoId=vid, media_body=MediaFileUpload(thumb, mimetype="image/jpeg")).execute()
        print("Custom thumbnail set.")
    except Exception as e:  # needs a verified channel / youtube scope - not fatal
        print(f"::warning title=Thumbnail not set::{str(e)[:300]}")

summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a") as f:
        f.write(f"### {meta['title']}\n\nhttps://youtu.be/{vid}\n\nScheduled: {when.isoformat()}\n")
