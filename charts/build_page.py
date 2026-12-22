"""Builds index.html from the CSV snapshots. Every number on the page is computed here from the CSVs.
Run:  python build_page.py          -> index.html (images from ./charts)
      python build_page.py embed    -> index_embedded.html (images inside the file)"""
import sys, re, html, base64, pandas as pd
EMBED = len(sys.argv) > 1 and sys.argv[1] == "embed"
d = pd.read_csv("data_centers.csv").fillna("")
dr = pd.read_csv("drought_by_county.csv")
esc = lambda s: html.escape(str(s))

def img(name, alt):
    p = f"charts/{name}"
    if EMBED:
        p = "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()
    return f'<img src="{p}" alt="{esc(alt)}" loading="lazy">'

def links(*cols_row):
    out = []
    for c in cols_row:
        for u in re.findall(r"https?://[^\s;,\"]+", str(c)):
            if u not in out: out.append(u)
    return out

n = len(d)
n_ver = int((d.verification_status == "verified").sum())
n_amt = int((d.water_use.astype(str) != "").sum())
n_cool = int((d.cooling_type != "").sum())
n_src = int((d.water_source != "").sum())
n_future = int((d.future_water_use.astype(str) != "").sum())

rows = []
for i, r in d.iterrows():
    amt = "No amount found"
    if str(r.water_use) != "":
        amt = f"{r.water_use} {r.water_unit}".strip()
        if str(r.water_status).startswith("reported as more than"): amt = "more than " + amt
        if str(r.water_year) not in ("", "nan"): amt += f" ({str(r.water_year).replace('.0','')})"
    ls = links(r.location_source_link, r.water_use_source_link, r.water_source_link, r.future_source_link, r.cooling_source_link, r.site_size_source_link)
    ltxt = " ".join(f'<a href="{esc(u)}" target="_blank" rel="noopener">source {k+1}</a>' for k, u in enumerate(ls))
    status = r.verification_status
    mw = f"{r.site_size_MW:g} MW" if str(r.site_size_MW) != "" else "not found"
    rows.append(f'''<tr class="site" data-status="{status}" data-text="{esc((r['name']+' '+r.city+' '+r.county).lower())}">
<td><b>{esc(r['name'])}</b><br><span class="mut">{esc(r.city)}</span></td>
<td>{esc(r.county)}</td>
<td>{esc(amt)}<br><span class="mut">{esc(r.water_status)}</span></td>
<td>{esc(r.cooling_type) or '<span class="mut">not found</span>'}</td>
<td><span class="tag {status}">{status}</span></td>
<td><button class="more" aria-expanded="false">details</button></td></tr>
<tr class="detail" hidden><td colspan="6">
<p><b>Water source:</b> {esc(r.water_source) or 'not found'}</p>
<p><b>Site size:</b> {esc(mw)} {esc(r.site_size_note)}</p>
<p><b>Why this status:</b> {esc(r.verification_note)}</p>
<p><b>Gaps:</b> {esc(r.gaps)}</p>
<p><b>Checked:</b> {esc(r.date_checked)[:10]} &nbsp; {ltxt}</p></td></tr>''')

g = d[d.water_consumed_same_unit.astype(str) != ""].copy()
for c in ["water_use", "water_consumed_same_unit", "water_sent_back_calculated"]:
    g[c] = pd.to_numeric(g[c], errors="coerce")
gw, gc = g.water_use.sum(), g.water_consumed_same_unit.sum()

css = """
:root{--ink:#191919;--mut:#666;--line:#e6e6e6;--blue:#257de0;--orange:#f47230}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:#fff}
main{max-width:1000px;margin:0 auto;padding:24px 18px 60px}h1{font-size:30px;margin:.2em 0}h2{font-size:22px;margin:2em 0 .4em;border-top:1px solid var(--line);padding-top:1em}
.lead{font-size:18px;color:#333}.mut{color:var(--mut);font-size:13px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:18px 0}
.stat{border:1px solid var(--line);border-radius:8px;padding:12px 14px}.stat b{display:block;font-size:30px;color:var(--blue)}
img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:6px}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}
th{position:sticky;top:0;background:#fafafa}.tag{padding:2px 8px;border-radius:10px;font-size:12px;border:1px solid}
.tag.verified{color:#0b6b2c;border-color:#0b6b2c}.tag.unverified{color:#8a4b00;border-color:#8a4b00}
.detail td{background:#fafafa;font-size:14px}.detail p{margin:.3em 0}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.bar button,.more{font:inherit;font-size:14px;padding:5px 12px;border:1px solid #bbb;background:#fff;border-radius:6px;cursor:pointer}
.bar button.on{background:var(--ink);color:#fff;border-color:var(--ink)}.bar input{font:inherit;padding:5px 10px;border:1px solid #bbb;border-radius:6px;min-width:200px}
.box{background:#f6f9fe;border-left:4px solid var(--blue);padding:10px 14px;margin:14px 0}
a{color:#0b5cad}footer{margin-top:3em;color:var(--mut);font-size:13px}
@media(max-width:700px){table,thead,tbody,tr,td{display:block}thead{display:none}tr.site{border-top:2px solid var(--line);padding-top:6px}}
"""
js = """
const f={s:'all',q:''};
function apply(){document.querySelectorAll('tr.site').forEach(r=>{
 const ok=(f.s==='all'||r.dataset.status===f.s)&&r.dataset.text.includes(f.q);
 r.hidden=!ok; const d=r.nextElementSibling; if(!ok) d.hidden=true;});}
document.querySelectorAll('.bar button').forEach(b=>b.onclick=()=>{f.s=b.dataset.s;
 document.querySelectorAll('.bar button').forEach(x=>x.classList.toggle('on',x===b));apply();});
document.getElementById('q').oninput=e=>{f.q=e.target.value.toLowerCase();apply();};
document.querySelectorAll('.more').forEach(b=>b.onclick=()=>{const d=b.closest('tr').nextElementSibling;
 d.hidden=!d.hidden;b.setAttribute('aria-expanded',!d.hidden);});
"""
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Texas Data Center Water Tracker</title><style>{css}</style></head><body><main>
<h1>Texas Data Center Water Tracker</h1>
<p class="lead">Big data centers use water to cool their computers, and some of it evaporates. In some places that water can come from the same sources a town uses for homes. This page shows what is publicly known about water use at {n} Texas data center sites, and what is still missing.</p>
<p class="mut">Snapshot of 2026-12-22. Every value in the table has a source link and a date checked. A blank means no source was found. It does not mean zero.</p>
<div class="stats">
<div class="stat"><b>{n}</b>sites tracked</div>
<div class="stat"><b>{n_amt}</b>have a water amount ({n-n_amt} have none)</div>
<div class="stat"><b>{n_ver}</b>rows verified against a primary source ({n-n_ver} not yet)</div>
<div class="stat"><b>{n_cool}</b>have a stated cooling type</div></div>
<div class="box"><b>Main finding:</b> the water amounts are mostly not public. Only {n_amt} of {n} sites have any figure, and the figures are different kinds (a company report, a range with no named source, a news article), so this page does not rank sites by water use.</div>

