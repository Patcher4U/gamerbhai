# Builds gta6-site-upload.zip for Cloudflare Pages.
# Stamps a fresh version on app.js / data.js / scene.js / style.css in every HTML page
# so browsers always load the newest code after a deploy (fixes "I still see the old site").
import html, json, os, re, time, zipfile, sys
root = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(root, "gta6-site")
ver = time.strftime("%Y%m%d%H%M")
pat = re.compile(r'(src|href)="(/?(?:app\.js|data\.js|scene\.js|style\.css))(\?v=[^"]*)?"')
n = 0
# speed (LCP): static copy of the header bar (logo + English menu) so it paints before app.js runs; app.js replaces #ssrBar
_data = open(os.path.join(src, "data.js"), encoding="utf-8").read()
_pages = re.findall(r'\{ id:"([a-z]+)",\s*href:"([^"]+)",\s*icon:"[^"]*",\s*nav:"(\w+)"', _data)
_label = {}
for k, v in re.findall(r'(nav[A-Z]\w*):"([^"]*)"', _data): _label.setdefault(k, v)   # first = English
_en = {}
_seg = _data[_data.index("window.T = {"):]
for k, v in re.findall(r'(\w+):"((?:[^"\\]|\\.)*)"', _seg): _en.setdefault(k, re.sub(r"\\(.)", r"\1", v))
_list = lambda k: json.loads(re.search(r"(?m)[ ,]" + k + r":(\[.*?\])(?=,\s*\w+:|\s*\}|,?\s*$)", _seg, re.S).group(1))
def ssr_text(s, fn):
    esc = lambda x: html.escape(x, quote=False)
    s = re.sub(r'(<(\w+)\b[^>]*\bdata-t="(\w+)"[^>]*>)(</\2>)', lambda m: m.group(1) + esc(_en.get(m.group(3), "")) + m.group(4), s)
    if fn == "faq.html":
        s = re.sub(r'(<div class="glass" id="faqList">).*?(</div></section>)', lambda m: m.group(1) + "".join(f'<details data-i="{i}"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(_list("faq"))) + m.group(2), s, count=1, flags=re.S)
        s = re.sub(r'(<ul id="scamList">).*?(</ul>)', lambda m: m.group(1) + "".join(f"<li>{esc(x)}</li>" for x in _list("scams")) + m.group(2), s, count=1, flags=re.S)
    return s
def ssr_bar(fn):
    links = "".join(f'<a href="{h}" class="{"cur" if h == fn else ""}">{_label.get(k, "")}</a>' for i, h, k in _pages if i != "home")
    return ('<div class="bar" id="ssrBar"><div class="wrap"><a class="brand" href="index.html" aria-label="GamerBhai home">'
            '<img src="img/icons/icon-192.png" alt="" width="30" height="30"><span>GAMER<b>BHAI</b></span></a>'
            f'<nav class="links">{links}</nav></div></div>')
for fn in os.listdir(src):
    if fn.endswith(".html"):
        p = os.path.join(src, fn)
        s = open(p, encoding="utf-8").read()
        t = pat.sub(lambda m: f'{m.group(1)}="{m.group(2)}?v={ver}"', s)
        # speed: fonts come from our own site (style.css @font-face), preloaded; no Google Fonts request
        t = re.sub(r'<link rel="preconnect" href="https://fonts\.(?:googleapis|gstatic)\.com"[^>]*>\n?', "", t)
        t = re.sub(r'<link rel="preload" as="style" href="https://fonts\.googleapis[^>]*><noscript>.*?</noscript>\n?', "", t)
        t = re.sub(r'<link href="https://fonts\.googleapis\.com[^>]*>\n?', "", t)
        if "fonts/unbounded.woff2" not in t:
            t = re.sub(r'(<link rel="stylesheet" href="/?style\.css)', r'<link rel="preload" as="font" type="font/woff2" href="/fonts/unbounded.woff2" crossorigin>\n<link rel="preload" as="font" type="font/woff2" href="/fonts/instrument.woff2" crossorigin>\n\1', t, count=1)
        if 'name="robots"' not in t:   # allow large pictures in Google results and Discover
            t = t.replace('<meta name="viewport"', '<meta name="robots" content="max-image-preview:large">\n<meta name="viewport"', 1)
        if "feed.xml" not in t:
            t = t.replace('<link rel="manifest"', '<link rel="alternate" type="application/rss+xml" title="GamerBhai" href="/feed.xml">\n<link rel="manifest"', 1)
        if _pages:  # (re)build the static menu every time so nav changes reach every page
            t = re.sub(r'\n?<div class="bar" id="ssrBar">.*?</nav></div></div>', "", t, count=1, flags=re.S)
            t = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + "\n" + ssr_bar(fn), t, count=1)
        # speed: three.js is fetched by scene.js on the homepage only, after the page is readable; our scripts never block painting
        t = re.sub(r'<script[^>]*src="[^"]*three(?:\.js/[^"]*|\.min\.js)"></script>\n?', "", t)
        t = re.sub(r'<script src="(/?(?:data|scene|app)\.js[^"]*)"></script>', r'<script defer src="\1"></script>', t)
        t = ssr_text(t, fn)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1
# search index: [title, address, icon], newest articles first
import html, json
_arts = json.load(open(os.path.join(root, "tools", "articles.json"), encoding="utf-8")); _arts.sort(key=lambda a: a["date"], reverse=True)
_idx = [[a["title"], a["slug"], a["emoji"]] for a in _arts]; _seen = {a["slug"] for a in _arts}
for fn in sorted(os.listdir(src)):
    if not fn.endswith(".html") or fn[:-5] in _seen or fn == "404.html": continue
    s = open(os.path.join(src, fn), encoding="utf-8").read()
    if "noindex" in s[:4000]: continue
    m = re.search(r"<title>(.*?)</title>", s, flags=re.S)
    u = "" if fn == "index.html" else fn[:-5]
    ic = "🏠" if not u else "💵" if "price" in u else "📻" if u.endswith("-radio") else "🎯" if "mission" in u else "🎮" if "cheat" in u else "🌴" if u.startswith("gta") else "📄"
    _idx.append([re.sub(r"\s*[|–-]\s*GamerBhai$", "", html.unescape(m.group(1))).strip(), u, ic])
json.dump(_idx, open(os.path.join(src, "search.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
out = os.path.join(root, "gta6-site-upload.zip")
if os.path.exists(out): os.remove(out)
z = zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED); count = 0
for r, dirs, files in os.walk(src):
    dirs[:] = [d for d in dirs if d != ".claude"]
    for f in files:
        p = os.path.join(r, f); z.write(p, os.path.relpath(p, src).replace(os.sep, "/")); count += 1
z.close()
print(f"version {ver}: stamped {n} pages, zipped {count} files")
