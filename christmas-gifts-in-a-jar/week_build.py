"""Weekly Molly build (python3 week5_build.py <week>): new hook slides, list slides, pins, extra pins, carousels, VO scripts.
Photos come from earlier pins (top 1000x980 = the item's book photo); the cover from a slide-4 image.
Usage: python3 week5_build.py   (writes to OUT)"""
import json, os, glob
from PIL import Image, ImageDraw, ImageOps, ImageFilter
from make_post import DEFAULTS, SERIF, BOLD, MED, rgb, font, wrap, centered, pill, shadowed, W, H
import make_carousel

import sys
WEEK = sys.argv[1] if len(sys.argv) > 1 else "5"
OUT = f"/home/claude/work/w{WEEK}"
P, S, BG, A = (rgb(DEFAULTS[k]) for k in ("primary", "secondary", "background", "accent"))
plan = json.load(open(f"week{WEEK}_plan.json"))
BAND = rgb(plan.get("pin_band", DEFAULTS["secondary"]))


def src_dir(key):
    for c in (f"posts/{key}", f"posts/w2_{key}", f"posts/w3_{key}", f"posts/w2_{key}r"):
        if os.path.isdir(c):
            return c
    raise FileNotFoundError(key)


def photo(key):
    return Image.open(f"{src_dir(key)}/pin.png").convert("RGB").crop((0, 0, 1000, 980))


def cover():
    im = Image.open("posts/033/4_book.png").convert("RGB")
    bg = Image.new("RGB", im.size, rgb(DEFAULTS["background"]))
    from PIL import ImageChops
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 40 else 0)
    box = diff.crop((0, 320, W, 1480)).getbbox()
    x0, y0, x1, y1 = box
    c = im.crop((x0, 320 + y0, x1, 320 + y1))
    # trim soft shadow: keep the core where the cover's dark border is
    return c


def fit(img, w, h, fy=0.5):
    return ImageOps.fit(img, (w, h), Image.LANCZOS, centering=(0.5, fy))


def collage(keys, w, h, gap=8):
    im = Image.new("RGB", (w, h), (255, 255, 255))
    n = len(keys)
    rows = [keys] if n == 1 else [keys[:2], keys[2:]] if n in (3, 4) else [keys[:2], keys[2:]]
    if n == 3:
        rows = [keys[:1], keys[1:]]
    rh = (h - gap * (len(rows) - 1)) // len(rows)
    y = 0
    for row in rows:
        cw = (w - gap * (len(row) - 1)) // len(row)
        x = 0
        for k in row:
            im.paste(fit(photo(k), cw, rh, 0.55), (x, y)); x += cw + gap
        y += rh + gap
    return im


