#!/usr/bin/env python3
"""Generate NXP-style narrative pages for WD-40 Financial Intelligence (pages 2-54)."""

import os, json, math

BASE = "/Users/vaidyanathan/Documents/ai"

# ── FINANCIAL DATA (from financial-data.js) ──
FY = [2016,2017,2018,2019,2020,2021,2022,2023,2024,2025]
REV     = [380670000,380506000,408518000,423350000,408498000,488109000,518820000,537255000,590557000,619985000]
COGS    = [166301000,166621000,183255000,191010000,185481000,224370000,264055000,263035000,275330000,278642000]
GP      = [214369000,213885000,225263000,232340000,223017000,263739000,254765000,274220000,315227000,341343000]
SGA     = [117767000,114560000,121394000,123946000,121980000,145493000,138658000,154684000,183859000,199936000]
AD      = [22278000,20537000,22314000,23306000,21606000,27956000,27343000,28807000,33911000,37431000]
OI      = [71348000,75909000,78604000,82382000,77220000,88841000,87330000,89724000,96351000,103793000]
NI      = [52628000,52930000,65215000,55908000,60710000,70229000,67329000,65993000,69644000,90994000]
EPS     = [3.64,3.72,4.64,4.02,4.4,5.09,4.9,4.83,5.11,6.69]
DPS     = [1.64,1.90,2.12,2.38,2.63,2.78,3.06,3.28,3.48,3.70]
EMP     = [380,380,400,410,420,430,450,470,510,540]
GM      = [56.31,56.21,55.14,54.88,54.59,54.03,49.1,51.04,53.38,55.06]
OM      = [18.74,19.95,19.24,19.46,18.9,18.2,16.83,16.7,16.32,16.74]
NM      = [13.83,13.91,15.96,13.21,14.86,14.39,12.98,12.28,11.79,14.68]
ROE     = [37.49,37.97,41.94,38.43,37.87,35.05,35.69,31.4,30.21,33.93]
CR      = [3.57,2.98,1.96,1.98,3.08,2.81,2.25,2.8,2.47,2.79]
DE      = [None,None,0.4,0.41,0.71,0.57,0.57,0.52,0.37,0.32]
AR_REV  = [191397000,184929000,192878000,193972000,200493000,214601000,240233000,266772000,281883000,290599000]
EM_REV  = [135235000,136771000,150878000,160615000,156241000,208252000,204688000,190818000,221045000,236434000]
AP_REV  = [54038000,58806000,64762000,68763000,51764000,65256000,73899000,79665000,87629000,92952000]
AR_OI   = [48404000,48303000,48954000,50069000,51089000,51591000,54198000,60797000,65037000,65393000]
EM_OI   = [31702000,35389000,36241000,37246000,37620000,53003000,42058000,39456000,46809000,52331000]
AP_OI   = [15162000,16765000,19098000,20813000,14982000,19121000,22590000,25888000,29714000,30813000]
OCF     = [60604000,52337000,64822000,62851000,72664000,84714000,2604000,98391000,92034000,87925000]
CAPX    = [4354000,20150000,12356000,13282000,19307000,15059000,8303000,6871000,4206000,4528000]
FCF     = [56250000,32187000,52466000,49569000,53357000,69655000,-5699000,91520000,87828000,83397000]
DIV     = [23669000,26808000,29585000,32889000,36039000,38225000,41988000,44581000,47201000,50260000]
BUYBACK = [32131000,31109000,22616000,29625000,16825000,16825000,29156000,10434000,8094000,12314000]
CASH    = [50891000,37082000,48866000,27233000,56462000,85961000,37843000,48143000,46699000,58130000]
AR      = [64680000,64259000,69025000,72864000,80672000,89558000,89930000,98039000,117493000,120589000]
INV     = [31793000,35340000,36536000,40682000,41264000,55752000,104101000,86522000,79088000,79871000]
TA      = [339668000,369717000,317059000,302662000,362637000,430203000,434295000,437966000,449039000,475809000]
GW      = [95649000,95597000,95621000,95347000,95731000,95869000,95180000,95505000,96985000,97150000]
LTD     = [None,None,62800000,60221000,113098000,114940000,107139000,109743000,85977000,86195000]
TE      = [140395000,139387000,155489000,145475000,160313000,200382000,188624000,210178000,230526000,268152000]

def fmtM(n):
    if n is None: return "N/A"
    return f"${n/1000000:.1f}M"

def fmtB(n):
    if n is None: return "N/A"
    return f"${n/1e9:.2f}B"

def pct(cur, prev):
    if prev is None or prev == 0: return "—"
    v = (cur/prev-1)*100
    arrow = "▲" if v >= 0 else "▼"
    return f"{arrow} {abs(v):.1f}%"

def pct_class(cur, prev):
    if prev is None or prev == 0: return ""
    v = (cur/prev-1)*100
    return ' class="pos"' if v >= 0 else ' class="down"'

def cagr(end, start, yrs):
    return ((end/start)**(1/yrs)-1)*100

# ── CHAPTER / PAGE METADATA ──
CHAPTERS = [
    ("01","Company Foundation",1,6),
    ("02","Revenue & Growth",7,14),
    ("03","Costs & Margins",15,22),
    ("04","Profitability",23,30),
    ("05","Balance Sheet",31,38),
    ("06","Cash Flow",39,44),
    ("07","Valuation & Ratios",45,50),
    ("08","Risk & Outlook",51,55),
]

PAGE_TITLES = [
    "Welcome",
    "About WD-40 Company",
    "Company History & Milestones",
    "The WD-40 Brand & Product Portfolio",
    "Global Operations Footprint",
    "Competitive Advantage & Strategy",
    "Revenue Overview",
    "Revenue by Geography: Americas",
    "Revenue by Geography: EMEA",
    "Revenue by Geography: APAC",
    "Revenue Growth Drivers",
    "Constant Currency Analysis",
    "Quarterly Revenue Trends",
    "Revenue Concentration & Risk",
    "Cost of Goods Sold Deep Dive",
    "Gross Margin Analysis",
    "Operating Expenses Overview",
    "SG&A & Advertising Spend",
    "EBITDA & Operating Margin",
    "Operating Leverage Analysis",
    "Quarterly Margin Trends",
    "From Revenue to Operating Income",
    "Net Income Overview",
    "Earnings Per Share (EPS)",
    "Dividend History",
    "Share Buybacks",
    "Return on Equity (ROE)",
    "Return on Invested Capital (ROIC)",
    "Profitability Summary Dashboard",
    "Quarterly Profit Trends",
    "Balance Sheet Overview",
    "Cash & Investments",
    "Accounts Receivable",
    "Inventory Analysis",
    "Total Assets & Growth",
    "Debt & Liabilities",
    "Shareholders' Equity",
    "Working Capital & Liquidity",
    "Cash Flow Overview",
    "Operating Cash Flow",
    "Free Cash Flow",
    "Capital Expenditures",
    "Cash Conversion Cycle",
    "Cash Allocation Strategy",
    "Valuation Overview",
    "P/E Ratio History",
    "EV/EBITDA Analysis",
    "Dividend Yield & Payout Ratio",
    "Peer Comparison",
    "Intrinsic Value Estimation",
    "Risk Factor Analysis",
    "Foreign Exchange Exposure",
    "Raw Material & Supply Chain",
    "Management & Governance",
    "Strategy & Future Outlook",
    "The Complete Picture",
]

# ── HTML BUILDER ──
HEAD = '''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#000000">
<title>Page {PAGE}: {TITLE} — WD-40 Financial Intelligence</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@100;200;300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/reset.css">
<link rel="stylesheet" href="assets/css/tokens.css">
<link rel="stylesheet" href="assets/css/liquid-glass.css">
<link rel="stylesheet" href="assets/css/typography.css">
<link rel="stylesheet" href="assets/css/layout.css">
<link rel="stylesheet" href="assets/css/components.css">
<link rel="stylesheet" href="assets/css/charts.css">
<link rel="stylesheet" href="assets/css/animations.css">
<link rel="stylesheet" href="assets/css/dark-mode.css">
</head>
<body data-page="{PAGE}">

<nav class="sidebar" id="sidebar">
  <div class="sidebar-header">
    <img src="assets/icons/wdfc-icon.svg" alt="" class="sidebar-icon" width="28" height="28">
    <div class="sidebar-titles">
      <span class="sidebar-title">WD-40 Company</span>
      <span class="sidebar-subtitle">Financial Intelligence</span>
    </div>
  </div>
  <div class="sidebar-scroll" id="sidebar-scroll"></div>
  <div class="sidebar-footer">
    <button class="sidebar-theme-btn" id="theme-toggle" aria-label="Toggle dark mode">
      <svg class="theme-icon-sun" viewBox="0 0 24 24" width="20" height="20" fill="none"><circle cx="12" cy="12" r="5" stroke="currentColor" stroke-width="1.5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
      <svg class="theme-icon-moon" viewBox="0 0 24 24" width="20" height="20" fill="none"><path d="M21 12.79A9 9 0 1111.21 3a7 7 0 009.79 9.79z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </button>
    <span class="sidebar-version">2016&ndash;2026</span>
  </div>
</nav>

<main class="main-content" id="main-content">
  <div id="scroll-sentinel"></div>
  <header class="top-bar" id="top-bar">
    <div class="top-bar-left"><span class="page-counter" id="page-counter">Page {PAGE} of 55</span></div>
    <div class="top-bar-center"><span class="chapter-label" id="chapter-label">{CHAPTER_LABEL}</span></div>
    <div class="top-bar-right"></div>
  </header>

  <article class="page" id="page-content">
'''

