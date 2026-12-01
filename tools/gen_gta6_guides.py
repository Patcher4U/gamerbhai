"""GTA 6 guide pages from tools/gta6_guides.json: safe codes, gang hideouts, robberies, legendary animals.
  python -I tools/gen_gta6_guides.py gta6-site
Facts cross-checked with GTA Field Guide (credited on each page), written in our own words.
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "gta6-site"))
BASE = "https://gamerbhai.com/"; TODAY = "2026-12-01"
e = lambda s: html.escape(s, quote=True)
asrc = open(os.path.join(HERE, "gen_articles.py"), encoding="utf-8").read()
A = {}; exec(asrc[asrc.index("HEAD ="):asrc.index("def fmt")], A); HEAD, FOOT = A["HEAD"], A["FOOT"]
G = json.load(open(os.path.join(HERE, "gta6_guides.json"), encoding="utf-8"))
def slugify(s): return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", "").replace("’", ""))).strip("-")
def mlink(name):
    sl = f"gta-6-{slugify(name)}-mission"
    return f'<a href="{sl}">{e(name)}</a>' if os.path.exists(os.path.join(SITE, sl + ".html")) else e(name)
def sec(n, h, inner): return f'  <section class="reveal"><h2><span class="n">{n}</span>{h}</h2><div class="glass">{inner}</div></section>\n'
def tbl(head, rows): return '<div class="gtable"><table class="cheats cw"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>"
CRED = lambda url: f'  <p class="note">Facts cross-checked with <a href="{url}" target="_blank" rel="noopener nofollow">GTA Field Guide</a> and other player guides (last checked 23 November 2026). Where guides disagree it is marked. Unofficial fan guide, not affiliated with Rockstar Games.</p>\n'
MORE = '  <p class="note">More GTA 6: <a href="gta-6-safe-codes">safe codes</a> · <a href="gta-6-gang-hideouts">gang hideouts</a> · <a href="gta-6-robberies">robberies &amp; bank vaults</a> · <a href="gta-6-legendary-animals">legendary animals</a> · <a href="gta-6-how-to-get-2-million">$2 million guide</a> · <a href="gta-6-trophies">trophies</a> · <a href="walkthrough">all missions</a></p>\n'
pages = []
def write(slug, title, desc, kicker, h1, lead, body, faq=None):
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": h1, "item": BASE + slug}]},
          {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": TODAY, "dateModified": TODAY, "image": BASE + "img/og.jpg", "author": {"@type": "Organization", "name": "GamerBhai"}, "mainEntityOfPage": BASE + slug}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
        body += sec("❓", "FAQ", "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq))
    open(os.path.join(SITE, slug + ".html"), "w", encoding="utf-8").write(
        HEAD.format(lang="en", stitle=e(title), title=e(title), desc=e(desc), url=BASE + slug, ogtype="article", ld=json.dumps(ld, ensure_ascii=False), page="article")
        + f'<header class="wrap phero reveal">\n  <div class="kicker">{kicker}</div>\n  <h1><span class="g">{e(h1)}</span></h1>\n  <p class="lead">{lead}</p>\n</header>\n<main class="wrap article">\n'
        + body + '  <div class="ad reveal">Ad</div>\n</main>\n' + FOOT)
    pages.append(slug); print(slug)

# ---------- safe codes
sc = G["safe_codes"]
story = [r for r in sc if "(" not in r[2] and r[2] != "Open world" and r[2] not in ("Leonida Carrier Warehouse", "Cigar Import Front", "Chatfield Storage & Logistics")]
hide = [r for r in sc if r not in story and r[2] != "Open world"]
world = [r for r in sc if r[2] == "Open world"]
row = lambda r, link: [f'<span class="code">{e(r[0])}</span>', e(r[1]), mlink(r[2]) if link else e(r[2]), e(r[3])]
body = '  <div class="warnbox">🔐 Tip: a sticky bomb opens any code safe if you don\'t know the code, and small safes need no code at all. Codes marked "disputed" differ between guides – try both.</div>\n'
body += sec("01", f"Mission and side-job codes ({len(story)})", tbl(["Code", "What it opens", "Mission", "Note"], [row(r, True) for r in story]))
body += sec("02", f"Gang hideout safe codes ({len(hide)})", tbl(["Code", "Where", "Hideout", "Note"], [row(r, False) for r in hide]) + '<p>Full hideout list with loot: <a href="gta-6-gang-hideouts">GTA 6 gang hideouts</a>.</p>')
body += sec("03", f"Open-world secrets ({len(world)})", tbl(["Code", "Where", "Type", "Note"], [row(r, False) for r in world]))
body += MORE + CRED("https://gtafieldguide.com/guides/safe-codes/")
write("gta-6-safe-codes", f"All {len(sc)} GTA 6 Safe Codes, Keypad Codes & Passwords", f"Every GTA 6 safe, keypad and door code ({len(sc)}): mission codes like 0420 and 7700, all gang hideout safes and secret open-world codes – with where each one is.",
      "GTA 6 · SAFE CODES", "GTA 6 Safe Codes", f"🔐 {len(sc)} safe, keypad and password codes – missions, gang hideouts and hidden secrets.", body,
      [("Do I need safe codes in GTA 6?", "No. A sticky bomb opens any code safe, and small safes have no code – but codes are quieter and keep your Professional rating."),
       ("Where do I find safe codes in GTA 6?", "Most are hinted nearby: notes, emails, wall maps, job cards or licence plates. This page lists every known code."),
       ("What is the Kingpin Bowling safe code?", "0300 (one guide prints 0330).")])

# ---------- gang hideouts
hd = G["hideouts"]; gangs = list(dict.fromkeys(h[1] for h in hd))
body = sec("★", "How illegal operations work", "<p>Gang hideouts – the game calls them <b>Illegal Operations</b> – show up as a yellow icon when you enter their area, or in the map's Robberies menu. Each one has <b>key valuables</b>: a unique weapon, a luxury watch, a safe or a custom vehicle. Take the last of them and the operation counts as cleared, so you don't have to grab everything in one visit.</p><p>Cash and safe money are yours straight away. Drugs, jewelry and marked bills go in your duffel bag and must be sold to a fence – <b>Tyrone</b> pays best for narcotics from Chapter 3, <b>Yasmani</b> for jewelry and marked bills. Vehicles can be sold at a Pay 'n' Spray or to Randy, or registered to you. Cleared sites turn grey and refill after a while (guides disagree on how long).</p>")
for i, g in enumerate(gangs, 1):
    rows = [[f"<b>{e(h[0])}</b>", e(h[2] or "–"), e(h[3]), e(h[4] or "")] for h in hd if h[1] == g]
    body += sec(f"{i:02d}", f"{e(g)} ({len(rows)})", tbl(["Hideout", "Where", "Key loot", "Tip"], rows))
body += '  <p class="note">The Ultimate Edition adds one more site (Illegal Goods Store, Southside). A few minor fronts have no confirmed details yet and are left out.</p>\n' + MORE + CRED("https://gtafieldguide.com/guides/gang-hideouts/")
write("gta-6-gang-hideouts", "GTA 6 Gang Hideouts: All Illegal Operations, Loot & Safe Codes", "Every GTA 6 gang hideout (Illegal Operation) by gang – Kingfishers, Kolt, M7, Final Chapter, San4San, Guardia Brothers and more – with unique weapons, watches, cars and safe codes.",
      "GTA 6 · GANG HIDEOUTS", "GTA 6 Gang Hideouts", f"🏚️ {len(hd)} illegal operations to rob, gang by gang, with the loot and safe codes.", body,
      [("How many gang hideouts are in GTA 6?", "Player guides count 39 Illegal Operations, plus one extra site in the Ultimate Edition."),
       ("Do gang hideouts respawn in GTA 6?", "Yes, cleared sites refill after some time, but guides disagree on exactly how long."),
       ("Who buys drugs from hideouts?", "Fences buy them – Tyrone pays the most for narcotics from Chapter 3.")])

# ---------- robberies
body = sec("01", "Every kind of robbery", tbl(["Type", "Unlocks", "Payout", "Tip"], [[f"<b>{e(a)}</b>", e(b), e(c), e(d)] for a, b, c, d in G["robbery_types"]]))
body += sec("02", "The 8 big bank vaults", "<p>Finish the optional mission <b>\"That's Where The Money Is...\"</b> at the end of Chapter 4 to open eight large bank vaults worth <b>$65,000–$205,000</b> each. The two best are Lombank branches – one in Downtown Vice City and one in Ocean Beach – at about $135,000–$205,000. The trick: follow a security van to the bank and slip in behind the guard before the vault locks.</p><p>Chaining these vaults is the fastest way to the <a href=\"gta-6-how-to-get-2-million\">$2 million Family Savings goal</a>.</p>")
body += sec("03", "Robbery equipment", tbl(["Item", "What it does", "How to get it"], [[f"<b>{e(a)}</b>", e(b), e(c)] for a, b, c in G["equipment"]]))
body += sec("04", "Selling the loot", "<p>Pocket cash is yours. Jewelry and marked bills sell best to <b>Yasmani</b>; narcotics to <b>Tyrone</b>. Marked bills carry dye packs until you have the Dye Pack Jammer.</p><p>Wear a mask, kill alarms and cameras first and avoid shooting civilians if you want to keep a Professional <a href=\"gta-6-criminal-profile-explained\">Criminal Profile</a>. Robbing stores with your partner also counts toward trophies – see <a href=\"gta-6-trophies\">all GTA 6 trophies</a>.</p>")
body += MORE + CRED("https://gtafieldguide.com/guides/robberies/")
write("gta-6-robberies", "GTA 6 Robberies: Bank Vaults, Jewelry Stores, Payouts & Gear", "Every GTA 6 robbery type – stores, pawn shops, jewelry, payday loans, small banks, the 8 big bank vaults ($65k–$205k), ATMs and armored trucks – with unlocks, payouts and gear.",
      "GTA 6 · ROBBERIES", "GTA 6 Robberies", "💰 Every robbery in GTA 6, what it pays and the gear you need.", body,
      [("What is the best robbery in GTA 6?", "The big bank vaults from late Chapter 4, worth up to about $205,000 each."),
       ("How do I unlock bank robberies in GTA 6?", "Small banks open after Credit Check in Chapter 3; the big vaults after \"That's Where The Money Is...\" at the end of Chapter 4."),
       ("How do I open a safe without the code?", "Use a sticky bomb – it opens any code safe, but it's loud.")])

# ---------- legendary animals
an = G["animals"]
body = sec("★", "How the legendary hunt works", "<p>Legendary animals open in <b>Chapter 2</b> after Bret Vogel's hunting tutorial. Bret texts a clue for each animal, and it <b>only appears after its clue arrives</b>, so going early finds nothing. Hunt it, and Bret pays by kill quality – a <b>Pristine</b> kill pays the most, so use the right rifle and aim for clean shots. Two extra animals (Karkinos and the Gang Panther) have no clue: find them yourself and send Bret a photo.</p><p>Separately, the <b>wildlife log</b> fills as you study animals up close, through binoculars or by fishing – 100 of its entries count toward 100% completion.</p>")
body += sec("01", f"The {len(an)} paying legendary animals", tbl(["Animal", "Where", "How", "Payout"], [[f"<b>{e(a)}</b>", e(b), e(c), e(d)] for a, b, c, d in an]))
body += sec("02", "Other rare and unique animals", "<ul>" + "".join(f"<li><b>{e(a)}</b> – {e(b)}</li>" for a, b in G["rare"]) + "</ul><p>These count for the wildlife log and Easter-egg hunters but have no confirmed payout.</p>")
body += MORE + CRED("https://gtafieldguide.com/guides/legendary-animals/")
write("gta-6-legendary-animals", "GTA 6 Legendary Animals: All Locations & Payouts", "All GTA 6 legendary animals for Bret's hunt – crocodile, golf course alligator, white fox, panther, Karkinos and more – with locations, best rifle and payouts up to $28,250.",
      "GTA 6 · HUNTING", "GTA 6 Legendary Animals", f"🐊 {len(an)} legendary animals, where to find them and what Bret pays.", body,
      [("When do legendary animals unlock in GTA 6?", "In Chapter 2, after Bret Vogel's hunting tutorial. Each animal appears only after Bret texts its clue."),
       ("Which legendary animal pays the most?", "The Crocodile, at about $16,250–$28,250 depending on kill quality.")])


# ---------- batch 2: collectibles, unique weapons, WAiNK curiosities, relationship
G2 = json.load(open(os.path.join(HERE, "gta6_guides2.json"), encoding="utf-8"))
MORE2 = MORE.replace('<a href="walkthrough">all missions</a>', '<a href="gta-6-collectibles">collectibles</a> · <a href="gta-6-unique-weapons">unique weapons</a> · <a href="gta-6-waink-curiosities">WAiNK curiosities</a> · <a href="gta-6-relationship">relationship</a> · <a href="walkthrough">all missions</a>')
co = G2["collectibles"]
body = '  <div class="warnbox">✅ You don’t need every collectible for 100% – most sets only need a share (for example 100 of 125 flamingos). The last column shows what counts.</div>\n'
body += sec("01", f"All {len(co)} collectible sets", tbl(["Set", "How many", "Where", "Reward", "Needed for 100%"], [[f"<b>{e(a)}</b>", e(b), e(c), e(d), e(f)] for a, b, c, d, f in co]))
body += sec("02", "Don’t miss these", '<p>Some magazines vanish once you leave Jason’s house, the Starlet Motel or the Bayside apartment, and the meditation spot at Jason’s house only exists in Chapter 1 – check the <a href="gta-6-missables">missables guide</a>. Collectible cards hidden in safes need the code (see <a href="gta-6-safe-codes">all safe codes</a>) or a sticky bomb.</p><p>Outside Collections, 100% also needs 200 of 277 vehicles, 50 of 66 weapons and 100 animals studied. Scanning sets with WAiNK: <a href="gta-6-waink-curiosities">all 35 curiosities</a>.</p>')
body += MORE2 + CRED("https://gtafieldguide.com/guides/collectibles/").replace("(last checked 23 November 2026)", "(last checked 23 November 2026; counts as reported by player guides)")
write("gta-6-collectibles", "GTA 6 Collectibles: Every Set, How Many & What Counts for 100%", "All GTA 6 collectibles: 480 cards, 125 cocaine flamingos, WAiNK scans, magazines, meditation spots, Kenton’s treasures and more – how many, where, rewards and what’s needed for 100%.",
      "GTA 6 · COLLECTIBLES", "GTA 6 Collectibles", f"📦 {len(co)} collectible sets, their rewards and how many you need for 100%.", body,
      [("How many collectibles are in GTA 6?", "Player guides list 17 sets, from 480 collectible cards and 125 cocaine flamingos to small sets like 4 Peewees billboards."),
       ("Do you need all collectibles for 100% in GTA 6?", "No. Most sets only need part – for example 15 of 18 card sets, 100 of 125 flamingos and 100 WAiNK scans.")])

W = G2["weapons"]; n = sum(len(v) for v in W.values())
body = '  <div class="warnbox">🔫 Unique weapons are named variants with their own look or stats. Free ones are hidden around Leonida; others are sold in specific gun shops or looted from gang hideouts.</div>\n'
for i, (grp, rows) in enumerate(W.items(), 1):
    body += sec(f"{i:02d}", f"{e(grp)} ({len(rows)})", tbl(["Weapon", "Where / how"], [[f"<b>{e(a)}</b>", e(b)] for a, b in rows]))
body += sec(f"{len(W) + 1:02d}", "Gang hideout weapons (about 30 more)", '<p>Almost every gang hideout has its own unique gun – for example the Kingfishers Laird 350, Gutterball Moreland 850 or Guardia Brothers FRA. See them all, with safe codes, on <a href="gta-6-gang-hideouts">GTA 6 gang hideouts</a>.</p>')
body += MORE2 + CRED("https://gtafieldguide.com/guides/unique-weapons/")
write("gta-6-unique-weapons", "GTA 6 Unique Weapons: All Locations (Free, Shops & Secrets)", "Every GTA 6 unique weapon variant: free hidden pickups like the Couch Potato Mustang, gun shop variants with prices, mission rewards and secret guns like the IAA SMS-01 – with where to find each.",
      "GTA 6 · UNIQUE WEAPONS", "GTA 6 Unique Weapons", f"🔫 {n}+ named weapon variants and exactly where to get them.", body,
      [("How many unique weapons are in GTA 6?", "Player guides count about 100 unique variants: free pickups, gun shop variants, gang hideout guns, mission rewards and secrets."),
       ("Where is the Couch Potato Mustang in GTA 6?", "On a couch hanging from a tree in Port Gellhorn – shoot the ropes to bring it down.")])

cu = G2["curiosities"]; regs = list(dict.fromkeys(c[0] for c in cu))
body = sec("★", "How WAiNK scanning works", '<p>WAiNK is the phone app you use to scan places. Curiosities are the odd ones – creature carcasses, wrecks, buried rocket parts, strange houses. Get close until a notice appears in the bottom-right corner, take out your phone (D-pad Up), aim at the object and <b>hold R1 / RB</b> until the scan finishes. A few only scan from one spot, noted below.</p><p>Each scan counts toward the <b>100 WAiNK scans</b> needed for 100% (out of 108 – landmarks, sculptures, billboards and No Flusher tags count too). Three curiosities hide a free unique weapon nearby: the Derelict Spy Vessel, Dino Golf and Selkie Hole – see <a href="gta-6-unique-weapons">unique weapons</a>.</p>')
for i, r in enumerate(regs, 1):
    rows = [[f"<b>{e(b)}</b>", e(c)] for a, b, c in cu if a == r]
    body += sec(f"{i:02d}", f"{e(r)} ({len(rows)})", tbl(["Curiosity", "Where"], rows))
body += MORE2 + CRED("https://gtafieldguide.com/guides/waink-curiosities/")
write("gta-6-waink-curiosities", f"All {len(cu)} GTA 6 WAiNK Curiosities: Locations by Region", f"Every GTA 6 WAiNK curiosity ({len(cu)}) by region – carcasses, the Desert Island Piano, C0-B8 rocket parts, Selkie Hole and more – with where to scan each one.",
      "GTA 6 · WAiNK", "GTA 6 WAiNK Curiosities", f"📱 {len(cu)} curiosities to scan, region by region.", body,
      [("What are WAiNK curiosities in GTA 6?", "Odd sights you scan with the WAiNK phone app, like carcasses, wrecks and rocket debris. They count toward the 100 scans needed for 100%."),
       ("How do you scan with WAiNK?", "Get close, take out the phone, aim at the object and hold R1 / RB until the scan completes.")])

rl = G2["relationship"]
body = sec("01", "The 4 relationship levels", tbl(["Level", "What it means"], [[f"<b>{e(a)}</b>", e(b)] for a, b in rl["levels"]]))
body += sec("02", "How to raise your relationship", "<ul>" + "".join(f"<li>{e(x)}</li>" for x in rl["raises"]) + "</ul>")
body += sec("03", "What lowers it", "<ul>" + "".join(f"<li>{e(x)}</li>" for x in rl["lowers"]) + "</ul><p>Guides disagree on whether flirting with others in clubs or a very bad Criminal Profile also hurts it.</p>")
body += sec("04", "Romance and the ending", '<p>Jason and Lucia can only be with each other – there’s no cheating or dating anyone else, and the relationship can’t end in a break-up. Intimate cutscenes start at level 3 and have a cooldown of a couple of real hours.</p><p>It matters for the story: reaching <b>Hot Together</b>, together with money in <a href="gta-6-how-to-get-2-million">Family Savings</a> and a clean <a href="gta-6-criminal-profile-explained">Criminal Profile</a>, is needed for the best outcome. Spoiler-free details: <a href="gta-6-how-many-endings">how many endings GTA 6 has</a>.</p>')
body += MORE2 + CRED("https://gtafieldguide.com/guides/relationship/")
write("gta-6-relationship", "GTA 6 Relationship Guide: All 4 Levels & How to Raise Them", "How the Jason and Lucia relationship works in GTA 6: the 4 levels from Running on Empty to Hot Together, what raises and lowers it, romance rules and why it matters for the ending.",
      "GTA 6 · RELATIONSHIP", "GTA 6 Relationship", "❤️ Keep Jason and Lucia close – the 4 levels and how to climb them.", body,
      [("How do you raise the relationship in GTA 6?", "Answer calls and texts, spend time together, share food, go on dates, do jobs as a pair and pay into Family Savings."),
       ("Does the relationship affect the ending in GTA 6?", "Yes. Reaching the top level, Hot Together, is one of the requirements for the best outcome."),
       ("Can Jason or Lucia date someone else?", "No. They can only be with each other, and the relationship can’t end in a break-up.")])


# ---------- batch 3: player FAQ and hidden secrets
G3 = json.load(open(os.path.join(HERE, "gta6_guides3.json"), encoding="utf-8"))
MORE3 = MORE2.replace('<a href="walkthrough">all missions</a>', '<a href="gta-6-questions-answered">45 player questions</a> · <a href="gta-6-secrets">secrets &amp; hidden encounters</a> · <a href="walkthrough">all missions</a>')
FAQ = G3["faq"]; allq = [qa for v in FAQ.values() for qa in v]
LINKS = {"money guide": '<a href="guides#money">money guide</a>', "Family Savings": '<a href="gta-6-how-to-get-2-million">Family Savings</a>', "Criminal Profile": '<a href="gta-6-criminal-profile-explained">Criminal Profile</a>', "cheat": '<a href="gta-6-cheats-kaise-lagaye">cheat</a>'}
def linkify(t):
    t = e(t)
    for k, v in LINKS.items(): t = t.replace(k, v, 1)
    return t
body = '  <div class="warnbox">❓ Quick answers to the questions GTA 6 players ask most. Tap a section, or use your browser\'s find (Ctrl+F).</div>\n'
for i, (grp, qs) in enumerate(FAQ.items(), 1):
    body += sec(f"{i:02d}", f"{e(grp)} ({len(qs)})", "".join(f"<h3>{e(q)}</h3><p>{linkify(a)}</p>" for q, a in qs))
body += MORE3 + CRED("https://gtafieldguide.com/handbook/questions/")
ld_faq = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in allq]}]
title = f"GTA 6 Questions Answered: {len(allq)} Things Players Ask (Saves, Cars, Money)"
desc = "Quick GTA 6 answers: how to save, switch characters, register cars, fast travel, lose the cops, find the tank, rob banks, unlock cheats, play online or on PC – and more."
ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": "GTA 6 questions", "item": BASE + "gta-6-questions-answered"}]}] + ld_faq
open(os.path.join(SITE, "gta-6-questions-answered.html"), "w", encoding="utf-8").write(
    HEAD.format(lang="en", stitle=e(title), title=e(title), desc=e(desc), url=BASE + "gta-6-questions-answered", ogtype="article", ld=json.dumps(ld, ensure_ascii=False), page="article")
    + f'<header class="wrap phero reveal">\n  <div class="kicker">GTA 6 · QUESTIONS</div>\n  <h1><span class="g">GTA 6 Questions Answered</span></h1>\n  <p class="lead">❓ {len(allq)} quick answers to what players ask most.</p>\n</header>\n<main class="wrap article">\n'
    + body + '  <div class="ad reveal">Ad</div>\n</main>\n' + FOOT)
pages.append("gta-6-questions-answered"); print("gta-6-questions-answered", len(allq))

SE = G3["secrets"]; cats = list(dict.fromkeys(s[0] for s in SE))
body = '  <div class="warnbox">🕵️ Light spoilers: these are optional secrets, not story twists. "Single report" means only one player has documented it so far.</div>\n'
for i, c in enumerate(cats, 1):
    rows = [[f"<b>{e(n)}</b>", e(w), e(d), "✅" if cf == "Confirmed" else ("❔" if cf == "Unsolved" else "🟡 single report")] for cc, n, w, d, cf in SE if cc == c]
    body += sec(f"{i:02d}", f"{e(c)} ({len(rows)})", tbl(["Secret", "Where", "What happens", "Status"], rows))
body += '  <p class="note">Older Easter-egg round-up: <a href="gta-6-easter-eggs">GTA 6 Easter eggs</a> · movie nods: <a href="gta-6-movie-tv-references">movie and TV references</a>.</p>\n'
body += MORE3 + CRED("https://gtafieldguide.com/discoveries/")
write("gta-6-secrets", f"GTA 6 Secrets: {len(SE)} Hidden Encounters, Easter Eggs & Mysteries", "GTA 6 secrets and hidden encounters: UFO abduction, the giant crab, the Scarface motel, a tank in the President's bunker, ghost ships, Arthur Morgan's hat and unsolved mysteries – with locations.",
      "GTA 6 · SECRETS", "GTA 6 Secrets", f"🕵️ {len(SE)} hidden encounters, Easter eggs, secret loot and mysteries – and where to find them.", body,
      [("What are the best secrets in GTA 6?", "Players love the UFO abduction near Port Gellhorn, the giant crab in Gullet Marsh, the Scarface-style motel scene and the President's bunker with a tank."),
       ("Is there a UFO in GTA 6?", "Yes – check an abandoned car with flashing lights on a back road near Port Gellhorn at night to trigger an abduction.")])

sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
for s in pages:
    loc = f"<loc>{BASE}{s}</loc>"
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(len(pages), "pages; sitemap", sm.count("<url>"))
