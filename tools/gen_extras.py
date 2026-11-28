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
more = lambda gk, name, own: f'  <p class="note">More {e(name)}: ' + " · ".join(f'<a href="{gk}-{s}">{l}</a>' for s, l in (("missions", "missions"), ("cheats", "cheats"), ("100-percent-completion", "100% checklist"), ("properties", "properties"), ("easter-eggs", "easter eggs"), ("glitches", "glitches"), ("cut-content", "cut content"), ("controls", "controls"), ("wanted-level", "wanted level"), ("businesses", "businesses"), ("websites", "websites"), ("tv-shows", "TV shows"), ("skills", "skills"), ("characters", "characters"), ("vehicles", "vehicles")) if s != own and os.path.exists(os.path.join(SITE, f"{gk}-{s}.html")) or s in ("properties", "easter-eggs") and s != own and os.path.exists(os.path.join(SRC, ("pr_" if s == "properties" else "ee_") + dict((g[0], g[1]) for g in GAMES)[gk] + ".json"))) + "</p>\n"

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

# ---------- controls, wanted level, businesses
kb = lambda t: re.sub(r"\[([^\]]{1,30})\]", lambda m: f'<span class="code">{m.group(1)}</span>', e(t).replace("[", "[").strip())
for gk, k, name, wk in GAMES:
    d = load(f"ct_{k}")
    tabs = [x["table"] for x in d if "table" in x and len(x["table"]) > 8] if d else []
    if not tabs: continue
    t = tabs[0]; hd = t[0]
    fi = next((j for j, h in enumerate(hd) if h.lower().startswith(("function", "control"))), 0)
    order = [fi] + [j for j in range(len(hd)) if j != fi]
    rows_all = [r + [""] * (len(hd) - len(r)) for r in t[1:]]
    order = [j for j in order if j == fi or any(r[j] for r in rows_all if len(set(r)) > 1)]
    rows, n = [], 0
    for r in rows_all:
        if len(set(c for c in r if c)) == 1 and r[0]: rows.append(f'<tr><td colspan="{len(order)}"><b>{e(r[0])}</b></td></tr>'); continue
        if sum(1 for j in order if j != fi and r[j]) == 0 or not r[fi]: continue
        rows.append("<tr>" + "".join(f"<td>{'<b>' + e(r[j]) + '</b>' if j == fi else kb(r[j])}</td>" for j in order) + "</tr>"); n += 1
    if n < 8: continue
    intro = next((x["p"] for x in d if "p" in x), "")
    body = sec(1, f"All {name} controls", f"<p>{e(intro)}</p>" + '<div class="gtable"><table class="cheats cw"><thead><tr>' + "".join(f"<th>{e(hd[j] or 'Action')}</th>" for j in order) + "</tr></thead><tbody>" + "".join(rows) + "</tbody></table></div>")
    extra = [x["p"] for x in d if "p" in x][1:4]
    if extra: body += sec(2, "Tips", "".join(f"<p>{e(x)}</p>" for x in extra))
    plats = ", ".join(dict.fromkeys(re.sub(r" \(.*\)", "", hd[j]) for j in order if j != fi and hd[j].lower() not in ("notes", "")))
    body += more(gk, name, "controls") + cred(f"Controls_for_{wk}", " Keys can be changed in the game's settings menu on PC.")
    write(f"{gk}-controls", f"{name} Controls ({plats}): Full Button Layout", clip(f"Every {name} control for {plats}: on foot, driving, flying, weapons and menus – the default keys and buttons in one table."),
          f"{e(name.upper())} · CONTROLS", f"{name} Controls", f"🎮 {n} default controls for {e(plats)}.", body, [("Home", ""), (f"{name} controls", f"{gk}-controls")])
    print(gk, "controls", n)

for gk, k, name, wk in GAMES:
    d = load(f"wl_{k}")
    if not d: continue
    body = render(d, maxp=3, skip=SKIP)
    if body.count("<section") < 3: continue
    body = f'  <div class="warnbox">🚨 Quick tip: most stars fade if you stay out of the cops’ sight. <a href="{gk}-cheats">{e(name)} cheats</a> include a lower-wanted-level code.</div>\n' + body + more(gk, name, "wanted-level") + cred(f"Wanted_Level_in_{wk}")
    write(f"{gk}-wanted-level", f"{name} Wanted Level: Every Star Explained & How to Lose Cops", clip(f"How the {name} wanted level works: what each star means, which crimes raise it, which police, SWAT and army units chase you and how to lose them."),
          f"{e(name.upper())} · WANTED LEVEL", f"{name} Wanted Level", f"⭐ What each wanted star means in {e(name)} and how to escape.", body, [("Home", ""), (f"{name} wanted level", f"{gk}-wanted-level")])
    print(gk, "wanted", body.count("<section"))

