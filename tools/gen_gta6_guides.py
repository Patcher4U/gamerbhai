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
body = sec("★", "How the legendary hunt works", "<p>Legendary animals open in <b>Chapter 2</b> after Bret Vogel's hunting tutorial. Bret texts a clue for each animal, and it <b>only appears after its clue arrives</b>, so going early finds nothing. Hunt it, and Bret pays by kill quality – a <b>Pristine</b> kill pays the most, so use the right rifle and aim for clean shots (<a href=\"gta-6-hunting-guide-rifles-prices\">hunting guide</a>). Two extra animals (Karkinos and the Gang Panther) have no clue: find them yourself and send Bret a photo.</p><p>Separately, the <b>wildlife log</b> fills as you study animals up close, through binoculars or by fishing – 100 of its entries count toward 100% completion.</p>")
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
body += sec("02", "Don’t miss these", '<p>Some magazines vanish once you leave Jason’s house, the Starlet Motel or the Bayside apartment, and the meditation spot at Jason’s house only exists in Chapter 1 – check the <a href="gta-6-missables">missables guide</a>. Collectible cards hidden in safes need the code (see <a href="gta-6-safe-codes">all safe codes</a>) or a sticky bomb.</p><p>Outside Collections, 100% also needs 200 of 277 vehicles, 50 of 66 weapons and 100 animals studied. See the <a href="gta-6-100-percent-completion-checklist">full 100% checklist</a>. Scanning sets with WAiNK: <a href="gta-6-waink-curiosities">all 35 curiosities</a>.</p>')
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
MORE3 = MORE2.replace('<a href="walkthrough">all missions</a>', '<a href="gta-6-questions-answered">44 player questions</a> · <a href="gta-6-secrets">secrets &amp; hidden encounters</a> · <a href="gta-6-wanted-level">wanted level</a> · <a href="gta-6-side-missions">side missions</a> · <a href="walkthrough">all missions</a>')
FAQ = G3["faq"]; allq = [qa for v in FAQ.values() for qa in v]
LINKS = {"search area": '<a href="gta-6-wanted-level">search area</a>', "money guide": '<a href="guides#money">money guide</a>', "Family Savings": '<a href="gta-6-how-to-get-2-million">Family Savings</a>', "Criminal Profile": '<a href="gta-6-criminal-profile-explained">Criminal Profile</a>', "cheat": '<a href="gta-6-cheats-kaise-lagaye">cheat</a>'}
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
write("gta-6-secrets", f"GTA 6 Secrets: {len(SE)} Hidden Encounters, Easter Eggs & Mysteries", "GTA 6 secrets and hidden encounters: UFO abduction, the giant crab, the Scarface motel, a tank in the President's bunker, a Niko Bellic cameo, Freddie Gibbs' bunker, Arthur Morgan's hat and unsolved mysteries – with locations.",
      "GTA 6 · SECRETS", "GTA 6 Secrets", f"🕵️ {len(SE)} hidden encounters, Easter eggs, secret loot and mysteries – and where to find them.", body,
      [("What are the best secrets in GTA 6?", "Players love the UFO abduction near Port Gellhorn, the giant crab in Gullet Marsh, the Scarface-style motel scene and the President's bunker with a tank."),
       ("Is there a UFO in GTA 6?", "Yes – check an abandoned car with flashing lights on a back road near Port Gellhorn at night to trigger an abduction."),
       ("Is Niko Bellic in GTA 6?", "Yes, briefly – a very familiar GTA IV voice appears in the Chapter 5 mission Taking Liberties, credited under a generic name.")])