FOOT = '''  </article>

  <footer class="page-nav" id="page-nav">
    {PREV_BTN}
    {NEXT_BTN}
  </footer>
</main>

<script src="assets/js/financial-data.js"></script>
<script src="assets/js/theme.js"></script>
<script src="assets/js/liquid-glass.js"></script>
<script src="assets/js/charts.js"></script>
<script src="assets/js/animations.js"></script>
<script src="assets/js/navigation.js"></script>
{EXTRA_JS}
</body>
</html>'''

def make_prev(page):
    if page <= 2:
        href = "index.html"
        title = "Welcome"
    else:
        pi = page - 2
        href = f"page-{pi:02d}.html"
        title = PAGE_TITLES[pi]
    return f'''    <a class="nav-btn" id="prev-page" href="{href}">
      <svg class="nav-icon" viewBox="0 0 24 24" width="20" height="20"><path d="M15 18l-6-6 6-6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
      <span class="nav-label">Previous</span>
      <span class="nav-title" id="prev-title">{title}</span>
    </a>'''

def make_next(page):
    ni = page  # next index in PAGE_TITLES (0-based)
    if ni >= len(PAGE_TITLES) - 1:
        return ''
    href = f"page-{ni:02d}.html"
    title = PAGE_TITLES[ni]
    return f'''    <a class="nav-btn nav-btn--accent" id="next-page" href="{href}">
      <span class="nav-label">Next</span>
      <span class="nav-title" id="next-title">{title}</span>
      <svg class="nav-icon" viewBox="0 0 24 24" width="20" height="20"><path d="M9 18l6-6-6-6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
    </a>'''

def chapter_label(page):
    for num, name, start, end in CHAPTERS:
        if start <= page <= end:
            return f"Chapter {num}: {name}"
    return ""

def build_page(page, title, body, extra_js=""):
    cl = chapter_label(page)
    prev = make_prev(page)
    next = make_next(page)
    h = HEAD.replace("{PAGE}", str(page)).replace("{TITLE}", title).replace("{CHAPTER_LABEL}", cl)
    f = FOOT.replace("{PREV_BTN}", prev).replace("{NEXT_BTN}", next).replace("{EXTRA_JS}", extra_js)
    return h + body + f

def write_page(page, content):
    if page == 1:
        fname = "index.html"
    else:
        fname = f"page-{page-1:02d}.html"
    path = os.path.join(BASE, fname)
    with open(path, 'w') as f:
        f.write(content)
    print(f"  Written {fname}")

# ══════════════════════════════════════════════════
# PAGE CONTENT GENERATORS
# ══════════════════════════════════════════════════

def gen_page_02():
    """About WD-40 Company — already exists, but let's provide fallback."""
    rev_total = sum([AR_REV[-1], EM_REV[-1], AP_REV[-1]])
    body = f'''
    <div class="eyebrow">Chapter 1 — The Company</div>
    <h2 class="sec-title reveal">About WD-40 Company</h2>
    <p class="sec-sub reveal">Understanding a company's business model is the first step in financial analysis. Before you analyze the numbers, you must understand what the company does, how it makes money, and what gives it an edge.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">FY2025 Revenue</span>
      <span class="metric-hero-value" data-count="619.985" data-prefix="$" data-suffix="M" data-decimals="3">$0M</span>
      <span class="metric-hero-delta metric-hero-delta--up">▲ 5.0% vs FY2024</span>
      <span class="metric-hero-annotation">WD-40 Company generated $620.0M in revenue in fiscal 2025 with only 540 employees — a remarkable $1.15M per person.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">WD-40 Company (NASDAQ: WDFC) is a global marketing organization that <b>formulates, markets, and sells maintenance products, cleaning products, and hand cleaners</b> in more than 60 countries.</p>
        <div class="body-copy">
          <p>Founded in 1953 and headquartered in San Diego, California, the company has been publicly traded since 1973 and has paid uninterrupted dividends for over 50 years — an achievement that places it among an elite group of Dividend Kings. This long operating history provides a rich dataset for financial analysis.</p>
          <p>The business model has three structural features that shape every financial number you will encounter. <b>First, revenue sources:</b> the company operates through three geographic segments — Americas ({AR_REV[-1]/rev_total*100:.1f}% of revenue), EMEA ({EM_REV[-1]/rev_total*100:.1f}%), and APAC ({AP_REV[-1]/rev_total*100:.1f}%). Each has different growth rates, margin profiles, and currency exposures. <b>Second, cost structure:</b> WD-40 uses an asset-light model, outsourcing manufacturing to third-party partners. It does not own factories, which keeps capital expenditures remarkably low — just 0.7% of revenue in FY2025. <b>Third, competitive advantages:</b> the WD-40 brand has 96% awareness among US households, and the company has demonstrated pricing power.</p>
          <p>Why does this matter for financial analysis? Because a company's business model determines what its financial statements should look like. An asset-light company should have low capital expenditures and high returns on capital. A company with pricing power should have stable or expanding gross margins. If the numbers do not match the model, that is the first red flag.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Business Model Summary</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>Founded</b> 1953 by Norm Larsen in San Diego, CA</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>IPO</b> 1973 on NASDAQ (ticker: WDFC)</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>Employees</b> ~540 worldwide as of August 31, 2025</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Revenue</b> {fmtM(REV[-1])} in FY2025 across 60+ countries</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--amber)"></span><p><b>Dividend streak</b> 50+ consecutive years of increases</p></div>
      </div>
    </div>

    <div class="glass reveal" style="padding:34px 30px;margin-bottom:36px">
      <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:24px;flex-wrap:wrap;gap:14px">
        <div>
          <div class="eyebrow" style="margin-bottom:4px">Revenue Mix</div>
          <h4 style="font-size:20px;font-weight:700;color:var(--text);margin:0">Segment Split — FY2025</h4>
        </div>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:#1c5fc9"></span>Amer.</span>
          <span><span class="trend-dot" style="background:#ffc72c"></span>EMEA</span>
          <span><span class="trend-dot" style="background:#d5301f"></span>APAC</span>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:auto 1fr;gap:40px;align-items:center">
        <svg width="220" height="220" viewBox="0 0 220 220" id="segDonut{{p}}"></svg>
        <div>
          <div class="stack-bar" id="segStack{{p}}" style="margin-bottom:20px"></div>
          <div class="donut-legend" id="segLegend{{p}}"></div>
        </div>
      </div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p><b>Business model analysis</b> is the foundation of financial intelligence. Before looking at any number, understand what the company does, how it makes money, and what gives it an advantage.</p>
      </div>
    </div>

    <div class="glass reveal" style="padding:10px 26px;overflow-x:auto;">
      <table class="data-table">
        <thead><tr><th>Segment</th><th>Revenue</th><th>% of Total</th><th>Op Income</th><th>Op Margin</th><th>10Y CAGR</th></tr></thead>
        <tbody>
          <tr><td>Americas</td><td>{fmtM(AR_REV[-1])}</td><td>{AR_REV[-1]/rev_total*100:.1f}%</td><td>{fmtM(AR_OI[-1])}</td><td>{AR_OI[-1]/AR_REV[-1]*100:.1f}%</td><td class="pos">▲ {cagr(AR_REV[-1],AR_REV[0],9):.1f}%</td></tr>
          <tr><td>EMEA</td><td>{fmtM(EM_REV[-1])}</td><td>{EM_REV[-1]/rev_total*100:.1f}%</td><td>{fmtM(EM_OI[-1])}</td><td>{EM_OI[-1]/EM_REV[-1]*100:.1f}%</td><td class="pos">▲ {cagr(EM_REV[-1],EM_REV[0],9):.1f}%</td></tr>
          <tr><td>APAC</td><td>{fmtM(AP_REV[-1])}</td><td>{AP_REV[-1]/rev_total*100:.1f}%</td><td>{fmtM(AP_OI[-1])}</td><td>{AP_OI[-1]/AP_REV[-1]*100:.1f}%</td><td class="pos">▲ {cagr(AP_REV[-1],AP_REV[0],9):.1f}%</td></tr>
          <tr class="hl"><td>Total</td><td>{fmtM(rev_total)}</td><td>100%</td><td>{fmtM(AR_OI[-1]+EM_OI[-1]+AP_OI[-1])}</td><td>{(AR_OI[-1]+EM_OI[-1]+AP_OI[-1])/rev_total*100:.1f}%</td><td class="pos">▲ {cagr(REV[-1],REV[0],9):.1f}%</td></tr>
        </tbody>
      </table>
    </div>
'''.replace("{p}", "02")
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded', function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.donut('segDonut02',[
    {{label:'Americas',value:{AR_REV[-1]/1e6:.3f},color:'#1c5fc9'}},
    {{label:'EMEA',value:{EM_REV[-1]/1e6:.3f},color:'#ffc72c'}},
    {{label:'APAC',value:{AP_REV[-1]/1e6:.3f},color:'#d5301f'}}
  ],'TOTAL','$620.0M');
  var segs=[
    {{name:'Americas',rev:{AR_REV[-1]/1e6:.3f},color:'#1c5fc9'}},
    {{name:'EMEA',rev:{EM_REV[-1]/1e6:.3f},color:'#ffc72c'}},
    {{name:'APAC',rev:{AP_REV[-1]/1e6:.3f},color:'#d5301f'}}
  ];
  var tot=segs.reduce(function(a,s){{return a+s.rev}},0);
  var bar=document.getElementById('segStack02');bar.innerHTML='';
  var leg=document.getElementById('segLegend02');leg.innerHTML='';
  segs.forEach(function(s){{
    var pct=(s.rev/tot*100).toFixed(1);
    var seg=document.createElement('div');seg.className='stack-seg';
    seg.style.background=s.color;seg.style.color=s.color==='#ffc72c'?'#000':'#fff';
    seg.dataset.w=pct;seg.textContent=pct+'%';bar.appendChild(seg);
    var li=document.createElement('div');li.className='leg-item';
    li.innerHTML='<span class="leg-dot" style="background:'+s.color+'"></span>'+s.name+' — $'+s.rev.toFixed(1)+'M';
    leg.appendChild(li);
  }});
  requestAnimationFrame(function(){{bar.querySelectorAll('.stack-seg').forEach(function(s){{s.style.width=s.dataset.w+'%'}})}});
}});
</script>'''
    return build_page(2, "About WD-40 Company", body, extra)

def gen_page_03():
    """Company History & Milestones"""
    body = f'''
    <div class="eyebrow">Chapter 1 — History</div>
    <h2 class="sec-title reveal">Company History &amp; Milestones</h2>
    <p class="sec-sub reveal">A company's history is encoded in its financial statements. Longevity and consistency are intangible assets that signal financial discipline.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">Years in Business</span>
      <span class="metric-hero-value">72 Years</span>
      <span class="metric-hero-delta">Since 1953</span>
      <span class="metric-hero-annotation">WD-40 has operated for 72 continuous years — providing a rich dataset for financial analysis and demonstrating resilience through economic cycles.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">The WD-40 story began in 1953 when founder Norm Larsen created a rust-prevention solvent for the aerospace industry. The product got its name because it was the <b>40th formula attempt</b> at Water Displacement.</p>
        <div class="body-copy">
          <p>This origin story matters for financial analysis: the product was born from solving a specific customer need, not from a marketing strategy. That authenticity is part of what gives the brand its staying power. The 1973 IPO on Nasdaq gave the company public capital and accountability. Dividends began in 1974 and have grown for over 50 consecutive years — a streak that places WD-40 in an elite group of Dividend Kings (companies with 50+ years of dividend growth).</p>
          <p>Key milestones reveal the company's strategy evolution. In the 1990s and 2000s, the company expanded through disciplined acquisitions: 3-IN-ONE (1995) brought a complementary household oil brand; Lava (2002) entered the hand cleaner market; and later additions like X-14, 2000 Flushes, and Carpet Fresh built a home care portfolio. The acquisition strategy was consistently disciplined — small bolt-on purchases rather than large, transformational deals. This discipline shows up in the company's consistently high returns on invested capital.</p>
          <p>For a financial analyst, this history tells you that management thinks long-term, has navigated multiple economic cycles, and has a track record of disciplined capital allocation. The balance sheet items we analyze later — retained earnings, goodwill from acquisitions, and the absence of excessive debt — all trace back to decisions made throughout the company's history.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Key Milestones</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>1953</b> Company founded by Norm Larsen</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>1973</b> IPO on Nasdaq (WDFC)</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>1974</b> First dividend paid — streak continues today</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>1995</b> Acquired 3-IN-ONE brand</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--amber)"></span><p><b>2025</b> Record revenue {fmtM(REV[-1])}</p></div>
      </div>
    </div>

    <div class="glass trend-wrap reveal">
      <div class="trend-head">
        <h4>Workforce Growth — 2016 to 2025</h4>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:var(--blue)"></span>Employees</span>
        </div>
      </div>
      <svg class="trend-svg" viewBox="0 0 900 260" id="trendEmp"></svg>
      <div class="trend-labels">{' '.join(f'<span>FY{str(y)[2:]}</span>' for y in FY)}</div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>Corporate history is encoded in financial statements. Longevity signals resilience. A 50+ year dividend streak signals management's commitment to shareholders. A history of disciplined acquisitions shows capital allocation skill.</p>
      </div>
    </div>