for gk, k, name, wk in GAMES:
    d = load(f"bz_{k}")
    if not d: continue
    for x in d:
        if "table" in x and x["table"] and "" in x["table"][0]: x["table"][0] = [h or "Stock ticker" for h in x["table"][0]]
    body = render(d, maxp=2, skip=SKIP)
    n = body.count("<li>") + body.count("<tr>") - body.count("<thead>")
    if body.count("<section") < 4: continue
    body += more(gk, name, "businesses") + cred(f"Businesses_in_{wk}", " Most names are parodies of real companies.")
    write(f"{gk}-businesses", f"{name} Businesses & Brands: Every Shop, Store and Company", clip(f"Every business and brand in {name} – shops, restaurants, bars, car makers, clothing brands and the real companies they parody."),
          f"{e(name.upper())} · BUSINESSES", f"{name} Businesses", f"🏪 Shops, brands and companies in {e(name)} – and the real ones they spoof.", body, [("Home", ""), (f"{name} businesses", f"{gk}-businesses")])
    print(gk, "businesses", body.count("<section"))

# ---------- single topic pages (websites, TV, interiors, skills)
ONE = [("ws_v", "gta-5", "GTA 5", "websites", "Websites", "🌐", "Websites_in_GTA_V", "Every in-game website in GTA 5 – the fake internet you browse on the phone and computers, from Elitás Travel to Legendary Motorsport, and what each one parodies."),
       ("ws_4", "gta-4", "GTA 4", "websites", "Websites", "🌐", "Websites_in_GTA_IV", "Every in-game website in GTA 4 you can visit at internet cafés and on the phone – dating sites, news, shops and hidden jokes."),
       ("tv_v", "gta-5", "GTA 5", "tv-shows", "TV Shows", "📺", "Television_in_GTA_V", "Every TV channel and show you can watch in GTA 5 – CNT, Weazel, cartoons, ads and the shows that parody real TV."),
       ("tv_4", "gta-4", "GTA 4", "tv-shows", "TV Shows", "📺", "Television_in_GTA_IV", "Every TV channel and show in GTA 4 – CNT, Weazel and the comedy shows you can watch in Niko’s safehouses."),
       ("sk_v", "gta-5", "GTA 5", "skills", "Skills & Stats", "📈", "Skills_in_GTA_V", "How GTA 5 skills work for Michael, Franklin and Trevor – stamina, shooting, strength, stealth, flying, driving and lung capacity – and the fastest way to max each one."),
       ("sk_o", "gta-online", "GTA Online", "skills", "Skills & Stats", "📈", "Skills_in_GTA_Online", "How GTA Online skills work – stamina, shooting, strength, stealth, flying, driving and lung capacity – and how to max each stat fast.")]
for f, gk, name, sl, word, ic, wk, desc in ONE:
    d = load(f)
    if not d: continue
    body = render(d, maxp=3, skip=SKIP)
    if body.count("<section") < 3: continue
    note = more(gk, name, sl) if gk != "gta-online" else '  <p class="note">More GTA Online: <a href="gta-online">GTA Online hub</a> · <a href="gta-online-ranks">ranks</a> · <a href="gta-online-heists">heists</a></p>\n'
    body += note + cred(wk)
    crumbs = [("Home", ""), ("GTA Online", "gta-online"), (word, f"{gk}-{sl}")] if gk == "gta-online" else [("Home", ""), (f"{name} {word.lower()}", f"{gk}-{sl}")]
    write(f"{gk}-{sl}", f"{name} {word}: Full List & Guide", clip(desc), f"{e(name.upper())} · {e(word.upper())}", f"{name} {word}", f"{ic} " + e(clip(desc, 150)), body, crumbs)
    print(gk, sl, body.count("<section"))

