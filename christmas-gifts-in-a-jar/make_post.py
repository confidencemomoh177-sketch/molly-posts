"""Shared helpers from the Book Social Media Autopilot framework (make_post.py, helper subset)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

G = "/usr/share/fonts/truetype/google-fonts/"
SERIF, BOLD, MED = G + "Lora-Variable.ttf", G + "Poppins-Bold.ttf", G + "Poppins-Medium.ttf"
W, H = 1080, 1920

DEFAULTS = {
    "primary": "#B22228", "secondary": "#1C4A30", "background": "#FCF6EB", "accent": "#FFDE96",
    "swipe_text": "swipe for the recipe",
    "inside_title": "What goes in the jar",
    "page_title": "Jar No. {num} from the book",
    "page_extra": "+ a printable gift tag for every jar",
    "more_title": "{more} more jars like this",
    "cta": "Link in bio",
    "pin_cta": "Get the recipe",
    "page_cut": 1470,
    "page_side": 120,
}


def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f


def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]


def centered(d, lines, f, y, fill, gap=1.2, stroke=0, w=W):
    for ln in lines:
        d.text(((w - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=fill,
               stroke_width=stroke, stroke_fill=(20, 10, 5))
        y += int(f.size * gap)
    return y


def pill(d, text, f, cx, y, bg, fg, px=40, py=18):
    tw = d.textlength(text, font=f)
    d.rounded_rectangle((cx - tw / 2 - px, y, cx + tw / 2 + px, y + f.size + 2 * py),
                        radius=(f.size + 2 * py) // 2, fill=bg)
    d.text((cx - tw / 2, y + py - f.size * .12), text, font=f, fill=fg)


def fill_frame(img, w, h):
    return ImageOps.fit(img, (w, h), Image.LANCZOS, centering=(0.5, 0.45))


def shadowed(img, blur=24, off=18, alpha=150):
    pad = blur * 2
    sh = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((pad, pad + off, pad + img.width, pad + img.height + off), fill=(0, 0, 0, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    sh.paste(img, (pad, pad))
    return sh