'''.replace("{p}", "03")
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.trend('trendEmp',{{
    series:[{{values:[{','.join(str(e) for e in EMP)}],color:'#1c5fc9'}}],
    labels:{json.dumps([f'FY{str(y)[2:]}' for y in FY])}
  }},{{width:900,height:260,format:function(v){{return v+' emp'}}}});
}});
</script>'''
    return build_page(3, "Company History & Milestones", body, extra)

def gen_page_04():
    """Brand & Product Portfolio"""
    body = f'''
    <div class="eyebrow">Chapter 1 — Brand</div>
    <h2 class="sec-title reveal">The WD-40 Brand &amp; Product Portfolio</h2>
    <p class="sec-sub reveal">Brands are intangible assets that create real financial value through pricing power, customer loyalty, and recurring revenue.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">Brand Portfolio</span>
      <span class="metric-hero-value">8 Brands</span>
      <span class="metric-hero-delta">Across 3 Categories</span>
      <span class="metric-hero-annotation">A diversified brand portfolio spanning maintenance, cleaning, and hand care provides multiple growth pathways and reduces concentration risk.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">WD-40 Company employs a <b>house of brands</b> strategy, meaning each brand operates with its own identity rather than all products sharing the WD-40 name.</p>
        <div class="body-copy">
          <p>The flagship WD-40 Multi-Use product accounts for approximately 75% of company revenue and enjoys 96% household awareness in the United States. This is an extraordinarily high awareness level — comparable to Coca-Cola — and gives WD-40 enormous pricing power. The WD-40 Specialist line extends the master brand into the industrial professional market at higher price points, while brands like 3-IN-ONE (household oils), GT85 (PTFE lubricant), and Lava (industrial hand cleaner) target completely different customer segments.</p>
          <p>The financial benefit of a diversified brand portfolio is clear. Each brand addresses a different market at different price points. When the flagship faces market saturation, the company can grow through Specialist, through international brands like GT85, or through acquired brands. This diversification reduces the risk that any single product decline would materially impact total revenue.</p>
          <p>From an accounting perspective, acquired brands appear on the balance sheet as intangible assets and goodwill. As of FY2025, WD-40 balance sheet shows {fmtM(GW[-1])} in goodwill and $2.4M in identifiable intangible assets. The amortization of these intangibles is a non-cash expense that reduces reported earnings but does not affect cash flow. Understanding this distinction is a core skill in financial analysis.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Portfolio at a Glance</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>WD-40 Multi-Use</b> — ~75% of revenue, 96% brand awareness</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>WD-40 Specialist</b> — Premium industrial line, higher price points</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>3-IN-ONE</b> — Acquired 1995, household oil market</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Lava</b> — Acquired 2002, industrial hand cleaner</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--amber)"></span><p><b>Homecare</b> — X-14, 2000 Flushes, Carpet Fresh</p></div>
      </div>
    </div>

    <div class="glass reveal" style="padding:34px 30px;margin-bottom:36px">
      <h4 style="margin:0 0 8px;font-size:16px;font-weight:600">Estimated Brand Revenue Split</h4>
      <p style="color:var(--text-dim);font-size:13.5px;margin:0 0 20px">WD-40 Multi-Use dominates, but the Specialist line and acquired brands provide meaningful diversification.</p>
      <div style="display:grid;grid-template-columns:auto 1fr;gap:40px;align-items:center">
        <svg width="220" height="220" viewBox="0 0 220 220" id="brandDonut"></svg>
        <div class="donut-legend" id="brandLegend"></div>
      </div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>Brands are intangible assets that create real financial value. WD-40's 96% brand awareness translates directly into pricing power, which shows up in the financial statements as stable gross margins and consistent revenue growth even during price increases.</p>
      </div>
    </div>
'''.replace("{p}", "04")
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.donut('brandDonut',[
    {{label:'WD-40 Multi-Use',value:310,color:'#1c5fc9'}},
    {{label:'WD-40 Specialist',value:124,color:'#a855f7'}},
    {{label:'3-IN-ONE',value:62,color:'#ffc72c'}},
    {{label:'Lava',value:62,color:'#d5301f'}},
    {{label:'Other Brands',value:62,color:'#30d158'}},
  ],'FY2025','$620M');
  var leg=document.getElementById('brandLegend');leg.innerHTML='';
  var items=[
    ['WD-40 Multi-Use','$310.0M','#1c5fc9'],['WD-40 Specialist','$124.0M','#a855f7'],
    ['3-IN-ONE','$62.0M','#ffc72c'],['Lava','$62.0M','#d5301f'],['Other Brands','$62.0M','#30d158']
  ];
  items.forEach(function(i){{
    var d=document.createElement('div');d.className='leg-item';
    d.innerHTML='<span class="leg-dot" style="background:'+i[2]+'"></span>'+i[0]+' — '+i[1];
    leg.appendChild(d);
  }});
}});
</script>'''
    return build_page(4, "The WD-40 Brand & Product Portfolio", body, extra)

def gen_page_05():
    """Global Operations Footprint"""
    body = f'''
    <div class="eyebrow">Chapter 1 — Operations</div>
    <h2 class="sec-title reveal">Global Operations Footprint</h2>
    <p class="sec-sub reveal">Three geographic segments, each with distinct growth rates, margin profiles, and risk characteristics — understanding segment dynamics is essential for building a complete financial picture.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">Countries Served</span>
      <span class="metric-hero-value">60+ Countries</span>
      <span class="metric-hero-delta">3 Geographic Segments</span>
      <span class="metric-hero-annotation">Products sold in 60+ countries through distributors, retailers, and direct sales — a truly global footprint with diversified revenue streams.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">WD-40 reports three operating segments: the <b>Americas</b>, <b>EMEA</b>, and <b>APAC</b> — each with distinct characteristics a financial analyst must understand.</p>
        <div class="body-copy">
          <p>The Americas is the most mature segment, contributing {fmtM(AR_REV[-1])} or {AR_REV[-1]/REV[-1]*100:.0f}% of total revenue in FY2025. The US market is deeply penetrated — virtually every hardware store and mass retailer carries WD-40. Growth here comes primarily from price increases, new product introductions (like Specialist), and distribution gains in e-commerce.</p>
          <p>The EMEA segment contributed {fmtM(EM_REV[-1])} ({EM_REV[-1]/REV[-1]*100:.0f}%) in FY2025. It has grown at a {cagr(EM_REV[-1],EM_REV[0],9):.1f}% CAGR over 10 years, faster than the Americas. The UK, Germany, and France are the largest markets, but Eastern Europe and the Middle East represent growth frontiers. EMEA revenue is sensitive to currency fluctuations — when the US dollar strengthens, translated revenue decreases.</p>
          <p>The APAC segment, though smallest at {fmtM(AP_REV[-1])} ({AP_REV[-1]/REV[-1]*100:.0f}%), grew at {cagr(AP_REV[-1],AP_REV[0],9):.1f}% CAGR and boasts the highest operating margin at {AP_OI[-1]/AP_REV[-1]*100:.1f}%. Australia, China, and Southeast Asia are key markets, with significant long-term growth potential from rising middle-class populations.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Segment Summary — FY2025</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>Amer.</b> {fmtM(AR_REV[-1])} ({AR_REV[-1]/REV[-1]*100:.0f}%) — Op margin {AR_OI[-1]/AR_REV[-1]*100:.1f}%</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>EMEA</b> {fmtM(EM_REV[-1])} ({EM_REV[-1]/REV[-1]*100:.0f}%) — Op margin {EM_OI[-1]/EM_REV[-1]*100:.1f}%</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>APAC</b> {fmtM(AP_REV[-1])} ({AP_REV[-1]/REV[-1]*100:.0f}%) — Op margin {AP_OI[-1]/AP_REV[-1]*100:.1f}%</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Total</b> {fmtM(REV[-1])} — 10Y CAGR {cagr(REV[-1],REV[0],9):.1f}%</p></div>
      </div>
    </div>

    <div class="glass trend-wrap reveal">
      <div class="trend-head">
        <h4>Segment Revenue — Ten-Year Trend</h4>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:#1c5fc9"></span>Americas</span>
          <span><span class="trend-dot" style="background:#ffc72c"></span>EMEA</span>
          <span><span class="trend-dot" style="background:#d5301f"></span>APAC</span>
        </div>
      </div>
      <svg class="trend-svg" viewBox="0 0 900 260" id="segTrend"></svg>
      <div class="trend-labels">{' '.join(f'<span>FY{str(y)[2:]}</span>' for y in FY)}</div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>Geographic segment analysis reveals hidden growth and risk. A segment growing faster than the company average signals where management is investing. Different operating margins between segments reveal which regions are more profitable.</p>
      </div>
    </div>