# ---------- batch 4: wanted level & heat
STARS = [["1", "Hitting someone, shooting in public, aiming at a cop, trespassing, taking an untracked car", "1–3 police cars; officers use tasers unless you pull a gun"],
         ["2", "Resisting at one star, hitting an officer, killing a civilian, blowing up a gas station, a stolen car's advanced tracker", "More and angrier officers; tasers if you're unarmed, guns if you keep fighting"],
         ["3", "Killing a cop, an explosion that kills several people, long car chases, a run of robberies", "Rifles, body armor, ramming cars, roadblocks, a spotter helicopter, police dogs if you run on foot"],
         ["4", "Killing several cops, robbing a big bank vault, stealing a plane from the airport", "SWAT in armored trucks, helicopters that shoot; fighter jets if you took a plane"],
         ["5", "A long killing spree or blowing up lots of vehicles", "Several helicopters and armored cars, many roadblocks, shots at your tyres – the last level you can still escape"],
         ["6", "Keeping a violent rampage going after five stars", "Police and army across the whole map – it only ends when you're Busted, Wasted or reload"]]
COLORS = [["Hollow white", "Crime reported, but they don't know it was you – holster and walk away"],
          ["Grey (or flashing)", "They have your description but can't see you – run, hide, change your look"],
          ["Solid white", "They can see you; the search circle follows you. Pay 'n' Spray won't let you in"],
          ["Flashing", "You're outside the search circle unseen – almost clear"],
          ["Solid red", "You escaped, but this area is still hot and you still match the description"],
          ["Hollow red", "Area still on alert, but you no longer match – a new crime brings the stars straight back"]]
ICONS = [["Face", "Put on or take off a hat, glasses or mask, or get a new haircut"],
         ["Outfit (hanger)", "Change clothes – spare outfit from your car trunk, a clothing store, or steal one while wanted"],
         ["Vehicle", "Respray at Pay 'n' Spray or switch cars without being seen"],
         ["Visible weapon", "Holster the pistol (L1); drop long guns or put them in the trunk"],
         ["Partner", "Split up: hold D-pad Right and press Triangle / Y"],
         ["CCTV", "Find the recorder and destroy the footage before leaving"],
         ["Cloud CCTV", "Can't be destroyed – clear the other icons and get out fast (common on bank jobs)"]]
ESC = ["<b>Leave before they arrive.</b> At one star with grey or hollow stars you can often just walk out of the circle before a car shows up.",
       "<b>Break line of sight.</b> Sharp turns, back roads, off-road or on foot – straight roads let them set roadblocks.",
       "<b>Exit the search circle.</b> Head for the side of the compass bar that isn't red; once out unseen, the stars flash and clear.",
       "<b>Hide.</b> In a parked car hold Circle / B to duck. Bushes, woods, ladders and open doors all break contact.",
       "<b>Clear the heat icons</b> (look, outfit, car, gun, partner) so you can walk past cops in a hot area.",
       "<b>Shoot tyres, not officers.</b> Killing cops raises the stars; shooting at the helicopter a few times makes it back off.",
       "<b>Use the police scanner</b> (from an early Chapter 1 mission) – when dispatch says the helicopter is refuelling, hide right then.",
       "<b>Don't hide from dogs.</b> K9 units track you at three stars on foot – keep moving.",
       "<b>Fast bike + train tracks</b> at four stars and up: few police cars follow along the wilderness tracks (one guide's tip).",
       "<b>Focus (L3 + R3)</b> shows where officers are – they aren't on the minimap.",
       "<b>Wait it out.</b> Heat in a red-tinted district fades if you stay away from it."]
BUST = [["Cash in your pocket", "Lost (most guides say all of it)"], ["BuckMe bank account", "A small fee"], ["Weapons you don't own", "Lost"],
        ["Weapons you own", "Kept – collect from your car trunk or an Ammu-Nation locker"], ["Stash bags you carried", "Usually lost"], ["Your car", "Impounded at the nearest lockup – break in to get it back"]]
