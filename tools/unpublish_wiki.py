"""Unpublish pages whose main text is still copied GTA Wiki prose (data-page="wiki", set by thin_noindex.py).
Run LAST, after thin_noindex.py:  python -I tools/unpublish_wiki.py gta6-site

Why (16 Dec 2026): AdSense rejected the account a third time ("Meet AdSense program policies"). Earlier runs removed
piracy, adult and profanity wording; the biggest remaining risk was ~540 noindexed pages of copied wiki prose that were
still public and linked. Reviewers judge every reachable page, so these pages are now taken off the site:
  * the .html file is deleted (generators recreate it next time, and this script deletes it again),
  * a 301 to the best hub goes into _redirects (block between the markers below),
  * links to it on other pages are removed (nav "·" lists, <li> items, cards) or unwrapped to plain text (tables).
Reversible: once a page gets its own walkthrough/tips (thin_noindex no longer marks it "wiki"), the regenerated file
survives this script, its redirect is dropped automatically and the generators link it again.
The slug -> target map lives in tools/unpublished.json.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), "gta6-site"))
STORE = os.path.join(HERE, "unpublished.json")
BEGIN, END = "# BEGIN unpublished wiki pages (tools/unpublish_wiki.py)", "# END unpublished wiki pages"
GAMES = ["gta-chinatown-wars", "gta-liberty-city-stories", "gta-vice-city-stories", "gta-vice-city", "gta-san-andreas",
         "gta-online", "gta-advance", "gta-london-1969", "gta-london-1961", "gta-4-tlad", "gta-4-tbogt", "gta-6", "gta-5", "gta-4", "gta-3", "gta-2", "gta-1"]

unpub = json.load(open(STORE, encoding="utf-8")) if os.path.exists(STORE) else {}
pages = {f[:-5]: open(os.path.join(SITE, f), encoding="utf-8").read() for f in os.listdir(SITE) if f.endswith(".html")}

# restore: a page that exists again and is no longer wiki-only leaves the list
for slug in list(unpub):
    if slug in pages and 'data-page="wiki"' not in pages[slug]: del unpub[slug]
wiki = sorted(s for s, h in pages.items() if 'data-page="wiki"' in h)
live = {s for s in pages if s not in wiki and s not in unpub}

def target(slug):
    g = next((g for g in GAMES if slug.startswith(g + "-")), None)
    cands = []
    if g:
        if slug.endswith("-mission"): cands += [g + "-missions"]
        if slug.endswith("-cheat"): cands += [g + "-cheats"]
        if slug.endswith("-random-event"): cands += [g + "-random-events"]
        cands += [g + "-missions", g + "-cheats", g + "-guide", g]
    for h, s in pages.items():  # a live hub that links to it
        if h in live and h not in cands and re.search(r'href="/?' + re.escape(slug) + r'(?:\.html)?"', s) and re.search(r"-(missions|cheats|guide|guides|events|activities)$", h):
            cands.append(h)
    cands += ["guides"]
    return next(c for c in cands if c in live)

for s in wiki: unpub[s] = target(s)
for s in wiki: os.remove(os.path.join(SITE, s + ".html"))

# unlink everywhere
if unpub:
    alt = "|".join(re.escape(s) for s in sorted(unpub, key=len, reverse=True))
    A = r'<a\b[^>]*\bhref="(?:/|https://gamerbhai\.com/)?(?:' + alt + r')(?:\.html)?"[^>]*>(?:(?!</a>).)*</a>'
    rx = [(re.compile(A + r"\s*·\s*", re.S), ""), (re.compile(r"\s*·\s*" + A, re.S), ""),
          (re.compile(r"<li\b[^>]*>\s*" + A + r"\s*</li>", re.S), ""),
          (re.compile(r'<a\b[^>]*class="[^"]*glass[^"]*"[^>]*\bhref="/?(?:' + alt + r')(?:\.html)?"[^>]*>(?:(?!</a>).)*</a>', re.S), ""),
          (re.compile(r'<a\b[^>]*\bhref="/?(?:' + alt + r')(?:\.html)?"[^>]*class="[^"]*glass[^"]*"[^>]*>(?:(?!</a>).)*</a>', re.S), "")]
    unwrap = re.compile(r'<a\b[^>]*\bhref="(?:/|https://gamerbhai\.com/)?(?:' + alt + r')(?:\.html)?"[^>]*>((?:(?!</a>).)*)</a>', re.S)
    changed = 0
    for s in live:
        h0 = h = pages[s]
        if not any(x in h for x in unpub): continue
        for r, rep in rx: h = r.sub(rep, h)
        h = unwrap.sub(lambda m: m.group(1), h)
        if h != h0: open(os.path.join(SITE, s + ".html"), "w", encoding="utf-8").write(h); changed += 1
else: changed = 0

# _redirects block
rp = os.path.join(SITE, "_redirects"); r = open(rp, encoding="utf-8").read()
r = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", "", r, flags=re.S).rstrip("\n") + "\n"
if unpub:
    r += BEGIN + "\n" + "".join(f"/{s} /{t} 301\n" for s, t in sorted(unpub.items())) + END + "\n"
open(rp, "w", encoding="utf-8").write(r)
json.dump(unpub, open(STORE, "w", encoding="utf-8"), indent=1, sort_keys=True)
print(f"unpublished {len(wiki)} wiki pages now, {len(unpub)} total in redirects; unlinked on {changed} pages")
# 23 Dec 2026: the thin pages Talha chose to remove (tools/removed_thin.json) go last, together with the .html rule.
import subprocess
subprocess.run([sys.executable, "-I", os.path.join(HERE, "unpublish_thin.py"), SITE], check=True)