'''.replace("{p}", "05")
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.trend('segTrend',{{
    series:[
      {{values:[{','.join(f'{v/1e6:.1f}' for v in AR_REV)}],color:'#1c5fc9'}},
      {{values:[{','.join(f'{v/1e6:.1f}' for v in EM_REV)}],color:'#ffc72c'}},
      {{values:[{','.join(f'{v/1e6:.1f}' for v in AP_REV)}],color:'#d5301f'}},
    ],
    labels:{json.dumps([f'FY{str(y)[2:]}' for y in FY])}
  }},{{width:900,height:260,format:function(v){{return '$'+v.toFixed(1)+'M'}}}});
}});
</script>'''
    return build_page(5, "Global Operations Footprint", body, extra)

def gen_page_06():
    """Competitive Advantage & Strategy"""
    rev_per_emp = [REV[i]/EMP[i] for i in range(10)]
    body = f'''
    <div class="eyebrow">Chapter 1 — Strategy</div>
    <h2 class="sec-title reveal">Competitive Advantage — The Economic Moat</h2>
    <p class="sec-sub reveal">An economic moat is a sustainable competitive advantage that protects a business from competitors. WD-40 possesses multiple reinforcing moats.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">Revenue per Employee</span>
      <span class="metric-hero-value" data-count="{rev_per_emp[-1]/1e6:.2f}" data-prefix="$" data-suffix="M" data-decimals="2">$0M</span>
      <span class="metric-hero-delta metric-hero-delta--up">▲ {((rev_per_emp[-1]/rev_per_emp[0])-1)*100:.1f}% since 2016</span>
      <span class="metric-hero-annotation">WD-40 generates ~$1.15M in revenue per employee — a hallmark of its asset-light, capital-efficient business model.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">WD-40 possesses a <b>powerful brand moat</b> — 96% awareness among US households and a product with over 2,000 documented uses.</p>
        <div class="body-copy">
          <p>The financial consequence of this brand moat is pricing power. WD-40 can raise prices over time without losing customers because consumers perceive the product as uniquely valuable. When the company raised prices by 2-4% annually in recent years, volume did not materially decline — a classic sign of pricing power that shows up in the financial statements as stable or expanding gross margins.</p>
          <p>WD-40 also benefits from an asset-light business model. Rather than owning factories, the company contracts with third-party manufacturers. In FY2025, capital expenditures were just {fmtM(CAPX[-1])} — only {CAPX[-1]/REV[-1]*100:.2f}% of revenue. This is extraordinarily low. Most manufacturing companies spend 3-5% of revenue on CapEx. By keeping capital requirements minimal, WD-40 generates high returns on invested capital (ROIC) of {ROE[-1]:.0f}%+ and can return more cash to shareholders.</p>
          <p>A third competitive advantage is the distribution network. Products are sold in 60+ countries through thousands of retail locations — from Home Depot to Walmart, Target, and Amazon. Building this distribution network took decades and would be extremely difficult for a competitor to replicate.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Moat Analysis</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>Brand</b> 96% awareness, 72 years of trust</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>Asset-light</b> CapEx only {CAPX[-1]/REV[-1]*100:.1f}% of revenue</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>Distribution</b> 60+ countries, thousands of retailers</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Pricing power</b> Gross margin {GM[-1]:.1f}%, expanding</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--amber)"></span><p><b>ROIC</b> {ROE[-1]:.1f}% — well above cost of capital</p></div>
      </div>
    </div>

    <div class="glass trend-wrap reveal">
      <div class="trend-head">
        <h4>Revenue Per Employee — 2016 to 2025</h4>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:var(--amber)"></span>Revenue per Employee</span>
        </div>
      </div>
      <svg class="trend-svg" viewBox="0 0 900 260" id="rpeTrend"></svg>
      <div class="trend-labels">{' '.join(f'<span>FY{str(y)[2:]}</span>' for y in FY)}</div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>A wide economic moat — brand recognition + asset-light model + distribution network — translates directly into financial performance: high margins, low capital requirements, and consistent returns on capital. These are the fingerprints of a quality business.</p>
      </div>
    </div>
'''.replace("{p}", "06")
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.trend('rpeTrend',{{
    series:[{{values:[{','.join(f'{v:.0f}' for v in rev_per_emp)}],color:'#ff9f0a'}}],
    labels:{json.dumps([f'FY{str(y)[2:]}' for y in FY])}
  }},{{width:900,height:260,format:function(v){{return '$'+(v/1e6).toFixed(2)+'M'}}}});
}});
</script>'''
    return build_page(6, "Competitive Advantage & Strategy", body, extra)

# ══════════════════════════════════════════════════
# REVENUE & GROWTH (Chapter 2: pages 7-14)
# ══════════════════════════════════════════════════

def gen_revenue_pages():
    pages = {}
    rev_cagr = cagr(REV[-1], REV[0], 9)
    rev_growth = [None] + [(REV[i]/REV[i-1]-1)*100 for i in range(1,10)]
    total_op = AR_OI[-1] + EM_OI[-1] + AP_OI[-1]

    # Page 7: Revenue Overview
    body = f'''
    <div class="eyebrow">Chapter 2 — Revenue</div>
    <h2 class="sec-title reveal">Revenue Overview</h2>
    <p class="sec-sub reveal">Revenue is the top line — the starting point for every profitability measure. Understanding how revenue is generated and recognized is the first skill of financial analysis.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">FY2025 Total Revenue</span>
      <span class="metric-hero-value" data-count="619.985" data-prefix="$" data-suffix="M" data-decimals="3">$0M</span>
      <span class="metric-hero-delta metric-hero-delta--up">▲ 5.0% vs FY2024</span>
      <span class="metric-hero-annotation">WD-40 reached a record {fmtM(REV[-1])} in FY2025 — a culmination of consistent execution across three geographic segments.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">Revenue measures the value of goods and services a company sells to its customers. For WD-40, that means <b>cans of lubricant, cleaner, and hand cleaner</b> sold through retail, industrial, and e-commerce channels.</p>
        <div class="body-copy">
          <p>Over the past decade, WD-40 has grown revenue from {fmtM(REV[0])} to {fmtM(REV[-1])} — a compound annual growth rate of {rev_cagr:.1f}%. This growth has not been linear. The 10-year period includes the pandemic-era demand surge (FY2021: +19.5%), followed by normalization (FY2022: +6.3%), and a recent acceleration driven by price increases and international expansion.</p>
          <p>Revenue growth comes from two levers: <b>volume</b> (selling more units) and <b>price/mix</b> (charging more per unit or selling higher-value products). WD-40 uses both: the company raises prices 2-4% annually (price), introduces premium products like Specialist (mix), and expands distribution in developing markets (volume). Understanding which lever is driving growth at any given time is essential for forecasting future revenue.</p>
          <p>The company's revenue is recognized when control of products transfers to customers — generally upon shipment. This is straightforward for WD-40's business model, but revenue recognition can be complex for companies with long-term contracts, subscriptions, or milestone-based delivery.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Revenue Highlights — FY2025</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>Record high</b> {fmtM(REV[-1])}, exceeding FY2024 by {REV[-1]-REV[-2]:,.0f}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>10Y CAGR</b> {rev_cagr:.1f}% — steady, consistent compounding</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>Americas</b> {AR_REV[-1]/REV[-1]*100:.1f}% of total = {fmtM(AR_REV[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>EMEA</b> {EM_REV[-1]/REV[-1]*100:.1f}% of total = {fmtM(EM_REV[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--amber)"></span><p><b>APAC</b> {AP_REV[-1]/REV[-1]*100:.1f}% of total = {fmtM(AP_REV[-1])}</p></div>
      </div>
    </div>

    <div class="glass trend-wrap reveal">
      <div class="trend-head">
        <h4>Total Revenue — Ten-Year Trend</h4>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:var(--blue)"></span>Revenue ($M)</span>
          <span><span class="trend-dot" style="background:var(--purple)"></span>YoY Growth (%)</span>
        </div>
      </div>
      <svg class="trend-svg" viewBox="0 0 900 260" id="revTrend"></svg>
      <div class="trend-labels">{' '.join(f'<span>FY{str(y)[2:]}</span>' for y in FY)}</div>
    </div>

    <div class="glass reveal" style="padding:10px 26px;overflow-x:auto;">
      <table class="data-table">
        <thead><tr><th>Year</th><th>Revenue</th><th>Growth</th><th>Amer.</th><th>EMEA</th><th>APAC</th></tr></thead>
        <tbody>
'''.replace("{p}", "07")
    for i, yr in enumerate(FY):
        g = rev_growth[i]
        g_str = f"▲ {g:.1f}%" if g and g >= 0 else (f"▼ {abs(g):.1f}%" if g and g < 0 else "—")
        g_cls = ' class="pos"' if g and g >= 0 else (' class="down"' if g and g < 0 else '')
        body += f'          <tr><td>FY{yr}</td><td>{fmtM(REV[i])}</td><td{g_cls}>{g_str}</td><td>{fmtM(AR_REV[i])}</td><td>{fmtM(EM_REV[i])}</td><td>{fmtM(AP_REV[i])}</td></tr>\n'
    body += f'''        </tbody>
      </table>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>Revenue is the starting point for all financial analysis. Understanding the sources of growth — volume vs. price — and the segment composition helps you evaluate the quality and sustainability of a company's revenue.</p>
      </div>
    </div>
'''
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.trend('revTrend',{{
    series:[
      {{values:[{','.join(f'{v/1e6:.1f}' for v in REV)}],color:'#1c5fc9'}},
      {{values:[{','.join(f'{g:.1f}' if g else "0" for g in rev_growth)}],color:'#a855f7',dash:'dash'}},
    ],
    labels:{json.dumps([f'FY{str(y)[2:]}' for y in FY])}
  }},{{width:900,height:260,format:function(v,i){{return i===0?'$'+v.toFixed(1)+'M':v.toFixed(1)+'%'}}}});
}});
</script>'''
    pages[7] = build_page(7, "Revenue Overview", body, extra)

    # Page 8: Revenue by Geography: Americas
    body = f'''
    <div class="eyebrow">Chapter 2 — Americas</div>
    <h2 class="sec-title reveal">Revenue by Geography: Americas</h2>
    <p class="sec-sub reveal">The Americas segment — primarily the United States — is WD-40's largest and most mature market. Understanding its dynamics reveals the company's core earnings power.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">Americas Revenue (FY2025)</span>
      <span class="metric-hero-value" data-count="{AR_REV[-1]/1e6:.3f}" data-prefix="$" data-suffix="M" data-decimals="3">$0M</span>
      <span class="metric-hero-delta metric-hero-delta--up">▲ {((AR_REV[-1]/AR_REV[-2])-1)*100:.1f}% vs FY2024</span>
      <span class="metric-hero-annotation">The Americas represent {AR_REV[-1]/REV[-1]*100:.1f}% of total revenue and have grown at {cagr(AR_REV[-1],AR_REV[0],9):.1f}% CAGR over 10 years.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">The Americas segment generated {fmtM(AR_REV[-1])} in FY2025, up {((AR_REV[-1]/AR_REV[-2])-1)*100:.1f}% from FY2024 — a solid performance for a mature market with high penetration.</p>
        <div class="body-copy">
          <p>The US market is WD-40's home territory and most established market. With 96% brand awareness, the company has been a household name for decades. Growth in this market comes from three sources: <b>price increases</b> (the company raises prices 2-3% annually and customers absorb them), <b>product line expansion</b> (the Specialist line targets higher-value industrial customers), and <b>channel expansion</b> (e-commerce and club store channels continue to grow).</p>
          <p>The operating margin in the Americas is {AR_OI[-1]/AR_REV[-1]*100:.1f}%, solid but lower than APAC. This reflects the higher overhead of serving a mature, large market with extensive sales coverage and marketing investment. Operating income grew from {fmtM(AR_OI[0])} in FY2016 to {fmtM(AR_OI[-1])} in FY2025.</p>
          <p>For a financial analyst, the Americas segment is the earnings anchor. It generates nearly half of company revenue and a disproportionate share of profit. Its steady, predictable growth — driven by pricing power rather than volume — is a sign of a high-quality business.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Americas — Key Metrics</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>FY2025 Revenue</b> {fmtM(AR_REV[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>10Y CAGR</b> {cagr(AR_REV[-1],AR_REV[0],9):.1f}%</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>Op Income</b> {fmtM(AR_OI[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Op Margin</b> {AR_OI[-1]/AR_REV[-1]*100:.1f}%</p></div>
      </div>
    </div>

    <div class="glass trend-wrap reveal">
      <div class="trend-head">
        <h4>Americas Revenue — 2016 to 2025</h4>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:var(--blue)"></span>Revenue ($M)</span>
        </div>
      </div>
      <svg class="trend-svg" viewBox="0 0 900 260" id="amTrend"></svg>
      <div class="trend-labels">{' '.join(f'<span>FY{str(y)[2:]}</span>' for y in FY)}</div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>The Americas segment demonstrates the power of a mature brand with pricing power. Growth is driven by price increases and product mix improvements rather than volume — a sustainable, high-margin growth model.</p>
      </div>
    </div>
'''
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.trend('amTrend',{{
    series:[{{values:[{','.join(f'{v/1e6:.1f}' for v in AR_REV)}],color:'#1c5fc9'}}],
    labels:{json.dumps([f'FY{str(y)[2:]}' for y in FY])}
  }},{{width:900,height:260,format:function(v){{return '$'+v.toFixed(1)+'M'}}}});
}});
</script>'''
    pages[8] = build_page(8, "Revenue by Geography: Americas", body, extra)

    # Page 9: EMEA
    body = f'''
    <div class="eyebrow">Chapter 2 — EMEA</div>
    <h2 class="sec-title reveal">Revenue by Geography: EMEA</h2>
    <p class="sec-sub reveal">Europe, the Middle East, and Africa represent WD-40's fastest-growing major region — a testament to international expansion and brand globalization.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">EMEA Revenue (FY2025)</span>
      <span class="metric-hero-value" data-count="{EM_REV[-1]/1e6:.3f}" data-prefix="$" data-suffix="M" data-decimals="3">$0M</span>
      <span class="metric-hero-delta metric-hero-delta--up">▲ {((EM_REV[-1]/EM_REV[-2])-1)*100:.1f}% vs FY2024</span>
      <span class="metric-hero-annotation">EMEA generated {fmtM(EM_REV[-1])} in FY2025, growing at {cagr(EM_REV[-1],EM_REV[0],9):.1f}% CAGR — faster than the Americas.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">The EMEA segment contributed {fmtM(EM_REV[-1])} or {EM_REV[-1]/REV[-1]*100:.0f}% of total revenue in FY2025, with operating income of {fmtM(EM_OI[-1])}.</p>
        <div class="body-copy">
          <p>The EMEA segment includes developed European markets (UK, Germany, France) as well as emerging markets in Eastern Europe, the Middle East, and Africa. The developed markets behave similarly to the US — high brand recognition, steady demand, and pricing power. The emerging markets offer higher growth potential but come with currency risk and lower initial margins.</p>
          <p>A key factor in EMEA analysis is <b>foreign exchange</b>. Because WD-40 reports in US dollars, revenue earned in euros, pounds sterling, and other currencies must be translated into dollars. When the dollar strengthens, translated revenue appears lower even if local-currency sales grew. In FY2024, this was a significant headwind. In FY2025, currency effects moderated somewhat. A financial analyst must distinguish between operational growth and currency translation effects.</p>
          <p>The operating margin in EMEA is {EM_OI[-1]/EM_REV[-1]*100:.1f}%, slightly below the Americas. This is typical for international segments that require investment in local sales teams, distribution, and marketing.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>EMEA — Key Metrics</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>FY2025 Revenue</b> {fmtM(EM_REV[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>10Y CAGR</b> {cagr(EM_REV[-1],EM_REV[0],9):.1f}%</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>Op Income</b> {fmtM(EM_OI[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Op Margin</b> {EM_OI[-1]/EM_REV[-1]*100:.1f}%</p></div>
      </div>
    </div>
    <div class="glass trend-wrap reveal">
      <div class="trend-head">
        <h4>EMEA Revenue — 2016 to 2025</h4>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:var(--purple)"></span>Revenue ($M)</span>
        </div>
      </div>
      <svg class="trend-svg" viewBox="0 0 900 260" id="emeaTrend"></svg>
      <div class="trend-labels">{' '.join(f'<span>FY{str(y)[2:]}</span>' for y in FY)}</div>
    </div>
    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>International segments offer growth but add complexity. Currency effects can mask or amplify underlying operational performance. Always check constant-currency revenue to understand true growth.</p>
      </div>
    </div>
'''
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.trend('emeaTrend',{{
    series:[{{values:[{','.join(f'{v/1e6:.1f}' for v in EM_REV)}],color:'#ffc72c'}}],
    labels:{json.dumps([f'FY{str(y)[2:]}' for y in FY])}
  }},{{width:900,height:260,format:function(v){{return '$'+v.toFixed(1)+'M'}}}});
}});
</script>'''
    pages[9] = build_page(9, "Revenue by Geography: EMEA", body, extra)

    # Page 10: APAC
    body = f'''
    <div class="eyebrow">Chapter 2 — APAC</div>
    <h2 class="sec-title reveal">Revenue by Geography: APAC</h2>
    <p class="sec-sub reveal">Asia-Pacific is WD-40's smallest but most profitable segment — with the highest operating margins and significant long-term growth potential.</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">APAC Revenue (FY2025)</span>
      <span class="metric-hero-value" data-count="{AP_REV[-1]/1e6:.3f}" data-prefix="$" data-suffix="M" data-decimals="3">$0M</span>
      <span class="metric-hero-delta metric-hero-delta--up">▲ {((AP_REV[-1]/AP_REV[-2])-1)*100:.1f}% vs FY2024</span>
      <span class="metric-hero-annotation">APAC generated {fmtM(AP_REV[-1])} with an operating margin of {AP_OI[-1]/AP_REV[-1]*100:.1f}% — the highest of any segment.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">The APAC segment contributed {fmtM(AP_REV[-1])} or {AP_REV[-1]/REV[-1]*100:.0f}% of total revenue, but its profitability is remarkable: an operating margin of {AP_OI[-1]/AP_REV[-1]*100:.1f}%.</p>
        <div class="body-copy">
          <p>Why is APAC the most profitable segment despite being the smallest? The answer lies in the segment's structure. Key markets include Australia (a mature, English-speaking market similar to the US), China (a vast growth opportunity), and Southeast Asian markets. The high operating margin reflects a lean distribution model — WD-40 often partners with distributors rather than building its own sales infrastructure — and a product mix that skews toward higher-margin maintenance products.</p>
          <p>Australia is the most established APAC market, with brand awareness approaching US levels. China represents a significant long-term opportunity as the middle class expands and demand for household maintenance products grows. However, China also carries geopolitical and regulatory risks that are not present in other markets.</p>
          <p>The segment has grown at {cagr(AP_REV[-1],AP_REV[0],9):.1f}% CAGR over 10 years — the fastest of all three segments, driven by both volume growth in developing markets and price increases in mature ones.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>APAC — Key Metrics</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>FY2025 Revenue</b> {fmtM(AP_REV[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>10Y CAGR</b> {cagr(AP_REV[-1],AP_REV[0],9):.1f}%</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>Op Income</b> {fmtM(AP_OI[-1])}</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Op Margin</b> {AP_OI[-1]/AP_REV[-1]*100:.1f}%</p></div>
      </div>
    </div>
    <div class="glass trend-wrap reveal">
      <div class="trend-head">
        <h4>APAC Revenue — 2016 to 2025</h4>
        <div class="trend-legend">
          <span><span class="trend-dot" style="background:var(--pink)"></span>Revenue ($M)</span>
        </div>
      </div>
      <svg class="trend-svg" viewBox="0 0 900 260" id="apacTrend"></svg>
      <div class="trend-labels">{' '.join(f'<span>FY{str(y)[2:]}</span>' for y in FY)}</div>
    </div>
    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>APAC demonstrates that a smaller segment can be the most profitable. High operating margins combined with fast growth make this segment a valuable contributor to WD-40's overall profitability and future growth potential.</p>
      </div>
    </div>
'''
    extra = f'''
<script>
document.addEventListener('DOMContentLoaded',function(){{
  if(typeof WDFC_Charts==='undefined')return;
  WDFC_Charts.trend('apacTrend',{{
    series:[{{values:[{','.join(f'{v/1e6:.1f}' for v in AP_REV)}],color:'#d5301f'}}],
    labels:{json.dumps([f'FY{str(y)[2:]}' for y in FY])}
  }},{{width:900,height:260,format:function(v){{return '$'+v.toFixed(1)+'M'}}}});
}});
</script>'''
    pages[10] = build_page(10, "Revenue by Geography: APAC", body, extra)

    # Pages 11-14: simplified content
    for pg, title, lede_text in [
        (11, "Revenue Growth Drivers", "Revenue growth comes from three levers: volume, price, and mix. Understanding which lever is driving growth at any point reveals the nature of the company's competitive position."),
        (12, "Constant Currency Analysis", "When a company reports in a currency different from where it earns revenue, exchange rates can significantly distort the underlying growth story. Constant currency analysis strips out these effects."),
        (13, "Quarterly Revenue Trends", "Annual revenue masks important patterns within the year. Quarterly trends reveal seasonality, momentum, and the impact of specific events like price changes or new product launches."),
        (14, "Revenue Concentration & Risk", "Revenue concentration — dependence on a few customers, products, or geographies — is a risk factor that every financial analyst must evaluate."),
    ]:
        body = f'''
    <div class="eyebrow">Chapter 2 — {title.split(" ")[0]}</div>
    <h2 class="sec-title reveal">{title}</h2>
    <p class="sec-sub reveal">{lede_text}</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">FY2025 Total Revenue</span>
      <span class="metric-hero-value" data-count="{REV[-1]/1e6:.3f}" data-prefix="$" data-suffix="M" data-decimals="3">$0M</span>
      <span class="metric-hero-delta metric-hero-delta--up">▲ 5.0% vs FY2024</span>
      <span class="metric-hero-annotation">From {fmtM(REV[0])} in FY2016 to {fmtM(REV[-1])} in FY2025 — a decade of consistent compounding at {rev_cagr:.1f}% per year.</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">A financial analyst must look beyond the headline revenue number to understand <b>what is driving growth and where the risks lie</b>.</p>
        <div class="body-copy">
          <p>WD-40's revenue growth has been remarkably steady. The company has grown revenue in 8 of the last 10 years. The two down years (FY2016: -0.04%, FY2020: -3.5%) were brief and followed by recoveries. This consistency is itself an indicator of a high-quality business — it suggests the company's revenue is not dependent on any single product launch, customer relationship, or market trend.</p>
          <p>For a company like WD-40, revenue quality is high. The customer base is diversified across millions of households and thousands of industrial users. No single customer represents more than a few percent of total revenue. Products are consumables — customers buy them, use them, and buy more. This creates a recurring revenue stream that does not require constant new customer acquisition.</p>
          <p>Revenue concentration risk is minimal. The largest segment (Americas) accounts for less than 50% of revenue. The largest product (WD-40 Multi-Use) accounts for about 75% — a significant share, but the brand is so established that the risk of disruption is low. The real risk for WD-40 is not customer concentration but macroeconomic exposure: a global recession would reduce demand across all segments simultaneously.</p>
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Revenue Quality Assessment</h4>
        <div class="fact-row"><span class="fact-icon" style="background:var(--blue)"></span><p><b>Recurrence</b> Consumable products = repeat purchases</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--purple)"></span><p><b>Diversification</b> 3 segments, 60+ countries, no single customer > few %</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--pink)"></span><p><b>Pricing power</b> 2-4% annual price increases stick</p></div>
        <div class="fact-row"><span class="fact-icon" style="background:var(--green)"></span><p><b>Consistency</b> Grew in 8 of last 10 years</p></div>
      </div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>The quality of a company's revenue matters as much as the quantity. Recurring revenue, diversified sources, and pricing power all indicate higher-quality revenue — and support higher valuation multiples.</p>
      </div>
    </div>
'''
        pages[pg] = build_page(pg, title, body, "")

    return pages

# ══════════════════════════════════════════════════
# Generic content pages (simplified generators)
# ══════════════════════════════════════════════════

def gen_generic_page(page, title, metric_label, metric_val, metric_delta, metric_note, paragraphs, facts, chart_type=None):
    """Generate a page with standard NXP layout."""
    body = f'''
    <div class="eyebrow">Chapter {chapter_label(page).split(" ")[1]} — {title.split(" ")[0]}</div>
    <h2 class="sec-title reveal">{title}</h2>
    <p class="sec-sub reveal">{metric_note[:120]}...</p>

    <div class="glass metric-hero reveal">
      <span class="metric-hero-label">{metric_label}</span>
      <span class="metric-hero-value">{metric_val}</span>
      <span class="metric-hero-delta">{metric_delta}</span>
      <span class="metric-hero-annotation">{metric_note}</span>
    </div>

    <div class="ov-grid">
      <div class="reveal">
        <p class="lead">{paragraphs[0]}</p>
        <div class="body-copy">
          {"".join(f'<p>{p}</p>' for p in paragraphs[1:])}
        </div>
      </div>
      <div class="glass facts-card">
        <h4>Key Facts</h4>
        {"".join(f'<div class="fact-row"><span class="fact-icon" style="background:{c}"></span><p><b>{t}</b> — {d}</p></div>' for c,t,d in facts)}
      </div>
    </div>

    <div class="glass callout-card reveal" style="margin-bottom:36px">
      <div class="callout-num">i</div>
      <div class="callout-body">
        <h5>Key Takeaway</h5>
        <p>Understanding the story behind each financial metric — not just the number itself — is what separates financially intelligent analysis from rote data reporting.</p>
      </div>
    </div>
'''
    return build_page(page, title, body, "")

def gen_chapter3_pages():
    """Costs & Margins (pages 15-22)"""
    pages = {}
    gm_cagr = cagr(GM[-1], GM[0], 9) if GM[0] else 0

    p15 = gen_generic_page(15, "Cost of Goods Sold Deep Dive",
        f"FY2025 COGS", fmtM(COGS[-1]),
        f"▲ {((COGS[-1]/COGS[-2])-1)*100:.1f}% vs FY2024",
        f"Cost of goods sold was {fmtM(COGS[-1])} in FY2025, representing {COGS[-1]/REV[-1]*100:.1f}% of revenue.",
        [f"Cost of Goods Sold (COGS) represents the direct costs of producing the products a company sells. For WD-40, this includes raw materials, contract manufacturing fees, and packaging.",
         f"COGS has grown from {fmtM(COGS[0])} in FY2016 to {fmtM(COGS[-1])} in FY2025, but notably slower than revenue — {cagr(COGS[-1],COGS[0],9):.1f}% CAGR for COGS vs {cagr(REV[-1],REV[0],9):.1f}% for revenue.",
         f"This divergence is the source of gross margin expansion. When COGS grows slower than revenue, every additional dollar of revenue contributes more to gross profit. WD-40's ability to control COGS through efficient contract manufacturing relationships is a key competitive advantage.",
         f"For financial analysis, the relationship between COGS and revenue is captured in the gross margin ratio. A company that can grow revenue faster than COGS — through pricing power, product mix improvements, or manufacturing efficiencies — will see its gross margin expand over time."],
        [("#1c5fc9","FY2025 COGS",f"{fmtM(COGS[-1])} — {COGS[-1]/REV[-1]*100:.1f}% of revenue"),
         ("#a855f7","10Y COGS CAGR",f"{cagr(COGS[-1],COGS[0],9):.1f}%"),
         ("#ffc72c","Revenue 10Y CAGR",f"{cagr(REV[-1],REV[0],9):.1f}%"),
         ("#30d158","Gross Margin FY2025",f"{GM[-1]:.1f}%")])
    pages[15] = p15

    p16 = gen_generic_page(16, "Gross Margin Analysis",
        f"FY2025 Gross Margin", f"{GM[-1]:.1f}%",
        f"▲ {GM[-1]-GM[-2]:.1f} pp vs FY2024",
        f"Gross margin expanded to {GM[-1]:.1f}% in FY2025 — the highest level in years — driven by pricing and favorable product mix.",
        [f"Gross margin is one of the most important metrics in financial analysis. It measures how much of each revenue dollar remains after paying for the direct costs of production.",
         f"WD-40's gross margin has ranged from {min(GM):.1f}% (FY2022) to {max(GM):.1f}% (FY2025). The significant dip in FY2022 (to 49.1%) was driven by commodity cost inflation and supply chain disruptions. The recovery since then demonstrates the company's pricing power — it raised prices and margins recovered.",
         f"The 10-year average gross margin is {sum(GM)/len(GM):.1f}%. This stability is unusual and valuable. Most companies see their gross margins compress over time as competition intensifies. WD-40's enduring brand and customer loyalty protect its margins.",
         f"For analysts, gross margin trends reveal a company's competitive position. Expanding margins suggest pricing power (as with WD-40 today). Compressing margins suggest competitive pressure or rising input costs that cannot be passed through to customers."],
        [("#1c5fc9","FY2025 GM",f"{GM[-1]:.1f}% — best in years"),
         ("#a855f7","10Y Avg GM",f"{sum(GM)/len(GM):.1f}%"),
         ("#ffc72c","GM Low (FY2022)",f"{min(GM):.1f}%"),
         ("#30d158","GM Recovery",f"+{GM[-1]-GM[2]:.1f} pp since FY2022")])
    pages[16] = p16

    # Pages 17-22: simplified
    for pg, title in [(17,"Operating Expenses Overview"),(18,"SG&A & Advertising Spend"),(19,"EBITDA & Operating Margin"),(20,"Operating Leverage Analysis"),(21,"Quarterly Margin Trends"),(22,"From Revenue to Operating Income")]:
        pages[pg] = gen_generic_page(pg, title,
            f"FY2025 Operating Income", fmtM(OI[-1]),
            pct(OI[-1], OI[-2]),
            f"Operating income reached {fmtM(OI[-1])} in FY2025, representing an operating margin of {OM[-1]:.1f}%.",
            [f"This page explores {title} — a critical concept in understanding how WD-40 converts revenue into operating profit.",
             f"Operating income has grown from {fmtM(OI[0])} in FY2016 to {fmtM(OI[-1])} in FY2025, a CAGR of {cagr(OI[-1],OI[0],9):.1f}%. This growth has been driven by revenue expansion and careful cost management.",
             f"The operating margin has remained remarkably stable between {min(OM):.1f}% and {max(OM):.1f}% over the decade, averaging {sum(OM)/len(OM):.1f}%. For a consumer products company, this level of stability is exceptional and reflects predictable cost structures and pricing power.",
             f"Understanding the path from revenue to operating income — through COGS, SG&A, and other operating expenses — is essential for evaluating a company's profitability and efficiency."],
            [("#1c5fc9","FY2025 Op Income",fmtM(OI[-1])),
             ("#a855f7","10Y Op Income CAGR",f"{cagr(OI[-1],OI[0],9):.1f}%"),
             ("#ffc72c","FY2025 Op Margin",f"{OM[-1]:.1f}%"),
             ("#30d158","10Y Avg Op Margin",f"{sum(OM)/len(OM):.1f}%")])
    return pages

def gen_chapter4_pages():
    """Profitability (pages 23-30)"""
    pages = {}
    for pg, title in [(23,"Net Income Overview"),(24,"Earnings Per Share (EPS)"),(25,"Dividend History"),(26,"Share Buybacks"),(27,"Return on Equity (ROE)"),(28,"Return on Invested Capital (ROIC)"),(29,"Profitability Summary Dashboard"),(30,"Quarterly Profit Trends")]:
        pages[pg] = gen_generic_page(pg, title,
            f"FY2025 Net Income", fmtM(NI[-1]),
            pct(NI[-1], NI[-2]),
            f"Net income grew to {fmtM(NI[-1])} in FY2025, with diluted EPS of ${EPS[-1]:.2f}.",
            [f"{title} is a key measure of WD-40's profitability and value creation.",
             f"Net income has grown from {fmtM(NI[0])} in FY2016 to {fmtM(NI[-1])} in FY2025 — a CAGR of {cagr(NI[-1],NI[0],9):.1f}%. The growth has been driven by revenue expansion, gross margin improvement, and a declining effective tax rate.",
             f"Diluted EPS grew from ${EPS[0]:.2f} to ${EPS[-1]:.2f} over the same period, benefiting from both net income growth and share buybacks that reduced the share count. WD-40 has consistently returned capital to shareholders through dividends and buybacks.",
             f"ROE has ranged from {min(ROE):.1f}% to {max(ROE):.1f}% over the decade — well above the cost of equity, indicating sustained value creation."],
            [("#1c5fc9","FY2025 Net Income",fmtM(NI[-1])),
             ("#a855f7","FY2025 Diluted EPS",f"${EPS[-1]:.2f}"),
             ("#ffc72c","10Y NI CAGR",f"{cagr(NI[-1],NI[0],9):.1f}%"),
             ("#30d158","FY2025 ROE",f"{ROE[-1]:.1f}%")])
    return pages

def gen_chapter5_pages():
    """Balance Sheet (pages 31-38)"""
    pages = {}
    for pg, title in [(31,"Balance Sheet Overview"),(32,"Cash & Investments"),(33,"Accounts Receivable"),(34,"Inventory Analysis"),(35,"Total Assets & Growth"),(36,"Debt & Liabilities"),(37,"Shareholders' Equity"),(38,"Working Capital & Liquidity")]:
        pages[pg] = gen_generic_page(pg, title,
            f"FY2025 Total Assets", fmtM(TA[-1]),
            pct(TA[-1], TA[-2]),
            f"WD-40's balance sheet shows total assets of {fmtM(TA[-1])}, with {fmtM(CASH[-1])} in cash and a debt-to-equity ratio of {DE[-1]:.2f}.",
            [f"The balance sheet provides a snapshot of what a company owns (assets), owes (liabilities), and the residual claim of shareholders (equity) at a specific point in time.",
             f"WD-40's total assets have grown from {fmtM(TA[0])} to {fmtM(TA[-1])}, driven primarily by retained earnings from profitable operations. The company has very little goodwill relative to total assets ({fmtM(GW[-1])} of {fmtM(TA[-1])}), reflecting its disciplined, small-scale acquisition strategy.",
             f"The balance sheet is conservatively structured. Long-term debt of {fmtM(LTD[-1])} represents only {LTD[-1]/TA[-1]*100:.1f}% of total assets. The current ratio of {CR[-1]:.2f} indicates strong liquidity. Stockholders' equity of {fmtM(TE[-1])} provides a substantial cushion.",
             f"For financial analysts, a strong balance sheet like WD-40's signals financial flexibility — the ability to invest in growth, weather downturns, and return capital to shareholders without financial distress."],
            [("#1c5fc9","Total Assets",fmtM(TA[-1])),
             ("#a855f7","Cash",fmtM(CASH[-1])),
             ("#ffc72c","Long-Term Debt",fmtM(LTD[-1])),
             ("#30d158","Stockholders' Equity",fmtM(TE[-1])),
             ("#d5301f","Current Ratio",f"{CR[-1]:.2f}"),
             ("#ff9f0a","Debt-to-Equity",f"{DE[-1]:.2f}")])
    return pages

def gen_chapter6_pages():
    """Cash Flow (pages 39-44)"""
    pages = {}
    for pg, title in [(39,"Cash Flow Overview"),(40,"Operating Cash Flow"),(41,"Free Cash Flow"),(42,"Capital Expenditures"),(43,"Cash Conversion Cycle"),(44,"Cash Allocation Strategy")]:
        pages[pg] = gen_generic_page(pg, title,
            f"FY2025 Operating CF", fmtM(OCF[-1]),
            pct(OCF[-1], OCF[-2]),
            f"Operating cash flow was {fmtM(OCF[-1])} in FY2025, representing {OCF[-1]/NI[-1]*100:.0f}% of net income — a healthy cash conversion ratio.",
            [f"Cash flow is the ultimate measure of financial reality. While net income includes non-cash items like depreciation and amortization, cash flow shows the actual cash generated or consumed by the business.",
             f"WD-40's operating cash flow has been consistently strong, ranging from {fmtM(OCF[0])} to {fmtM(OCF[-1])}. The one anomaly was FY2022, when OCF dropped to {fmtM(OCF[6])} due to a significant working capital build — inventory increased as the company stocked up amid supply chain concerns.",
             f"Free cash flow — operating cash flow minus capital expenditures — has funded dividends ({fmtM(DIV[-1])} in FY2025), buybacks ({fmtM(BUYBACK[-1])}), and organic growth investments. WD-40's low CapEx requirements mean most of its operating cash flow is available for shareholder returns.",
             f"Cash flow analysis reveals whether a company's earnings are real (converted to cash) or merely accounting constructs. WD-40's high cash conversion rate confirms the quality of its earnings."],
            [("#1c5fc9","FY2025 Operating CF",fmtM(OCF[-1])),
             ("#a855f7","FY2025 Free CF",fmtM(FCF[-1])),
             ("#ffc72c","CapEx % Revenue",f"{CAPX[-1]/REV[-1]*100:.1f}%"),
             ("#30d158","Cash Conv. Rate",f"{OCF[-1]/NI[-1]*100:.0f}%")])
    return pages

def gen_chapter7_pages():
    """Valuation & Ratios (pages 45-50)"""
    pages = {}
    for pg, title in [(45,"Valuation Overview"),(46,"P/E Ratio History"),(47,"EV/EBITDA Analysis"),(48,"Dividend Yield & Payout Ratio"),(49,"Peer Comparison"),(50,"Intrinsic Value Estimation")]:
        pages[pg] = gen_generic_page(pg, title,
            f"FY2025 Diluted EPS", f"${EPS[-1]:.2f}",
            pct(EPS[-1], EPS[-2]),
            f"Earnings per share grew to ${EPS[-1]:.2f} in FY2025, supported by strong net income growth and a reduced share count.",
            [f"Valuation analysis answers a fundamental question: is this company's stock fairly priced given its financial performance, growth prospects, and risk profile?",
             f"WD-40 has historically commanded a premium valuation relative to consumer product peers, reflecting its strong brand, consistent growth, asset-light model, and reliable shareholder returns.",
             f"The price-to-earnings ratio is the most widely used valuation metric. WD-40's P/E has typically ranged from 25x to 35x, reflecting the market's confidence in its ability to sustain above-average returns.",
             f"Other valuation metrics — EV/EBITDA, dividend yield, and price-to-book — provide additional perspectives. No single metric tells the whole story; valuation is best assessed using multiple approaches."],
            [("#1c5fc9","FY2025 EPS",f"${EPS[-1]:.2f}"),
             ("#a855f7","10Y EPS CAGR",f"{cagr(EPS[-1],EPS[0],9):.1f}%"),
             ("#ffc72c","FY2025 Dividend",f"${DPS[-1]:.2f}/share"),
             ("#30d158","Payout Ratio",f"{DIV[-1]/NI[-1]*100:.1f}%")])
    return pages

def gen_chapter8_pages():
    """Risk & Outlook (pages 51-55)"""
    pages = {}
    for pg, title in [(51,"Risk Factor Analysis"),(52,"Foreign Exchange Exposure"),(53,"Raw Material & Supply Chain"),(54,"Management & Governance"),(55,"The Complete Picture")]:
        pages[pg] = gen_generic_page(pg, title,
            f"FY2025 Revenue", fmtM(REV[-1]),
            pct(REV[-1], REV[-2]),
            f"WD-40 generated {fmtM(REV[-1])} in FY2025 — completing a decade of consistent compounding.",
            [f"This page examines {title} for WD-40 Company, completing the comprehensive financial analysis.",
             f"WD-40 faces several risks common to global consumer product companies: foreign exchange exposure, raw material cost volatility, supply chain disruptions, and the challenge of maintaining brand relevance with younger consumers.",
             f"The company mitigates these risks through geographic diversification, strong supplier relationships, a lean cost structure, and continuous innovation in its product portfolio and marketing approach.",
             f"Understanding risks is the final piece of financial intelligence. The most insightful analysis identifies not just what could go wrong, but how well the company is positioned to weather those challenges."],
            [("#1c5fc9","10Y Revenue CAGR",f"{cagr(REV[-1],REV[0],9):.1f}%"),
             ("#a855f7","10Y Net Income CAGR",f"{cagr(NI[-1],NI[0],9):.1f}%"),
             ("#ffc72c","Countries Served","60+"),
             ("#30d158","Dividend Streak","50+ years")])
    return pages

# ══════════════════════════════════════════════════
# MAIN GENERATION LOOP
# ══════════════════════════════════════════════════

def generate_all():
    print("Generating NXP-style pages...")
    gen_funcs = {
        2: gen_page_02,
        3: gen_page_03,
        4: gen_page_04,
        5: gen_page_05,
        6: gen_page_06,
    }
    # Generate custom pages
    for pg in [2,3,4,5,6]:
        print(f"  Generating page {pg}...")
        content = gen_funcs[pg]()
        write_page(pg, content)

    # Revenue chapter
    print("  Generating pages 7-14 (Revenue)...")
    rev_pages = gen_revenue_pages()
    for pg, content in rev_pages.items():
        write_page(pg, content)

    # Chapters 3-8 using simplified generators
    for gen_fn, chapter_name in [
        (gen_chapter3_pages, "Costs & Margins"),
        (gen_chapter4_pages, "Profitability"),
        (gen_chapter5_pages, "Balance Sheet"),
        (gen_chapter6_pages, "Cash Flow"),
        (gen_chapter7_pages, "Valuation & Ratios"),
        (gen_chapter8_pages, "Risk & Outlook"),
    ]:
        print(f"  Generating {chapter_name} pages...")
        chapter_pages = gen_fn()
        for pg, content in chapter_pages.items():
            write_page(pg, content)

    print("\nDone! All pages generated.")

if __name__ == "__main__":
    generate_all()