body = '  <div class="warnbox">🚨 Quick version: break line of sight, leave the red search circle, then change your look, outfit and car. Six stars can\'t be escaped at all.</div>\n'
body += sec("01", "What each star brings", '<p>Stars come from what gets <b>reported</b> – a cop sees it, a witness calls, or an alarm trips. Walk up to a witness and press Square / X to knock the phone away before they finish the call.</p>' + tbl(["Stars", "How you get there", "What comes after you"], [[f"<b>{'⭐' * int(a)}</b>", e(b), e(c)] for a, b, c in STARS]))
body += sec("02", "What the star colours mean", tbl(["Stars look", "Meaning"], [[f"<b>{e(a)}</b>", e(b)] for a, b in COLORS]))
body += sec("03", "The red heat icons (and how to clear each)", '<p>The round red icons under your stars are the clues the police have. Clear one and it counts at once. On the map, a blue circle means they haven\'t linked you yet; red means they have.</p>' + tbl(["Icon", "How to clear it"], [[f"<b>{e(a)}</b>", e(b)] for a, b in ICONS]))
body += sec("04", "Car heat, trackers and Pay 'n' Spray", '<p>A respray at <b>Pay \'n\' Spray</b> clears vehicle heat (paid from BuckMe), but only once the cops have lost sight of you. Find shops in the Index → Vehicles tab. Getting out of the car also drops the red car icon – just don\'t get back in while the area is hot.</p><p>Expensive cars carry <b>trackers</b> (icon above the minimap): a <b>yellow</b> one reports you if you stop for a few seconds; a <b>red</b> one if you drive slowly for about five seconds. Pay \'n\' Spray refuses red-tracker cars until you finish Randy\'s vehicle contracts. More on cars: <a href="gta-6-vehicles">GTA 6 vehicles</a>.</p>')
body += sec("05", "Masks and quick disguises", '<p>Wear a <b>mask</b> before the crime and take it off once out of sight. Gun stores (every Ammu-Nation, and Chuck\'s Tackle &amp; Shot in Key Lento from the start) sell them. Each character can keep up to <b>five outfits in the car trunk</b> – add them at any wardrobe and swap through the loadout (hold L1, then R1). Blood or an exploded dye pack makes you easier to spot – shower at a safehouse.</p>')
body += sec("06", "Every way to lose the cops", "<ol>" + "".join(f"<li>{x}</li>" for x in ESC) + "</ol>")
body += sec("07", "Busted: what you lose", tbl(["Item", "What happens"], [[f"<b>{e(a)}</b>", e(b)] for a, b in BUST]) + '<p>You restart at the last safehouse you visited. To surrender, walk to the police with your gun holstered and press R1 (not possible with a Psycho or Irredeemable <a href="gta-6-criminal-profile-explained">Criminal Profile</a>). Bank your cash at an ATM before risky jobs – see the <a href="gta-6-how-to-get-2-million">money guide</a>.</p>')
body += sec("08", "Six stars, cheats and the patch", '<p>Six stars take a long rampage – roughly ten minutes to reach five, then another 10–15 minutes of survival. Breaking into Vice City Airport or Mike Zero Air Station gives four or five stars instantly. Once you have six, the whole map is wanted and the military joins in; there is no escape.</p><p>Wanted <a href="gta-6-cheats-kaise-lagaye">cheats</a>: <b>Raise Wanted Level</b> (lose a 3-star wanted level 50 times; caps at five stars), <b>Raise Heat Level</b> (25 times) and the <b>Migraine filter</b> (survive 6 minutes at six stars). There is no cheat to lower stars, and cheats disable saving and <a href="gta-6-trophies">trophies</a>. Losing four stars with your partner earns the <b>Hot Together</b> trophy – easiest on the Chapter 4 bank vault jobs.</p><p>Stars stuck and won\'t clear? Patch <b>01.002.002</b> (23 November 2026) fixed that bug – update the game.</p>')
body += MORE3 + CRED("https://gtafieldguide.com/guides/wanted-level/")
write("gta-6-wanted-level", "GTA 6 Wanted Level: All 6 Stars, Heat Icons & How to Lose the Cops", "GTA 6 wanted level explained: what each of the 6 stars brings, star colours, the red heat icons and how to clear them, Pay 'n' Spray, trackers, what Busted costs and six-star tips.",
      "GTA 6 · WANTED LEVEL", "GTA 6 Wanted Level & Heat", "🚨 Six stars, red heat icons and every way to shake the cops.", body,
      [("How many wanted stars are in GTA 6?", "Six. One star means a few police cars with tasers; six brings police and the military across the whole map and can't be escaped."),
       ("How do you lose the cops in GTA 6?", "Break line of sight, get out of the red search circle and hide until the stars flash and clear. Changing your look, outfit and car, holstering your gun and splitting up from your partner clears the heat icons."),
       ("What are the red icons under the stars in GTA 6?", "Heat icons – what the police know: your face, outfit, vehicle, a visible weapon, your partner or camera footage. Clear each one to stop being recognised."),
       ("What do you lose when Busted in GTA 6?", "Your pocket cash, a small BuckMe fee, weapons you don't own and usually any stash bags you carried. Owned weapons can be recovered."),
       ("Does Pay 'n' Spray remove your wanted level in GTA 6?", "It clears the car's heat so the cops stop recognising it, but you can't drive in while they can still see you.")])