# ---------- GTA Online activities and DLC story missions
OA = [("gun-van", "Gun Van", "🔫", "Gun_Van", "where the Gun Van can spawn, what it sells and the weekly discounts"),
      ("street-dealers", "Street Dealers", "💊", "Street_Dealers", "every Street Dealer location and what they buy"),
      ("stash-houses", "Stash Houses", "🏚️", "Stash_Houses", "every Stash House location, the safe codes and rewards"),
      ("hidden-caches", "Hidden Caches", "🌊", "Hidden_Caches", "every underwater Hidden Cache location and reward"),
      ("treasure-chests", "Treasure Chests", "🪙", "Treasure_Chests", "every Cayo Perico Treasure Chest location and reward"),
      ("time-trials", "Time Trials", "⏱️", "Time_Trials", "every Time Trial route, par time and reward"),
      ("business-battles", "Business Battles", "⚔️", "Business_Battles", "every Business Battle type and what you win"),
      ("treasure-hunt", "Treasure Hunt", "🗺️", "Treasure_Hunt", "every clue location and the Double Action Revolver reward"),
      ("ghosts-exposed", "Ghosts Exposed", "👻", "Ghosts_Exposed", "every ghost location, the time it appears and the reward"),
      ("ls-tags", "LS Tags", "🎨", "LS_Tags", "every LS Tag graffiti location and reward"),
      ("snowmen", "Snowmen", "⛄", "Snowmen", "every snowman location and the festive reward"),
      ("jack-o-lanterns", "Jack O' Lanterns", "🎃", "Jack_O%27_Lanterns", "every Jack O' Lantern location and the Halloween rewards"),
      ("daily-objectives", "Daily Objectives", "📅", "Daily_Objectives", "every daily objective, the rewards and the streak bonuses"),
      ("lucky-wheel", "Lucky Wheel", "🎡", "Lucky_Wheel", "every Lucky Wheel prize and how the podium car works"),
      ("casino-work", "Casino Work", "🎰", "Casino_Work", "every Casino Work mission for Agatha Baker and Ms. Baker"),
      ("exotic-exports", "Exotic Exports", "🚘", "Exotic_Exports", "every Exotic Exports car and the daily list"),
      ("short-trips", "Short Trips", "🎤", "Short_Trips", "every Short Trip mission with Franklin and Lamar"),
      ("payphone-hits", "Payphone Hits", "☎️", "Payphone_Hits", "every Payphone Hit target, the bonus condition and payout"),
      ("security-contracts", "Security Contracts", "🛡️", "Security_Contracts", "every Agency Security Contract type and payout"),
      ("first-dose", "The First Dose", "🧪", "First_Dose", "every First Dose mission in order and the rewards"),
      ("last-dose", "The Last Dose", "💉", "Last_Dose", "every Last Dose mission in order and the rewards"),
      ("project-overthrow", "Project Overthrow", "🎯", "Project_Overthrow", "every Project Overthrow mission and reward"),
      ("cluckin-bell-farm-raid", "Cluckin' Bell Farm Raid", "🐔", "Cluckin%27_Bell_Farm_Raid", "every Cluckin' Bell Farm Raid setup and finale payout"),
      ("bottom-dollar-bounties", "Bottom Dollar Bounties", "🤠", "Bottom_Dollar_Bounties", "every bounty target, location and payout"),
      ("agents-of-sabotage", "Agents of Sabotage", "🕶️", "Agents_of_Sabotage", "every Agents of Sabotage mission, the Darnell Bros. job and rewards"),
      ("money-fronts", "Money Fronts", "💵", "Money_Fronts", "every Money Fronts business, mission and how laundering works"),
      ("yuanbao", "Yuanbao", "🧧", "Yuanbao", "every Yuanbao location for the Lunar New Year event"),
      ("madrazo-hits", "Madrazo Hits", "💀", "Madrazo_Hits", "every Madrazo Hit target, bonus and payout"),
      ("diamond-casino-heist", "Diamond Casino Heist", "💎", "The_Diamond_Casino_Heist", "every approach, setup mission, target, crew cut and the best payout for the Diamond Casino Heist"),
      ("cayo-perico-heist", "Cayo Perico Heist", "🏝️", "The_Cayo_Perico_Heist", "every scope-out, prep mission, primary target value and the fastest solo route for the Cayo Perico Heist"),
      ("doomsday-heist", "Doomsday Heist", "☢️", "The_Doomsday_Heist", "all three acts, every prep and setup mission and the payouts for the Doomsday Heist"),
      ("arena-war", "Arena War", "🏟️", "Arena_War", "every Arena War mode, vehicle, Arena Workshop upgrade and career reward"),
      ("stunt-races", "Stunt Races", "🏎️", "Stunt_Races", "every Stunt Race by update, with vehicle class and track"),
      ("transform-races", "Transform Races", "🔄", "Transform_Races", "every Transform Race, the vehicles you switch between and the tracks"),
      ("ls-car-meet", "LS Car Meet", "🚗", "LS_Car_Meet", "membership, reputation levels, rewards and the Test Track"),
      ("prize-ride-challenge", "Prize Ride Challenge", "🏆", "Prize_Ride_Challenge", "how the weekly Prize Ride works and every past prize car"),
      ("taxi-work", "Taxi Work", "🚕", "Taxi_Work", "how Downtown Cab Co. Taxi Work pays and every special fare"),
      ("auto-shop-service", "Auto Shop Service", "🔧", "Auto_Shop_Service", "how customer car deliveries work and what they pay"),
      ("salvage-yard-robberies", "Salvage Yard Robberies", "🚙", "Salvage_Yard_Robberies", "every Salvage Yard robbery, the prep work and the car value"),
      ("import-export", "Import/Export", "📦", "Import/Export", "how vehicle Import/Export works, every collection and the sale prices"),
      ("smugglers-run", "Smuggler's Run", "✈️", "Smuggler%27s_Run", "Hangar air freight cargo, the new aircraft and how smuggling pays"),
      ("gunrunning", "Gunrunning", "🪖", "Gunrunning", "Bunker research, Mobile Operations missions and how weapon sales pay"),
      ("after-hours", "After Hours", "🪩", "After_Hours", "Nightclub missions, the DJs, warehouse goods and the Terrorbyte"),
      ("mansions", "Mansions", "🏰", "Mansions", "every Mansion location, price and the extras you get"),
      ("gta-plus", "GTA+", "➕", "GTA%2B", "what GTA+ membership gives you each month and what it costs"),
      ("shark-cards", "Shark Cards", "🦈", "Shark_Cards", "every Shark Card value and price"),
      ("bad-sport", "Bad Sport", "😡", "Bad_Sport", "how Bad Sport works and how to get out of it"),
      ("passive-mode", "Passive Mode", "🕊️", "Passive_Mode", "how Passive Mode works, the cooldown and what it blocks"),
      ("updates", "Updates", "🗓️", "Updates_in_GTA_Online", "every GTA Online update in order with its release date"),
      ("special-vehicle-work", "Special Vehicle Work", "🚀", "Special_Vehicle_Work", "every Special Vehicle Work mission and the vehicle it unlocks"),
      ("mobile-operations-center", "Mobile Operations Center", "🚛", "Mobile_Operations_Center", "the MOC trailer, every module and upgrade price"),
      ("avenger", "Avenger", "🛩️", "Avenger", "the Avenger aircraft, its turrets, Vehicle Workshop and price"),
      ("terrorbyte", "Terrorbyte", "💻", "Terrorbyte", "the Terrorbyte, client jobs, the drone and upgrade prices"),
      ("dispatch-work", "Dispatch Work", "🚓", "Dispatch_Work", "every Dispatch Work call, how to start it and the payout"),
      ("hotring-circuit", "Hotring Circuit", "🏁", "Hotring_Circuit", "every Hotring Circuit race, the cars and tracks"),
      ("haos-special-works", "Hao's Special Works", "⚡", "Hao%27s_Special_Works", "every HSW vehicle upgrade, the time trials and the costs"),
      ("vinewood-club", "Vinewood Club", "⭐", "Vinewood_Club", "Vinewood Club membership benefits, the garage and the price"),
      ("fleeca-job", "The Fleeca Job", "🏦", "The_Fleeca_Job", "the Fleeca Job setups, finale, crew roles and payout – the first heist you unlock"),
      ("prison-break-heist", "The Prison Break", "⛓️", "The_Prison_Break", "every Prison Break setup, the finale roles and payout"),
      ("humane-labs-raid", "The Humane Labs Raid", "🧬", "The_Humane_Labs_Raid", "every Humane Labs Raid setup, the finale roles and payout"),
      ("series-a-funding", "Series A Funding", "🌿", "Series_A_Funding", "every Series A Funding setup, the finale and payout"),
      ("pacific-standard-job", "The Pacific Standard Job", "💰", "The_Pacific_Standard_Job", "every Pacific Standard setup, the finale roles and the biggest original-heist payout"),
      ("data-breaches", "The Data Breaches", "💾", "The_Data_Breaches", "Doomsday Act I: every prep and setup mission and the payout"),
      ("bogdan-problem", "The Bogdan Problem", "🚢", "The_Bogdan_Problem", "Doomsday Act II: every prep and setup mission and the payout"),
      ("doomsday-scenario", "The Doomsday Scenario", "☢️", "The_Doomsday_Scenario", "Doomsday Act III: every prep and setup mission and the payout"),
      ("client-jobs", "Client Jobs", "💻", "Client_Jobs", "every Terrorbyte Client Job and what it pays"),
      ("vip-work", "VIP Work", "🕴️", "VIP_Work", "every VIP and CEO Work job, the cooldowns and payouts"),
      ("nightclub-management", "Nightclub Management", "🎧", "Nightclub_Management", "nightclub popularity, management missions and how the safe fills up"),
      ("robbery-contracts", "Robbery Contracts", "🔓", "Robbery_Contracts", "every Auto Shop Robbery Contract, the preps and payouts"),
      ("union-depository-contract", "Union Depository Contract", "🏛️", "The_Union_Depository_Contract", "the Union Depository Contract preps, finale and payout"),
      ("geralds-last-play", "Gerald's Last Play", "📞", "Gerald%27s_Last_Play", "every Gerald's Last Play mission and the rewards"),
      ("los-santos-customs", "Los Santos Customs", "🛠️", "Los_Santos_Customs", "every Los Santos Customs location, upgrade and what you can sell"),
      ("bennys", "Benny's Original Motor Works", "🚙", "Benny%27s_Original_Motor_Works", "every Benny's upgrade, the vehicles you can convert and the prices"),
      ("arena-workshop", "Arena Workshop", "🔩", "Arena_Workshop", "the Arena Workshop floors, vehicle upgrades and prices"),
      ("weed-farm", "Weed Farm", "🌱", "Weed_Farm", "every Weed Farm location, price, upgrades and profit"),
      ("cocaine-lockup", "Cocaine Lockup", "❄️", "Cocaine_Lockup", "every Cocaine Lockup location, price, upgrades and profit"),
      ("counterfeit-cash-factory", "Counterfeit Cash Factory", "💸", "Counterfeit_Cash_Factory", "every Counterfeit Cash Factory location, price, upgrades and profit"),
      ("meth-lab", "Meth Lab", "⚗️", "Methamphetamine_Lab", "every Meth Lab location, price, upgrades and profit"),
      ("document-forgery-office", "Document Forgery Office", "📄", "Document_Forgery_Office", "every Document Forgery Office location, price, upgrades and profit"),
      ("eclipse-blvd-garage", "Eclipse Blvd Garage", "🅿️", "Eclipse_Blvd_Garage", "the Eclipse Blvd Garage floors, price and personal quarters"),
      ("warstock-cache-and-carry", "Warstock Cache & Carry", "🛒", "Warstock_Cache_%26_Carry", "every military vehicle on Warstock and its price"),
      ("legendary-motorsport", "Legendary Motorsport", "🏎️", "Legendary_Motorsport", "every car on Legendary Motorsport and its price"),
      ("southern-san-andreas-super-autos", "Southern San Andreas Super Autos", "🚗", "Southern_San_Andreas_Super_Autos", "every car on Southern San Andreas Super Autos and its price")]
