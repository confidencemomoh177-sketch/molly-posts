"""Week 5 (30 Nov-6 Dec), with voiceover: 4 carousel-style posts, rendered as slides AND as music videos
(week-2 review: silent photo carousels got almost no reach; videos get FYP/Reels reach).
Usage: python3 carousels_w5.py  -> carousels_w5/NN_key/{ig,tt}_SS.jpg + video.mp4"""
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
 dict(key="snow_day_games", date="2026-11-30", music="christmas_jingle_bells_piano.wav",
   vo=["Snow day? Here are three indoor games.", "Snowball toss, move like the friends, and paper snowflakes.", "All from our Cozy Christmas Countdown. Link in bio!"], slides=[
   dict(kicker="Snow day?", title="3 indoor games for a snowy day", body="From our Cozy Christmas Countdown", img=cdn(12), tsize=68),
   dict(kicker="Game 1", title="Indoor snowball toss", body="Scrunch up 10 paper snowballs and aim for the basket!", img=cdn(12)),
   dict(kicker="Game 2", title="Move like the friends", body="Hop like Juniper, waddle like Waddles, stomp like Pip!", img=cdn(28)),
   dict(kicker="Craft", title="Make a paper snowflake", body="Fold, snip with a grown-up, and open it up. Ta-da!", img=cdn(14)),
   dict(bg=RED, kicker="Cozy Christmas Countdown", title="25 days of cozy fun", body="A story, an activity and a kindness mission every day. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Save this for a snow day")]),
 dict(key="three_crafts", date="2026-12-02", music="christmas_we_wish_musicbox.wav",
   vo=["Three easy Christmas crafts for kids.", "A Christmas card, ornament cut-outs, and gift tags to color.", "All from our Cozy Christmas Countdown. Link in bio!"], slides=[
   dict(kicker="Crafty kids", title="3 easy Christmas crafts", body="Paper, crayons and a grown-up with scissors", img=cdn(20), tsize=70),
   dict(kicker="Craft 1", title="Make a Christmas card", body="Fold, draw, write a message, and give it to someone special!", img=cdn(20)),
   dict(kicker="Craft 2", title="Ornament cut-outs", body="Color, cut out and hang them up with string.", img=cdn(22)),
   dict(kicker="Craft 3", title="Gift tags to color", body="Color the tags and write who each gift is for.", img=cdn(30)),
   dict(bg=RED, kicker="Cozy Christmas Countdown", title="25 days of cozy fun", body="A story, an activity and a kindness mission every day. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Save this for craft time")]),
 dict(key="kindness_ideas", date="2026-12-04", music="children_twinkle_xylophone.wav",
   vo=["Three little kindness ideas for December.", "Kindness bingo, a card for a friend, and a thank-you note.", "From our Cozy Christmas Countdown. Link in bio!"], slides=[
   dict(kicker="Kind kids", title="3 kindness ideas for December", body="Small missions to share with family and friends", img=cdn(26), tsize=68),
   dict(kicker="Idea 1", title="Kindness bingo", body="Give a hug, say thank you, help set the table…", img=cdn(26)),
   dict(kicker="Idea 2", title="A card for a friend", body="Pip, Juniper and Waddles make a card for Grandma Owl.", img=cdn(19)),
   dict(kicker="Idea 3", title="Write a thank-you note", body="Draw a little picture in the corner and sign your name.", img=cdn(46)),
   dict(bg=GREEN, kicker="Cozy Christmas Countdown", title="A Kindness Mission every day", body="December 1st to 25th · ages 4–8. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Save this kindness list")]),
 dict(key="last_four_days", date="2026-12-06", music="children_twinkle_musicbox.wav",
   vo=["What happens on the last four days of the countdown?", "Cookie day, a blanket fort, Christmas Eve, and Christmas morning!", "Find all twenty-five stars. Link in bio!"], slides=[
   dict(kicker="Sneak peek", title="The last 4 days of the countdown", body="Cozy Christmas Countdown · Days 22 to 25", img=cdn(49), tsize=66),
   dict(kicker="Day 22", title="Cookie Day", body="Stir, stir, stir! Pip mixed the cookie dough.", img=cdn(49)),
   dict(kicker="Day 23", title="The Cozy Blanket Fort", body="It was the day before Christmas Eve.", img=cdn(51)),
   dict(kicker="Day 24 & 25", title="Christmas Eve & Christmas Morning", body="Will the lantern glow?", img=cdn(55)),
   dict(bg=RED, kicker="Cozy Christmas Countdown", title="Find all 25 stars", body="A story, an activity and a kindness mission every day. Link in bio.", img=COV("cozy-christmas-countdown.jpg"), foot="Save this for December")]),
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
    out = f"{REPO}/carousels_w5"
    build(CAROUSELS, out, sys.argv[1:])
    for n, c in enumerate(CAROUSELS):
        if sys.argv[1:] and c["key"] not in sys.argv[1:]: continue
        f = f"{out}/{n+1:02d}_{c['key']}"
        print(c["key"], round(video(f, c["music"]), 1), "s")
        os.replace(f"{f}/video.mp4", f"{f}/video_music.mp4")
        from voiceover import voiceover
        print(voiceover(f"{f}/video_music.mp4", c["vo"], f"{f}/video.mp4"))