# ---------- batch 5: phone apps and map icons
APPS = [["Reminders", "Missed calls and notifications in one list", "Check it after a break to catch prompts you skipped"],
        ["Contacts", "People and services you can call", "Call Paradise Taxi for a cab once you have the number – keep cash for the fare"],
        ["WhatUp", "Text threads with your contacts", "Re-read old messages or check in with your partner"],
        ["WAiNK", "Scanner for cars (details, condition, tracker) and curiosities", "Hold D-pad Up for the shortcut, aim and hold R1 / RB"],
        ["BuckMe", "Bank balance, transfers and history (unlocks during the story)", "Use ATM Finder to route to a cash machine. Family Savings transfers can't be undone"],
        ["RydeMe", "Rideshare paid from your bank account", "Pick a destination on a road and request a pickup; L2 / LT on the driver gives trip options"],
        ["Fitness", "Workout log and recovery", "Shows when your current workout has maxed out and you need to rest"],
        ["News", "Local Leonida news stories", "Browse what's happening around the map"],
        ["Snapmatic", "Social feed of posts from Leonida", "Scroll between trips"],
        ["Camera", "Phone camera for photo objectives and <a href="gta-6-photo-mode-selfies-where-saved">selfies</a>", "Frame the subject and follow the capture prompt"],
        ["Gallery", "Photos you take or receive", "Story texts can drop pictures here too"],
        ["Scooter Bros", "Delivers your registered cars and bikes (later unlock)", "Pick a vehicle and pay the fee; your previous one goes back to storage"],
        ["Vice City Real Estate", "Garage listings for more vehicle storage", "Check prices before buying a garage"],
        ["Key Cloner", "Story-unlocked tool for the car-entry minigame", "Use it at a compatible car and follow the pink timing marker"],
        ["Police scanner", "Plays police dispatch chatter automatically", "Listen during chases – it tells you when the helicopter leaves"],
        ["Weather", "Forecast for Leonida", "Check before long boat trips or fishing"],
        ["Settings", "Ringtone and wallpaper", "Game-wide options are in the pause menu"]]
body = '  <div class="warnbox">📱 Press <b>D-pad Up</b> to take out the phone. More apps appear as the story goes on.</div>\n'
body += sec("01", f"All {len(APPS)} phone apps", tbl(["App", "What it does", "Tip"], [[f"<b>{e(a)}</b>", e(b), e(c)] for a, b, c in APPS]))
body += sec("02", "Most useful apps", '<p><b>WAiNK</b> is needed for 100% (100 scans – see <a href="gta-6-waink-curiosities">WAiNK curiosities</a>). <b>BuckMe</b> keeps your money safe from being Busted – details in the <a href="gta-6-wanted-level">wanted level guide</a> and the <a href="gta-6-how-to-get-2-million">$2 million guide</a> · <a href="gta-6-buckme-limit-pending-frozen-account">limits, pending and frozen money</a>. The <b>police scanner</b> warns you when the helicopter goes to refuel, the best moment to hide.</p>')
body += MORE3 + CRED("https://gtafieldguide.com/handbook/phone-apps/")
write("gta-6-phone-apps", f"GTA 6 Phone Apps: All {len(APPS)} Apps and What They Do", "Every GTA 6 phone app explained: WAiNK scanner, BuckMe bank, RydeMe, Scooter Bros, Key Cloner, police scanner, Snapmatic and more – with tips for each.",
      "GTA 6 · PHONE", "GTA 6 Phone Apps", f"📱 {len(APPS)} apps on Jason and Lucia's phone and how to use them.", body,
      [("How do you use the phone in GTA 6?", "Press D-pad Up to take it out. Apps like BuckMe, RydeMe and Scooter Bros unlock as the story goes on."),
       ("What is the WAiNK app in GTA 6?", "A phone scanner. Aim at a car to see its details and tracker, or at a curiosity to log it. Hold R1 / RB to scan."),
       ("How do you get a taxi in GTA 6?", "Call Paradise Taxi from Contacts, or order a RydeMe rideshare that bills your bank account.")])