def hook_slide(pic, tag, hook, sub, out):
    s = Image.new("RGB", (W, H), S)
    top = 800
    ph = fit(pic, W, H - top, 0.5) if pic.size != (W, H - top) else pic
    s.paste(ph, (0, top))
    # soft blend from band into photo
    g = Image.new("L", (1, 90))
    for y in range(90):
        g.putpixel((0, y), int(255 * (1 - y / 90)))
    s.paste(Image.new("RGB", (W, 90), S), (0, top), g.resize((W, 90)))
    d = ImageDraw.Draw(s)
    pill(d, tag, font(BOLD, 40), W // 2, 262, P, "white")
    f = font(SERIF, 88, 700)
    lines = wrap(d, hook, f, 960)
    if len(lines) > 3:
        f = font(SERIF, 76, 700); lines = wrap(d, hook, f, 960)
    y = centered(d, lines, f, 370, "white", gap=1.15)
    centered(d, [sub], font(MED, 46), y + 22, A)
    assert y + 22 + 60 < top + 40, (out, y)
    s.save(out)


def list_slide2(title, items, out):
    s = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(s)
    d.rectangle((0, 0, W, 330), fill=S)
    centered(d, [title], font(SERIF, 76, 700), 125, "white")
    n = len(items)
    rowh = 230 if n <= 4 else 205
    y = 380 if n <= 4 else 365
    for i, (k, name, sub) in enumerate(items, 1):
        th = fit(photo(k), rowh - 30, rowh - 30)
        s.paste(th, (110, y))
        d.ellipse((80, y - 22, 140, y + 38), fill=P)
        nf = font(BOLD, 36)
        d.text((110 - d.textlength(str(i), font=nf) / 2, y - 16), str(i), font=nf, fill="white")
        tx = 110 + rowh - 30 + 40
        nf2 = font(BOLD, 50 if len(name) < 22 else 42)
        d.text((tx, y + (rowh - 30) / 2 - 62), name, font=nf2, fill=S)
        d.text((tx, y + (rowh - 30) / 2 + 6), sub, font=font(MED, 38), fill=(110, 95, 85))
        y += rowh
    assert y < H - 380, (out, y)
    s.save(out)


def list_slide3(items, out):
    s = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(s)
    d.rectangle((0, 0, W, 330), fill=S)
    centered(d, ["All in one book"], font(SERIF, 76, 700), 125, "white")
    keys = [k for k, _, _ in items]
    cl = collage(keys, 960, 980)
    card = shadowed(cl).rotate(-1.5, expand=True, resample=Image.BICUBIC)
    s.paste(card, ((W - card.width) // 2, 360), card)
    centered(d, ["+ a printable gift tag for every jar"], font(MED, 44), 1440, S)
    s.save(out)


def pin_v2(pic, title, sub, out, cta="Get the recipe"):
    PW, PH = 1000, 1500
    p = Image.new("RGB", (PW, PH), BG)
    d = ImageDraw.Draw(p)
    d.rectangle((0, 0, PW, 300), fill=BAND)
    f = font(SERIF, 64, 700)
    lines = wrap(d, title, f, 900)
    if len(lines) > 2:
        f = font(SERIF, 54, 700); lines = wrap(d, title, f, 900)
    yy = 150 - len(lines) * f.size * 0.6 - 10
    yy = centered(d, lines, f, int(yy), "white", gap=1.15, w=PW)
    centered(d, [sub], font(MED, 36), yy + 6, A, w=PW)
    p.paste(fit(pic, PW, 900, 0.5), (0, 300))
    cv = cover()
    cv = cv.resize((250, int(250 * cv.height / cv.width)), Image.LANCZOS)
    cc = shadowed(cv, blur=12, off=8)
    p.paste(cc, (PW - cc.width - 20, PH - cc.height - 10), cc)
    d = ImageDraw.Draw(p)
    d.text((50, 1240), "Christmas Gifts in a Jar", font=font(SERIF, 48, 700), fill=P)
    d.text((50, 1305), "100 recipes + printable gift tags", font=font(MED, 32), fill=S)
    pill(d, cta, font(BOLD, 38), 210, 1380, P, "white")
    p.save(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    cover().save(f"{OUT}/cover.png")
    vo = []
    for v in plan["videos"]:
        o = f"{OUT}/{v['k']}"; os.makedirs(o, exist_ok=True)
        if v["type"] == "list":
            keys = [k for k, _, _ in v["items"]]
            hook_slide(collage(keys[:4] if len(keys) != 5 else keys, W, H - 800), v["tag"], v["hook"], v["subhook"], f"{o}/1_hook.png")
            list_slide2(v["list_title"], v["items"], f"{o}/2_list.png")
            list_slide3(v["items"], f"{o}/3_book.png")
            slides = [f"{o}/1_hook.png", f"{o}/2_list.png", f"{o}/3_book.png", "posts/w3_L18/4_book.png"]
            pin_v2(collage(keys[:4], 1000, 900), v["pin_title"], v["pin_sub"], f"{o}/pin.png", "Get the recipes")
        else:
            sd = f"posts/{v['src']}"
            hook_slide(photo(v["src"]), v["tag"], v["hook"], v["subhook"], f"{o}/1_hook.png")
            slides = [f"{o}/1_hook.png", f"{sd}/2_layers.png", f"{sd}/3_page.png", f"{sd}/4_book.png"]
            pin_v2(photo(v["src"]), v["pin_title"], v["pin_sub"], f"{o}/pin.png")
        vo.append({"out": f"{o}/video.mp4", "slides": slides, "script": v["script"],
                   "music": f"/home/claude/work/music/{v['music']}.wav", "speed": 1.08, "k": v["k"]})
    json.dump(vo, open(f"{OUT}/vo_jobs.json", "w"), indent=1)
    for k, src, title, sub, _ in plan["extra_pins"]:
        pin_v2(photo(src), title, sub, f"{OUT}/{k}.png")
    for c in plan["carousels"]:
        o = f"{OUT}/{c['k']}"; os.makedirs(o + "/ph", exist_ok=True)
        photo(c["cover"]).save(f"{o}/ph/cover.png")
        sl = []
        for i, (k, t, b) in enumerate(c["slides"]):
            pth = f"{o}/ph/{i}.png"; photo(k).save(pth)
            sl.append({"photo": pth, "title": t, "body": b, "focus": 0.55})
        r = {**DEFAULTS, "out": o, "tag": c["tag"], "hook": c["hook"], "subhook": c["subhook"],
             "cover_photo": f"{o}/ph/cover.png", "slides": sl, "cta_title": c["cta_title"],
             "cover": f"{OUT}/cover.png", "cover_focus": 0.5}
        make_carousel.build(r, o)
    print("built", len(plan["videos"]), "posts,", len(plan["extra_pins"]), "extra pins,", len(plan["carousels"]), "carousels")


if __name__ == "__main__":
    main()
