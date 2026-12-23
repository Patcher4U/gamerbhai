"""Take the thin generated pages off the site: 301 each one to its main guide and unlink it everywhere.
Runs LAST in the build (unpublish_wiki.py calls it):  python -I tools/unpublish_thin.py gta6-site

Why (23 Dec 2026, approved by Talha): Google sent almost no traffic after 28 Nov, 837 URLs sat in "Discovered - currently
not indexed" and good new articles were declined, while about 870 pages were short template pages (one cheat, one mission
row, one country price) already marked noindex. Their facts stay on the hub tables; only the separate pages are gone.

  * Only slugs listed in tools/removed_thin.json are touched. A page that turns thin later is just noindexed as before.
  * Removed pages STAY removed when a generator recreates them. Do not bring them back in bulk.
  * --add-thin            add every page now marked data-page="thin"/"doorway" to the list (used once, 23 Dec 2026)
  * --restore slug ...    bring single pages back from git (commit stored in the json) and link them again
Links to a removed page become <a data-u="slug"> without href (plain text for visitors and crawlers), so they can be restored.
Cloudflare Pages allows 2,000 static redirects, so every slug gets one line; the dynamic /:slug.html rule at the very end
covers the .html variants. It must stay last: static rules after a dynamic one count towards the limit of 100.
"""
import json, os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
SITE = os.path.abspath(args[0] if args else os.path.join(ROOT, "gta6-site"))
STORE = os.path.join(HERE, "removed_thin.json")
BEGIN, END = "# BEGIN removed thin pages (tools/unpublish_thin.py)", "# END removed thin pages"
DYN = "/index.html / 301\n/:slug.html /:slug 301\n"
GAMES = ["gta-chinatown-wars", "gta-liberty-city-stories", "gta-vice-city-stories", "gta-vice-city", "gta-san-andreas", "gta-online",
         "gta-advance", "gta-london-1969", "gta-4-tlad", "gta-4-tbogt", "gta-6", "gta-5", "gta-4", "gta-3", "gta-2", "gta-1"]
FIXED = {"gta-the-lost-and-damned-missions": "gta-4-missions", "gta-advance-missions": "guides", "gta-2-cheats": "gta-cheats",
         "gta-london-1969-cheats": "gta-cheats", "gta-5-safehouses": "gta-5-100-percent-completion"}
# 23 Dec 2026 (approved by Talha): 31 short GTA 6 pages merged into three full guides. Links to them go to the guide instead of being
# unlinked; the guide itself drops them. gen_pages.py still makes these pages, they are taken off again here.
MERGED = {"gta-6-prologue-walkthrough": "walkthrough#ch0", **{f"gta-6-chapter-{n}-walkthrough": f"walkthrough#ch{n}" for n in range(1, 6)},
          **{"gta-6-" + c: "story#" + c for c in ("jason-duval", "lucia-caminos", "brian-heder", "cal-hampton", "boobie-ike", "drequan-priest", "real-dimez", "raul-bautista")}}
CHEATS6 = "how-to-unlock-gta-6-cheats"
# hub wording that promised a page for every entry
TEXT = [("How to enter them, one page per cheat.", "How to enter them."),
        (" – one page per cheat", ""), (" (one page per mission)", ""), ('<p class="note">. ', '<p class="note">'),
        ('Previous &amp; next mission</h2><p class="note">', 'More guides</h2><p class="note">')]
path = lambda s: os.path.join(SITE, s + ".html")
read = lambda p: open(p, encoding="utf-8").read()
def write(p, t): open(p, "w", encoding="utf-8").write(t)

store = json.load(open(STORE, encoding="utf-8")) if os.path.exists(STORE) else {"commit": "", "pages": {}}
R = store["pages"]
if "--restore" in sys.argv:
    for s in args[1:]:
        if s not in R: print("not in the removed list:", s); continue
        write(path(s), subprocess.run(["git", "show", f"{store['commit']}:gta6-site/{s}.html"], cwd=ROOT, check=True, capture_output=True).stdout.decode("utf-8"))
        del R[s]; print("restored", s)
