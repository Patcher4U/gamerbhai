"""Build article pages from tools/articles.json (no AI at build time).
  python -I tools/gen_articles.py gta6-site
Writes <slug>.html at the site root, the hub page articles.html, and adds them to sitemap.xml and indexnow.json.
"""
import collections, html, json, os, re, sys
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from covers import scene_of
import subprocess; subprocess.run([sys.executable, "-I", os.path.join(HERE, "covers.py"), sys.argv[1] if len(sys.argv) > 1 else "gta6-site"], cwd=os.path.dirname(HERE), check=True)   # share cards for new articles
SITE = sys.argv[1] if len(sys.argv) > 1 else "gta6-site"
ROOT = os.path.dirname(HERE); BASE = "https://gamerbhai.com/"
arts = json.load(open(os.path.join(HERE, "articles.json"), encoding="utf-8"))
arts.sort(key=lambda a: a["date"], reverse=True)
e = lambda s: html.escape(s, quote=True)
strip = lambda s: re.sub(r"<[^>]+>", "", s)

_HEAD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{stitle}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<meta property="og:image" content="https://gamerbhai.com/{ogimg}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="GamerBhai">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/img/icons/icon-192.png">
<link rel="apple-touch-icon" href="/img/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#150d2b">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@200..900&family=Instrument+Sans:wght@400..700&family=Noto+Sans+Arabic:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=1">
<script type="application/ld+json">{ld}</script>
</head>
<body data-page="{page}" data-seo="1">
<canvas id="bg" aria-hidden="true"></canvas>
<div class="scrim"></div>
"""
class _H:
    def format(self, ogimg="img/og.jpg", **k): return _HEAD.format(ogimg=ogimg, **k)
HEAD = _H()
FOOT = """<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script src="data.js?v=1"></script>
<script src="scene.js?v=1"></script>
<script src="app.js?v=1"></script>
</body>
</html>
"""
def st(t): return t + " | GamerBhai" if len(t) <= 48 else t
def fmt(d): return date.fromisoformat(d).strftime("%d %B %Y").lstrip("0")

upd = lambda a: a.get("updated", a["date"])
CATS = {"GTA 6": ("GTA 6", "guides"), "Games": ("Games", "games"), "Movies": ("Movies", "movies")}
_stop = set("the a an and or of to in on for with is it how what when where all every your you do does can be from by at gta 6 guide 2026 2027 ka ki ke hai kya me mein se aur kaise urdu".split())
def words(a): return {w for w in re.findall(r"[a-z0-9]+", (a["title"] + " " + a["slug"].replace("-", " ") + " " + a["desc"]).lower()) if w not in _stop and len(w) > 2}
_w = {a["slug"]: words(a) for a in arts}
_df = collections.Counter(w for s in _w.values() for w in s)
_used = collections.Counter()
def related(a, n=6):
    """Closest articles by shared rare words, same language first; articles that few pages link to get a small push."""
    lang, cat = a.get("lang", "en"), a.get("cat", "GTA 6")
    def score(b):
        s = sum(1 / _df[w] for w in _w[a["slug"]] & _w[b["slug"]])
        return s * (1 if b.get("lang", "en") == lang else .45) + (.35 if b.get("cat", "GTA 6") == cat else 0) - .12 * min(_used[b["slug"]], 8)
    r = sorted((b for b in arts if b is not a), key=score, reverse=True)[:n]
    for b in r: _used[b["slug"]] += 1
    return r
def row(a, d=True):
    x = upd(a)
    return f'<li><a href="{a["slug"]}"><span class="ic" aria-hidden="true">{a["emoji"]}</span><b>{e(a["title"])}</b>' + (f'<time datetime="{x}">{date.fromisoformat(x).strftime("%d %b").lstrip("0")}</time>' if d else "") + "</a></li>"
rows = lambda L, d=True: '<ul class="rows">' + "".join(row(a, d) for a in L) + "</ul>"
def mins(a): return max(1, round(len(strip(" ".join([a["lead"]] + [p for _, p in a["sections"]] + [x for f in a.get("faq", []) for x in f])).split()) / 220))

for i, a in enumerate(arts):
    url = BASE + a["slug"]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
          "datePublished": a["date"], "dateModified": a.get("updated", a["date"]), "image": [BASE + f"img/s/{scene_of(a)}.jpg", BASE + f"img/c/{a['slug']}.jpg"],
          "author": {"@type": "Organization", "name": "GamerBhai"},
          "publisher": {"@type": "Organization", "name": "GamerBhai", "logo": {"@type": "ImageObject", "url": "https://gamerbhai.com/img/icons/icon-512.png"}},
          "mainEntityOfPage": url}
    cn, ch = CATS[a.get("cat", "GTA 6")]
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": cn, "item": BASE + ch}, {"@type": "ListItem", "position": 3, "name": a["title"]}]}
    body = [HEAD.format(ogimg=f"img/c/{a['slug']}.jpg", lang={"ur": "ur-Latn"}.get(a.get("lang", "en"), a.get("lang", "en")), stitle=e(st(a.get("seo") or a["title"])), title=e(a["title"]), desc=e(a["desc"]), url=url, ogtype="article", ld=json.dumps([ld, crumb] + ([{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(x)}} for q, x in a["faq"]]}] if a.get("faq") else []), ensure_ascii=False), page="article")]
    ur_ = a.get("lang") == "ur"
    when = (("Updated " if not ur_ else "Update: ") if a.get("updated") else "") + fmt(upd(a))
    body.append(f'<header class="wrap phero">\n  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><a href="{ch}">{cn}</a>' + ('<a href="urdu">Roman Urdu</a>' if ur_ else "") + f'</nav>\n  <h1><span class="g">{e(a["title"])}</span></h1>\n  <p class="lead">{e(a["lead"])}</p>\n  <p class="meta"><time datetime="{upd(a)}">{when}</time><span>{mins(a)} min read</span><span>{len(a["sources"])} {"source" if len(a["sources"]) == 1 else "sources"}</span></p>\n</header>\n<main class="wrap article">\n')
    if len(a["sections"]) > 3:
        body.append(f'  <nav class="toc" aria-label="Contents"><b>{"Is page par" if ur_ else "Auf dieser Seite" if a.get("lang") == "de" else "On this page"}</b><ol>' + "".join(f'<li><a href="#s{n}">{e(h)}</a></li>' for n, (h, p) in enumerate(a["sections"], 1)) + "</ol></nav>\n")
    for n, (h, p) in enumerate(a["sections"], 1):
        p = re.sub(r"<td>(\d{1,2}) ([A-Z][a-z]{2})</td>", r"<td>\1&nbsp;\2</td>", p)   # dates stay on one line on phones
        body.append(f'  <section id="s{n}"><h2><span class="n">{n:02d}</span>{e(h)}</h2><div class="glass"><p>{p}</p></div></section>\n')
    if a.get("faq"):
        body.append(f'  <section class="reveal"><h2><span class="n">❓</span>FAQ</h2><div class="glass">' + "".join(f"<h3>{e(q)}</h3><p>{x}</p>" for q, x in a["faq"]) + '</div></section>\n')
    src = " · ".join(f'<a href="{e(u)}" target="_blank" rel="noopener nofollow">{e(t)}</a>' for t, u in a["sources"])
    UR = a.get("lang") == "ur"; CAT = a.get("cat", "GTA 6")
    note = (f'Zariye (sources): {src}. Maloomat {e(fmt(a["date"]))} ko check ki gayin; game updates ke baad tabdeel ho sakti hain. ' + ("GamerBhai ek unofficial fan site hai, Rockstar Games se iska koi talluq nahi." if CAT == "GTA 6" else "GamerBhai ek independent site hai; zikr kiye gaye studios se iska koi talluq nahi.") if UR else
            f'Quellen: {src}. Stand: {e(a.get("updated", a["date"]))}; Details können sich mit Updates ändern. GamerBhai ist eine inoffizielle Fanseite und gehört nicht zu Rockstar Games.' if a.get("lang") == "de" else
            f'Sources: {src}. Facts checked {e(fmt(a.get("updated", a["date"])))}; details can change with updates. ' + ('GamerBhai is an unofficial fan site, not affiliated with Rockstar Games.' if CAT == 'GTA 6' else 'GamerBhai is an independent site, not affiliated with the studios mentioned.'))
    body.append(f'  <section class="reveal"><div class="glass"><p class="note">{note}</p></div></section>\n')
    head = "Yeh bhi parhein" if UR else "Mehr lesen" if a.get("lang") == "de" else "Read next"
    body.append(f'  <section><h2>{head}</h2>{rows(related(a))}<p class="note"><a href="{ch}">{"Saare" if UR else "All"} {cn} {"pages" if UR else "pages"} →</a></p></section>\n  <div class="ad reveal">Ad</div>\n</main>\n')
    body.append(FOOT)
    open(os.path.join(SITE, a["slug"] + ".html"), "w", encoding="utf-8").write("".join(body))

# ---------- section pages ----------
card = lambda a: f'<a class="glass tilt area" href="{a["slug"]}"><div class="pop"><div class="ic">{a["emoji"]}</div><h3>{e(a["title"])}</h3><p>{e(a["desc"][:120])}…</p><div class="go">{e(fmt(upd(a)))}</div></div></a>'
is_ur = lambda a: a.get("lang") == "ur"
arts.sort(key=lambda a: a["date"], reverse=True)
G6 = [a for a in arts if a.get("cat", "GTA 6") == "GTA 6" and not is_ur(a)]
GM = [a for a in arts if a.get("cat") == "Games" and not is_ur(a)]
MV = [a for a in arts if a.get("cat") == "Movies" and not is_ur(a)]
UR_ = [a for a in arts if is_ur(a)]

def library():
    """Older GTA games, GTA Online and prices: every reference page, grouped, so each one is two clicks from home."""
    known = {a["slug"] for a in arts}; groups = collections.OrderedDict((k, []) for k in (
        "GTA Online", "GTA 5", "GTA 4", "GTA San Andreas", "GTA Vice City Stories", "GTA Vice City", "GTA Liberty City Stories", "GTA 3", "GTA Chinatown Wars", "GTA 1 and 2", "GTA 6 prices by country", "GTA 6 cheats, missions and characters", "More"))
    pre = [("gta-online", "GTA Online"), ("gta-5", "GTA 5"), ("gta-4", "GTA 4"), ("gta-san-andreas", "GTA San Andreas"), ("gta-vice-city-stories", "GTA Vice City Stories"), ("gta-vice-city", "GTA Vice City"),
           ("gta-liberty-city-stories", "GTA Liberty City Stories"), ("gta-3", "GTA 3"), ("gta-chinatown-wars", "GTA Chinatown Wars"), ("gta-1", "GTA 1 and 2"), ("gta-2", "GTA 1 and 2"), ("gta-6-price-in", "GTA 6 prices by country"), ("gta-6", "GTA 6 cheats, missions and characters")]
    for fn in sorted(os.listdir(SITE)):
        s = fn[:-5]
        if not fn.endswith(".html") or not s.startswith("gta") or s in known: continue
        t = open(os.path.join(SITE, fn), encoding="utf-8").read(6000)
        if "noindex" in t: continue
        m = re.search(r"<title>(.*?)</title>", t, flags=re.S); name = re.sub(r"\s*[|–-]\s*GamerBhai$", "", m.group(1)).strip()
        groups[next((g for p, g in pre if s.startswith(p)), "More")].append((s, name))
    return "".join(f'<details><summary>{k} <small>{len(v)}</small></summary><ul class="cols">' + "".join(f'<li><a href="{s}">{n}</a></li>' for s, n in v) + "</ul></details>" for k, v in groups.items() if v)

def section_page(slug, page, seo, title, desc, lead, scene, alt, items, extra=""):
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": BASE + slug, "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n, "url": BASE + a["slug"]} for n, a in enumerate(items[:20], 1)]}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": title}]}]
    out = [HEAD.format(ogimg=f"img/s/{scene}.jpg", lang="ur-Latn" if page == "urdu" else "en", stitle=st(seo), title=e(title), desc=e(desc), url=BASE + slug, ogtype="website", ld=json.dumps(ld, ensure_ascii=False), page=page)]
    out.append(f'<header class="wrap phero secthead">\n  <div><h1><span class="g">{e(title)}</span></h1>\n  <p class="lead">{lead}</p></div>\n  <img src="/img/s/{scene}.webp" width="900" height="506" alt="{e(alt)}" fetchpriority="high">\n</header>\n<main class="wrap">\n')
    if slug != "articles":
        out.append('  <section><h2>' + ("Naye articles" if page == "urdu" else "Newest") + '</h2><div class="grid">' + "".join(card(a) for a in items[:8]) + '</div></section>\n')
        rest = items[8:]
        if rest: out.append('  <section><h2>' + ("Saare articles" if page == "urdu" else "Everything else") + "</h2>" + rows(rest) + "</section>\n")
    out.append(extra + '  <div class="ad reveal">Ad</div>\n</main>\n' + FOOT)
    open(os.path.join(SITE, slug + ".html"), "w", encoding="utf-8").write("".join(out))

ALT = {"games": "Painting of a gaming room at night with a glowing screen and a controller", "movies": "Painting of an empty cinema with a yellow projector beam and popcorn", "urdu": "Painting of an old city street at dusk with a painted truck, a cycle rickshaw and a tea stall",
       "gta1": "Painting of a red convertible on a beach road at sunset", "gta2": "Painting of a neon city skyline across the water at night", "gta3": "Painting of an alligator and an airboat in a swamp at sunset", "gta4": "Painting of a pink car on a long bridge over turquoise sea"}
section_page("games", "games", "New Games: Release Dates, Free Games and Guides", "Games", "Game release dates, free games, editions and practical guides beyond GTA 6, plus a full library for every older GTA game and GTA Online.",
             "What is coming out, what is free and what is worth knowing. Below the news you will find our library for every older GTA game.", "games", ALT["games"], GM,
             f'  <section id="library"><h2>GTA library</h2><p class="note">Cheats, missions, radio, safehouses and collectibles for the whole series.</p>{library()}</section>\n')
section_page("movies", "movies", "Movies: Release Dates, Box Office, Post-Credits", "Movies and shows", "Movie and TV release dates, box office, runtimes, casts and post-credits scenes for Hollywood and Bollywood, with sources on every page.",
             "Release dates, box office, runtimes and post-credits scenes, for Hollywood and Bollywood.", "movies", ALT["movies"], MV,
             '  <section><h2>Roman Urdu mein</h2>' + rows([a for a in UR_ if a.get("cat") == "Movies"]) + "</section>\n")
section_page("urdu", "urdu", "Roman Urdu: GTA 6, Games aur Movies Guides", "Roman Urdu guides", "GTA 6 cheats, paise, missions aur PC news, nayi games aur movies ki release dates: sab kuch asaan Roman Urdu / Hindi mein.",
             "GTA 6, nayi games aur movies ki poori maloomat asaan Roman Urdu mein.", "urdu", ALT["urdu"], UR_)
section_page("articles", "articles", "All Articles: Games, Movies and GTA 6", "All articles", "Every GamerBhai article in one list: GTA 6 news and guides, other games, movies and shows, in English and Roman Urdu.",
             f"All {len(arts)} articles, newest first in each section.", "gta2", ALT["gta2"], arts,
             "".join(f'  <section id="{i}"><h2>{h}</h2>{rows(L)}</section>\n' for i, h, L in (("gta6", "GTA 6", G6), ("games", "Games", GM), ("movies", "Movies and shows", MV), ("urdu", "Roman Urdu", UR_))))

# ---------- homepage: everything between <!--guides:start--> and <!--guides:end--> is plain HTML that Google can read ----------
ip = os.path.join(SITE, "index.html")
if os.path.exists(ip):
    home = open(ip, encoding="utf-8").read()
    if "<!--guides:start-->" in home:
        en = [a for a in arts if not is_ur(a)]
        lead_, latest = en[0], en[1:7]; seen = {a["slug"] for a in [lead_] + latest}
        rest = lambda L, n: [a for a in L if a["slug"] not in seen][:n]
        sc = scene_of(lead_)
        hubs = [("📖", "Walkthrough: all 118 missions", "walkthrough"), ("🎮", "All cheat codes", "guides#cheats"), ("💰", "Money guide", "guides#money"), ("📍", "100% map tracker", "map"),
                ("📋", "Missables", "gta-6-missables"), ("💵", "Price in your country", "countries"), ("🖥️", "PC version status", "pc"), ("🌐", "GTA Online", "gta-online")]
        def band(name, href, all_, scene, items, flip=False):
            return (f'  <section class="band{" flip" if flip else ""}"><a class="cover" href="{href}" tabindex="-1" aria-hidden="true"><img src="/img/s/{scene}.webp" width="900" height="506" alt="" loading="lazy" decoding="async"></a>'
                    f'<div><div class="shead"><h2>{name}</h2><a href="{href}">{all_} →</a></div>{rows(items)}</div></section>\n')
        blk = ('<!--guides:start-->\n'
               f'  <section class="front"><a class="lead1" href="{lead_["slug"]}"><img src="/img/s/{sc}.webp" width="900" height="506" alt="{e(ALT[sc])}" fetchpriority="high"><span class="tagc">{e(CATS[lead_.get("cat", "GTA 6")][0])}</span><h2>{e(lead_["title"])}</h2><p>{e(lead_["lead"] if len(lead_["lead"]) < 230 else lead_["desc"])}</p></a>'
               f'<div><div class="shead"><h2>Latest</h2><a href="articles">All articles →</a></div>{rows(latest)}</div></section>\n'
               '  <section><div class="shead"><h2>GTA 6 hub</h2><a href="guides">All GTA 6 guides →</a></div><div class="pops">' + "".join(f'<a class="pc" href="{h}"><div class="c">{i}</div><div class="p">{e(t)}</div></a>' for i, t, h in hubs) + '</div><div class="grid">' + "".join(card(a) for a in rest(G6, 3)) + '</div></section>\n'
               + band("Games", "games", "All games", "games" if sc != "games" else "gta4", rest(GM, 5)) + band("Movies", "movies", "All movies", "movies" if sc != "movies" else "gta1", rest(MV, 5), True) + band("Roman Urdu", "urdu", "Saare articles", "urdu", rest(UR_, 5))
               + '<!--guides:end-->')
        home = re.sub(r"<!--guides:start-->.*?<!--guides:end-->", lambda m: blk, home, flags=re.S)
        open(ip, "w", encoding="utf-8").write(home)

# news and FAQ pages: plain HTML from our own sourced GTA 6 articles
def fill(fn, tag, blk):
    q = os.path.join(SITE, fn); t = open(q, encoding="utf-8").read()
    t = re.sub(f"<!--{tag}:start-->.*?<!--{tag}:end-->", lambda m: f"<!--{tag}:start-->{blk}<!--{tag}:end-->", t, flags=re.S)
    open(q, "w", encoding="utf-8").write(t)
fill("news.html", "newsmore", '<section><div class="shead"><h2>Latest GTA 6 stories</h2><a href="articles">All articles →</a></div>' + rows(G6[:12]) + '</section>\n  <section><h2>Timeline</h2></section>')
_q = [(a, a["faq"][0]) for a in G6 if a.get("faq")][:16]
fill("faq.html", "faqmore", '<section><h2>More GTA 6 questions</h2><p class="note">Short answers from our guides. Each link has the full story and its sources.</p>' + "".join(f'<details><summary>{e(q)}</summary><p>{x}</p><p><a href="{a["slug"]}">{e(a["title"])} →</a></p></details>' for a, (q, x) in _q) + "</section>")

# feed for readers and news apps
from email.utils import format_datetime
from datetime import datetime, timezone
rfc = lambda d: format_datetime(datetime.fromisoformat(d).replace(tzinfo=timezone.utc))
open(os.path.join(SITE, "feed.xml"), "w", encoding="utf-8", newline="\n").write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>GamerBhai</title><link>https://gamerbhai.com/</link><description>Games and movies, explained. English and Roman Urdu.</description><language>en</language><atom:link href="https://gamerbhai.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
    + "".join(f'<item><title>{e(a["title"])}</title><link>{BASE}{a["slug"]}</link><guid>{BASE}{a["slug"]}</guid><pubDate>{rfc(a["date"])}</pubDate><category>{e(a.get("cat", "GTA 6"))}</category><description>{e(a["desc"])}</description></item>\n' for a in arts[:40]) + "</channel></rss>\n")

# sitemap + indexnow
sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
top = arts[0]["date"]
for slug, d in [("", top), ("articles", top), ("games", max(map(upd, GM))), ("movies", max(map(upd, MV))), ("urdu", max(map(upd, UR_)))] + [(a["slug"], upd(a)) for a in arts]:
    loc = f"<loc>{BASE}{slug}</loc>"
    sm = re.sub(re.escape(loc) + r"\s*<lastmod>[^<]*</lastmod>", f"{loc}<lastmod>{d}</lastmod>", sm)   # real update dates, so Google re-reads refreshed pages
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{d}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(f"{len(arts)} articles + hub written; sitemap has {sm.count('<url>')} urls")
