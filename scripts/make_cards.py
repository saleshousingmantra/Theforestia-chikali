# -*- coding: utf-8 -*-
"""Generates one branded 1200x630 illustration per guide (images/blog/<slug>*.webp and <slug>-og.jpg).
Original artwork (logo, title, key figure), so no other project's pictures are implied.
Run by build_all.sh before build_site.py; skips guides whose title/figure did not change (images/blog/.cards.json).
Needs Pillow and the Inter OTF fonts (fc-list | grep Inter); falls back to the site's own woff2 converted to ttf."""
import os, json, hashlib, re, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import content as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "images", "blog")
os.makedirs(OUT, exist_ok=True)
BOLD = next(p for p in ("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf") if os.path.exists(p))
MED = next(p for p in ("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", "/usr/share/fonts/opentype/inter/Inter-Medium.otf") if os.path.exists(p))
LOGO = Image.open(os.path.join(ROOT, "images/logo/forestia-logo-light.webp")).convert("RGBA")
W, H = 1200, 630
CAT_NAME = {"project": "Project guide", "locality": "Locality guide", "buying": "Buying guide", "topic": "Chikhali flat guide", "tool": "Free calculator", "plans": "Floor plans", "amen": "Amenity guide", "bhk": "BHK by area", "budget": "Budget guide", "area": "Area guide"}


def stat(g):
    s = g["slug"]
    if g.get("stat"):
        return g["stat"]
    mm = re.match(r"(\d+)-sq-ft-(\d)-bhk", s)
    if mm:
        u = C.UNITS[mm.group(1)]
        return f"{u['kind']}  \u00b7  {u['total'][1]:.0f} sq ft total carpet"
    if s.startswith("2-bhk"):
        return "2 BHK  \u00b7  741\u2013779 sq ft total carpet"
    if s.startswith("3-bhk"):
        return "3 BHK  \u00b7  903\u2013904 sq ft total carpet"
    if g["cat"] == "tool":
        return "Free calculator  \u00b7  illustrative figures"
    if g["cat"] == "locality" or g["cat"] == "topic":
        return "Dehu-Alandi Road, Chikhali, Pune"
    if g["cat"] == "amen":
        return "30+ amenities  \u00b7  pool, gyms, rooftop"
    return "2 & 3 BHK  \u00b7  Chikhali, Pune"


def short_title(t):
    t = re.sub(r"\s*\|.*$", "", t)
    t = t.replace("The Forestia Chikhali ", "").replace("at The Forestia, Chikhali", "").replace("The Forestia ", "")
    return t.strip()


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_card(g):
    seed = int(hashlib.md5(g["slug"].encode()).hexdigest()[:6], 16)
    img = Image.new("RGB", (W, H), "#01382f")
    px = Image.new("RGB", (W, H))
    # diagonal gradient
    top, bot = (10, 74, 59), (1, 40, 33)
    v = Image.linear_gradient("L").resize((W, H))
    hz = Image.linear_gradient("L").rotate(90).resize((W, H))
    grad = ImageChops.add(v, hz, scale=2)
    img = Image.composite(Image.new("RGB", (W, H), bot), Image.new("RGB", (W, H), top), grad)
    d = ImageDraw.Draw(img, "RGBA")
    # decorative arcs (echo the logo's C mark), position varies per page
    cx, cy = 880 + (seed % 260), 120 + (seed // 7 % 300)
    for i, r in enumerate((420, 330, 240, 150)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(230, 191, 104, 46 - i * 7), width=3)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((cx - 160, cy - 160, cx + 160, cy + 160), fill=(230, 191, 104, 70))
    img = Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(80))).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    # logo
    lg = LOGO.resize((int(LOGO.width * 0.36), int(LOGO.height * 0.36)), Image.LANCZOS)
    img.paste(lg, (56, 40), lg)
    # category pill
    f_pill = ImageFont.truetype(MED, 24)
    label = CAT_NAME[g["cat"]].upper()
    tw = d.textlength(label, font=f_pill)
    d.rounded_rectangle((W - 56 - tw - 44, 52, W - 56, 100), radius=24, outline=(230, 191, 104, 255), width=2)
    d.text((W - 56 - tw - 22, 76), label, font=f_pill, fill=(230, 191, 104, 255), anchor="lm")
    # title (brand eyebrow above it)
    f_e = ImageFont.truetype(MED, 26)
    d.text((60, 196), "THE FORESTIA CHIKHALI", font=f_e, fill=(230, 191, 104, 255), anchor="lm")
    title = short_title(g["title"])
    size = 70
    while True:
        f_t = ImageFont.truetype(BOLD, size)
        lines = wrap(d, title, f_t, 1040)
        if len(lines) <= 3 or size <= 46:
            break
        size -= 4
    lines = lines[:4]
    y = 228
    for ln in lines:
        d.text((60, y), ln, font=f_t, fill="white")
        y += int(size * 1.16)
    # stat band
    f_s = ImageFont.truetype(MED, 32)
    d.rectangle((0, 520, W, H), fill=(0, 0, 0, 70))
    d.rectangle((60, 520, 60 + 90, 524), fill=(230, 191, 104, 255))
    d.text((60, 560), stat(g), font=f_s, fill=(255, 215, 122, 255), anchor="lm")
    return img


def main():
    mf = os.path.join(OUT, ".cards.json")
    old = json.load(open(mf)) if os.path.exists(mf) else {}
    new, made = {}, 0
    for g in C.GUIDES:
        key = hashlib.md5((g["title"] + "|" + stat(g) + "|" + g["cat"] + "|v5").encode()).hexdigest()
        new[g["slug"]] = key
        base = os.path.join(OUT, g["slug"])
        if old.get(g["slug"]) == key and os.path.exists(base + ".webp") and os.path.exists(base + "-og.jpg"):
            continue
        im = draw_card(g)
        im.save(base + ".webp", "WEBP", quality=80, method=6)
        im.save(base + "-og.jpg", "JPEG", quality=82, optimize=True)
        for w in (480, 640, 800):
            im.resize((w, round(H * w / W)), Image.LANCZOS).save(f"{base}-{w}.webp", "WEBP", quality=78, method=6)
        made += 1
    for f in os.listdir(OUT):   # remove cards of guides that no longer exist
        m = re.match(r"(.+?)(-\d+)?\.webp$|(.+)-og\.jpg$", f)
        if m and (m.group(1) or m.group(3)) not in new and not f.startswith("."):
            os.remove(os.path.join(OUT, f))
    json.dump(new, open(mf, "w"), indent=0, sort_keys=True)
    print("cards generated:", made, "of", len(new))


if __name__ == "__main__":
    main()
