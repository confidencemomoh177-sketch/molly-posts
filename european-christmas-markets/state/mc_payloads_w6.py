"""Write Metricool createScheduledPost payloads for week 6 (Dec 8-14) to mc_w6.json.
Usage: python3 mc_payloads_w6.py <commit_sha>"""
import json, sys
sys.path.insert(0, '.')
from captions_w6 import C
from carousels_w6 import CAROUSELS
from carousel_captions_w6 import CAP
SHA = sys.argv[1]
RAW = f"https://raw.githubusercontent.com/confidencemomoh177-sketch/molly-posts/{SHA}/european-christmas-markets/"
BOARD = "617978448809090278"; TZ = "America/New_York"
cal = [r for r in json.load(open('calendar.json')) if 106 <= r['n'] <= 126]
out = []
def base(dt, net, text, media, extra, first=""):
    info = {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": first, "hasNotReadNotes": False,
            "media": media, "mediaAltText": [], "providers": [{"network": net}], "shortener": False,
            "smartLinkData": {"ids": []}, "text": text, "publicationDate": {"dateTime": dt, "timezone": TZ}}
    info.update(extra); return info
for r in cal:
    dt = f"{r['date']}T{r['time']}:00"; d = f"posts/{r['n']}_{r['key']}/"
    vid, pin = RAW + d + "video.mp4", RAW + d + "pin.jpg"
    tags = [t.lstrip('#') for t in C[r['key']]['tags']] + ["christmasmarkets", "europetravel", "christmas markets", "europe travel"]
    out.append(dict(ref=f"{r['n']} tiktok", date=dt, info=base(dt, "tiktok", r['tiktok'], [vid], {"tiktokData": {
        "privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentOwnBrand": True, "title": r['hook'], "autoAddMusic": False, "isAigc": True}})))
    out.append(dict(ref=f"{r['n']} instagram", date=dt, info=base(dt, "instagram", r['instagram'], [vid], {"instagramData": {
        "type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}})))
    out.append(dict(ref=f"{r['n']} youtube", date=dt, info=base(dt, "youtube", r['youtube_desc'], [vid], {"youtubeData": {
        "title": r['youtube_title'], "type": "short", "privacy": "public", "tags": tags, "category": "TRAVEL_EVENTS",
        "madeForKids": False, "isAiGeneratedContent": True}}, first=r['youtube_pinned_comment'])))
    out.append(dict(ref=f"{r['n']} pinterest", date=dt, info=base(dt, "pinterest", r['pin_desc'], [pin], {"pinterestData": {
        "boardId": BOARD, "pinTitle": r['pin_title'], "pinLink": r['pin_link'], "pinNewFormat": False,
        "isAiGenerated": True, "isAiGeneratedPerson": False}})))
for c in CAROUSELS:
    dt = f"{c['date']}T16:00:00"; d = f"carousels/{c['key']}/"; cap = CAP[c['key']]
    slides = [RAW + d + f"{i}.jpg" for i in range(1, 7)]
    tt = cap['tt'] + "\nFull guide in bio. " + c['tags']
    ig = (cap['title'] + ".\n\n" + cap['ig'] + "\n\nSave this for your trip planning 🎄\nDates, hours & itineraries for every market are in the guide (link in bio).\n\n"
          + c['tags'] + " #europeanchristmasmarkets #christmasineurope #europetravel")
    out.append(dict(ref=f"car {c['key']} tiktok", date=dt, info=base(dt, "tiktok", tt, slides, {"tiktokData": {
        "privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentOwnBrand": True, "title": cap['title'], "autoAddMusic": False,
        "photoCoverIndex": 0, "isAigc": True}})))
    out.append(dict(ref=f"car {c['key']} instagram", date=dt, info=base(dt, "instagram", ig, [RAW + d + "video.mp4"], {"instagramData": {
        "type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}})))
    assert len(tt) < 2200 and len(ig) < 2200
def dedupe(t):
    lines=t.split('\n'); last=lines[-1]
    if last.startswith('#'):
        seen=[]; [seen.append(w) for w in last.split() if w not in seen]; lines[-1]=' '.join(seen)
    return '\n'.join(lines)
for p in out: p['info']['text']=dedupe(p['info']['text'])
json.dump(out, open('mc_w6.json', 'w'), ensure_ascii=False, indent=0)
print(len(out))
