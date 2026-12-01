"""Privacy Policy, Terms of Use and Contact pages (needed for Google AdSense review).
  python -I tools/gen_legal.py gta6-site
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "gta6-site"))
BASE = "https://gamerbhai.com/"; UPDATED = "1 December 2026"; ISO = "2026-12-01"
e = lambda s: html.escape(s, quote=True)
asrc = open(os.path.join(HERE, "gen_articles.py"), encoding="utf-8").read()
A = {}; exec(asrc[asrc.index("HEAD ="):asrc.index("def fmt")], A); HEAD, FOOT = A["HEAD"], A["FOOT"]
MAIL = '<a href="mailto:contact@gamerbhai.com">contact@gamerbhai.com</a>'
def sec(n, h, inner): return f'  <section class="reveal"><h2><span class="n">{n:02d}</span>{h}</h2><div class="glass">{inner}</div></section>\n'
def write(slug, title, desc, h1, lead, parts):
    body = "".join(sec(i, h, x) for i, (h, x) in enumerate(parts, 1))
    body += f'  <p class="note">Last updated: {UPDATED}. GamerBhai is an unofficial fan site and is not affiliated with Rockstar Games or Take-Two Interactive.</p>\n'
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": BASE + slug, "dateModified": ISO}]
    open(os.path.join(SITE, slug + ".html"), "w", encoding="utf-8").write(
        HEAD.format(lang="en", stitle=e(title + " | GamerBhai"), title=e(title), desc=e(desc), url=BASE + slug, ogtype="website", ld=json.dumps(ld), page="article")
        + f'<header class="wrap phero reveal">\n  <div class="kicker">GAMERBHAI</div>\n  <h1><span class="g">{e(h1)}</span></h1>\n  <p class="lead">{lead}</p>\n</header>\n<main class="wrap article">\n'
        + body + '</main>\n' + FOOT)

write("privacy", "Privacy Policy", "How GamerBhai handles data: no accounts needed, what is stored in your browser, cookies used by Google AdSense, YouTube and other partners, and how to opt out.",
      "Privacy Policy", "GamerBhai (gamerbhai.com) is a free GTA fan guide. This page explains what information is collected when you use the site and how it is used.", [
 ("Who we are", f"<p>GamerBhai is an independent, unofficial fan website about the Grand Theft Auto games, run by a single owner. You can contact us at {MAIL}.</p>"),
 ("Information you give us", "<p>You don't need an account to read GamerBhai. If you play our free mini-game <b>Neon Run</b>, the racer name you choose and your scores are sent to our leaderboard server so the world top 10 can be shown. If you post in the Community section, the text you post is stored and shown publicly. Please don't post personal information there.</p><p>If you choose \"Sign in with Google\", we receive your Google account's basic profile (name and email) only to keep your game progress across devices. We never sell this information.</p>"),
 ("Information stored in your browser", "<p>Your language choice, game progress, ticked checklists and similar settings are saved in your own browser (local storage). They stay on your device and you can delete them at any time by clearing your browser data.</p>"),
 ("Cookies and advertising", "<p>GamerBhai may show ads from <b>Google AdSense</b>. Third-party vendors, including Google, use cookies to serve ads based on your previous visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visits to this site and/or other sites on the internet.</p><p>You can opt out of personalised advertising by visiting <a href=\"https://adssettings.google.com\" target=\"_blank\" rel=\"noopener\">Google Ads Settings</a>, and you can learn more at <a href=\"https://policies.google.com/technologies/ads\" target=\"_blank\" rel=\"noopener\">How Google uses cookies in advertising</a>. You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href=\"https://www.aboutads.info/choices/\" target=\"_blank\" rel=\"noopener\">aboutads.info</a>.</p><p>Where the law requires it (for example in the European Economic Area and the UK), you will be asked for consent before personalised ads are shown.</p>"),
 ("Other services we use", "<ul><li><b>YouTube</b> – trailers and walkthrough videos are played from YouTube, which may set its own cookies when you play a video.</li><li><b>Cloudflare</b> – hosts the site and protects it from attacks; it processes technical data such as your IP address.</li><li><b>Google Search Console</b> – shows us which searches bring visitors, without identifying you.</li><li><b>Supabase</b> – stores the Neon Run leaderboard and Community posts.</li><li><b>open.er-api.com</b> – provides exchange rates for the price converter (no personal data is sent).</li></ul>"),
 ("Affiliate links", "<p>Some links to game stores may be affiliate links. If you buy something through them we may earn a small commission at no extra cost to you. Affiliate links are clearly marked.</p>"),
 ("Children", "<p>GamerBhai is a general-audience site about games rated for mature players. We do not knowingly collect personal information from children under 13. If you believe a child has given us personal information, contact us and we will delete it.</p>"),
 ("Your choices and rights", f"<p>You can clear your browser storage at any time, opt out of personalised ads with the links above, and ask us to delete your leaderboard name, scores or Community posts by emailing {MAIL}.</p>"),
 ("Changes to this policy", "<p>If this policy changes, the new version will be posted on this page with a new \"last updated\" date.</p>")])

write("terms", "Terms of Use", "Terms of using GamerBhai: an unofficial GTA fan guide. Content accuracy, trademarks, third-party content and licences, community rules and liability.",
      "Terms of Use", "By using gamerbhai.com you agree to these simple terms.", [
 ("Unofficial fan site", "<p>GamerBhai is an unofficial fan website. It is not affiliated with, endorsed by or sponsored by Rockstar Games or Take-Two Interactive. Grand Theft Auto, GTA and related names and logos are trademarks of Take-Two Interactive Software. All game names and images belong to their respective owners and are used only to identify the games we write about.</p>"),
 ("Accuracy", "<p>We check our guides carefully, but game details, prices and release dates can change with updates and announcements. Information is provided \"as is\" without any warranty. Always confirm prices in the official store before you buy.</p>"),
 ("Third-party content and licences", "<p>Some reference lists (for example vehicles, weapons, collectibles and older-game data) are based on the community GTA Wiki under the Creative Commons Attribution-ShareAlike 3.0 licence and are credited on each page. Videos are embedded from YouTube and belong to their creators. Links to other websites are provided for convenience; we are not responsible for their content.</p>"),
 ("No downloads or cheats for sale", "<p>GamerBhai never offers game downloads, cracks, accounts, money or modded saves. Any site or message claiming to offer these in our name is a scam.</p>"),
 ("Community and leaderboard", "<p>Be respectful. No hate, harassment, spam, illegal content or personal information. We may remove posts, names or scores that break these rules or look manipulated. Neon Run is a free game played just for fun; there are no prizes.</p>"),
 ("Limitation of liability", "<p>To the extent allowed by law, GamerBhai is not liable for any loss arising from use of the site or reliance on its content.</p>"),
 ("Contact", f"<p>Questions about these terms: {MAIL}.</p>")])

write("contact", "Contact GamerBhai", "How to contact GamerBhai: email for corrections, copyright requests, privacy questions and business enquiries.",
      "Contact us", "Found a mistake in a guide, have a question or want something removed? We read every message.", [
 ("Email", f"<p>Email: {MAIL}<br>We usually reply within a few days.</p>"),
 ("Corrections", "<p>If a guide, price or date is wrong, tell us the page address and what should change – we fix errors quickly.</p>"),
 ("Copyright and removal requests", "<p>If you own content shown on GamerBhai and want it credited differently or removed, email us with the page address and proof of ownership and we will act promptly.</p>"),
 ("Privacy requests", "<p>To delete your Neon Run name, scores or Community posts, email us from the address linked to them or tell us your racer name. See our <a href=\"privacy\">Privacy Policy</a>.</p>"),
 ("Elsewhere", "<p>YouTube: <a href=\"https://www.youtube.com/@gamerbhaicom\" target=\"_blank\" rel=\"noopener\">@gamerbhaicom</a></p>")])

sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
for s in ("privacy", "terms", "contact"):
    loc = f"<loc>{BASE}{s}</loc>"
    if loc not in sm: sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{ISO}</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
inx = os.path.join(ROOT, "indexnow.json")
if os.path.exists(inx):
    j = json.load(open(inx, encoding="utf-8")); j["urlList"] = re.findall(r"<loc>(.*?)</loc>", sm); json.dump(j, open(inx, "w", encoding="utf-8"))
print("privacy, terms, contact written; sitemap", sm.count("<url>"))