oextra = []
for i, (sl, nm, ic, wk, what) in enumerate(OA):
    d = load(f"oa_{i}")
    if not d: continue
    body = render(d, maxp=3, skip=SKIP + ("Gallery", "Images", "Video Walkthrough", "Videos", "Audio", "Stock", "Current week", "Previous week stock", "2023", "2024", "2025", "2026", "Oversights", "Soundtrack"))
    if body.count("<section") < 3 or len(re.sub(r"<.*?>", "", body)) < 2500: print("skip", sl); continue
    slug = f"gta-online-{sl}"
    body += ('  <p class="note">More GTA Online: <a href="gta-online">GTA Online hub</a> · <a href="gta-online-heists">heists</a> · <a href="gta-online-contact-missions">contact missions</a> · '
             + " · ".join(f'<a href="gta-online-{s2}">{e(n2)}</a>' for j, (s2, n2, _, _, _) in enumerate(OA) if s2 != sl and os.path.exists(os.path.join(SITE, f"gta-online-{s2}.html"))) + '</p>\n'
             + cred(wk, " GTA Online payouts and locations change with updates and weekly events."))
    write(slug, f"GTA Online {nm}: " + ("Heist Guide, Preps & Payout" if any(w in sl for w in ("heist", "raid", "funding", "breaches", "problem", "scenario", "robbery-contracts")) else "Locations, Rewards & Guide"), clip(f"GTA Online {nm} guide: {what}."), "GTA ONLINE", f"GTA Online {nm}", f"{ic} " + e(what[0].upper() + what[1:]) + ".", body,
          [("Home", ""), ("GTA Online", "gta-online"), (nm, slug)])
    oextra.append((slug, nm, ic)); print(slug, body.count("<section"))