<h2>What is known and what is missing</h2>
{img('1_whats_known.png','Bar chart of how many of the 16 sites have each kind of information')}

<h2>The sites</h2>
<div class="bar"><button class="on" data-s="all">All {n}</button><button data-s="verified">Verified {n_ver}</button><button data-s="unverified">Unverified {n-n_ver}</button><input id="q" placeholder="Search name, city or county" aria-label="Search"></div>
<table><thead><tr><th>Site</th><th>County</th><th>Water use reported</th><th>Cooling</th><th>Status</th><th></th></tr></thead><tbody>
{''.join(rows)}
</tbody></table>
<p class="mut">Verified means every filled key value (the county, and the water amount if there is one) comes from a primary source that was opened: a government record or the company's own page or report. Unverified means at least one of those rests on a news article, a directory page or a second-hand source.</p>

<h2>Withdrawn versus consumed (Google only)</h2>
<p>Water taken in is not the same as water used up. Some goes back to the source. Only Google's 2025 environmental report gives both numbers. Across its four Texas sites it withdrew {gw:.1f} million gallons and consumed {gc:.1f} million gallons ({gc/gw*100:.1f} percent). The Wilmer and Pflugerville rows are marked unverified (county and site link, see the notes).</p>
{img('2_google_withdrawn_consumed.png','Stacked bars of Google water withdrawn, split into consumed and sent back, for four Texas sites')}

<h2>Drought where the sites sit</h2>
<p>Share of each county's area in drought for the week of 2026-12-15 to 2026-12-21, from the US Drought Monitor. This is a county average. It does not say where a site gets its water or how much its city or aquifer has left.</p>
{img('3_drought_by_county.png','Bar chart of drought share in the 13 counties')}
{img('5_county_map.png','Map of Texas counties with a tracked data center, shaded by severe drought')}
{img('4_drought_trend_12_weeks.png','Small charts of the 12 week drought trend in each county')}

<h2>What this page cannot tell you</h2>
<ul>
<li>It is not a complete list of Texas data centers. {n} sites are in the table. A longer list of leads is in the repository and is mostly unchecked.</li>
<li>Permitted or planned water amounts are not actual use. Only {n_future} sites have one and all are second-hand.</li>
<li>Withdrawal, discharge and consumption are different things. Sites are not compared when they report different ones.</li>
<li>The map places sites by county, not by exact location. The data holds no site coordinates.</li>
<li>The numbers come from company reports, government records and news articles at the dates shown. Anything could have changed since.</li>
</ul>

<h2>Data and method</h2>
<p>Data is collected by hand from public sources and saved as CSV files in the repository: <code>data_centers.csv</code>, <code>drought_by_county.csv</code>, <code>drought_weekly_long.csv</code>, <code>leads_to_check.csv</code> and <code>state_tax_list.csv</code>. Drought data: US Drought Monitor county statistics (cumulative percent of area), retrieved 2026-12-22. County outlines: plotly/datasets <code>geojson-counties-fips.json</code>, US Census based. The analysis is in <code>phase2_analysis.ipynb</code> and the charts are made by <code>make_charts.py</code>.</p>
<footer>Built by Charitha Ande, UNT MS Data Science. Page generated from the CSV files by <code>build_page.py</code>.</footer>
</main><script>{js}</script></body></html>"""
open("index_embedded.html" if EMBED else "index.html", "w").write(page)
print("ok", n, n_ver, n_amt, n_cool, n_src, n_future, round(gw,1), round(gc,1))
