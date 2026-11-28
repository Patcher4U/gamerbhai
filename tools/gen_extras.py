"""Section pages from GTA Wiki articles: properties/assets and easter eggs per game - data only.
  python -I tools/gen_prose.py <folder with pr_*.json ee_*.json> gta6-site
Data: GTA Wiki (CC BY-SA, credited on every page), saved by the browser.
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = sys.argv[1]; SITE = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "gta6-site"))
BASE = "https://gamerbhai.com/"; TODAY = "2026-11-29"
e = lambda s: html.escape(s, quote=True)
asrc = open(os.path.join(HERE, "gen_articles.py"), encoding="utf-8").read()
A = {}; exec(asrc[asrc.index("HEAD ="):asrc.index("def fmt")], A); HEAD, FOOT = A["HEAD"], A["FOOT"]
sys.path.insert(0, HERE); from wiki_clean import fix
def clip(t, n=158): return t if len(t) <= n else t[:t.rfind(' ', 0, n - 1)].rstrip(' ,.:;') + '…'
def sec(n, h, inner): return f'  <section class="reveal"><h2><span class="n">{n:02d}</span>{h}</h2><div class="glass">{inner}</div></section>\n'
def tbl(head, rows): return '<div class="gtable"><table class="cheats cw"><thead><tr>' + "".join(f"<th>{e(h)}</th>" for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>"
load = lambda f: json.loads(fix(open(os.path.join(SRC, f + ".json"), encoding="utf-8").read())) if os.path.exists(os.path.join(SRC, f + ".json")) else []
pages = []
def write(slug, title, desc, kicker, h1, lead, body, crumbs):
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]}]
    open(os.path.join(SITE, slug + ".html"), "w", encoding="utf-8").write(
        HEAD.format(lang="en", stitle=e(title), title=e(title), desc=e(desc), url=BASE + slug, ogtype="article", ld=json.dumps(ld, ensure_ascii=False), page="article")
        + f'<header class="wrap phero reveal">\n  <div class="kicker">{kicker}</div>\n  <h1><span class="g">{e(h1)}</span></h1>\n  <p class="lead">{lead}</p>\n</header>\n<main class="wrap article">\n'
        + body + '  <div class="ad reveal">Ad</div>\n</main>\n' + FOOT)
    pages.append(slug)
def render(d, maxp=3, skip=("Contents",)):
    out, k, cur, pc, buf = "", 1, None, 0, ""
    def flush():
        nonlocal out, k, buf
        if buf.strip() and cur and cur not in skip: out += sec(k, e(cur), buf); k += 1
        buf = ""
    for x in d:
        if "h" in x: flush(); cur = x["h"]; pc = 0; continue
        if cur is None: cur = "Overview"
        if "p" in x and pc < maxp and len(x["p"]) > 40: buf += f"<p>{e(x['p'])}</p>"; pc += 1
        elif "li" in x and len(x["li"]) < 400 and not re.match(r"^\d+(\.\d+)* ", x["li"]): buf += f"<ul><li>{e(x['li'])}</li></ul>"
        elif "table" in x and len(x["table"]) > 1:
            t = [list(r) for r in x["table"]]
            if len(set(t[0])) == 1 and len(t) > 2: t = t[1:]
            hd = t[0]; data = [r + [""] * (len(hd) - len(r)) for r in t[1:] if r != hd]
            keep = [j for j, h in enumerate(hd) if h not in ("Image", "Map", "Icon") and any(r[j] for r in data)]
            if keep and data: buf += tbl([hd[j] for j in keep], [[e(r[j]) for j in keep] for r in data])
    flush()
    return out.replace("</ul><ul>", "")
cred = lambda pg, extra="": f'  <p class="note">From the <a href="https://gta.fandom.com/wiki/{pg}" rel="nofollow noopener" target="_blank">GTA Wiki</a> (CC BY-SA 3.0).{extra} Unofficial fan guide, not affiliated with Rockstar Games.</p>\n'


GAMES = [("gta-5", "v", "GTA 5", "GTA_V"), ("gta-san-andreas", "sa", "GTA San Andreas", "GTA_San_Andreas"), ("gta-vice-city", "vc", "GTA Vice City", "GTA_Vice_City"), ("gta-3", "3", "GTA 3", "GTA_III"),
         ("gta-4", "4", "GTA 4", "GTA_IV"), ("gta-liberty-city-stories", "lcs", "GTA Liberty City Stories", "GTA_Liberty_City_Stories"),
         ("gta-vice-city-stories", "vcs", "GTA Vice City Stories", "GTA_Vice_City_Stories"), ("gta-chinatown-wars", "ctw", "GTA Chinatown Wars", "GTA_Chinatown_Wars")]
SKIP = ("Contents", "Navigation", "Video", "Videos", "See also", "See Also", "References", "Gallery", "Trivia")
more = lambda gk, name, own: f'  <p class="note">More {e(name)}: ' + " · ".join(f'<a href="{gk}-{s}">{l}</a>' for s, l in (("missions", "missions"), ("cheats", "cheats"), ("100-percent-completion", "100% checklist"), ("properties", "properties"), ("easter-eggs", "easter eggs"), ("glitches", "glitches"), ("cut-content", "cut content"), ("characters", "characters"), ("vehicles", "vehicles")) if s != own and os.path.exists(os.path.join(SITE, f"{gk}-{s}.html")) or s in ("properties", "easter-eggs") and s != own and os.path.exists(os.path.join(SRC, ("pr_" if s == "properties" else "ee_") + dict((g[0], g[1]) for g in GAMES)[gk] + ".json"))) + "</p>\n"

# ---------- properties / assets
for gk, k, name, wk in GAMES:
    d = load(f"pr_{k}")
    if not d: continue
    body = render(d, maxp=3, skip=SKIP)
    n = body.count("<section")
    if n < 2: continue
    word = "Properties" if gk in ("gta-5",) else "Assets"
    pg = f"Properties_in_{wk}" if gk != "gta-liberty-city-stories" else f"Assets_in_{wk}"
    body += more(gk, name, "properties") + cred(pg)
    write(f"{gk}-properties", f"{name} {word}: Every Property, Price & Income", clip(f"Every {name} property you can buy or take over, with price, location, weekly income and what each one unlocks." if word == "Properties" else f"Every {name} asset you can buy or take over, with price, how to unlock it, the asset missions and maximum income."),
          f"{e(name.upper())} · {word.upper()}", f"{name} {word}", f"💰 Which {e(name)} {word.lower()} to buy, what they cost and what they earn.", body, [("Home", ""), (f"{name} {word.lower()}", f"{gk}-properties")])
    print(gk, "properties", n)

# ---------- easter eggs
for gk, k, name, wk in GAMES:
    d = load(f"ee_{k}")
    if not d: continue
    out, i, cur, items, total = "", 1, None, [], 0
    def flush():
        global out, i, items
        if items and cur not in SKIP:
            out += sec(i, e(cur), '<ul class="ee">' + "".join(f"<li>{('<b>' + e(t) + '</b> – ') if t else ''}{e(clip(dd, 600))}</li>" for t, dd in items) + "</ul>"); i += 1
        items = []
    for x in d:
        if "h" in x: flush(); cur = x["h"]; continue
        if x.get("d") and len(x["d"]) > 25: items.append((x.get("t", ""), x["d"])); total += 1 if cur not in SKIP else 0
    flush()
    if total < 5: continue
    ex = [t for t, _ in [(y.get("t"), 0) for y in d if y.get("t")]][:4]
    body = f'  <div class="warnbox">🥚 {total} secrets, hidden references and in-jokes in {e(name)}. Some need a specific time, weather or mission to see.</div>\n' + out + more(gk, name, "easter-eggs") + cred(f"Easter_Eggs_in_{wk}")
    write(f"{gk}-easter-eggs", f"All {total} {name} Easter Eggs & Secrets", clip(f"Every {name} easter egg ({total}): " + ", ".join(ex) + " and more hidden secrets, references and in-jokes."),
          f"{e(name.upper())} · EASTER EGGS", f"{name} Easter Eggs", f"🥚 {total} hidden secrets and references in {e(name)}.", body, [("Home", ""), (f"{name} easter eggs", f"{gk}-easter-eggs")])
    print(gk, "easter eggs", total)

# ---------- glitches and cut (beta) content
for kind, pre, wpre, ic, word in (("glitches", "gl", "Glitches_in_", "🐞", "Glitches"), ("cut-content", "be", "Beta_Content_in_", "✂️", "Cut Content")):
    for gk, k, name, wk in GAMES:
        d = load(f"{pre}_{k}")
        if not d: continue
        body = render(d, maxp=3, skip=SKIP + ("Description", "List of Glitches"))
        n = body.count("<section")
        if n < 3 or len(re.sub(r"<.*?>", "", body)) < 3000: continue
        heads = [html.unescape(re.sub(r"<.*?>", "", h)) for h in re.findall(r'</span>(.*?)</h2>', body)]
        if kind == "glitches":
            lead = f"🐞 {n - 1} known {e(name)} glitches and bugs – what happens and how to trigger or avoid them."
            title, desc = f"{name} Glitches: {n - 1} Known Bugs & How They Work", clip(f"Every known {name} glitch: " + ", ".join(heads[1:5]) + " and more – what each bug does and how to trigger or avoid it.")
            warn = f'  <div class="warnbox">💾 Save in a different slot before trying a glitch – some can corrupt a save or block 100%. Many were fixed in later patches and remasters.</div>\n'
        else:
            lead = f"✂️ Characters, missions, cars and features cut from {e(name)} before release."
            title, desc = f"{name} Cut Content: Removed Missions, Characters & Beta Features", clip(f"What was cut from {name} before release: " + ", ".join(h for h in heads[:5] if h != "Overview") + " – from trailers, game files and early screenshots.")
            warn = ""
        body = warn + body + more(gk, name, kind) + cred(f"{wpre}{wk}")
        write(f"{gk}-{kind}", title, desc, f"{e(name.upper())} · {word.upper()}", f"{name} {word}", lead, body, [("Home", ""), (f"{name} {word.lower()}", f"{gk}-{kind}")])
        print(gk, kind, n)

sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
for s in pages:
    loc = f"<loc>{BASE}{s}</loc>"
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(len(pages), "pages; sitemap", sm.count("<url>"), "urls")