json.dump(oextra, open(os.path.join(HERE, "online_extra2.json"), "w", encoding="utf-8"), ensure_ascii=False)

# ---------- GTA 5 and San Andreas activities (ga_<i>.json, index = GA order)
V, SA = ("gta-5", "GTA 5"), ("gta-san-andreas", "GTA San Andreas")
GA = [(V, "endings", "Endings", "🎬", "Endings_in_GTA_V", "all three GTA 5 endings – Kill Trevor, Kill Michael and Deathwish – what happens in each and which one is canon"),
      (V, "stock-market", "Stock Market", "📈", "BAWSAQ", "how the BAWSAQ and LCN stock markets work and how to make billions with Lester’s assassinations"),
      None,
      (V, "hunting", "Hunting", "🦌", "Hunting", "how hunting works with Cletus, every animal, the challenges and the rewards"),
      (V, "under-the-bridge", "Under the Bridge", "🌉", "Under_the_Bridge", "every bridge you must fly under for 100% completion"),
      (V, "knife-flights", "Knife Flights", "🛩️", "Knife_Flights", "every Knife Flight – flying sideways between buildings – for 100% completion"),
      (V, "chop", "Chop", "🐕", "Chop", "Franklin’s dog Chop: how to unlock him, play fetch, find hidden items and keep him happy"),
      (V, "arms-trafficking", "Arms Trafficking", "📦", "Arms_Trafficking", "Trevor’s air and ground Arms Trafficking missions and the rewards"),
      (V, "special-ability", "Special Abilities", "⚡", "Special_Ability", "Michael’s bullet time, Franklin’s driving focus and Trevor’s red mist – how each special ability works"),
      (V, "director-mode", "Director Mode", "🎥", "Director_Mode", "how Director Mode works, the actors you can unlock and the settings"),
      (V, "rockstar-editor", "Rockstar Editor", "🎞️", "Rockstar_Editor", "how to record clips and edit videos with the Rockstar Editor"),
      (V, "golf", "Golf", "⛳", "Golf", "how golf works at the Los Santos Golf Club, the controls and the 9 holes"),
      (V, "tennis", "Tennis", "🎾", "Tennis", "where to play tennis, the controls and the opponents"),
      (V, "triathlon", "Triathlon", "🏊", "Triathlon", "every Triathlon race, the routes and tips to win"),
      (V, "yoga", "Yoga", "🧘", "Yoga", "how Michael’s yoga works, the poses and the button prompts"),
      (V, "darts", "Darts", "🎯", "Darts", "where to play darts, the rules and how to win"),
      (V, "shooting-range", "Shooting Range", "🔫", "Shooting_Range", "every Ammu-Nation shooting range challenge and the medals"),
      (V, "off-road-races", "Off-Road Races", "🏁", "Off-Road_Races", "every off-road race location and how to win"),
      (V, "sea-races", "Sea Races", "🚤", "Sea_Races", "every sea race location and how to win"),
      (V, "heists", "Heists", "💰", "Heists_in_GTA_V", "all six GTA 5 story heists, the approaches, crew choices and best payouts"),
      (SA, "pilot-school", "Pilot School", "✈️", "Pilot_School", "all 10 Pilot School tests, the medals and the rewards"),
      (SA, "driving-school", "Driving School", "🚗", "Driving_School", "every Driving School test, how to get gold and the reward cars"),
      (SA, "bike-school", "Bike School", "🏍️", "Bike_School", "every Bike School test, how to get gold and the reward bikes"),
      (SA, "boat-school", "Boat School", "🚤", "Boat_School", "every Boat School test, how to get gold and the reward boats"),
      (SA, "gym", "Gyms", "💪", "Gym", "every gym, how muscle and stamina work and the fighting styles you can learn"),
      (SA, "burglary", "Burglary", "🏠", "Burglary", "how burglary missions work, the houses and the rewards"),
      (SA, "courier", "Courier", "📦", "Courier", "every Courier mission in Los Santos, San Fierro and Las Venturas and the rewards"),
      (SA, "trucking", "Trucking", "🚚", "Trucking", "all 8 Trucking missions and the reward"),
      (SA, "valet-parking", "Valet Parking", "🅿️", "Valet_Parking", "the Valet Parking side mission levels and the reward"),
      (SA, "pimping", "Pimping", "💼", "Pimping", "how the Pimping side mission works and the reward"),
      None,
      (SA, "bmx-challenge", "BMX Challenge", "🚲", "BMX_Challenge", "the BMX Challenge in Glen Park, the checkpoints and the reward"),
      (SA, "nrg-500-challenge", "NRG-500 Challenge", "🏍️", "NRG-500_Challenge", "the NRG-500 Challenge in San Fierro, the checkpoints and the reward"),
      (SA, "chiliad-challenge", "Chiliad Challenge", "⛰️", "Chiliad_Challenge", "all three Chiliad Challenge downhill races and the reward"),
      (SA, "kickstart", "Kickstart", "🏟️", "Kickstart", "how to win Kickstart at the Blackfield Stadium"),
      (SA, "blood-bowl", "Blood Bowl", "💥", "Blood_Bowl", "how to win the Blood Bowl stadium event"),
      (SA, "8-track", "8-Track", "🏁", "8-Track", "how to win the 8-Track stadium race"),
      (SA, "dirt-track", "Dirt Track", "🏍️", "Dirt_Track", "how to win the Dirt Track stadium race"),
      (SA, "respect", "Respect", "🤝", "Respect", "how Respect works, what raises it and what it unlocks"),
      (SA, "fat", "Fat & Muscle", "🍔", "Fat", "how CJ gets fat, how eating and the gym work and how body shape affects the game"),
      (SA, "hot-coffee", "Hot Coffee", "☕", "Hot_Coffee", "the Hot Coffee controversy: what was found in the game files and what happened next")]
