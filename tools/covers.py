"""Pictures for sharing: one 1200x630 card per article (painted GamerBhai scene + the article's own title).
  python -I tools/covers.py gta6-site
Only makes cards that are missing or whose title changed (tools/covers.json remembers them), so it is quick to run each time.
Also writes the site-sized painted scenes to img/s/<name>.webp (900 px wide) and .jpg (1200 px, for Google).
"""
import json, os, sys, zlib
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = sys.argv[1] if len(sys.argv) > 1 else "gta6-site"
FONT = os.path.join(HERE, "fonts", "Unbounded-600.ttf")
INK, TEXT, YELLOW, PINK = (21, 13, 43), (245, 241, 255), (255, 207, 63), (255, 95, 174)
SRC = {"games": "tools/scenes/games.png", "movies": "tools/scenes/movies.png", "urdu": "tools/scenes/urdu.png",
       "gta1": "gta6-site/img/boot/scene1.webp", "gta2": "gta6-site/img/boot/scene2.webp", "gta3": "gta6-site/img/boot/scene3.webp", "gta4": "gta6-site/img/boot/scene4.webp"}
ROOT = os.path.dirname(HERE)

def scene_of(a):
    """Which painted scene stands for an article."""
    if a.get("cat") == "Movies": return "movies"
    if a.get("cat") == "Games": return "games"
    return "gta%d" % (zlib.crc32(a["slug"].encode()) % 4 + 1)

def fit(im, w, h):
    r = max(w / im.width, h / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def wrap(dr, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if dr.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    return [l for l in lines + [cur] if l]

def card(a, bg, out):
    im = bg.copy(); dr = ImageDraw.Draw(im)
    for size in range(54, 29, -2):
        f = ImageFont.truetype(FONT, size); lines = wrap(dr, a["title"], f, 960)
        if len(lines) <= 4 and all(dr.textlength(l, font=f) <= 960 for l in lines): break
    lh = round(size * 1.24); h = lh * len(lines) + 104; top = 630 - h - 40
    for k in (3, 2, 1): dr.rectangle((40 + k * 9, top + k * 9 - 27, 1100 + k * 9, 630 - 67 + k * 9), fill=INK, outline=TEXT)   # stacked hairline sheets
    dr.rectangle((40, top - 27, 1100, 630 - 67), fill=INK, outline=TEXT)
    small = ImageFont.truetype(FONT, 21)
    dr.text((76, top + 2), {"GTA 6": "GTA 6"}.get(a.get("cat", "GTA 6"), a.get("cat")) + ("  ·  ROMAN URDU" if a.get("lang") == "ur" else ""), font=small, fill=YELLOW)
    dr.text((1064, top + 2), "gamerbhai.com", font=small, fill=PINK, anchor="ra")
    for i, l in enumerate(lines): dr.text((76, top + 46 + i * lh), l, font=f, fill=TEXT)
    im.save(out, "JPEG", quality=80, optimize=True, progressive=True)

if __name__ == "__main__":
    os.makedirs(os.path.join(SITE, "img", "s"), exist_ok=True); os.makedirs(os.path.join(SITE, "img", "c"), exist_ok=True)
    big = {}
    for k, p in SRC.items():
        im = Image.open(os.path.join(ROOT, p)).convert("RGB"); big[k] = fit(im, 1200, 630)
        w, j = os.path.join(SITE, "img", "s", k + ".webp"), os.path.join(SITE, "img", "s", k + ".jpg")
        if not os.path.exists(w): fit(im, 900, 506).save(w, "WEBP", quality=74, method=6)
        if not os.path.exists(j): fit(im, 1200, 675).save(j, "JPEG", quality=80, optimize=True, progressive=True)
    memo = os.path.join(HERE, "covers.json"); done = json.load(open(memo, encoding="utf-8")) if os.path.exists(memo) else {}
    arts = json.load(open(os.path.join(HERE, "articles.json"), encoding="utf-8")); n = 0
    for a in arts:
        out = os.path.join(SITE, "img", "c", a["slug"] + ".jpg"); key = a["title"] + "|" + scene_of(a)
        if done.get(a["slug"]) == key and os.path.exists(out): continue
        bg = big["urdu"] if a.get("lang") == "ur" and zlib.crc32(a["slug"].encode()) % 3 == 0 else big[scene_of(a)]
        card(a, bg, out); done[a["slug"]] = key; n += 1
    json.dump(done, open(memo, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(n, "share cards made,", len(arts), "articles")
