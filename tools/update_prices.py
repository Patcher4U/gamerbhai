"""Refresh GTA 6 local prices on every page with today's USD exchange rates (free open.er-api.com, no key).
  python -I tools/update_prices.py gta6-site
Updates: data-usd/data-cur price chips, the page currency's amounts in titles/meta/FAQ text, "1 USD = x CUR",
the rate date, and sitemap lastmod of the country price pages.
Real store prices (India, Netherlands, South Korea and others) are plain text without data-usd, so this script and app.js leave them alone. Prints "changed N" when files were rewritten.
"""
import json, os, re, sys, urllib.request
from datetime import datetime, timezone
SITE = sys.argv[1] if len(sys.argv) > 1 else "gta6-site"
data = json.load(urllib.request.urlopen("https://open.er-api.com/v6/latest/USD", timeout=30))
assert data.get("result") == "success", data
R = data["rates"]
day = datetime.fromtimestamp(data["time_last_update_unix"], timezone.utc)
DATE = f"{day.day} {day:%B %Y}"; ISO = day.strftime("%Y-%m-%d")
fmt = lambda v: f"{round(v):,}" if v >= 1000 else f"{v:,.2f}"
CHIP = re.compile(r'data-usd="([\d.]+)" data-cur="([A-Z]{3})">([A-Z]{3}) ([\d,.]+)')
changed, price_pages = 0, []
for f in sorted(os.listdir(SITE)):
    if not f.endswith(".html"): continue
    p = os.path.join(SITE, f); s = open(p, encoding="utf-8").read()
    if 'data-cur="' not in s: continue
    o = s
    if f.startswith("gta-6-price-in-"):
        price_pages.append(f[:-5])
        chips = CHIP.findall(s)
        if chips:
            cur = chips[0][1]
            if cur in R:
                # the page's own currency: replace every "CUR old" amount (title, meta, FAQ text) for each edition
                for usd, c, _, old in {(u, c, x, o2) for u, c, x, o2 in chips if c == cur}:
                    s = s.replace(f"{cur} {old}", f"{cur} {fmt(float(usd) * R[cur])}")
                s = re.sub(r"1 USD = [\d.,]+ " + cur, f"1 USD = {R[cur]:.4f} {cur}", s)
                s = re.sub(r"(rate on |exchange rate on )\d{1,2} [A-Z][a-z]+ \d{4}", lambda m: m.group(1) + DATE, s)
    s = CHIP.sub(lambda m: f'data-usd="{m.group(1)}" data-cur="{m.group(2)}">{m.group(3)} {fmt(float(m.group(1)) * R[m.group(2)])}' if m.group(2) in R else m.group(0), s)
    if s != o: open(p, "w", encoding="utf-8").write(s); changed += 1
sm_path = os.path.join(SITE, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read(); o = sm
for slug in price_pages:
    sm = re.sub(r"(<loc>https://gamerbhai\.com/" + re.escape(slug) + r"(?:\.html)?</loc><lastmod>)[\d-]+", lambda m: m.group(1) + ISO, sm)
if sm != o: open(sm_path, "w", encoding="utf-8").write(sm)
print(f"changed {changed}" if changed else "unchanged", "rates", DATE)
