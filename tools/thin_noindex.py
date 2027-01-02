"""Mark thin generated pages (< MIN words of real content) as noindex,follow and drop them from the sitemap.
Run after any generator:  python -I tools/thin_noindex.py gta6-site
Keeps them on the site for visitors; Google stops judging the site by them (AdSense / quality clean-up, Dec 2026).
GTA 6 pages, core pages and JS-rendered pages are never touched.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "gta6-site"))
MIN = 300   # 20 Dec 2026: raised from 150 after the 3rd AdSense rejection (717 template pages of 150-300 words looked low value).
            # Applies to non-GTA 6 pages only; a page is indexed again automatically once its own text passes 300 words.
ARTICLES = {x["slug"] for x in json.load(open(os.path.join(HERE, "articles.json"), encoding="utf-8"))}
HUB_KEEP = {"gta-cheats"} | {f"{g}-{k}" for g in ("gta-3", "gta-4", "gta-5", "gta-san-andreas", "gta-vice-city", "gta-online") for k in ("cheats", "missions")}
PRICE_KEEP = {"china", "egypt", "vietnam", "south-korea", "usa", "netherlands", "pakistan", "india"}  # Search Console traffic + main audience
CORE = {"index", "faq", "news", "trailers", "price", "community", "404", "about", "map", "countries", "story", "walkthrough", "guides",
        "articles", "pc", "contest", "privacy", "terms", "contact"}
TAG = '<meta name="robots" content="noindex, follow">'
# 17 Dec 2026: own written guide sections (tools/own_guides.json) go in first so those pages pass the word count
import subprocess
subprocess.run([sys.executable, "-I", os.path.join(HERE, "add_own_guides.py"), SITE], check=True)
thin, fixed, copied = [], 0, 0
# AdSense safety: pages with adult wording (mostly quoted GTA Wiki text) get no ads (data-page="adult", in app.js MONEY.noAdPages) and noindex
ADULT = re.compile(r"child porn|pornograph|internet porn|porn ?star|\bnude\b|\bxxx\b|xxx ?mags|hot coffee mod", re.I)
# Dec 2026 (account not approved): list items / table rows with adult wording are removed outright instead of only
# noindexing the page, so former "adult" pages become normal pages again (data-page restored to "article").
ADULT_ROW = r"child porn|pornograph|internet porn|porn ?stars?|\bnude\b|\bxxx\b|xxx ?mags|hot coffee|sex (?:kitten|lard)|pussycat|masturbat|genital|ass licker|\bporn\b|sexual predator|knowledge about sex"
DROP = re.compile(r"<(li|tr)\b[^>]*>(?:(?!<\1\b)(?!</\1>).)*?(?:" + ADULT_ROW + r")(?:(?!<\1\b).)*?</\1>", re.I | re.S)
# AdSense (account "wasn't approved", 8 Dec 2026): soften profanity / drug / sex-work words in visible text on EVERY page.
# href/src values and full URLs are skipped, so slugs such as dont-spank-ma-bitch-up stay valid.
SOFT = [(r"motherfuck(\w*)", lambda m: "m*therf*ck" + m.group(1)), (r"porn studio", lambda m: "film studio"), (r"fuck(\w*)", lambda m: "f*ck" + m.group(1)), (r"shit(s|ty|ter|ster)?", lambda m: "sh*t" + (m.group(1) or "")),
        (r"bitch(es|in|z)?", lambda m: "b*tch" + (m.group(1) or "")), (r"whore(s)?", lambda m: "wh*re" + (m.group(1) or "")),
        (r"(cocaine|heroin)", lambda m: "contraband"), (r"prostitution", lambda m: "street crime"),
        (r"(?<!Phil )(prostitute|hooker)(s)?", lambda m: "street worker" + (m.group(2) or "")), (r"stripper(s)?", lambda m: "dancer" + (m.group(1) or "")),
        (r"XXX ?Mags", lambda m: "the magazine store"), (r"(?:a )?pornographic (?:film|movie)", lambda m: "a film"),
        (r"strip club(s)?", lambda m: "club" + (m.group(1) or ""))]
SOFT = [(re.compile(r"\b" + p + r"\b", re.I), fn) for p, fn in SOFT]
def _case(fn):
    return lambda m: (lambda r: r[:1].upper() + r[1:] if m.group(0)[:1].isupper() else r)(fn(m))
SKIP_BLOCK = re.compile(r"(<script(?![^>]*ld\+json)[^>]*>.*?</script>|<style[^>]*>.*?</style>|(?:href|src)=\"[^\"]*\"|https?://[^\s\"'<]+)", re.S | re.I)
def soften(s):
    parts = SKIP_BLOCK.split(s)
    for i in range(0, len(parts), 2):
        for rx, fn in SOFT: parts[i] = rx.sub(_case(fn), parts[i])
    return "".join(parts)
def wiki_prose_share(s):
    """Share of main-content words that sit in long (20+ word) paragraphs/cells on a GTA Wiki-credited page
    without our own walkthrough or cheat tips; those long passages are wiki prose."""
    if "CC BY-SA" not in s or "How to complete" in s or "cross-checked" in s or "<!--own-guide-->" in s: return 0
    m = s[s.find("<main"):s.find("</main>")]
    tot = len(re.sub(r"<[^>]+>", " ", m).split())
    cells = (re.sub(r"<[^>]+>", " ", x).split() for x in re.findall(r"<(?:p|td|li)>(.*?)</(?:p|td|li)>", m, flags=re.S))
    return sum(len(c) for c in cells if len(c) >= 20) / max(tot, 1)
softened = 0
for f in sorted(os.listdir(SITE)):
    if not f.endswith(".html"): continue
    p = os.path.join(SITE, f); s0 = open(p, encoding="utf-8").read(); s1 = soften(s0)
    if s1 != s0: open(p, "w", encoding="utf-8").write(s1); softened += 1
print(f"softened wording on {softened} pages")
for f in sorted(os.listdir(SITE)):
    if not f.endswith(".html"): continue
    slug = f[:-5]
    if slug in CORE: continue
    p = os.path.join(SITE, f); s = open(p, encoding="utf-8").read()
    if "<main" not in s: continue
    # AdSense (Dec 2026): the 58 "GTA 6 price in <country>" pages are one template with the currency swapped (doorway pages).
    # Only the main-audience ones stay indexed with ads; the rest: noindex + no ads (data-page="doorway"). countries.html is the hub.
    if slug.startswith("gta-6-price-in-"):
        # 20 Dec 2026 (after the 3rd AdSense rejection, user approved): keep only the countries with real Search Console
        # traffic plus the main audience indexed; the other ~50 near-identical pages stay live for visitors but noindex + no ads.
        keep = slug[len("gta-6-price-in-"):] in PRICE_KEEP
        s2 = s.replace('data-page="doorway"', 'data-page="country"', 1).replace(TAG + "\n", "") if keep else \
             s.replace('data-page="country"', 'data-page="doorway"', 1).replace('<meta name="viewport"', ("" if TAG in s else TAG + "\n") + '<meta name="viewport"', 1)
        if s2 != s: open(p, "w", encoding="utf-8").write(s2); fixed += 1
        if not keep: thin.append(slug)
        continue
    if slug.startswith("gta-6") and 'note">From the <a' not in s: continue  # GTA 6 pages: only the copied-wiki rule applies
    if slug in ARTICLES or slug in HUB_KEEP:  # own written news articles (any slug) and the main cheat/mission hubs stay indexed
        s2 = s.replace('data-page="thin"', 'data-page="article"', 1).replace(TAG + "\n", "").replace(TAG, "")
        if s2 != s: open(p, "w", encoding="utf-8").write(s2); fixed += 1
        continue
    s2 = DROP.sub("", s)
    if ADULT.search(s2[s2.find("<main"):s2.find("</main>")]):
        s2 = re.sub(r'data-page="[^"]*"', 'data-page="adult"', s2, count=1)
        if TAG not in s2: s2 = s2.replace('<meta name="viewport"', TAG + '\n<meta name="viewport"', 1)
        if s2 != s: open(p, "w", encoding="utf-8").write(s2); fixed += 1
        thin.append(slug); continue
    # AdSense (9 Dec 2026, account "wasn't approved - meet program policies"): pages whose main text is GTA Wiki prose
    # copied word for word (gen_prose / gen_extras "From the GTA Wiki" pages, mission pages that only have the wiki summary
    # and no own walkthrough) are copied content: no ads (data-page="wiki", MONEY.noAdPages) + noindex. Own walkthrough -> back to normal.
    if 'note">From the <a' in s2 or ('Summary from the <a' in s2 and "How to complete" not in s2) or wiki_prose_share(s2) >= 0.4:
        s2 = re.sub(r'data-page="[^"]*"', 'data-page="wiki"', s2, count=1)
        if TAG not in s2: s2 = s2.replace('<meta name="viewport"', TAG + '\n<meta name="viewport"', 1)
        if s2 != s: open(p, "w", encoding="utf-8").write(s2); fixed += 1
        thin.append(slug); copied += 1; continue
    s2 = s2.replace('data-page="adult"', 'data-page="article"', 1).replace('data-page="wiki"', 'data-page="article"', 1)
    m = s2[s2.find("<main"):s2.find("</main>")]
    m = re.sub(r'<p class="note">.*?</p>', "", m, flags=re.S)
    words = len(re.sub(r"<[^>]+>", " ", m).split())
    if words >= MIN:  # full page: indexed, ads allowed
        s2 = s2.replace('data-page="thin"', 'data-page="article"', 1).replace(TAG + "\n", "").replace(TAG, "")
        if s2 != s: open(p, "w", encoding="utf-8").write(s2); fixed += 1
        continue
    # thin page: noindex + no ads (data-page="thin" in MONEY.noAdPages), Dec 2026 AdSense clean-up
    thin.append(slug)
    s2 = s2.replace('data-page="article"', 'data-page="thin"', 1)
    if TAG not in s2: s2 = s2.replace('<meta name="viewport"', TAG + '\n<meta name="viewport"', 1)
    if s2 != s: open(p, "w", encoding="utf-8").write(s2); fixed += 1
sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read(); n0 = sm.count("<url>")
T = set(thin)
sm = "".join(l for l in sm.splitlines(True) if not (m2 := re.search(r"<loc>https://gamerbhai\.com/([^<]+?)(?:\.html)?</loc>", l)) or m2.group(1) not in T)
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(f"copied-wiki pages (no ads, noindex): {copied}; thin pages: {len(thin)}; files changed: {fixed}; sitemap {n0} -> {sm.count('<url>')}")
# 16 Dec 2026 (3rd AdSense rejection): pages still marked data-page="wiki" are taken off the site (301 to their hub, links removed).
import subprocess
subprocess.run([sys.executable, "-I", os.path.join(HERE, "unpublish_wiki.py"), SITE], check=True)
