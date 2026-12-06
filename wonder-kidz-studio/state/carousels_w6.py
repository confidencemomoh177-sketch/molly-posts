"""Week 6 (7-13 Dec), TikTok only, with voiceover: 4 carousel-style posts, rendered as slides AND as music videos
(week-2 review: silent photo carousels got almost no reach; videos get FYP/Reels reach).
Usage: python3 carousels_w6.py  -> carousels_w6/NN_key/{ig,tt}_SS.jpg + video.mp4"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carousel import *  # noqa  (slide, tiktok, page, C, split, CTA_ACT, CTA_COL, build, REPO, ACT, GREEN, RED)
import pymupdf as fitz
from PIL import Image

# SEN = "/home/claude/molly-posts/wonder-kidz-studio/books/large_print_seniors_interior.pdf"
def sen(n):
    d = fitz.open(SEN); pix = d[n - 1].get_pixmap(dpi=110)
    from carousel import trim
    return trim(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
# COVER_SEN = Image.open(f"{REPO}/site/img/large-print-christmas-word-search-for-seniors.jpg").convert("RGB")

CDN = "/home/claude/molly-posts/wonder-kidz-studio/books/cozy_christmas_countdown/Cozy_Christmas_Countdown_Interior.pdf"
def cdn(n):
    d = fitz.open(CDN); pix = d[n - 1].get_pixmap(dpi=110)
    from carousel import trim
    return trim(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
IMG = f"{REPO}/site/img"
COV = lambda f: Image.open(f"{IMG}/{f}").convert("RGB")
CP = f"{REPO}/colored_pages"
BA = lambda k: split(f"{CP}/{k}_lines.png", f"{CP}/{k}_colored.png")

CAROUSELS = [
 dict(key="next_week_peek", date="2026-12-07", music="children_bright_xylophone.wav",
   vo=["What's coming next in the countdown?", "A Christmas market, a scarf for Waddles, and joke day!", "Find a golden star every day. Link in bio!"], slides=[
   dict(kicker="Sneak peek", title="Coming up in the countdown", body="Cozy Christmas Countdown · Days 14 to 16", img=cdn(33), tsize=68),
   dict(kicker="Day 14", title="The Christmas Market", body="Cookies, cocoa and candy canes. \"I spy… a star!\"", img=cdn(33)),
   dict(kicker="Day 15", title="A Scarf for Waddles", body="Red stripe, white stripe, red stripe, white stripe…", img=cdn(35)),
   dict(kicker="Day 16", title="Waddles' Joke Day", body="Pip laughed so hard he snorted cocoa!", img=cdn(37)),
   dict(bg=RED, kicker="Cozy Christmas Countdown", title="25 days of cozy fun", body="A story, an activity and a kindness mission every day. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Save this for December")]),
 dict(key="bedtime_stories", date="2026-12-09", music="christmas_we_wish_piano.wav",
   vo=["Three cozy Christmas stories for bedtime.", "A first snowball, paper snowflakes, and a cocoa cafe.", "Every story hides a golden star. Link in bio!"], slides=[
   dict(kicker="Bedtime", title="3 cozy Christmas stories to read tonight", body="Short enough for sleepy eyes", img=cdn(11), tsize=62),
   dict(kicker="Story 1", title="Waddles' First Snowball", body="\"SNOW DAY!\" shouted Waddles.", img=cdn(11)),
   dict(kicker="Story 2", title="Juniper's Paper Snowflakes", body="No two were the same! Snip, snip, snip.", img=cdn(13)),
   dict(kicker="Story 3", title="The Cocoa Café", body="Waddles ordered extra extra marshmallows.", img=cdn(15)),
   dict(bg=GREEN, kicker="Cozy Christmas Countdown", title="A story for every day", body="December 1st to 25th · ages 4–8. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Save this for bedtime")]),
 dict(key="gift_inside", date="2026-12-11", music="christmas_jingle_bells_musicbox.wav",
   vo=["Need a last-minute gift for a little one?", "Here's what's inside the Cozy Christmas Countdown.", "It's a printable. Download it tonight. Link in bio!"], slides=[
   dict(kicker="Last-minute gift", title="What's inside the Cozy Christmas Countdown?", body="Printable · instant download · ages 4–8", img=cdn(43), tsize=60),
   dict(kicker="Every day", title="A story to read aloud", body="Swoosh! Waddles twirled on the frozen pond.", img=cdn(43)),
   dict(kicker="Every day", title="A Kindness Mission", body="Say thank you to someone who helps you every day.", img=cdn(45)),
   dict(kicker="Every day", title="A golden star to find", body="Find all 25 before Christmas morning!", img=cdn(53)),
   dict(bg=RED, kicker="Print it tonight", title="Cozy Christmas Countdown", body="A story, coloring page and craft for every day. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Last-minute gift idea")]),
 dict(key="music_presents_play", date="2026-12-13", music="children_row_row_bells.wav",
   vo=["Music, secret presents, and a Christmas play!", "Here's what the friends get up to next week.", "From our Cozy Christmas Countdown. Link in bio!"], slides=[
   dict(kicker="Next week", title="Music, presents and a Christmas play", body="Cozy Christmas Countdown · Days 17, 18 and 21", img=cdn(39), tsize=64),
   dict(kicker="Day 17", title="Jingle and Jive", body="Pip tapped a spoon on a pot. Clap, clap, shake!", img=cdn(39)),
   dict(kicker="Day 18", title="Pip's Secret Presents", body="He used so much tape that one present stuck to his paw!", img=cdn(41)),
   dict(kicker="Day 21", title="The Christmas Play", body="Waddles was a very wobbly star.", img=cdn(47)),
   dict(bg=GREEN, kicker="Cozy Christmas Countdown", title="12 days to go", body="It's not too late to start. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Save this for next week")]),
]

SLIDE_S, FADE = 3.2, 0.45


def video(folder, music):
    tts = sorted(f for f in os.listdir(folder) if f.startswith("tt_"))
    n = len(tts); dur = n * SLIDE_S - (n - 1) * FADE
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for f in tts: args += ["-loop", "1", "-t", str(SLIDE_S), "-i", f"{folder}/{f}"]
    args += ["-i", f"/home/claude/wk/music/{music}"]
    fc, last = [], "[0:v]"
    for i in range(1, n):
        off = i * (SLIDE_S - FADE)
        out = f"[v{i}]"; fc.append(f"{last}[{i}:v]xfade=transition=fade:duration={FADE}:offset={off:.2f}{out}"); last = out
    fc.append(f"{last}format=yuv420p,scale=1080:1920[vout]")
    fc.append(f"[{n}:a]atrim=0:{dur:.2f},afade=t=out:st={dur-1.5:.2f}:d=1.5[aout]")
    args += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-r", "30", "-c:v", "libx264",
             "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", f"{folder}/video.mp4"]
    subprocess.run(args, check=True)
    return dur


if __name__ == "__main__":
    for c in CAROUSELS:  # videos: no "swipe" buttons
        c["slides"] = [dict(x, foot=x.get("foot", "")) if i < len(c["slides"]) - 1 else x for i, x in enumerate(c["slides"])]
    out = f"{REPO}/carousels_w6"
    build(CAROUSELS, out, sys.argv[1:])
    for n, c in enumerate(CAROUSELS):
        if sys.argv[1:] and c["key"] not in sys.argv[1:]: continue
        f = f"{out}/{n+1:02d}_{c['key']}"
        print(c["key"], round(video(f, c["music"]), 1), "s")
        os.replace(f"{f}/video.mp4", f"{f}/video_music.mp4")
        from voiceover import voiceover
        print(voiceover(f"{f}/video_music.mp4", c["vo"], f"{f}/video.mp4"))