pages = {f[:-5]: read(os.path.join(SITE, f)) for f in os.listdir(SITE) if f.endswith(".html")}
if "--add-thin" in sys.argv:
    store["commit"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()
    for s, h in pages.items():
        if re.search(r'data-page="(?:thin|doorway)"', h): R[s] = ""
MERGED.update({s: CHEATS6 for s in set(pages) | set(R) if re.fullmatch(r"gta-6-.+-cheat", s)})
for s in MERGED:
    if s in pages: R.setdefault(s, "")
live = {s for s in pages if s not in R}

def target(s):
    if s in MERGED: return MERGED[s]
    if s in FIXED: return FIXED[s]
    if s.startswith("gta-6-price-in-"): return "countries"
    g = next((g for g in GAMES if s.startswith(g + "-")), None); c = []
    if g == "gta-online": c = ["gta-online-contact-missions", "gta-online"]
    elif g:
        if s.endswith("-cheat"): c += [g + "-cheats"]
        if s.endswith("-radio"): c += [g + "-radio-stations"]
        if s.endswith("-random-event"): c += [g + "-random-events"]
        if s.endswith("-strangers-and-freaks"): c += [g + "-strangers-and-freaks"]
        if s.endswith("-mission") and g == "gta-5": c += ["gta-5-100-percent-completion"]   # no GTA 5 mission list on the site
        c += [g + "-missions", g + "-cheats"]
        if g.startswith("gta-4-"): c += ["gta-4-cheats", "gta-4-missions"]
    return next(x for x in c + ["guides"] if x in live)
gone = 0
for s in R:
    R[s] = target(s)
    if s in pages: os.remove(path(s)); gone += 1

ANCHOR = re.compile(r'<a\b([^>]*?)\s*\bhref="(?:/|https://gamerbhai\.com/)?([a-z0-9-]+)(?:\.html)?(?:[#?][^"]*)?"([^>]*)>((?:(?!</a>).)*)</a>', re.S)
dead = lambda m: m.group(2) in R
ONLY = re.compile(r"\s*" + ANCHOR.pattern + r"\s*", re.S)
def note(m):   # "A · B · C" link rows: drop the dead entries, and the row when nothing but its label is left
    if not any(dead(a) for a in ANCHOR.finditer(m.group(2))): return m.group(0)
    lead = re.match(r"\s*(?:[^<·:]{1,40}:\s*)?", m.group(2)).group(0)
    keep = [x for x in m.group(2)[len(lead):].split(" · ") if not ((a := ONLY.fullmatch(x)) and dead(a))]
    return m.group(1) + lead + " · ".join(keep) + m.group(3) if keep else ""
def crumbs(m):   # JSON-LD breadcrumbs must not point at a removed page
    if not any(f'gamerbhai.com/{s}"' in m.group(2) for s in re.findall(r'gamerbhai\.com/([a-z0-9-]+)"', m.group(2)) if s in R): return m.group(0)
    d = json.loads(m.group(2)); blocks = d if isinstance(d, list) else [d]
    for b in blocks:
        if b.get("@type") in ("BreadcrumbList", "ItemList"):
            b["itemListElement"] = [i for i in b["itemListElement"] if str(i.get("item") or i.get("url") or "").rsplit("/", 1)[-1] not in R]
            for n, i in enumerate(b["itemListElement"], 1): i["position"] = n
    return m.group(1) + json.dumps(d, ensure_ascii=False) + "</script>"
def merged(m, slug):
    t = MERGED.get(m.group(2))
    if not t or m.group(2) not in R: return m.group(0)
    if t.split("#")[0] == slug: return re.sub(r" - chapter guide$", "", m.group(4))
    return f'<a{m.group(1)} href="{t}"{m.group(3)}>{m.group(4)}</a>'
def unlink(h, slug):
    if "gta-6-" in h:   # code tables: the cheat name is enough, one link under the table leads to the full guide
        h = re.sub(r"(<td>[^<]*)" + ANCHOR.pattern + r"(?=</td>)", lambda m: m.group(1) + m.group(5) if MERGED.get(m.group(3)) == CHEATS6 and m.group(3) in R else m.group(0), h, flags=re.S)
        h = ANCHOR.sub(lambda m: merged(m, slug), h)
    h = re.sub(r'(<script[^>]*ld\+json[^>]*>)(.*?)</script>', crumbs, h, flags=re.S)
    h = re.sub(r'([ \t]*<p class="note"[^>]*>)((?:(?!</p>).)*)(</p>\n?)', note, h, flags=re.S)
    h = re.sub(r"<li\b[^>]*>\s*" + ANCHOR.pattern + r"\s*</li>\n?", lambda m: "" if dead(m) else m.group(0), h, flags=re.S)
    def card(m):   # previous/next mission cards stay as plain info, other dead cards go
        if not dead(m) or not re.search(r'class="[^"]*\bglass\b', m.group(1) + m.group(3)): return m.group(0)
        return f'<a class="glass" data-u="{m.group(2)}">{m.group(4)}</a>' if "⬅️" in m.group(4) or "➡️" in m.group(4) else ""
    h = ANCHOR.sub(card, h)
    h = re.sub(r'<div class="grid">\s*</div>', "", h)
    if slug == "gta-cheats":   # "most searched cheats": the code is listed on the game's cheat hub
        h = ANCHOR.sub(lambda m: f'<a{m.group(1)} href="{R[m.group(2)]}"{m.group(3)}>{m.group(4)}</a>' if dead(m) else m.group(0), h)
    h = ANCHOR.sub(lambda m: f'<a{m.group(1)} data-u="{m.group(2)}"{m.group(3)}>{m.group(4)}</a>' if dead(m) else m.group(0), h)
    # restored or regenerated pages: link again
    return re.sub(r'(<a\b[^>]*?) data-u="([a-z0-9-]+)"', lambda m: f'{m.group(1)} href="{m.group(2)}"' if m.group(2) in live else m.group(0), h)
changed = 0
for s in live:
    h = unlink(pages[s], s)
    for a, b in TEXT: h = h.replace(a, b)
    n = len(re.findall(r'<td><a href="[a-z0-9-]+-mission"', h))
    h = re.sub(r" (?:Tap a mission for its page|Linked missions have a full guide)\.", " Linked missions have a full guide." if n else "", h)
    if h != pages[s]: write(path(s), h); changed += 1

sm_p = os.path.join(SITE, "sitemap.xml"); sm = read(sm_p)
sm2 = "".join(l for l in sm.splitlines(True) if not (m := re.search(r"<loc>https://gamerbhai\.com/([^<]+?)(?:\.html)?</loc>", l)) or m.group(1) not in R)
if sm2 != sm: write(sm_p, sm2)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm2); json.dump(j, open(inx, "w", encoding="utf-8"))

rp = os.path.join(SITE, "_redirects"); r = read(rp).replace(DYN, "")
r = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", "", r, flags=re.S).rstrip("\n") + "\n"
r = re.sub(r"^(/\S+) /(\S+) 301$", lambda m: f"{m.group(1)} /{R.get(m.group(2), m.group(2))} 301", r, flags=re.M)   # no redirect chains
r += BEGIN + "\n" + "".join(f"/{s} /{t} 301\n" for s, t in sorted(R.items())) + END + "\n" + DYN
to = dict(re.findall(r"^/(\S+) /(\S+) 301$", r, flags=re.M))
r = re.sub(r"^(/[^:\s]+) /(\S+) 301$", lambda m: f"{m.group(1)} /{to.get(m.group(2), m.group(2))} 301", r, flags=re.M)   # older hand-written rules
write(rp, r)
static = sum(1 for l in r.splitlines() if l.startswith("/")) - 1
assert static < 2000, f"{static} static redirects: Cloudflare Pages ignores everything after 2,000"
json.dump(store, open(STORE, "w", encoding="utf-8"), indent=1, sort_keys=True)
print(f"removed thin pages: {len(R)} in list, {gone} files taken off now, links changed on {changed} pages, {static} static redirects, {len(live)} pages left")