ICN = {"Map controls": [["Open map", "Touchpad / View; D-pad Right opens the Index list"], ["Set destination", "Select a place and press Cross / A (a new one replaces the old)"], ["Personal marker", "Square / X anywhere on the map – you can place several"], ["Quick Navigation", "Hold D-pad Down in free roam, then click R3 on a nearby place to route there"], ["Recenter / 3D view", "L3 to recenter, R3 for the 3D map"]],
       "Map Index categories": [["Personal (arrowhead)", "Your home, registered cars, garages and cash points"], ["Story (open book)", "Next mission objective and optional tasks"], ["Robberies (money bag)", "Banks, deliveries, hold-ups and gang sites you've found"], ["Activities (dumbbell)", "Races, gyms, golf, fishing, shooting range"], ["Exploration (magnifying glass)", "Points of interest, investigations, collectors, jumps"], ["Vehicles (car front)", "Garages, mod shops, fuel, chargers, transport"], ["Weapons (handgun)", "Ammu-Nation shops by specialty"], ["Style (T-shirt)", "Clothes, electronics, shoes, hair and tattoo shops"], ["Food & Drink (fork and knife)", "Stores, fast food, bars, cafés"]],
       "Mission and vehicle markers": [["Gold/orange diamond", "Something new in that Index category"], ["Hourglass", "Time-limited task – check before sleeping or skipping time"], ["Pink icon", "Main story mission"], ["Dark icon, pink letters", "Optional mission or errand"], ["Pink line", "Route to the current objective"], ["Turquoise car", "Your registered personal vehicle"], ["Grey car", "Last unregistered car you drove (can vanish)"], ["Gold car", "Standout car with special parts – don't swap them at a mod shop"]],
       "Places": [["House, turquoise square", "Safehouse – sleep and heal"], ["Target", "Shooting range (trains Focus)"], ["Flag on green", "Golf (trains Focus)"], ["Eight ball", "Pool (trains Focus)"], ["Fish", "Fishing (trains Focus)"], ["Shopping basket", "Grocery store – Zombix restores health"], ["Dumbbell, blue tile", "Gym – more health or stamina"], ["Handgun, pink tile", "Ammu-Nation – armor and weapon locker"], ["Scissors", "Barber"], ["Spray gun, pink tile", "Pay 'n' Spray"], ["Garage door, turquoise pin", "Garage – each spot lets you register one more car"], ["Car in a gear, pink pin", "Mod shop"], ["Bank, green pin", "Robbable bank (marked bills need the Dye Pack Jammer and a fence)"], ["Hand with $, green pin", "Payday loan office you can rob"], ["Lock-up with $, pale green", "Fence – hover to see prices"], ["Balaclava, yellow pin", "Gang hideout"], ["Safe door, white pin", "Safe – code nearby or crack it"], ["Magnifying glass, dark pin", "WAiNK curiosity (35 total)"], ["Hand at cash machine", "ATM"], ["Locker with gun", "Weapon locker"], ["Headphones, pink tile", "Electronics shop (headphones for music on foot)"], ["T-shirt", "Clothing store"]],
       "HUD": [["Pink heart", "Health – natural healing stops at the white line; items or sleep go past it"], ["Pink heart with ring", "Buffed health (ends when Wasted)"], ["Gold heart with ring", "Adrenaline – short stat boost"], ["Purple eye and bar", "Focus – click both sticks"], ["Purple eye with ring", "Buffed Focus"], ["Gas pump", "Fuel level"]]}
