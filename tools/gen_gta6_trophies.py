"""GTA 6 trophy / achievement checklist from tools/gta6_trophies.json ([name, unlock text, PS tier, hidden]).
  python -I tools/gen_gta6_trophies.py gta6-site
Data: published GTA 6 trophy lists (CULTR, cross-checked with GamesRadar/PC Gamer/Beebom names). Hidden trophies are folded away (spoilers).
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "gta6-site"))
BASE = "https://gamerbhai.com/"; TODAY = "2026-11-29"
e = lambda s: html.escape(s, quote=True)
asrc = open(os.path.join(HERE, "gen_articles.py"), encoding="utf-8").read()
A = {}; exec(asrc[asrc.index("HEAD ="):asrc.index("def fmt")], A); HEAD, FOOT = A["HEAD"], A["FOOT"]
csrc = open(os.path.join(HERE, "gen_completion.py"), encoding="utf-8").read()
JS = eval("(" + re.search(r'JS = \((.*?)\)\n', csrc, re.S).group(1) + ")")
T = json.load(open(os.path.join(HERE, "gta6_trophies.json"), encoding="utf-8"))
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
    + "".join(f'<tr><td class="chk"><input type="checkbox" aria-label="unlocked"></td><td><b>{e(n)}</b></td><td>{link(d)}</td><td>{ICON[t]} {t}</td></tr>' for n, d, t, h in items) + "</tbody></table></div>")
vis = [x for x in T if not x[3]]; hid = [x for x in T if x[3]]
cnt = {k: sum(1 for x in T if x[2] == k) for k in ICON}
body = f'  <div class="warnbox">✅ Tick each trophy you unlock – ticks are saved in this browser only. <b id="chkc"></b> Secret trophies are folded away below because they spoil the story.</div>\n'
body += sec("★", "Quick facts", f"<p>GTA 6 has <b>{len(T)} trophies</b> on PS5 (achievements on Xbox Series X|S): {len(vis)} visible and {len(hid)} secret. "
            f"That's {cnt['Platinum']} Platinum, {cnt['Gold']} Gold, {cnt['Silver']} Silver and {cnt['Bronze']} Bronze. The Platinum, <b>Vice Got a Price!</b>, needs every other trophy, and <b>A Long Road</b> needs <a href=\"gta-6-100-percent-completion-checklist\">100% completion</a>.</p>"
            '<p>Plan ahead: check the <a href="gta-6-missables">GTA 6 missables guide</a> before the point of no return, and note that cheats are unlocked by playing – see <a href="how-to-unlock-gta-6-cheats">how to unlock GTA 6 cheats</a>.</p>')
body += sec("01", f"Visible trophies ({len(vis)})", rows(vis))
body += ('  <section class="reveal"><h2><span class="n">02</span>Secret trophies (' + str(len(hid)) + ')</h2><div class="glass"><details><summary><b>⚠️ Show secret trophies (story spoilers)</b></summary>'
         + rows(hid) + "</details></div></section>\n")
body += ('  <p class="note">More GTA 6: <a href="gta-6-saare-missions-urdu">all missions</a> · <a href="gta-6-chapter-1-walkthrough">walkthrough</a> · <a href="gta-6-vehicles">vehicles</a> · <a href="gta-6-weapons">weapons</a> · <a href="gta-6-leonida">Leonida map</a></p>\n'
         '  <p class="note">Trophy names and unlock text as published in GTA 6 trophy lists (CULTR, 18 November 2026; names match GamesRadar, PC Gamer and Beebom). Xbox Gamerscore values aren\'t confirmed here. Unofficial fan guide, not affiliated with Rockstar Games.</p>\n')
title = f"All {len(T)} GTA 6 Trophies & Achievements (Checklist)"
desc = f"Every GTA 6 trophy and achievement ({len(T)}): how to unlock each one, its tier, the Platinum 'Vice Got a Price!' – as a tick-box checklist with secret trophies hidden."
ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": "GTA 6 trophies", "item": BASE + "gta-6-trophies"}]}]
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
