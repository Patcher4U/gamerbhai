"""GTA 6 data pages: Leonida areas, vehicles, weapons, characters - data only.
  python -I tools/gen_gta6.py <folder with g6_*.json g6v.json g6w.json> gta6-site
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
def slugify(s): return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", "").replace("&", "and"))).strip("-")
load = lambda f: json.loads(fix(open(os.path.join(SRC, f + ".json"), encoding="utf-8").read())) if os.path.exists(os.path.join(SRC, f + ".json")) else []
pages = []
def write(slug, title, desc, kicker, h1, lead, body, crumbs, page="article"):
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]}]
    open(os.path.join(SITE, slug + ".html"), "w", encoding="utf-8").write(
        HEAD.format(lang="en", stitle=e(title), title=e(title), desc=e(desc), url=BASE + slug, ogtype="article", ld=json.dumps(ld, ensure_ascii=False), page=page)
        + f'<header class="wrap phero reveal">\n  <div class="kicker">{kicker}</div>\n  <h1><span class="g">{e(h1)}</span></h1>\n  <p class="lead">{lead}</p>\n</header>\n<main class="wrap article">\n'
        + body + ('  <div class="ad reveal">Ad</div>\n' if page != "char" else "") + '</main>\n' + FOOT)
    pages.append(slug)
cred = lambda pg: f'  <p class="note">From the <a href="https://gta.fandom.com/wiki/{pg}" rel="nofollow noopener" target="_blank">GTA Wiki</a> (CC BY-SA 3.0). Unofficial fan guide, not affiliated with Rockstar Games.</p>\n'
SKIP = {"Contents", "Navigation", "Gallery", "Videos", "Video", "References", "Official Screenshots", "Trailers", "Artwork", "Trailer Screenshots", "Leaked Screenshots", "Screenshots", "Trivia", "See also", "See Also"}
def render(d, maxp=4):
    out, k, cur, pc, buf = "", 1, None, 0, ""
    def flush():
        nonlocal out, k, buf
        if buf.strip() and cur not in SKIP: out += sec(k, e(cur), buf); k += 1
        buf = ""
    for x in d:
        if "h" in x: flush(); cur = x["h"]; pc = 0; continue
        if cur is None: cur = "Overview"
        if "p" in x and pc < maxp and len(x["p"]) > 40: buf += f"<p>{e(x['p'])}</p>"; pc += 1
        elif "li" in x and len(x["li"]) < 300: buf += f"<ul><li>{e(x['li'])}</li></ul>"
    flush()
    return out.replace("</ul><ul>", "")
MORE = ('  <p class="note">More GTA 6: <a href="gta-6-leonida">Leonida map &amp; regions</a> · <a href="gta-6-vehicles">vehicles</a> · <a href="gta-6-weapons">weapons</a> · '
        '<a href="gta-6-characters">characters</a> · <a href="gta-6-trophies">trophies</a> · <a href="gta-6-radio-stations-soundtrack">radio</a> · <a href="gta-6-saare-missions-urdu">missions</a> · <a href="gta-6-map-size">map size</a></p>\n')

# ---------- areas
AREAS = [(0, "leonida", "Leonida", "🌴", "State_of_Leonida", "the state where GTA 6 takes place – its regions, cities, climate and the real Florida places that inspired it"),
         (1, "vice-city", "Vice City", "🌆", "Vice_City_(HD_Universe)", "GTA 6’s main city – its neighborhoods, landmarks and the real Miami spots behind them"),
         (2, "port-gellhorn", "Port Gellhorn", "🎡", "Port_Gellhorn", "Leonida’s ‘forgotten coast’ – the faded tourist city, its gang and landmarks"),
         (3, "grassrivers", "Grassrivers", "🐊", "Grassrivers", "GTA 6’s Everglades-style wetlands – airboats, alligators and Watson Bay"),
         (4, "ambrosia", "Ambrosia", "🏭", "Ambrosia", "the sugar-refinery town in western Leonida and what you’ll find there"),
         (5, "leonida-keys", "Leonida Keys", "🏝️", "Leonida_Keys", "GTA 6’s chain of tropical islands – Key Lento, the bridges and the beaches"),
         (6, "kelly-county", "Kelly County", "🗺️", "Kelly_County", "the southwestern county that holds Port Gellhorn and Ambrosia"),
         (7, "mount-kalaga", "Mount Kalaga", "⛰️", "Mount_Kalaga", "Mount Kalaga National Park – Leonida’s wild northern hills, trails and hunting grounds")]
PLACES = [(14, "Key Lento"), (15, "Hamlet"), (16, "Watson Bay"), (17, "Lake Leonida"), (18, "Vice-Dale County"), (19, "Little Cuba"), (20, "Leonida Penitentiary"), (21, "Jack of Hearts"), (22, "Final Chapter MC"), (23, "Allied Crystal")]
made = []
for i, sl, nm, ic, wk, what in AREAS:
    d = load(f"g6_{i}")
    body = render(d)
    if body.count("<section") < 2 or len(re.sub(r"<.*?>", "", body)) < 1500: print("skip", sl); continue
    made.append((sl, nm, ic, what))
for sl, nm, ic, what in made:
    d = load(f"g6_{[a[0] for a in AREAS if a[1] == sl][0]}")
    wk = [a[4] for a in AREAS if a[1] == sl][0]
    body = render(d)
    if sl == "leonida":
        pl = ""
        for j, nm2 in PLACES:
            dd = load(f"g6_{j}"); ps = [x["p"] for x in dd if "p" in x and len(x["p"]) > 50][:2]
            if ps: pl += f"<h3>{e(nm2)}</h3>" + "".join(f"<p>{e(x)}</p>" for x in ps)
        if pl: body += sec(body.count("<section") + 1, "More places in Leonida", pl)
    others = " · ".join(f'<a href="gta-6-{s2}">{e(n2)}</a>' for s2, n2, _, _ in made if s2 != sl)
    body += f'  <p class="note">Other GTA 6 areas: {others}</p>\n' + MORE + cred(wk)
    write(f"gta-6-{sl}", f"GTA 6 {nm}: Map, Locations & Real-Life Inspiration", clip(f"GTA 6 {nm}: {what}."), "GTA 6 · MAP", f"GTA 6 {nm}", f"{ic} " + e(what[0].upper() + what[1:]) + ".", body,
          [("Home", ""), ("Map", "map"), (nm, f"gta-6-{sl}")])
    print("gta-6-" + sl, body.count("<section"))

# ---------- vehicles and weapons (category grids)
def grid(d, skip_heads=("Navigation",)):
    out, h = [], None
    for x in d:
        if "h" in x: h = x["h"]; continue
        rows = x.get("rows") or []
        if not rows or any(it.startswith("[ v") or it.startswith("v •") for c in rows[0] for it in c["items"]): continue
        cats = None
        for r in rows:
            if all(c["th"] for c in r): cats = [" ".join(c["items"]) for c in r]; continue
            if cats:
                for j, c in enumerate(r):
                    if j < len(cats) and c["items"]: out.append((h, cats[j], [re.sub(r"\*$", "", it).strip() for it in c["items"]]))
    return out
GENERIC = {"convertible", "sports car", "sedan", "coupe", "hatchback", "suv", "pickup truck", "pickup", "van", "truck", "motorcycle", "boat", "helicopter", "plane", "bus", "minivan", "muscle car", "station wagon", "jet ski", "airboat"}
v = grid(load("g6v")); body, k, total = "", 1, 0
for part in dict.fromkeys(h for h, _, _ in v):
    inner = ""
    for h, cat, items in v:
        if h != part: continue
        items = [it for it in dict.fromkeys(items) if it.lower() not in GENERIC and len(it) < 60]
        if not items: continue
        total += len(items); inner += f"<h3>{e(cat)} ({len(items)})</h3><p>" + " · ".join(e(it) for it in items) + "</p>"
    if inner: body += sec(k, e(part), inner); k += 1
vp = [x["p"] for x in load("g6_8") if "p" in x and len(x["p"]) > 80][:3]
body = sec(0, "GTA 6 vehicles at a glance", "".join(f"<p>{e(p)}</p>" for p in vp)).replace('<span class="n">00</span>', '<span class="n">★</span>') + body
body += '  <p class="note">Names marked on the wiki as trailer-only may change. Want speed? See <a href="gta-6-fastest-cars">GTA 6 fastest cars</a>.</p>\n' + MORE + cred("Vehicles_in_GTA_VI")
write("gta-6-vehicles", f"GTA 6 Vehicles: Full List of {total}+ Cars, Bikes, Boats & Planes", clip(f"Every GTA 6 vehicle known so far ({total}+), sorted by class – new cars and returning favourites like the Banshee, Buffalo and Infernus."),
      "GTA 6 · VEHICLES", "GTA 6 Vehicles", f"🚗 {total}+ cars, bikes, boats and aircraft in Leonida, by class.", body, [("Home", ""), ("GTA 6 vehicles", "gta-6-vehicles")])
print("gta-6-vehicles", total)

w = grid(load("g6w")); inner, total = "", 0
for h, cat, items in w:
    items = list(dict.fromkeys(items)); total += len(items)
    inner += f"<h3>{e(cat)} ({len(items)})</h3><p>" + " · ".join(e(it) for it in items) + "</p>"
wd = load("g6_9")
body = sec(1, "Every GTA 6 weapon by type (including variants)", inner)
k = 2
for title in ("Weapon mechanics", "Weapon variants"):
    ps, on = [], False
    for x in wd:
        if "h" in x: on = x["h"] == title; continue
        if on and "p" in x: ps.append(x["p"])
    if ps: body += sec(k, title, "".join(f"<p>{e(p)}</p>" for p in ps[:4])); k += 1
intro = [x["p"] for x in wd if "p" in x][1:3]
body = sec(0, "Overview", "".join(f"<p>{e(p)}</p>" for p in intro)).replace('<span class="n">00</span>', '<span class="n">★</span>') + body
body += '  <p class="note">Ammo and armor cheats: <a href="gta-6-infinite-ammo-cheat">infinite ammo</a> · <a href="gta-6-max-ammo-cheat">max ammo</a> · <a href="gta-6-body-armor-cheat">body armor</a></p>\n' + MORE + cred("Weapons_in_GTA_VI")
write("gta-6-weapons", "GTA 6 Weapons: Full List of Guns, Melee & Throwables", clip(f"Every GTA 6 weapon by type – melee, pistols, revolvers, SMGs, shotguns, rifles and heavy weapons – plus how the new weapon wheel and carry limit work."),
      "GTA 6 · WEAPONS", "GTA 6 Weapons", "🔫 Every weapon in GTA 6, grouped by type – 68 weapons plus their variants.", body, [("Home", ""), ("GTA 6 weapons", "gta-6-weapons")])
print("gta-6-weapons", total)

# ---------- characters
cd = load("g6_10"); body, k, h, lis, n = "", 1, None, [], 0
def flush_li():
    global body, k, lis
    if lis and h not in ("References", "Navigation"):
        body += sec(k, e(h), "<p>" + " · ".join(lk(x) for x in dict.fromkeys(lis)) + "</p>"); k += 1
    lis = []
lk = lambda nm: f'<a href="gta-6-{slugify(nm)}">{e(nm)}</a>' if os.path.exists(os.path.join(SITE, f"gta-6-{slugify(nm)}.html")) else e(nm)
for x in cd:
    if "h" in x: flush_li(); h = x["h"].strip('"'); continue
    if "table" in x and h not in ("Navigation",):
        rows = [r for r in x["table"] if len(r) >= 2 and r[0] and r[1]]
        if rows:
            body += sec(k, e(h), "".join(f"<p><b>{lk(r[0])}</b> – {e(clip(r[1][len(r[0]):].strip() if r[1].startswith(r[0]) else r[1], 420))}</p>" for r in rows)); k += 1; n += len(rows)
    elif "li" in x and len(x["li"]) < 80: lis.append(x["li"]); n += 1
flush_li()
body += MORE + cred("Characters_in_GTA_VI")
write("gta-6-characters", "GTA 6 Characters: Full Cast List (Lucia, Jason & Everyone Else)", "Every GTA 6 character: Lucia Caminos and Jason Duval, the central cast like Brian Heder, Cal Hampton and Boobie Ike, plus side, voice-only and mentioned characters.",
      "GTA 6 · CHARACTERS", "GTA 6 Characters", "👥 Lucia, Jason and the whole cast of GTA 6.", body, [("Home", ""), ("GTA 6 characters", "gta-6-characters")], page="char")
print("gta-6-characters", n)

XC = [(0, "Lori Heder", "Lori_Heder"), (1, "Donnie Carter", "Donnie_Carter"), (4, "Mattia Tauro", "Mattia_Tauro")]
for j, nm, wk in XC:
    d = load(f"g6c_{j}"); sl = "gta-6-" + slugify(nm)
    fp = os.path.join(SITE, sl + ".html")
    if os.path.exists(fp) and "gta_6_xchar" not in open(fp, encoding="utf-8").read(): print("exists", sl); continue
    body = render(d, maxp=4)
    if len(re.sub(r"<.*?>", "", body)) < 1500: print("skip", sl); continue
    first = next((x["p"] for x in d if "p" in x and len(x["p"]) > 40), "")
    body = '  <div class="warnbox">⚠️ Story spoilers below.<!--gta_6_xchar--></div>\n' + body + '  <p class="note">More: <a href="gta-6-characters">all GTA 6 characters</a> · <a href="gta-6-jason-duval">Jason Duval</a> · <a href="gta-6-lucia-caminos">Lucia Caminos</a> · <a href="gta-6-brian-heder">Brian Heder</a></p>\n' + cred(wk)
    write(sl, f"{nm} in GTA 6: Who Is {nm.split()[0]}? (Character Guide)", clip(first), "GTA 6 · CHARACTER", nm, "👤 " + e(clip(first, 150)), body, [("Home", ""), ("GTA 6 characters", "gta-6-characters"), (nm, sl)], page="char")
    print(sl)

sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
for s in pages:
    loc = f"<loc>{BASE}{s}</loc>"
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(len(pages), "pages; sitemap", sm.count("<url>"), "urls")