def acts(GA, pre):
  for i, g in enumerate(GA):
    if not g: continue
    (gk, name), sl, word, ic, wk, what = g
    d = load(f"{pre}_{i}")
    if not d: continue
    body = render(d, maxp=3, skip=SKIP + ("Gallery", "Videos", "Video Walkthrough", "Soundtrack", "Navigation"))
    if body.count("<section") < 3 or len(re.sub(r"<.*?>", "", body)) < 2000: print("skip", sl); continue
    body += ('  <p class="note">More ' + e(name) + ': ' + " · ".join(f'<a href="{gk}-{x[1]}">{e(x[2])}</a>' for x in GA if x and x[0][0] == gk and x[1] != sl and os.path.exists(os.path.join(SITE, f"{gk}-{x[1]}.html"))) + f' · <a href="{gk}-missions">missions</a></p>\n' + cred(wk))
    write(f"{gk}-{sl}", f"{name} {word}: Full Guide", clip(f"{name} {word.lower()} guide: {what}."), f"{e(name.upper())} · {e(word.upper())}", f"{name} {word}", f"{ic} " + e(what[0].upper() + what[1:]) + ".", body,
          [("Home", ""), (f"{name} {word.lower()}", f"{gk}-{sl}")])
    print(gk, sl, body.count("<section"))