n = sum(len(v) for v in ICN.values())
body = '  <div class="warnbox">🗺️ Open the map and press <b>D-pad Right</b> for the Index – pick a category, then a place, and the route appears.</div>\n'
LINK5 = {"Gang hideout": "gta-6-gang-hideouts", "Safe – code nearby or crack it": "gta-6-safe-codes", "WAiNK curiosity (35 total)": "gta-6-waink-curiosities", "Robbable bank (marked bills need the Dye Pack Jammer and a fence)": "gta-6-robberies", "Pay 'n' Spray": "gta-6-wanted-level"}
for i, (g, rows) in enumerate(ICN.items(), 1):
    body += sec(f"{i:02d}", f"{e(g)} ({len(rows)})", tbl(["Icon / button", "Meaning"], [[f"<b>{e(a)}</b>", (f'<a href="{LINK5[b]}">{e(b)}</a>' if b in LINK5 else e(b))] for a, b in rows]))
body += '  <p class="note">Full map of Leonida: <a href="map">GTA 6 map</a> · areas: <a href="gta-6-leonida">Leonida</a>.</p>\n' + MORE3 + CRED("https://gtafieldguide.com/handbook/map-icons/")
write("gta-6-map-icons", "GTA 6 Map Icons & Symbols: What Every Icon Means", "GTA 6 map icons and HUD symbols explained: Index categories, mission markers, car colours, safehouse, Pay 'n' Spray, fence, gang hideout, safe and WAiNK pins, plus map controls.",
      "GTA 6 · MAP ICONS", "GTA 6 Map Icons", f"🗺️ {n} map icons, markers and HUD symbols decoded.", body,
      [("What does the turquoise car mean on the GTA 6 map?", "It's your registered personal vehicle. A grey car is the last unregistered car you drove, and a gold car has special parts."),
       ("How do you set a waypoint in GTA 6?", "Open the map, select a place and press Cross / A. Press Square / X to drop extra personal markers."),
       ("What does the hourglass mean in GTA 6?", "The task is time-limited – do it before sleeping or skipping time, or it can expire.")])

# ---------- batch 6: English beginner tips
UL = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
body = '  <div class="warnbox">🌴 New to GTA 6? Do these in your first hours and you\'ll save time, money and a lot of frustration. Urdu version: <a href="gta-6-naye-players-tips">naye players ke liye tips</a>.</div>\n'
body += sec("01", "Your first hour", UL([
  "<b>Pick a control layout first.</b> Settings → Control Scheme has Default, Classic and Left-Handed. Test running, crouching and climbing before you choose.",
  "<b>Set one destination.</b> Open the map, press D-pad Right for the Index, pick your next Story objective and press Cross / A. Activities and Exploration list places you've found. Icons explained: <a href=\"gta-6-map-icons\">map icons</a>.",
  "<b><a href=\"gta-6-how-to-refuel-cars-boats-planes\">Check fuel</a> before long drives.</b> Tap D-pad Down – a yellow pump means low. Index → Vehicles → Gas Stations lists the nearest.",
  "<b>Make your own save.</b> Pause outside a mission → Game → Save Game in a spare slot before big activities or choices. If saving is blocked right after a call, step outside and try again.",
  "<b>Grab missables early.</b> Some books and magazines (like the Liberty City memoir at Jason's house) vanish after Chapter 1 – see <a href=\"gta-6-missables\">missables</a>."]))
body += sec("02", "Money: keep your first paycheck", UL([
  "<b>Pocket cash is lost</b> when you're Busted or Wasted – carry only enough for small buys and taxis.",
  "<b>Bank the rest.</b> Once banking opens, open BuckMe → ATM Finder, then at the ATM press Triangle / Y to deposit. Purchases over $1,000 come from checking.",
  "<b>Each character has their own balance.</b> Family Savings is shared, and money moved there can't come back for normal spending.",
  "Big-money routes: <a href=\"gta-6-how-to-get-2-million\">how to get $2 million</a> and <a href=\"gta-6-robberies\">robberies &amp; bank vaults</a>."]))
