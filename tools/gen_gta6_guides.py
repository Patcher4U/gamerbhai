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

sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
for s in pages:
    loc = f"<loc>{BASE}{s}</loc>"
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print(len(pages), "pages; sitemap", sm.count("<url>"))