acts(GA, "ga")
I4, VC, G3, TB, V5 = ("gta-4", "GTA 4"), ("gta-vice-city", "GTA Vice City"), ("gta-3", "GTA 3"), ("gta-the-ballad-of-gay-tony", "GTA The Ballad of Gay Tony"), ("gta-5", "GTA 5")
GC = [(I4, "endings", "Endings", "🎬", "Endings_in_GTA_IV", "both GTA 4 endings – Deal and Revenge – what happens in each and which one is canon"),
      (I4, "bowling", "Bowling", "🎳", "Bowling", "where to bowl in Liberty City, the controls and how bowling dates work"),
      (I4, "pool", "Pool", "🎱", "Pool", "where to play pool, the rules and tips to win"),
      (I4, "qub3d", "QUB3D", "🟦", "QUB3D", "the QUB3D arcade game – how to play and where to find the machines"),
      (I4, "most-wanted", "Most Wanted", "🚨", "Most_Wanted", "every Most Wanted target from the police computer and how to take them down"),
      None,
      (I4, "stevies-car-thefts", "Stevie's Car Thefts", "🚗", "Stevie%27s_Car_Thefts", "all 30 of Stevie’s car theft jobs and where to find each car"),
      (TB, "drug-wars", "Drug Wars", "💊", "Drug_Wars", "every Drug Wars mission for Luis and the rewards"),
      (TB, "club-management", "Club Management", "🪩", "Club_Management", "every Club Management mission at Maisonette 9 and Hercules"),
      (TB, "base-jumps", "BASE Jumps", "🪂", "Base_Jumping", "every BASE jump location and how to land on target"),
      (I4, "alderney", "Alderney", "🗺️", "Alderney", "Alderney, Liberty City’s western state – every neighborhood and landmark"),
      (I4, "algonquin", "Algonquin", "🗽", "Algonquin", "Algonquin, Liberty City’s Manhattan – every neighborhood and landmark"),
      (I4, "broker", "Broker", "🏘️", "Broker", "Broker, Liberty City’s Brooklyn – every neighborhood and landmark"),
      (I4, "dukes", "Dukes", "✈️", "Dukes", "Dukes, Liberty City’s Queens – every neighborhood and landmark"),
      (I4, "bohan", "Bohan", "🏙️", "Bohan", "Bohan, Liberty City’s Bronx – every neighborhood and landmark"),
      (V5, "blaine-county", "Blaine County", "🏜️", "Blaine_County", "Blaine County – Sandy Shores, Paleto Bay, Grapeseed and every town outside Los Santos"),
      (VC, "pcj-playground", "PCJ Playground", "🏍️", "PCJ_Playground", "the PCJ Playground challenge – where it is and how to beat it"),
      (VC, "trial-by-dirt", "Trial by Dirt", "🏁", "Trial_by_Dirt", "the Trial by Dirt challenge – where it is and how to beat it"),
      (VC, "test-track", "Test Track", "⏱️", "Test_Track", "the Test Track challenge – where it is and how to beat it"),
      (VC, "cone-crazy", "Cone Crazy", "🚧", "Cone_Crazy", "the Cone Crazy challenge – where it is and how to beat it"),
      (VC, "bloodring", "Bloodring", "💥", "Bloodring", "how to win Bloodring at the Hyman Memorial Stadium"),
      (VC, "hotring", "Hotring", "🏎️", "Hotring", "how to win Hotring at the Hyman Memorial Stadium"),
      (VC, "dirtring", "Dirtring", "🏍️", "Dirtring", "how to win Dirtring at the Hyman Memorial Stadium"),
      (G3, "diablo-destruction", "Diablo Destruction", "💀", "Diablo_Destruction", "the Diablo Destruction challenge – how to start and beat it"),
      (G3, "mafia-massacre", "Mafia Massacre", "🔫", "Mafia_Massacre", "the Mafia Massacre challenge – how to start and beat it"),
      (G3, "casino-calamity", "Casino Calamity", "🎰", "Casino_Calamity", "the Casino Calamity challenge – how to start and beat it"),
      (G3, "rumpo-rampage", "Rumpo Rampage", "🚐", "Rumpo_Rampage", "the Rumpo Rampage challenge – how to start and beat it"),
      (G3, "patriot-playground", "Patriot Playground", "🚙", "Patriot_Playground", "the Patriot Playground challenge – how to start and beat it"),
      (G3, "multistorey-mayhem", "Multistorey Mayhem", "🅿️", "Multistorey_Mayhem", "the Multistorey Mayhem challenge – how to start and beat it"),
      (G3, "gripped", "Gripped!", "🏁", "Gripped!", "the Gripped! challenge – how to start and beat it")]
acts(GC, "gc")

sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
for s in pages:
    loc = f"<loc>{BASE}{s}</loc>"
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(len(pages), "pages; sitemap", sm.count("<url>"), "urls")
