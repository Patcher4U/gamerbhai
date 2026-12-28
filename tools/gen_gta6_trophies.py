"""GTA 6 trophy / achievement checklist from tools/gta6_trophies.json ([name, unlock text, PS tier, hidden]).
  python -I tools/gen_gta6_trophies.py gta6-site
Data: published GTA 6 trophy lists (CULTR, cross-checked with GamesRadar/PC Gamer/Beebom names). Hidden trophies are folded away (spoilers).
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "gta6-site"))
BASE = "https://gamerbhai.com/"; TODAY = "2026-12-28"
e = lambda s: html.escape(s, quote=True)
asrc = open(os.path.join(HERE, "gen_articles.py"), encoding="utf-8").read()
A = {}; exec(asrc[asrc.index("_HEAD ="):asrc.index("def fmt")], A); HEAD, FOOT = A["HEAD"], A["FOOT"]
csrc = open(os.path.join(HERE, "gen_completion.py"), encoding="utf-8").read()
JS = eval("(" + re.search(r'JS = \((.*?)\)\n', csrc, re.S).group(1) + ")")
T = json.load(open(os.path.join(HERE, "gta6_trophies.json"), encoding="utf-8"))
NK = lambda n: n.replace("\u2019", "'").replace("\u2026", "...")
TIPS = {NK(k): v for k, v in json.load(open(os.path.join(HERE, "gta6_trophy_tips.json"), encoding="utf-8")).items()}
assert all(NK(x[0]) in TIPS for x in T), [x[0] for x in T if NK(x[0]) not in TIPS]
def sec(n, h, inner): return f'  <section class="reveal"><h2><span class="n">{n}</span>{h}</h2><div class="glass">{inner}</div></section>\n'
ICON = {"Platinum": "💠", "Gold": "🥇", "Silver": "🥈", "Bronze": "🥉"}
def link(t):
    out = e(t)
    m = re.match(r"Complete (.+)\.$", t)
    if m:
        sl = "gta-6-" + re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", m.group(1).lower().replace("’", "").replace("'", ""))).strip("-") + "-mission"
        if os.path.exists(os.path.join(SITE, sl + ".html")): out = e("Complete ") + f'<a href="{sl}">{e(m.group(1))}</a>.'
    return out
def rows(items): return ('<div class="gtable"><table class="cheats cw"><thead><tr><th>✔</th><th>Trophy</th><th>How to unlock</th><th>Tier</th></tr></thead><tbody>'
    + "".join(f'<tr><td class="chk"><input type="checkbox" aria-label="unlocked"></td><td><b>{e(n)}</b></td><td>{link(d)}<br><small>💡 {TIPS[NK(n)][1]}</small></td><td>{ICON[t]} {t}<br><small>{TIPS[NK(n)][0]}G</small></td></tr>' for n, d, t, h in items) + "</tbody></table></div>")
vis = [x for x in T if not x[3]]; hid = [x for x in T if x[3]]
cnt = {k: sum(1 for x in T if x[2] == k) for k in ICON}
FAQ = [("How many trophies does GTA 6 have?", f"{len(T)}: {cnt['Platinum']} Platinum, {cnt['Gold']} Gold, {cnt['Silver']} Silver and {cnt['Bronze']} Bronze. On Xbox the same {len(T)} achievements add up to 1,000 Gamerscore."),
       ("How long does the GTA 6 Platinum take?", "About 200 hours in one playthrough. The story is 60 to 80 hours of that; most of the rest is the 100% checklist."),
       ("Are there missable trophies in GTA 6?", "Probably none. Trophy quest givers come back after the story. The only doubt is one Chapter 1 meditation with Lucia, and guides disagree on whether it matters, so accept it."),
       ("Do cheats disable trophies in GTA 6?", "Yes. Using a cheat turns off trophies and saving, so keep cheats off on your trophy save."),
       ("What is the hardest GTA 6 trophy?", "A Long Road (100% completion) takes the longest. It does not need everything, for example about 70 of the 80 challenges and 200 of the 277 vehicles, but it still takes around 100 hours after the story."),
       ("Are there online trophies in GTA 6?", "No. Every trophy is single-player, and there is no difficulty trophy either.")]
body = f'  <div class="warnbox">✅ Tick each trophy you unlock – ticks are saved in this browser only. <b id="chkc"></b> Secret trophies are folded away below because they spoil the story.</div>\n'
body += sec("★", "Quick facts", f"<p>GTA 6 has <b>{len(T)} trophies</b> on PS5 (achievements on Xbox Series X|S): {len(vis)} visible and {len(hid)} secret. "
            f"That's {cnt['Platinum']} Platinum, {cnt['Gold']} Gold, {cnt['Silver']} Silver and {cnt['Bronze']} Bronze. The Platinum, <b>Vice Got a Price!</b>, needs every other trophy, and <b>A Long Road</b> needs <a href=\"gta-6-100-percent-completion-checklist\">100% completion</a>.</p>"
            '<p>Plan ahead: check the <a href="gta-6-missables">GTA 6 missables guide</a> before the point of no return, and note that cheats are unlocked by playing – see <a href="how-to-unlock-gta-6-cheats">how to unlock GTA 6 cheats</a>.</p>')
body += sec("01", f"Visible trophies ({len(vis)})", rows(vis))
body += ('  <section class="reveal"><h2><span class="n">02</span>Secret trophies (' + str(len(hid)) + ')</h2><div class="glass"><details><summary><b>⚠️ Show secret trophies (story spoilers)</b></summary>'
         + rows(hid) + "</details></div></section>\n")
body += sec("03", "A sensible order for the Platinum", "<p>Guides rate the Platinum about 4 out of 10 for difficulty. It is long rather than hard, and everything fits in one playthrough.</p><ol>"
    "<li><b>Story first (60-80 hours).</b> Take optional missions when they appear. Start scanning vehicles and sights with WAiNK straight away, and say yes to Lucia's meditation in Chapter 1.</li>"
    "<li><b>Keep saves.</b> There is free roam after the story but no mission replay, so keep a save at the start and end of each chapter. See <a href=\"gta-6-how-to-save-replay-missions-lost-save\">how saving works</a>.</li>"
    "<li><b>The 100% checklist (about 100 hours).</b> After the credits, open Progress, then Stats, then 100% Completion. It needs every robbery, underwater discovery, shooting range, drone race and Bret quest, but only part of everything else. Most of the small trophies pop on the way.</li>"
    "<li><b>Clean-up (about 10 hours).</b> Strangers & Freaks is not part of 100%, so finish the 8 strands and any character questlines that are left.</li></ol>"
    "<p>Long grinds to keep an eye on: 250 stunts, 42 shooting range golds, 100 WAiNK scans, 100 vehicle scans, 50 challenges and $250,000 laundered.</p>")
body += sec("04", "GTA 6 trophy FAQ", "".join(f"<details><summary><b>{e(q)}</b></summary><p>{e(a)}</p></details>" for q, a in FAQ))
body += ('  <p class="note">More GTA 6: <a href="gta-6-saare-missions-urdu">all missions</a> · <a href="walkthrough">walkthrough</a> · <a href="guides">all guides</a> · <a href="story">story</a> · <a href="map">map</a></p>\n'
         '  <p class="note">Trophy names and unlock text as published in GTA 6 trophy lists (CULTR, 18 November 2026; names match GamesRadar, PC Gamer and Beebom). Tips, Gamerscore values and the Platinum order come from the GTA Field Guide trophy guide (last checked 23 November 2026), which credits PowerPyx and GTABase; written in our own words, checked 28 December 2026. Where guides disagree, the tip says so. Unofficial fan guide, not affiliated with Rockstar Games.</p>\n')
title = f"All {len(T)} GTA 6 Trophies & Achievements (Checklist)"
desc = f"Every GTA 6 trophy and achievement ({len(T)}): how to unlock each one with tips, tier and Gamerscore, plus a Platinum plan – as a tick-box checklist with secret trophies hidden."
ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": "GTA 6 trophies", "item": BASE + "gta-6-trophies"}]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
open(os.path.join(SITE, "gta-6-trophies.html"), "w", encoding="utf-8").write(
    HEAD.format(lang="en", stitle=e(title), title=e(title), desc=e(desc), url=BASE + "gta-6-trophies", ogtype="article", ld=json.dumps(ld, ensure_ascii=False), page="article")
    + f'<header class="wrap phero reveal">\n  <div class="kicker">GTA 6 · TROPHIES</div>\n  <h1><span class="g">GTA 6 Trophies</span></h1>\n  <p class="lead">🏆 All {len(T)} trophies and achievements, with how to unlock each one.</p>\n</header>\n<main class="wrap article">\n'
    + body + '  <div class="ad reveal">Ad</div>\n</main>\n' + JS + FOOT)
sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
loc = f"<loc>{BASE}gta-6-trophies</loc>"
if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print("gta-6-trophies", len(T), cnt, "sitemap", sm.count("<url>"))
