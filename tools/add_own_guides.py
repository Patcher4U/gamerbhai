"""Add GamerBhai's own written guide section (tools/own_guides.json) to data pages whose generators' source tables
are not in the repo (classic GTA safehouses / weapons / vehicles). Idempotent: the block sits between
<!--own-guide--> markers and is rewritten each run, so re-running a generator and then thin_noindex restores it.
Pages that become indexable are added back to the sitemap. Run automatically at the start of thin_noindex.py.
  python -I tools/add_own_guides.py gta6-site
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "gta6-site"))
G = json.load(open(os.path.join(HERE, "own_guides.json"), encoding="utf-8"))
BLOCK = re.compile(r"  <!--own-guide-->.*?<!--/own-guide-->\n", re.S)
sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
n = 0
for slug, g in G.items():
    p = os.path.join(SITE, slug + ".html")
    if not os.path.exists(p): continue
    s0 = open(p, encoding="utf-8").read(); s = BLOCK.sub("", s0)
    k = len(re.findall(r'<span class="n">', s[s.find("<main"):s.find("</main>")])) + 1
    blk = (f'  <!--own-guide--><section class="reveal"><h2><span class="n">{k:02d}</span>{html.escape(g["h"])}</h2><div class="glass">'
           + "".join(f"<p>{html.escape(x)}</p>" for x in g["p"]) + "</div></section><!--/own-guide-->\n")
    i = s.find('  <p class="note">', s.find("<main"))
    if i < 0: i = s.find('  <div class="ad', s.find("<main"))
    s = s[:i] + blk + s[i:]
    if s != s0: open(p, "w", encoding="utf-8").write(s); n += 1
    if f"/{slug}</loc>" not in sm:
        sm = sm.replace("</urlset>", f"  <url><loc>https://gamerbhai.com/{slug}</loc><lastmod>2026-12-17</lastmod></url>\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
print(f"own guide sections: {len(G)} defined, {n} pages changed")