body += sec("03", "Driving and getting around", UL([
  "<b>Indicators and lights:</b> tap D-pad Left/Right to signal. Hold D-pad Left for the radio wheel, then push the right stick up for vehicle options (headlights, hazards).",
  "<b>Handbrake turn:</b> hold Cross / A while steering at speed.",
  "<b>Engine warning:</b> tap D-pad Down; an orange engine icon means get to a gas station (small repairs) or <a href=\"gta-6-pay-n-spray-locations\">Pay 'n' Spray</a> / <a href=\"gta-6-mod-shops-locations\">mod shop</a>.",
  "<b>Electric cars</b> show a charge gauge and use the Electric Chargers in the same Index list.",
  "<b>Lost your car?</b> Index → Personal shows it or the impound. Scooter Bros (later) delivers registered vehicles for a fee. A destroyed unregistered car is gone.",
  "<b>Let someone else drive:</b> buses and trains (hold Triangle / Y to skip the ride), Paradise Taxi from Contacts (cash), or RydeMe (bank). Skipping a taxi ride costs about $100 extra. All apps: <a href=\"gta-6-phone-apps\">phone apps</a>."]))
body += sec("04", "Staying out of trouble", UL([
  "<b>Wear a mask</b> for crimes and take it off once out of sight; keep spare outfits in your car trunk.",
  "<b>To lose the cops:</b> break line of sight, leave the red circle, then change your look, outfit and car – full guide: <a href=\"gta-6-wanted-level\">wanted level &amp; heat</a>.",
  "<b>Your Criminal Profile</b> and the Jason–Lucia <a href=\"gta-6-relationship\">relationship</a> both affect the ending – see <a href=\"gta-6-criminal-profile-explained\">Criminal Profile explained</a>."]))
body += sec("05", "Worth doing early", UL([
  "Train at <a href=\"gta-6-gym-locations-strength-cardio\">gyms</a> (more health and stamina) and play golf, pool, fishing or the shooting range – they all build Focus.",
  "Scan oddities with WAiNK – 100 scans count toward 100%: <a href=\"gta-6-waink-curiosities\">curiosities</a> · <a href=\"gta-6-collectibles\">collectibles</a>.",
  "Free unique guns are hidden around the map: <a href=\"gta-6-unique-weapons\">unique weapons</a> · <a href=\"gta-6-safe-codes\">safe codes</a>."]))
body += MORE3 + CRED("https://gtafieldguide.com/handbook/first-hour/")
write("gta-6-beginner-tips", "GTA 6 Beginner Tips: 21 Things to Know Before You Play", "GTA 6 beginner tips: best first-hour setup, saving, keeping your money safe with BuckMe, fuel and car repairs, taxis and trains, losing the cops and what to do early.",
      "GTA 6 · BEGINNER TIPS", "GTA 6 Beginner Tips", "🌴 Start smart: setup, money, driving and staying out of jail.", body,
      [("How do you save in GTA 6?", "Pause outside a mission, open Game and choose Save Game in a spare slot. The game also autosaves."),
       ("How do you keep money safe in GTA 6?", "Deposit it at an ATM with the BuckMe app. Pocket cash is lost when you're Busted or Wasted; purchases over $1,000 come from checking."),
       ("How do you get fuel in GTA 6?", "Tap D-pad Down to see the gauge, then use Index → Vehicles → Gas Stations to route to the nearest pump and press Cross / A there."),
       ("How do you fast travel in GTA 6?", "Take a bus or train and hold Triangle / Y to skip the ride, or call a taxi or RydeMe and skip the trip for a fee.")])

# ---------- batch 7: side missions (tools/side_walk.json)
def clip_d(t, n=158): return t if len(t) <= n else t[:t.rfind(' ', 0, n - 1)].rstrip(' ,.:–-') + '…'
strip = lambda s: re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")
SW = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "side_walk.json"), encoding="utf-8"))
SIDES = sorted(SW.items(), key=lambda kv: kv[1]["name"].lower())
for key, S in SIDES:
    nm = S["name"]; slug = f"gta-6-{key}-mission"
    others = " · ".join(f'<a href="gta-6-{k}-mission">{e(v["name"])}</a>' for k, v in SIDES if k != key)
    body = sec("01", "At a glance", f'<ul><li>🎮 <b>Play as:</b> {e(S["who"])}</li><li>🚦 <b>How it starts:</b> {e(S["start"])}</li><li>💰 <b>Reward:</b> {S["reward"]}</li></ul>')
    body += sec("🧭", f"{e(nm)} step-by-step walkthrough", "<ol>" + "".join(f"<li>{x}</li>" for x in S["steps"]) + f'</ol><p>💡 <b>Tip:</b> {S["tip"]}</p>')
    body += sec("02", "More GTA 6 side missions", f'<p><a href="gta-6-side-missions">All {len(SIDES)} side missions</a> · <a href="walkthrough">main story missions</a></p><p class="note">{others}</p>')
    body += MORE3 + CRED("https://gtafieldguide.com/missions/side-missions/")
    t = f"GTA 6 {nm} Side Mission Walkthrough"
    if len(t) > 60: t = f"GTA 6 {nm} Walkthrough"
    write(slug, t, clip_d(f"GTA 6 {nm} side mission: how to start it ({S['who']}), every step and the reward – {strip(S['reward'])}"),
          "GTA 6 · SIDE MISSION", f"GTA 6 {nm}", f"🧭 How to unlock <b>{e(nm)}</b>, what to do and what you get.", body,
          [(f"How do you start {nm} in GTA 6?", strip(S["start"])), (f"What is the reward for {nm} in GTA 6?", strip(S["reward"]))])
rows = [[f'<a href="gta-6-{k}-mission"><b>{e(v["name"])}</b></a>', e(v["who"]), v["reward"]] for k, v in SIDES]
body = '  <div class="warnbox">🧭 Side missions unlock through texts, flyers and phone calls as the story goes on. Many stay open after the ending, and several count toward 100% and trophies.</div>\n'
body += sec("01", f"All {len(SIDES)} GTA 6 side missions", tbl(["Side mission", "Play as", "Reward"], rows))
body += sec("02", "Best-paying side missions", '<p>Pilot Pete\'s three package runs pay <b>$20,000</b> each, Mall Rats pays $12,000, and Hometown Heroes, Spin On This and Puff Puff Pass pay $10,000. The best cars on <a href="gta-6-randys-wish-list-cars">Randy\'s Wish List</a> pay about $20,000 each, plus up to $10,000 if they have no damage. Full money plan: <a href="gta-6-how-to-get-2-million">how to get $2 million</a>.</p>')
body += MORE3 + CRED("https://gtafieldguide.com/missions/side-missions/")
write("gta-6-side-missions", f"GTA 6 Side Missions: All {len(SIDES)} With Rewards", f"All {len(SIDES)} GTA 6 side missions: how each one unlocks, who can play it and the reward – Pilot Pete, Yago, Kyle, Kenton, Bret, Billy, Andy, Moses and more.",
      "GTA 6 · SIDE MISSIONS", "GTA 6 Side Missions", f"🧭 {len(SIDES)} side missions, how they unlock and what they pay.", body,
      [("How many side missions are in GTA 6?", f"This guide covers {len(SIDES)} side missions and side strands, from Moses' car requests to Pilot Pete's deliveries."),
       ("Which GTA 6 side mission pays the most?", "Pilot Pete's package runs pay $20,000 each, and the best cars on Randy's Wish List pay about $20,000, plus up to $10,000 if they have no damage.")])

sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
for s in pages:
    loc = f"<loc>{BASE}{s}</loc>"
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(len(pages), "pages; sitemap", sm.count("<url>"))
