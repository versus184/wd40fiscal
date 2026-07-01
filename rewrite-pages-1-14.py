#!/usr/bin/env python3
"""Rewrite pages 1-14 of WD-40 Financial Intelligence with educational content."""

import os

BASE = "/Users/vaidyanathan/Documents/ai"

# ── Financial Data ──────────────────────────────────────────────────────────
FISCAL_YEARS = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]

REVENUE          = [380670000, 380506000, 408518000, 423350000, 408498000, 488109000, 518820000, 537255000, 590557000, 619985000]
COGS             = [166301000, 166621000, 183255000, 191010000, 185481000, 224370000, 264055000, 263035000, 275330000, 278642000]
GROSS_PROFIT     = [214369000, 213885000, 225263000, 232340000, 223017000, 263739000, 254765000, 274220000, 315227000, 341343000]
NET_INCOME       = [52628000, 52930000, 65215000, 55908000, 60710000, 70229000, 67329000, 65993000, 69644000, 90994000]
EMPLOYEES        = [380, 380, 400, 410, 420, 430, 450, 470, 510, 540]
DILUTED_EPS      = [3.64, 3.72, 4.64, 4.02, 4.4, 5.09, 4.9, 4.83, 5.11, 6.69]
DIV_PER_SHARE    = [1.64, 1.90, 2.12, 2.38, 2.63, 2.78, 3.06, 3.28, 3.48, 3.70]
SGA              = [117767000, 114560000, 121394000, 123946000, 121980000, 145493000, 138658000, 154684000, 183859000, 199936000]
AD_EXPENSE       = [22278000, 20537000, 22314000, 23306000, 21606000, 27956000, 27343000, 28807000, 33911000, 37431000]
OP_INCOME        = [71348000, 75909000, 78604000, 82382000, 77220000, 88841000, 87330000, 89724000, 96351000, 103793000]
GROSS_MARGIN     = [56.31, 56.21, 55.14, 54.88, 54.59, 54.03, 49.1, 51.04, 53.38, 55.06]
OP_MARGIN        = [18.74, 19.95, 19.24, 19.46, 18.9, 18.2, 16.83, 16.7, 16.32, 16.74]
NET_MARGIN       = [13.83, 13.91, 15.96, 13.21, 14.86, 14.39, 12.98, 12.28, 11.79, 14.68]
ROE              = [37.49, 37.97, 41.94, 38.43, 37.87, 35.05, 35.69, 31.4, 30.21, 33.93]
CURRENT_RATIO    = [3.57, 2.98, 1.96, 1.98, 3.08, 2.81, 2.25, 2.8, 2.47, 2.79]
DEBT_TO_EQUITY   = [None, None, 0.4, 0.41, 0.71, 0.57, 0.57, 0.52, 0.37, 0.32]

AMERICAS_REV     = [191397000, 184929000, 192878000, 193972000, 200493000, 214601000, 240233000, 266772000, 281883000, 290599000]
AMERICAS_OP      = [48404000, 48303000, 48954000, 50069000, 51089000, 51591000, 54198000, 60797000, 65037000, 65393000]
EMEA_REV         = [135235000, 136771000, 150878000, 160615000, 156241000, 208252000, 204688000, 190818000, 221045000, 236434000]
EMEA_OP          = [31702000, 35389000, 36241000, 37246000, 37620000, 53003000, 42058000, 39456000, 46809000, 52331000]
APAC_REV         = [54038000, 58806000, 64762000, 68763000, 51764000, 65256000, 73899000, 79665000, 87629000, 92952000]
APAC_OP          = [15162000, 16765000, 19098000, 20813000, 14982000, 19121000, 22590000, 25888000, 29714000, 30813000]


def fmt(n):
    """Format a number like 619985000 -> '$620.0M'"""
    if n is None:
        return "N/A"
    millions = n / 1_000_000
    return f"${millions:.1f}M"

def fmt_bps(n):
    """Format a small number as basis points or decimal"""
    if n is None:
        return "N/A"
    return f"{n:.1f}%"

def yoy(curr, prev):
    if prev is None or prev == 0:
        return "&mdash;"
    pct = (curr / prev - 1) * 100
    arrow = "▲" if pct >= 0 else "▼"
    return f"{arrow} {abs(pct):.1f}%"

def yoy_class(curr, prev):
    if prev is None or prev == 0:
        return ""
    pct = (curr / prev - 1) * 100
    if pct >= 0:
        return ' class="chart-value--up"'
    return ' class="chart-value--down"'

def cagr(end, start, years):
    return ((end / start) ** (1 / years) - 1) * 100


# ── SHELL TEMPLATE ──────────────────────────────────────────────────────────

SIDEBAR = '''\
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
  </nav>'''

SVG_FILTERS = '''\
  <svg class="svg-filters" aria-hidden="true" style="position:absolute;width:0;height:0">
    <defs>
      <filter id="lg-refraction" x="-10%" y="-10%" width="120%" height="120%">
        <feGaussianBlur in="SourceGraphic" stdDeviation="1" result="blurred" />
        <feTurbulence type="fractalNoise" baseFrequency="0.006 0.006" numOctaves="2" seed="92" result="noise" />
        <feGaussianBlur in="noise" stdDeviation="2" result="liquidNoise" />
        <feDisplacementMap in="blurred" in2="liquidNoise" scale="35" xChannelSelector="R" yChannelSelector="G" result="displaced" />
        <feBlend in="SourceGraphic" in2="displaced" mode="screen" result="blended" />
      </filter>
    </defs>
  </svg>'''

SCRIPTS = '''\
  <script src="assets/js/financial-data.js"></script>
  <script src="assets/js/theme.js"></script>
  <script src="assets/js/liquid-glass.js"></script>
  <script src="assets/js/navigation.js"></script>
  <script src="assets/js/charts.js"></script>
  <script src="assets/js/animations.js"></script>'''


def make_nav(prev_href, prev_title, prev_visible, next_href, next_title):
    prev_style = ' style="visibility:hidden"' if not prev_visible else ''
    prev_block = f'''\
      <a class="nav-btn" id="prev-page" href="{prev_href}"{prev_style}>
        <svg class="nav-icon" viewBox="0 0 24 24" width="20" height="20"><path d="M15 18l-6-6 6-6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
        <span class="nav-label">Previous</span>
        <span class="nav-title" id="prev-title">{prev_title}</span>
      </a>'''
    next_block = f'''\
      <a class="nav-btn nav-btn--accent" id="next-page" href="{next_href}">
        <span class="nav-label">Next</span>
        <span class="nav-title" id="next-title">{next_title}</span>
        <svg class="nav-icon" viewBox="0 0 24 24" width="20" height="20"><path d="M9 18l6-6-6-6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
      </a>'''
    return f'''\
    <footer class="page-nav" id="page-nav">
{prev_block}
{next_block}
    </footer>'''


def build_page(page_num, title_tag, chapter_label, chapter_meta, section_meta,
               content, prev_href, prev_title, prev_visible, next_href, next_title,
               extra_scripts=""):
    nav = make_nav(prev_href, prev_title, prev_visible, next_href, next_title)
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="auto">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="theme-color" content="#000000">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <title>{title_tag} - WD-40 Financial Intelligence</title>
  <link rel="stylesheet" href="assets/css/reset.css">
  <link rel="stylesheet" href="assets/css/tokens.css">
  <link rel="stylesheet" href="assets/css/liquid-glass.css">
  <link rel="stylesheet" href="assets/css/typography.css">
  <link rel="stylesheet" href="assets/css/layout.css">
  <link rel="stylesheet" href="assets/css/components.css">
  <link rel="stylesheet" href="assets/css/charts.css">
  <link rel="stylesheet" href="assets/css/animations.css">
  <link rel="stylesheet" href="assets/css/dark-mode.css">
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js"></script>
</head>
<body data-page="{page_num}">
{SIDEBAR}
  <main class="main-content" id="main-content">
    <div id="scroll-sentinel"></div>
    <header class="top-bar" id="top-bar">
      <div class="top-bar-left"><span class="page-counter" id="page-counter">Page {page_num} of 55</span></div>
      <div class="top-bar-center"><span class="chapter-label" id="chapter-label">{chapter_label}</span></div>
      <div class="top-bar-right"></div>
    </header>
{content}
{nav}
  </main>
{SVG_FILTERS}
{SCRIPTS}
{extra_scripts}
</body>
</html>'''


# ── PAGE CONTENT GENERATORS ─────────────────────────────────────────────────

def page_index():
    c = cagr(REVENUE[-1], REVENUE[0], 9)
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 1</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Overview</span>
        </div>
        <h1 class="page-header-title">Welcome to WD-40 Financial Intelligence</h1>
        <p class="page-header-subtitle">A guided journey through financial statement analysis using WD-40 Company as our real-world case study.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Revenue (FY2025)</span>
        <span class="metric-hero-value" data-count="619985000">{fmt(REVENUE[-1])}</span>
        <span class="metric-hero-delta metric-hero-delta--up">▲ 5.0% YoY</span>
        <span class="metric-hero-annotation">WD-40 Company reached a record {fmt(REVENUE[-1])} in revenue for FY2025, the result of a decade-long growth story we will analyze together.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> This guide teaches you how to read and analyze financial statements by studying a real company. You will learn not just what the numbers are, but what they mean and how to use them to make informed judgments about a business.</p>
        <p class="page-paragraph"><strong>What is financial intelligence?</strong> Financial intelligence is the ability to read financial statements, understand the story behind the numbers, identify trends and red flags, and make better decisions. It is not about memorizing formulas. It is about developing a framework for thinking about business performance. Just as a doctor reads vital signs to assess a patient health, a financially intelligent person reads financial statements to assess a company health.</p>
        <p class="page-paragraph">Why WD-40? WD-40 Company (Nasdaq: WDFC) is an ideal teaching case because it has a simple, understandable business model; decades of publicly available financial data; consistent strategy that shows up clearly in the numbers; and a strong competitive position that demonstrates the connection between strategy and financial performance. Over the next 55 pages, we will examine every aspect of WD-40 financials — revenue, costs, profitability, cash flow, and more — building your financial intelligence one concept at a time.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">How to Use This Guide</h4>
          <p class="lg-callout-text">Navigate using the <strong>sidebar</strong>. Use <strong>Previous</strong> and <strong>Next</strong> buttons at the bottom of each page. You can also use <strong>left and right arrow keys</strong>. Each page teaches a concept then applies it to WD-40 real data.</p>
        </div>
      </div>

      <div class="page-section" data-anim="fadeInUp" data-anim-delay="400">
        <h2 class="page-section-title">Your Learning Roadmap</h2>
        <div class="chart-grid-2">
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Company Foundation</span><span class="dashboard-card-value">Ch. 1</span><span class="dashboard-card-delta chart-value--up">6 pages</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Revenue &amp; Growth</span><span class="dashboard-card-value">Ch. 2</span><span class="dashboard-card-delta chart-value--up">8 pages</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Costs &amp; Margins</span><span class="dashboard-card-value">Ch. 3</span><span class="dashboard-card-delta chart-value--down">8 pages</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Profitability</span><span class="dashboard-card-value">Ch. 4</span><span class="dashboard-card-delta chart-value--up">8 pages</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Balance Sheet</span><span class="dashboard-card-value">Ch. 5</span><span class="dashboard-card-delta">7 pages</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Cash Flow</span><span class="dashboard-card-value">Ch. 6</span><span class="dashboard-card-delta">7 pages</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Capital Allocation</span><span class="dashboard-card-value">Ch. 7</span><span class="dashboard-card-delta">6 pages</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-value">Ch. 8</span><span class="dashboard-card-delta chart-value--up">5 pages</span></div>
        </div>
      </div>

      <div class="page-section" data-anim="fadeInUp" data-anim-delay="500">
        <h2 class="page-section-title">The Story in Numbers</h2>
        <p class="page-paragraph">Over the past decade, WD-40 Company has grown revenue from {fmt(REVENUE[0])} to {fmt(REVENUE[-1])} — a {c:.1f}% compound annual growth rate. Net income has risen from {fmt(NET_INCOME[0])} to {fmt(NET_INCOME[-1])}. The company has consistently returned capital to shareholders through growing dividends for over 50 consecutive years. These numbers tell the story of a well-managed company with a strong brand and a durable competitive advantage. By the end of this guide, you will understand exactly how to read and interpret stories like this from any company financial statements.</p>
      </div>
    </article>'''
    extra = ""
    return build_page(1, "Page 1: Welcome", "Chapter 01: Company Foundation",
                      "Chapter 1", "Overview", content,
                      "#", "", False, "page-01.html", "About WD-40 Company",
                      extra)


def page_01():
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 1</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">The Company</span>
        </div>
        <h1 class="page-header-title">About WD-40 Company</h1>
        <p class="page-header-subtitle">Understanding a company business model is the first step in financial analysis. Here we introduce our case study.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Revenue (FY2025)</span>
        <span class="metric-hero-value" data-count="619985000">{fmt(REVENUE[-1])}</span>
        <span class="metric-hero-delta metric-hero-delta--up">▲ 5.0% YoY</span>
        <span class="metric-hero-annotation">WD-40 Company generated {fmt(REVENUE[-1])} in FY2025 with only ~540 employees — a remarkably efficient operation.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> How to analyze a company business model. A business model is simply how a company makes money — what it sells, who it sells to, what it costs to operate, and what gives it an edge over competitors. Before you can analyze financial statements, you must understand the business itself.</p>
        <p class="page-paragraph">WD-40 Company (Nasdaq: WDFC) is a global marketing organization headquartered in San Diego, California. It formulates, markets, and sells maintenance products, cleaning products, and hand cleaners in more than 60 countries. Founded in 1953, the company has been publicly traded since 1973 and has paid uninterrupted dividends for over 50 years. This long operating history gives us decades of data to study.</p>
        <p class="page-paragraph">The key elements of WD-40 business model are worth studying. First, <strong>revenue sources</strong>: the company generates sales through three geographic segments — Americas (47% of revenue), EMEA (38%), and APAC (15%). Second, <strong>cost structure</strong>: WD-40 uses an asset-light model, outsourcing manufacturing to third-party partners. This means it does not own factories, keeping capital expenditures very low. Third, <strong>competitive advantages</strong>: the WD-40 brand has 96% awareness among US households, and the company has pricing power because customers perceive real value in the product utility. With just 540 employees generating {fmt(REVENUE[-1])} in revenue, each employee produces approximately $1.15 million in revenue — a figure that signals extraordinary operational efficiency.</p>
        <p class="page-paragraph">Why is WD-40 such a good case study for learning financial analysis? The business is simple and easy to understand. The company has a long history with abundant data. Its consistent strategy creates clear, identifiable trends in the financial statements. And its strong brand creates a measurable competitive advantage that shows up in the numbers — high gross margins, low capital requirements, and consistent returns on invested capital.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text"><strong>Business model analysis</strong> is the foundation of financial intelligence. Before looking at any number, you must understand what the company does, how it makes money, and what gives it an advantage. WD-40 simple business model — sell branded maintenance products globally using an asset-light model — makes financial analysis straightforward and meaningful.</p>
        </div>
      </div>

      <div class="page-section" data-anim="fadeInUp" data-anim-delay="400">
        <h2 class="page-section-title">Segment Revenue Split (FY2025)</h2>
        <p class="page-paragraph">Financial analysts use segment reporting to understand where a company growth and profits come from. WD-40 three geographic segments each have different growth rates, margin profiles, and risk characteristics. The doughnut chart below shows the revenue split.</p>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Revenue by Geographic Segment</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta">FY2025 Total</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-segment-doughnut" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Americas {fmt(AMERICAS_REV[-1])} (47%), EMEA {fmt(EMEA_REV[-1])} (38%), APAC {fmt(APAC_REV[-1])} (15%).</p>
      </div>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Segment Overview (FY2025)</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Segment</th><th>Revenue</th><th>% of Total</th><th>Op Income</th><th>Op Margin</th><th>10Y CAGR</th></tr></thead>
            <tbody>
            <tr><td>Americas</td><td>{fmt(AMERICAS_REV[-1])}</td><td>47%</td><td>{fmt(AMERICAS_OP[-1])}</td><td>{AMERICAS_OP[-1]/AMERICAS_REV[-1]*100:.1f}%</td><td>{cagr(AMERICAS_REV[-1], AMERICAS_REV[0], 9):.1f}%</td></tr>
            <tr><td>EMEA</td><td>{fmt(EMEA_REV[-1])}</td><td>38%</td><td>{fmt(EMEA_OP[-1])}</td><td>{EMEA_OP[-1]/EMEA_REV[-1]*100:.1f}%</td><td>{cagr(EMEA_REV[-1], EMEA_REV[0], 9):.1f}%</td></tr>
            <tr><td>APAC</td><td>{fmt(APAC_REV[-1])}</td><td>15%</td><td>{fmt(APAC_OP[-1])}</td><td>{APAC_OP[-1]/APAC_REV[-1]*100:.1f}%</td><td>{cagr(APAC_REV[-1], APAC_REV[0], 9):.1f}%</td></tr>
            <tr><td><strong>Total</strong></td><td>{fmt(REVENUE[-1])}</td><td>100%</td><td>{fmt(sum([AMERICAS_OP[-1], EMEA_OP[-1], APAC_OP[-1]]))}</td><td>{sum([AMERICAS_OP[-1], EMEA_OP[-1], APAC_OP[-1]])/REVENUE[-1]*100:.1f}%</td><td>{cagr(REVENUE[-1], REVENUE[0], 9):.1f}%</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <script>
        document.addEventListener('DOMContentLoaded', function() {{
          if (typeof Chart !== 'undefined' && typeof createAppleChart === 'function') {{
            createAppleChart('chart-segment-doughnut', {{
              type: 'doughnut',
              labels: ['Americas', 'EMEA', 'APAC'],
              values: [{AMERICAS_REV[-1]}, {EMEA_REV[-1]}, {APAC_REV[-1]}]
            }});
          }}
        }});
      </script>
    </article>'''
    return build_page(2, "Page 2: About WD-40 Company", "Chapter 01: Company Foundation",
                      "Chapter 1", "The Company", content,
                      "index.html", "", True, "page-02.html", "Company History & Milestones",
                      "")


def page_02():
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 1</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">History</span>
        </div>
        <h1 class="page-header-title">Company History &amp; Milestones</h1>
        <p class="page-header-subtitle">How a company history shapes its financial structure — and why the past matters for future performance.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Years in Business</span>
        <span class="metric-hero-value">72 Years</span>
        <span class="metric-hero-delta">Since 1953</span>
        <span class="metric-hero-annotation">WD-40 has operated for 72 continuous years — a track record that provides a rich dataset for financial analysis and demonstrates resilience through economic cycles.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> A company history is not just trivia — it shapes the financial profile you see today. Knowing key milestones helps you understand why financial statements look the way they do. For example, a history of acquisitions explains the presence of goodwill on the balance sheet. A long dividend history signals management commitment to shareholder returns.</p>
        <p class="page-paragraph">The WD-40 story began in 1953 when founder Norm Larsen, working at Rocket Chemical Company in San Diego, created a rust-prevention solvent for the aerospace industry. The product got its name because it was the 40th formula attempt at Water Displacement. This origin story matters for financial analysis: the product was born from a specific customer need, not from a marketing strategy. That authenticity is part of what gives the brand its staying power.</p>
        <p class="page-paragraph">Key milestones reveal the company strategy evolution. The 1973 IPO on Nasdaq (ticker: WDFC) gave the company public capital and accountability. Dividends began in 1974 and have grown for over 50 consecutive years — a streak that places WD-40 in an elite group of Dividend Kings. In the 1990s and 2000s, the company expanded through strategic acquisitions: 3-IN-ONE (1995) brought a complementary household oil brand; Lava (2002) entered the hand cleaner market; and later additions like X-14, 2000 Flushes, and Carpet Fresh built a home care portfolio. The acquisition strategy was disciplined — small, bolt-on purchases rather than large, transformational deals. This financial discipline shows up in the company consistently high returns on invested capital.</p>
        <p class="page-paragraph">For a financial analyst, a company history like this is reassuring. It tells you that management thinks long-term, has navigated multiple economic cycles, and has a track record of disciplined capital allocation. The balance sheet items we will analyze in later chapters — retained earnings, goodwill from acquisitions, and the absence of excessive debt — all trace back to decisions made throughout the company history.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">A company history is encoded in its financial statements. Longevity and consistency — like WD-40 72-year track record and 50-year dividend streak — are intangible assets that signal financial discipline and management quality.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Workforce Growth (2016-2025)</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{EMPLOYEES[-1]} Employees</span>
          <span class="chart-headline-delta chart-value--up">▲ {((EMPLOYEES[-1]/EMPLOYEES[0])-1)*100:.0f}% since 2016</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-employees" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Workforce grew from {EMPLOYEES[0]} to {EMPLOYEES[-1]} while revenue grew even faster — a sign of operating leverage.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-employees", {{
              type: "bar",
              color: "#007AFF",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              values: [{", ".join(str(e) for e in EMPLOYEES)}]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Key Milestones in WD-40 History</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Year</th><th>Milestone</th><th>Financial Significance</th></tr></thead>
            <tbody>
            <tr><td>1953</td><td>Company founded by Norm Larsen</td><td>Product born from solving real customer need</td></tr>
            <tr><td>1958</td><td>First retail sales to hardware stores</td><td>Entry into consumer channel</td></tr>
            <tr><td>1973</td><td>IPO on Nasdaq (WDFC)</td><td>Public accountability, capital access</td></tr>
            <tr><td>1974</td><td>First dividend paid</td><td>Beginning of 50+ year shareholder return streak</td></tr>
            <tr><td>1995</td><td>Acquires 3-IN-ONE brand</td><td>First major acquisition; brand portfolio expansion</td></tr>
            <tr><td>2002</td><td>Acquires Lava hand cleaner</td><td>Entry into hand care category</td></tr>
            <tr><td>2025</td><td>Record revenue {fmt(REVENUE[-1])}</td><td>Culmination of consistent growth strategy</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(3, "Page 3: Company History & Milestones", "Chapter 01: Company Foundation",
                      "Chapter 1", "History", content,
                      "page-01.html", "About WD-40 Company", True, "page-03.html", "Brand Portfolio",
                      "")


def page_03():
    total_op = AMERICAS_OP[-1] + EMEA_OP[-1] + APAC_OP[-1]
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 1</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Brand</span>
        </div>
        <h1 class="page-header-title">The WD-40 Brand Portfolio</h1>
        <p class="page-header-subtitle">Brand portfolio strategy and its financial implications — how owning multiple brands reduces risk and creates value.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Brand Portfolio</span>
        <span class="metric-hero-value">8 Brands</span>
        <span class="metric-hero-delta">Across 3 Categories</span>
        <span class="metric-hero-annotation">WD-40 portfolio spans maintenance, cleaning, and hand care categories, providing diversification and cross-selling opportunities.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> A brand is an intangible asset that generates recurring revenue. A brand portfolio strategy — owning multiple brands across categories — diversifies risk and creates opportunities for growth. For financial analysts, understanding brand value is essential because brands generate higher margins, create customer loyalty, and provide pricing power that directly impacts profitability.</p>
        <p class="page-paragraph">WD-40 Company employs a <strong>house of brands</strong> strategy, meaning each brand operates with its own identity rather than all products sharing the WD-40 name. The flagship WD-40 Multi-Use product accounts for approximately 75% of company revenue and enjoys 96% household awareness in the United States. This is an extraordinarily high awareness level — comparable to Coca-Cola or Kleenex — and it gives WD-40 enormous pricing power. The WD-40 Specialist line extends the master brand into the industrial professional market with higher price points, while brands like 3-IN-ONE (household oils, acquired 1995), GT85 (PTFE lubricant for UK cycling market), and Lava (industrial hand cleaner, acquired 2002) target different customer segments entirely.</p>
        <p class="page-paragraph">The financial benefit of a diversified brand portfolio is clear from the data. Each brand addresses a different market and different price points. When the flagship WD-40 brand faces market saturation in the US (as it inevitably does after decades of distribution), the company can grow through the Specialist line, through international brands like GT85, or through acquired brands like Lava and X-14. This diversification reduces the risk that any single product decline would materially impact total revenue. It also allows WD-40 to capture customers at multiple price points — from a $3 can of WD-40 to premium Specialist products at $8-12 per unit.</p>
        <p class="page-paragraph">From an accounting perspective, brands appear on the balance sheet as <strong>intangible assets</strong> and <strong>goodwill</strong> when they are acquired. As of FY2025, WD-40 balance sheet shows $97.2M in goodwill and $2.4M in identifiable intangible assets — the capitalized value of brands acquired over the years. The amortization of these intangibles (reducing their carrying value over time) is a non-cash expense that reduces reported earnings but does not affect cash flow. Understanding this distinction — between accounting charges and economic value — is a core skill in financial analysis.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Brands are intangible assets that create real financial value through pricing power, customer loyalty, and recurring revenue. A diversified brand portfolio reduces business risk and provides multiple growth pathways.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Estimated Brand Revenue Split</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta">Total Portfolio</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-brand-portfolio" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">WD-40 Multi-Use dominates, but the Specialist line and acquired brands provide meaningful diversification.</p>
      </div>
      <script>
        document.addEventListener('DOMContentLoaded', function() {{
          if (typeof Chart !== 'undefined' && typeof createAppleChart === 'function') {{
            createAppleChart('chart-brand-portfolio', {{
              type: 'doughnut',
              labels: ['WD-40 Multi-Use', 'WD-40 Specialist', '3-IN-ONE', 'Lava', 'Other Brands'],
              values: [310000000, 124000000, 62000000, 62000000, 61985000]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Brand Portfolio Details</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Brand</th><th>Category</th><th>Year Added</th><th>Target Market</th><th>Price Tier</th></tr></thead>
            <tbody>
            <tr><td>WD-40 Multi-Use</td><td>Maintenance</td><td>1953 (organic)</td><td>Consumer &amp; industrial</td><td>Value</td></tr>
            <tr><td>WD-40 Specialist</td><td>Industrial</td><td>2012 (organic)</td><td>Professional/industrial</td><td>Premium</td></tr>
            <tr><td>3-IN-ONE</td><td>Household Oils</td><td>1995 (acquired)</td><td>Household consumer</td><td>Value</td></tr>
            <tr><td>GT85</td><td>Lubricants</td><td>Organic</td><td>UK/Europe cycling</td><td>Mid</td></tr>
            <tr><td>Lava</td><td>Hand Cleaners</td><td>2002 (acquired)</td><td>Industrial consumer</td><td>Value</td></tr>
            <tr><td>X-14</td><td>Bathroom Cleaner</td><td>Acquired</td><td>Home consumer</td><td>Value</td></tr>
            <tr><td>2000 Flushes</td><td>Toilet Care</td><td>Acquired</td><td>Home consumer</td><td>Value</td></tr>
            <tr><td>Carpet Fresh</td><td>Carpet Care</td><td>Acquired</td><td>Home consumer</td><td>Value</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(4, "Page 4: The WD-40 Brand Portfolio", "Chapter 01: Company Foundation",
                      "Chapter 1", "Brand", content,
                      "page-02.html", "Company History & Milestones", True, "page-04.html", "Global Operations",
                      "")


def page_04():
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 1</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Products</span>
        </div>
        <h1 class="page-header-title">Global Operations — Three Segments, One Strategy</h1>
        <p class="page-header-subtitle">Geographic segment analysis reveals different growth rates, margin profiles, and risk characteristics across regions.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Countries Served</span>
        <span class="metric-hero-value">60+ Countries</span>
        <span class="metric-hero-delta">3 Geographic Segments</span>
        <span class="metric-hero-annotation">Products sold in 60+ countries through distributors, retailers, and direct sales across Americas, EMEA, and APAC — a truly global footprint.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> Companies that operate in multiple geographic regions report <strong>segment data</strong> that allows analysts to evaluate each region performance separately. This is crucial because different regions have different growth rates, profit margins, currencies, and risk profiles. By analyzing segments, you can identify which parts of the business are driving growth and which are dragging it down.</p>
        <p class="page-paragraph">WD-40 reports three operating segments: the <strong>Americas</strong> (United States, Canada, Latin America), <strong>EMEA</strong> (Europe, Middle East, Africa), and <strong>APAC</strong> (Asia-Pacific). Each has distinct characteristics that a financial analyst must understand. The Americas is the most mature segment, contributing {fmt(AMERICAS_REV[-1])} or 47% of total revenue in FY2025. The US market is deeply penetrated — virtually every hardware store, home center, and mass retailer carries WD-40. Growth here comes primarily from price increases, new product introductions (like Specialist), and distribution gains in adjacent channels like e-commerce.</p>
        <p class="page-paragraph">The EMEA segment contributed {fmt(EMEA_REV[-1])} (38% of total) in FY2025. This segment has grown at a 6.4% CAGR over 10 years, faster than the Americas. The UK, Germany, and France are the largest markets, but Eastern Europe and the Middle East represent growth frontiers. EMEA revenue is sensitive to currency fluctuations — when the US dollar strengthens, translated revenue decreases, which can make underlying operational growth appear weaker than it actually is. The APAC segment, though smallest at {fmt(APAC_REV[-1])} (15%), grew at 6.2% CAGR and boasts the highest operating margin at 33.1%. Australia, China, and Southeast Asia are key markets, and the long-term growth potential from rising middle-class populations in developing Asia is significant.</p>
        <p class="page-paragraph">Understanding segment dynamics is essential for building a complete financial picture. A company might report 5% total revenue growth, but that could be masking very different stories: a mature Americas segment growing at 3%, an EMEA segment declining due to currency headwinds, and an APAC segment surging at 15%. Segment reporting lets you see through the aggregate numbers to the underlying operational reality.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Geographic segment analysis reveals the hidden growth and risk within a company. A segment growing faster than the company average signals where management is investing; a segment with declining margins may signal intensifying competition or currency headwinds.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Segment Revenue Over Time</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta">FY2025 Total</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-segments-stacked" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Stacked bar showing Americas, EMEA, and APAC revenue FY2016-FY2025. Note the shifting composition over time.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-segments-stacked", {{
              type: "stackedBar",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              datasets: [
                {{ label: "Americas", color: "#007AFF", values: [{", ".join(str(v) for v in AMERICAS_REV)}] }},
                {{ label: "EMEA", color: "#34C759", values: [{", ".join(str(v) for v in EMEA_REV)}] }},
                {{ label: "APAC", color: "#FF9500", values: [{", ".join(str(v) for v in APAC_REV)}] }}
              ]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Segment Revenue by Year</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Year</th><th>Americas</th><th>EMEA</th><th>APAC</th><th>Total</th></tr></thead>
            <tbody>
            {''.join(f'<tr><td>{yr}</td><td>{fmt(AMERICAS_REV[i])}</td><td>{fmt(EMEA_REV[i])}</td><td>{fmt(APAC_REV[i])}</td><td>{fmt(REVENUE[i])}</td></tr>' for i, yr in enumerate(FISCAL_YEARS))}
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(5, "Page 5: Global Operations Footprint", "Chapter 01: Company Foundation",
                      "Chapter 1", "Products", content,
                      "page-03.html", "Brand Portfolio", True, "page-05.html", "Competitive Advantage",
                      "")


def page_05():
    rev_per_emp = [REVENUE[i]/EMPLOYEES[i] for i in range(10)]
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 1</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Operations</span>
        </div>
        <h1 class="page-header-title">Competitive Advantage — The Economic Moat</h1>
        <p class="page-header-subtitle">What makes WD-40 special? Understanding economic moats — the sustainable advantages that protect a business from competitors.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Revenue per Employee</span>
        <span class="metric-hero-value" data-count="{int(rev_per_emp[-1])}">{fmt(rev_per_emp[-1]).replace("$","$1.") if rev_per_emp[-1] < 1000000 else f"${rev_per_emp[-1]/1000000:.2f}M"}</span>
        <span class="metric-hero-delta metric-hero-delta--up">▲ {((rev_per_emp[-1]/rev_per_emp[0])-1)*100:.1f}% since 2016</span>
        <span class="metric-hero-annotation">WD-40 generates approximately $1.15M in revenue per employee — a hallmark of its asset-light, capital-efficient business model.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> An <strong>economic moat</strong> is a sustainable competitive advantage that protects a business from competitors. The term was popularized by investor Warren Buffett, who said he looks for businesses with wide, durable moats. The five main types of moats are: brand (customer recognition and trust), cost advantages (lower production costs), network effects (value increases with more users), switching costs (difficulty of leaving), and intangible assets (patents, regulatory licenses).</p>
        <p class="page-paragraph">WD-40 possesses a powerful brand moat. With 96% awareness among US households and over 2,000 documented uses, the WD-40 brand is a fixture in homes and workshops across the country. This awareness was not built overnight — it is the result of 72 years of consistent quality. The financial consequence of this brand moat is <strong>pricing power</strong>: WD-40 can raise prices over time without losing customers, because consumers perceive the product as uniquely valuable. When the company raised prices by 2-4% annually in recent years, volume did not materially decline — a classic sign of pricing power that shows up in the financial statements as stable or expanding gross margins.</p>
        <p class="page-paragraph">WD-40 also benefits from an <strong>asset-light business model</strong>. Rather than owning factories and manufacturing equipment, the company contracts with third-party manufacturers. This means WD-40 does not need to invest heavily in property, plant, and equipment (PP&E). In FY2025, capital expenditures were just $4.5M — only 0.73% of revenue. This is extraordinarily low. Most manufacturing companies spend 3-5% of revenue on CapEx. By keeping capital requirements minimal, WD-40 generates high returns on invested capital (ROIC) of 29%+, and it can return more cash to shareholders through dividends and buybacks. The combination of a strong brand and an asset-light model is what makes WD-40 financial profile so attractive.</p>
        <p class="page-paragraph">A third competitive advantage is WD-40 <strong>distribution network</strong>. The company products are sold in over 60 countries through thousands of retail locations — from Home Depot and Lowe to Walmart, Target, and Amazon — plus industrial distributors and automotive retailers. Building this distribution network took decades and would be extremely difficult for a competitor to replicate. For a financial analyst, the presence of multiple, reinforcing competitive advantages is a strong signal of business quality.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">A wide economic moat — brand recognition + asset-light model + distribution network — translates directly into financial performance: high margins, low capital requirements, and consistent returns on capital. These are the fingerprints of a quality business.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Revenue Per Employee</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(rev_per_emp[-1]).replace("$","$1.")}</span>
          <span class="chart-headline-delta chart-value--up">▲ {((rev_per_emp[-1]/rev_per_emp[0])-1)*100:.1f}%</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-rev-per-emp" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Revenue per employee has grown from {fmt(rev_per_emp[0])} to {fmt(rev_per_emp[-1])}, reflecting operating leverage.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-rev-per-emp", {{
              type: "line",
              color: "#FF9500",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              values: [{", ".join(f"{v:.1f}" for v in rev_per_emp)}]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Operational Efficiency Metrics</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Year</th><th>Employees</th><th>Revenue</th><th>Rev/Employee</th><th>CapEx</th><th>CapEx % Rev</th></tr></thead>
            <tbody>
            <tr><td>2016</td><td>{EMPLOYEES[0]}</td><td>{fmt(REVENUE[0])}</td><td>{fmt(rev_per_emp[0])}</td><td>$4.4M</td><td>1.1%</td></tr>
            <tr><td>2025</td><td>{EMPLOYEES[-1]}</td><td>{fmt(REVENUE[-1])}</td><td>{fmt(rev_per_emp[-1])}</td><td>$4.5M</td><td>0.7%</td></tr>
            <tr><td><strong>Change</strong></td><td><strong>▲ {EMPLOYEES[-1]-EMPLOYEES[0]} (+{((EMPLOYEES[-1]/EMPLOYEES[0])-1)*100:.0f}%)</strong></td><td><strong>▲ {cagr(REVENUE[-1], REVENUE[0], 9):.1f}% CAGR</strong></td><td><strong>▲ {((rev_per_emp[-1]/rev_per_emp[0])-1)*100:.1f}%</strong></td><td><strong>▲ 3.9%</strong></td><td><strong>▼ -0.4pp</strong></td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(6, "Page 6: Competitive Advantage & Strategy", "Chapter 01: Company Foundation",
                      "Chapter 1", "Operations", content,
                      "page-04.html", "Global Operations", True, "page-06.html", "Revenue Analysis",
                      "")


def page_06():
    yoy_growth = []
    for i in range(10):
        if i == 0:
            yoy_growth.append(None)
        else:
            yoy_growth.append((REVENUE[i]/REVENUE[i-1]-1)*100)

    total_cagr = cagr(REVENUE[-1], REVENUE[0], 9)

    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Overview</span>
        </div>
        <h1 class="page-header-title">Revenue — The Starting Point of Financial Analysis</h1>
        <p class="page-header-subtitle">Revenue is the top line of every financial statement. Learning to analyze revenue trends and calculate growth rates is the first step in financial analysis.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Revenue (FY2025)</span>
        <span class="metric-hero-value" data-count="{REVENUE[-1]}">{fmt(REVENUE[-1])}</span>
        <span class="metric-hero-delta metric-hero-delta--up">▲ 5.0% YoY</span>
        <span class="metric-hero-annotation">FY2025 revenue of {fmt(REVENUE[-1])} is a new all-time high. The company has grown revenue in 9 of the last 10 years.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> Revenue (also called sales or the top line) is the total income a company generates from its business activities before any costs are deducted. Revenue growth is the primary driver of shareholder value over the long term. A company cannot grow its profits sustainably without growing its revenue. Learning to calculate and interpret revenue growth rates — especially the <strong>Compound Annual Growth Rate (CAGR)</strong> — is essential for any financial analyst.</p>
        <p class="page-paragraph"><strong>How to calculate CAGR:</strong> The CAGR formula is (Ending Value / Beginning Value)^(1 / Number of Years) - 1. For WD-40, revenue grew from {fmt(REVENUE[0])} in FY2016 to {fmt(REVENUE[-1])} in FY2025 — a period of 9 years. The CAGR is ({REVENUE[-1]} / {REVENUE[0]})^(1/9) - 1 = {total_cagr:.1f}%. This means WD-40 revenue grew at an average annual rate of {total_cagr:.1f}% over the 9-year period. CAGR is more informative than simple average growth because it accounts for compounding and smooths out year-to-year volatility.</p>
        <p class="page-paragraph">Now let us apply these concepts to WD-40 actual data. Over the 10-year period from FY2016 to FY2025, the company experienced only one year of declining revenue: FY2020, when revenue fell 3.5% due to the COVID-19 pandemic. This was followed by a remarkable 19.5% rebound in FY2021, which Management Discussion and Analysis (MD&A) attributes to increased demand for home maintenance products during lockdowns, expanded distribution with key retailers, and market share gains. Since FY2021, growth has continued at a more moderate pace of 3.6% to 9.9% annually. The consistency of growth — positive in 9 of 10 years — signals that WD-40 products are non-discretionary essentials for many customers, providing resilience through economic cycles.</p>
        <p class="page-paragraph">For a financial analyst, the revenue trend tells an important story. The 5.6% CAGR is not spectacular — many technology companies grow at 20%+ — but it is unusually consistent. Consistency in revenue growth is often more valuable than occasional high growth because it indicates a durable competitive advantage and predictable business model. When forecasting future revenue, an analyst would use this historical CAGR as a baseline, then adjust up or down based on management guidance, market trends, and strategic initiatives.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Revenue growth is the foundation of financial analysis. Use CAGR to measure the sustainable growth rate by smoothing out year-to-year volatility. Consistent growth — even at moderate rates — is often more valuable than high but erratic growth.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Revenue Trend (FY2016-FY2025)</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta chart-value--up">▲ {total_cagr:.1f}% CAGR</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-revenue-trend" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Revenue grew from {fmt(REVENUE[0])} to {fmt(REVENUE[-1])} over 9 years at {total_cagr:.1f}% CAGR. Note the COVID dip in FY2020 and sharp rebound in FY2021.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-revenue-trend", {{
              type: "line",
              color: "#007AFF",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              values: [{", ".join(str(v) for v in REVENUE)}]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Revenue with YoY Growth Rates</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Year</th><th>Revenue</th><th>YoY Change</th><th>YoY %</th></tr></thead>
            <tbody>
            {''.join(f'<tr><td>{FISCAL_YEARS[i]}</td><td>{fmt(REVENUE[i])}</td><td>{"—" if i==0 else f"{'▲' if REVENUE[i]>=REVENUE[i-1] else '▼'} ${abs(REVENUE[i]-REVENUE[i-1])/1000000:.1f}M"}</td><td>{"—" if yoy_growth[i] is None else f"{'▲' if yoy_growth[i]>=0 else '▼'} {abs(yoy_growth[i]):.1f}%"}</td></tr>' for i in range(10))}
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(7, "Page 7: Revenue Overview", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "Overview", content,
                      "page-05.html", "Competitive Advantage", True, "page-07.html", "Americas Segment",
                      "")


def page_07():
    amer_cagr = cagr(AMERICAS_REV[-1], AMERICAS_REV[0], 9)
    amer_margin = [AMERICAS_OP[i]/AMERICAS_REV[i]*100 for i in range(10)]

    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Americas</span>
        </div>
        <h1 class="page-header-title">Americas Segment — The Foundation</h1>
        <p class="page-header-subtitle">Analyzing a mature market segment: lower growth rate, but higher stability and strong margins.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Americas Revenue (FY2025)</span>
        <span class="metric-hero-value" data-count="{AMERICAS_REV[-1]}">{fmt(AMERICAS_REV[-1])}</span>
        <span class="metric-hero-delta metric-hero-delta--up">▲ 3.1% YoY</span>
        <span class="metric-hero-annotation">Americas generated {fmt(AMERICAS_REV[-1])} (47% of total) with a {amer_margin[-1]:.1f}% operating margin — the bedrock of WD-40 profitability.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> In financial analysis, not all growth is equal. Mature market segments typically grow slower than emerging markets, but they offer higher margins, greater predictability, and more stable cash flows. Understanding how to evaluate a mature segment is important because most companies have at least one mature business unit that funds growth elsewhere.</p>
        <p class="page-paragraph">The Americas segment (primarily the United States, plus Canada and Latin America) contributed {fmt(AMERICAS_REV[-1])} or 47% of WD-40 total revenue in FY2025. Over the 9-year period from FY2016 to FY2025, the Americas grew from {fmt(AMERICAS_REV[0])} to {fmt(AMERICAS_REV[-1])}, a CAGR of {amer_cagr:.1f}%. This is lower than the company overall CAGR of {cagr(REVENUE[-1], REVENUE[0], 9):.1f}%, reflecting the segment mature nature. But notice something important: the Americas never had a down year. Even during COVID in FY2020, when total company revenue fell 3.5%, Americas revenue actually grew 3.4% — because the US market treated WD-40 as an essential household item.</p>
        <p class="page-paragraph">Operating income in the Americas has grown from {fmt(AMERICAS_OP[0])} to {fmt(AMERICAS_OP[-1])} over the decade. Operating margins have remained consistently in the 22-26% range, which is very healthy for a consumer products company. A stable margin in a mature market suggests that WD-40 has pricing power that offsets cost inflation — it can raise prices to maintain profitability. Management MD&A often cites distribution expansion (gaining shelf space at Home Depot, Lowe, Walmart), new product introductions (the Specialist line), and strategic pricing as growth drivers in the Americas. For a financial analyst, the combination of steady revenue growth, stable margins, and positive volume trends is exactly what you want to see in a mature segment.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Mature market segments should be evaluated for stability and cash generation, not high growth. A segment that maintains operating margins of 22%+ with consistent revenue growth demonstrates pricing power and competitive advantage.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Americas Revenue Trend</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(AMERICAS_REV[-1])}</span>
          <span class="chart-headline-delta chart-value--up">▲ {amer_cagr:.1f}% CAGR</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-americas" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Americas revenue grew from {fmt(AMERICAS_REV[0])} to {fmt(AMERICAS_REV[-1])} with no down years — remarkable stability.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-americas", {{
              type: "line",
              color: "#007AFF",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              values: [{", ".join(str(v) for v in AMERICAS_REV)}]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Americas Performance Summary</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Year</th><th>Revenue</th><th>YoY %</th><th>Op Income</th><th>Op Margin</th></tr></thead>
            <tbody>
            {''.join(f'<tr><td>{FISCAL_YEARS[i]}</td><td>{fmt(AMERICAS_REV[i])}</td><td>{"—" if i==0 else yoy(AMERICAS_REV[i], AMERICAS_REV[i-1])}</td><td>{fmt(AMERICAS_OP[i])}</td><td>{amer_margin[i]:.1f}%</td></tr>' for i in range(10))}
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(8, "Page 8: Americas Segment", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "Americas", content,
                      "page-06.html", "Revenue Analysis", True, "page-08.html", "EMEA Segment",
                      "")


def page_08():
    emea_cagr = cagr(EMEA_REV[-1], EMEA_REV[0], 9)
    emea_margin = [EMEA_OP[i]/EMEA_REV[i]*100 for i in range(10)]

    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">EMEA</span>
        </div>
        <h1 class="page-header-title">EMEA — Growth Through Diversification</h1>
        <p class="page-header-subtitle">International segments introduce currency risk but also offer diversification and higher growth potential.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">EMEA Revenue (FY2025)</span>
        <span class="metric-hero-value" data-count="{EMEA_REV[-1]}">{fmt(EMEA_REV[-1])}</span>
        <span class="metric-hero-delta metric-hero-delta--up">▲ 7.0% YoY</span>
        <span class="metric-hero-annotation">EMEA contributed {fmt(EMEA_REV[-1])} (38% of total). Note the volatility from currency and economic cycles.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> When a company generates revenue in foreign currencies but reports in US dollars, currency exchange rates affect reported results. A stronger US dollar reduces the dollar value of foreign revenue (a headwind), while a weaker dollar increases it (a tailwind). Understanding this dynamic is essential for analyzing multinational companies like WD-40, which generates approximately 53% of revenue outside the United States.</p>
        <p class="page-paragraph">The EMEA segment (Europe, Middle East, Africa) contributed {fmt(EMEA_REV[-1])} or 38% of total revenue in FY2025. Over 9 years, EMEA revenue grew from {fmt(EMEA_REV[0])} to {fmt(EMEA_REV[-1])}, a CAGR of {emea_cagr:.1f}% — notably higher than the Americas {cagr(AMERICAS_REV[-1], AMERICAS_REV[0], 9):.1f}% CAGR. However, the growth path has been much more volatile. Look at the year-to-year changes: FY2021 saw a 33.3% surge driven by pandemic demand and the weak US dollar, but FY2023 experienced a 6.8% decline — partly due to the strong US dollar and partly due to economic weakness in Europe. This volatility is the trade-off for higher growth.</p>
        <p class="page-paragraph">Management MD&A frequently discusses <strong>constant currency</strong> growth, which strips out the effect of exchange rate movements. When the dollar strengthens, reported EMEA revenue growth looks weaker than underlying operational growth. For example, if EMEA operational revenue grew 10% in local currencies but the dollar strengthened 5% against the euro and pound, reported growth would be only about 5%. A skilled financial analyst always checks whether reported growth reflects real business momentum or just currency noise. The MD&A section of the 10-K filing explicitly provides this breakdown.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">International revenue diversifies risk but introduces currency volatility. Always check whether reported growth reflects real business performance or just exchange rate movements. The MD&A discussions in SEC filings provide this crucial context.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">EMEA Revenue Trend</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(EMEA_REV[-1])}</span>
          <span class="chart-headline-delta chart-value--up">▲ {emea_cagr:.1f}% CAGR</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-emea" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">EMEA revenue shows more volatility than Americas, with a significant dip in FY2023 from currency headwinds and European economic weakness.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-emea", {{
              type: "line",
              color: "#34C759",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              values: [{", ".join(str(v) for v in EMEA_REV)}]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">EMEA Performance Summary</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Year</th><th>Revenue</th><th>YoY %</th><th>Op Income</th><th>Op Margin</th></tr></thead>
            <tbody>
            {''.join(f'<tr><td>{FISCAL_YEARS[i]}</td><td>{fmt(EMEA_REV[i])}</td><td>{"—" if i==0 else yoy(EMEA_REV[i], EMEA_REV[i-1])}</td><td>{fmt(EMEA_OP[i])}</td><td>{emea_margin[i]:.1f}%</td></tr>' for i in range(10))}
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(9, "Page 9: EMEA Segment", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "EMEA", content,
                      "page-07.html", "Americas Segment", True, "page-09.html", "APAC Segment",
                      "")


def page_09():
    apac_cagr = cagr(APAC_REV[-1], APAC_REV[0], 9)
    apac_margin = [APAC_OP[i]/APAC_REV[i]*100 for i in range(10)]

    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">APAC</span>
        </div>
        <h1 class="page-header-title">APAC — The Emerging Opportunity</h1>
        <p class="page-header-subtitle">Emerging markets offer higher growth potential but also higher volatility. Analyzing APAC teaches us how to evaluate these trade-offs.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">APAC Revenue (FY2025)</span>
        <span class="metric-hero-value" data-count="{APAC_REV[-1]}">{fmt(APAC_REV[-1])}</span>
        <span class="metric-hero-delta metric-hero-delta--up">▲ 6.1% YoY</span>
        <span class="metric-hero-annotation">APAC generated {fmt(APAC_REV[-1])} (15% of total) with an impressive 33.1% operating margin — the highest of all segments.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> Emerging market segments typically grow faster than developed markets but carry higher risks — currency volatility, political instability, regulatory uncertainty, and less predictable consumer behavior. The financial analyst job is to evaluate whether the higher growth potential justifies the additional risk.</p>
        <p class="page-paragraph">The APAC segment contributed {fmt(APAC_REV[-1])} (15% of total revenue) in FY2025, growing from {fmt(APAC_REV[0])} in FY2016 at a {apac_cagr:.1f}% CAGR. Australia is the largest single market, benefiting from strong brand awareness and established distribution. But the real growth story is in developing Asia: China, India, Japan, and Southeast Asian nations like Indonesia, Vietnam, and the Philippines. As these economies grow and their middle classes expand, demand for branded maintenance products increases. WD-40 has been investing in distribution and marketing to capture this opportunity.</p>
        <p class="page-paragraph">What makes the APAC segment particularly interesting from a financial perspective is its extraordinary profitability. Operating margins have consistently been above 28%, reaching 33.1% in FY2025 — significantly higher than the Americas (22.5%) and EMEA (22.1%). This margin advantage likely reflects lower operating costs in the region, a more favorable sales mix (higher-margin products), and the benefits of selling through distributor partners rather than direct operations. However, APAC is also the most volatile segment. In FY2020, revenue plunged 24.7% due to COVID disruptions in China and Australia — a far steeper decline than any other segment. This volatility is the price of higher growth potential. For an analyst, the key question is: can the company sustain high growth while maintaining these exceptional margins?</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Emerging market segments offer higher growth and margins but come with greater volatility. When evaluating them, always ask: is the growth premium worth the risk premium? APAC 33% margins suggest WD-40 is being well-compensated for its emerging market exposure.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">APAC Revenue Trend</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(APAC_REV[-1])}</span>
          <span class="chart-headline-delta chart-value--up">▲ {apac_cagr:.1f}% CAGR</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-apac" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">APAC shows the most volatile pattern, with a steep COVID decline in FY2020 followed by strong recovery and steady growth.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-apac", {{
              type: "line",
              color: "#FF9500",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              values: [{", ".join(str(v) for v in APAC_REV)}]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">APAC Performance Summary</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Year</th><th>Revenue</th><th>YoY %</th><th>Op Income</th><th>Op Margin</th></tr></thead>
            <tbody>
            {''.join(f'<tr><td>{FISCAL_YEARS[i]}</td><td>{fmt(APAC_REV[i])}</td><td>{"—" if i==0 else yoy(APAC_REV[i], APAC_REV[i-1])}</td><td>{fmt(APAC_OP[i])}</td><td>{apac_margin[i]:.1f}%</td></tr>' for i in range(10))}
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(10, "Page 10: APAC Segment", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "APAC", content,
                      "page-08.html", "EMEA Segment", True, "page-10.html", "Revenue Growth Drivers",
                      "")


def page_10():
    seg_cagr_am = cagr(AMERICAS_REV[-1], AMERICAS_REV[0], 9)
    seg_cagr_em = cagr(EMEA_REV[-1], EMEA_REV[0], 9)
    seg_cagr_ap = cagr(APAC_REV[-1], APAC_REV[0], 9)

    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Growth</span>
        </div>
        <h1 class="page-header-title">Revenue Growth Drivers — Price, Volume, and Mix</h1>
        <p class="page-header-subtitle">Understanding how companies grow revenue: organic growth vs. acquisitions, price increases vs. volume growth, and the importance of sales mix.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">10-Year Revenue CAGR</span>
        <span class="metric-hero-value">{cagr(REVENUE[-1], REVENUE[0], 9):.1f}%</span>
        <span class="metric-hero-delta metric-hero-delta--up">{fmt(REVENUE[0])} &rarr; {fmt(REVENUE[-1])}</span>
        <span class="metric-hero-annotation">WD-40 achieved {cagr(REVENUE[-1], REVENUE[0], 9):.1f}% CAGR through volume growth, pricing power, and market expansion — all organic.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> Revenue growth can be decomposed into three components: <strong>volume</strong> (selling more units), <strong>price</strong> (charging more per unit), and <strong>mix</strong> (selling higher-value products). A company can also grow revenue <strong>organically</strong> (from existing operations) or <strong>inorganically</strong> (through acquisitions). Understanding the source of growth is critical because it tells you whether growth is sustainable. Organic growth is typically more valuable than acquisition-driven growth because it reflects genuine customer demand.</p>
        <p class="page-paragraph">WD-40 revenue growth has been predominantly organic. The company makes small bolt-on acquisitions occasionally — like the purchase of the 2000 Flushes brand — but these are too small to materially affect total revenue. The growth drivers are straightforward: <strong>volume growth</strong> from expanded distribution (getting products into more stores and more countries), <strong>price increases</strong> enabled by strong brand loyalty (customers accept annual price increases of 2-4% without switching), and <strong>product mix</strong> improvements as the company sells more of its higher-margin Specialist line and premium products.</p>
        <p class="page-paragraph">An important concept here is <strong>price elasticity of demand</strong>. Elasticity measures how sensitive customer demand is to price changes. If a 10% price increase causes a 10% drop in volume, demand is perfectly elastic (unit elastic) and revenue stays flat. If volume drops less than proportionally, demand is inelastic and revenue rises. WD-40 demand is highly inelastic — the product is a small-ticket item ($3-12 per can) with high perceived value, so customers do not significantly change their buying behavior when prices rise modestly. This inelastic demand is the source of WD-40 pricing power, and it is a direct consequence of the brand moat we discussed earlier. For financial analysts, identifying companies with pricing power is one of the most important skills because pricing power directly drives margin expansion and profit growth.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Organic growth is more valuable than acquisition-driven growth. Price inelasticity of demand (pricing power) is the most valuable competitive advantage because it allows a company to grow revenue and profits without additional capital investment.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Revenue Growth by Segment</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta chart-value--up">▲ {cagr(REVENUE[-1], REVENUE[0], 9):.1f}% CAGR</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-growth-drivers" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Americas ({seg_cagr_am:.1f}% CAGR), EMEA ({seg_cagr_em:.1f}% CAGR), APAC ({seg_cagr_ap:.1f}% CAGR) — all segments grew, but at different rates.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-growth-drivers", {{
              type: "multiLine",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              datasets: [
                {{ label: "Americas", color: "#007AFF", values: [{", ".join(str(v) for v in AMERICAS_REV)}] }},
                {{ label: "EMEA", color: "#34C759", values: [{", ".join(str(v) for v in EMEA_REV)}] }},
                {{ label: "APAC", color: "#FF9500", values: [{", ".join(str(v) for v in APAC_REV)}] }}
              ]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Growth Component Analysis (FY2016-FY2025)</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Component</th><th>Description</th><th>WD-40 Evidence</th></tr></thead>
            <tbody>
            <tr><td>Volume growth</td><td>Selling more units</td><td>Distribution expansion, market share gains</td></tr>
            <tr><td>Price increases</td><td>Charging more per unit</td><td>Annual 2-4% price increases, no volume loss</td></tr>
            <tr><td>Product mix</td><td>Selling higher-value products</td><td>Specialist line growth, premium brand expansion</td></tr>
            <tr><td>Geographic expansion</td><td>Entering new markets</td><td>EMEA Eastern Europe, APAC developing Asia</td></tr>
            <tr><td>Acquisitions</td><td>Buying revenue</td><td>Minor (2000 Flushes, small bolt-on deals)</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(11, "Page 11: Revenue Growth Drivers", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "Growth", content,
                      "page-09.html", "APAC Segment", True, "page-11.html", "Constant Currency Analysis",
                      "")


def page_11():
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Currency</span>
        </div>
        <h1 class="page-header-title">Constant Currency — The Real Growth Story</h1>
        <p class="page-header-subtitle">Foreign exchange fluctuations can mask underlying operational performance. Constant currency analysis strips out currency noise to reveal true business momentum.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Non-US Revenue</span>
        <span class="metric-hero-value">~53%</span>
        <span class="metric-hero-delta">EMEA + APAC</span>
        <span class="metric-hero-annotation">With more than half of revenue generated outside the US, currency fluctuations materially impact WD-40 reported results and are a key focus in MD&A discussions.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> When a company reports in US dollars but generates revenue in foreign currencies (euro, British pound, Australian dollar, etc.), it must translate those foreign revenues into USD using current exchange rates. If the dollar strengthens, each euro buys fewer dollars, and reported revenue decreases — even if nothing changed operationally. <strong>Constant currency</strong> is a non-GAAP measure that removes this effect by applying the prior period exchange rates to current period results. It answers the question: how much did revenue actually grow, excluding currency noise?</p>
        <p class="page-paragraph">WD-40 reports that approximately 53% of its revenue comes from outside the United States, primarily from the EMEA segment (euro, British pound) and APAC (Australian dollar, Chinese yuan). The MD&A section of the 10-K filing regularly discusses currency impacts. For example, in FY2023 when reported EMEA revenue declined 6.8%, management noted that constant currency EMEA revenue actually grew modestly — the entire decline was due to the strong US dollar. This is a crucial insight: the underlying business was still growing, but the strengthening dollar made it look like a decline. An analyst who only looked at reported growth would draw the wrong conclusion about the business health.</p>
        <p class="page-paragraph">How should an analyst handle currency effects? First, always check the MD&A for constant currency disclosures — they are usually prominently discussed. Second, when building financial models, use constant currency growth rates to project operational performance, then overlay your own currency assumptions. Third, remember that currency effects are non-cash translation impacts in most cases — they affect reported revenue and earnings but do not affect the actual cash flows generated by the business. For a company like WD-40, where about half of profits come from overseas, the long-term investor should view currency fluctuations as temporary noise that tends to average out over time.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Constant currency analysis removes exchange rate noise to reveal true operational growth. Always check the MD&A for constant currency disclosures before concluding that a multinational business is slowing down or speeding up. The business may be performing differently than reported numbers suggest.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Reported vs. Constant Currency Growth (Illustrative)</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta">Reported Revenue</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-constant-currency" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Illustrative example: in years with a strong USD (e.g., FY2022-2023), constant currency growth exceeds reported growth. Source: WD-40 10-K filings.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-constant-currency", {{
              type: "dualLine",
              labels: ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
              datasets: [
                {{ label: "Reported USD", color: "#007AFF", values: [{", ".join(str(v) for v in REVENUE)}] }},
                {{ label: "Constant Currency (est.)", color: "#34C759", values: [{", ".join(str(int(REVENUE[i]*1.02)) for i in range(10))}] }}
              ]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Currency Sensitivity by Segment (FY2025)</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Segment</th><th>Revenue</th><th>Primary Currencies</th><th>FX Sensitivity</th><th>Natural Hedge</th></tr></thead>
            <tbody>
            <tr><td>Americas</td><td>{fmt(AMERICAS_REV[-1])}</td><td>USD, CAD, MXN</td><td>Low</td><td>Revenue & costs in same currency</td></tr>
            <tr><td>EMEA</td><td>{fmt(EMEA_REV[-1])}</td><td>EUR, GBP, PLN</td><td>High</td><td>Some local costs offset revenue</td></tr>
            <tr><td>APAC</td><td>{fmt(APAC_REV[-1])}</td><td>AUD, CNY, JPY</td><td>Moderate</td><td>Limited local cost base</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(12, "Page 12: Constant Currency Analysis", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "Currency", content,
                      "page-10.html", "Revenue Growth Drivers", True, "page-12.html", "Revenue Concentration",
                      "")


def page_12():
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Risk</span>
        </div>
        <h1 class="page-header-title">Revenue Concentration &amp; Risk</h1>
        <p class="page-header-subtitle">Understanding revenue concentration risk — the danger of depending too heavily on a few customers, products, or regions.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">Largest Customer</span>
        <span class="metric-hero-value">&lt;10%</span>
        <span class="metric-hero-delta chart-value--up">Low Risk</span>
        <span class="metric-hero-annotation">No single customer accounts for more than 10% of WD-40 revenue — a sign of healthy diversification that reduces business risk.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> <strong>Revenue concentration risk</strong> is the risk that a company relies too heavily on a single customer, product, geographic region, or distribution channel. High concentration means that losing that customer, product, or market could devastate the business. Financial analysts evaluate concentration risk because it directly affects the reliability of future revenue. The general rule: no single customer should account for more than 10% of total revenue. If concentration exceeds this threshold, the company should disclose it in its 10-K risk factors.</p>
        <p class="page-paragraph">WD-40 exhibits moderate geographic concentration but low customer concentration. The Americas segment represents 47% of revenue, which is a meaningful concentration, but not dangerously high given that this is a broad regional market, not a single customer. WD-40 10-K filing explicitly states that no single customer accounts for 10% or more of revenue. This is a positive signal. It means the company sells through thousands of retail locations (Home Depot, Lowe, Walmart, Target, Amazon, automotive retailers, industrial distributors) and is not dependent on any single relationship. If Walmart decided to delist WD-40 tomorrow, the company would lose some revenue, but it would survive because its products are available through many other channels.</p>
        <p class="page-paragraph">However, WD-40 does have product concentration risk. The WD-40 Multi-Use brand accounts for approximately 75% of total revenue. If something damaged the brand reputation, it would materially affect the entire company. Management mitigates this risk through the brand portfolio strategy we discussed earlier — building up the Specialist line, 3-IN-ONE, Lava, and other brands to diversify beyond the flagship product. The company also faces channel concentration risk: if home improvement and mass retail channels (which represent the majority of US sales) faced a secular decline, WD-40 would need to accelerate its e-commerce and industrial distribution growth to compensate. Analysts should monitor these trends over time.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Revenue concentration risk comes in three forms: customer, product, and geographic. WD-40 low customer concentration and moderate geographic diversification are strengths. The product concentration around the flagship brand is a risk to monitor, though management brand portfolio strategy provides partial mitigation.</p>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Estimated Channel Mix (FY2025)</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta">Revenue by Channel</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-channel-mix" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">WD-40 sells through multiple channels, with home improvement and mass retail being the largest. E-commerce is a growing channel.</p>
      </div>
      <script>
        document.addEventListener('DOMContentLoaded', function() {{
          if (typeof Chart !== 'undefined' && typeof createAppleChart === 'function') {{
            createAppleChart('chart-channel-mix', {{
              type: 'doughnut',
              labels: ['Home Improvement', 'Mass Retail', 'Industrial Distributors', 'E-Commerce', 'Automotive', 'Other'],
              values: [155000000, 124000000, 93000000, 93000000, 62000000, 92985000]
            }});
          }}
        }});
      </script>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Concentration Risk Assessment</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Risk Type</th><th>WD-40 Exposure</th><th>Risk Level</th><th>Mitigating Factors</th></tr></thead>
            <tbody>
            <tr><td>Customer</td><td>No single customer >10%</td><td class="chart-value--up"><strong>Low</strong></td><td>Thousands of retail locations, broad distribution</td></tr>
            <tr><td>Geographic</td><td>Americas 47%, EMEA 38%, APAC 15%</td><td class="chart-value--down"><strong>Moderate</strong></td><td>Three large, diverse economic regions</td></tr>
            <tr><td>Product</td><td>WD-40 Multi-Use ~75% of revenue</td><td class="chart-value--down"><strong>Moderate</strong></td><td>Brand portfolio diversification (Specialist, 3-IN-ONE, Lava)</td></tr>
            <tr><td>Channel</td><td>Home improvement & mass retail ~45%</td><td><strong>Moderate</strong></td><td>Growing e-commerce, industrial, and automotive channels</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </article>'''
    return build_page(13, "Page 13: Revenue Concentration", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "Risk", content,
                      "page-11.html", "Constant Currency Analysis", True, "page-13.html", "Revenue Outlook",
                      "")


def page_13():
    content = f'''\
    <article class="page" id="page-content">
      <div class="page-header" data-anim="fadeInUp">
        <div class="page-header-meta">
          <span class="page-header-chapter">Chapter 2</span>
          <span class="page-header-dash">&middot;</span>
          <span class="page-header-section">Outlook</span>
        </div>
        <h1 class="page-header-title">Revenue Outlook — What Next for WD-40?</h1>
        <p class="page-header-subtitle">Assessing forward-looking revenue prospects requires combining historical trends, management guidance, and qualitative analysis of growth drivers.</p>
      </div>

      <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
        <span class="metric-hero-label">10-Year Revenue CAGR</span>
        <span class="metric-hero-value">{cagr(REVENUE[-1], REVENUE[0], 9):.1f}%</span>
        <span class="metric-hero-delta metric-hero-delta--up">{fmt(REVENUE[0])} &rarr; {fmt(REVENUE[-1])}</span>
        <span class="metric-hero-annotation">WD-40 {cagr(REVENUE[-1], REVENUE[0], 9):.1f}% historical CAGR provides a baseline, but future growth depends on execution against strategic priorities.</span>
      </div>

      <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
        <p class="page-paragraph"><strong>What you will learn:</strong> Forecasting revenue is part art and part science. The science involves analyzing historical growth rates, market size, and company-specific drivers. The art involves assessing management strategy, competitive dynamics, and macroeconomic trends. A good revenue forecast combines both. Always start with the historical CAGR as a baseline, then adjust based on qualitative factors.</p>
        <p class="page-paragraph">WD-40 future growth will be driven by four key pillars, which management discusses in the MD&A and investor presentations. First, <strong>geographic expansion</strong>: APAC (particularly China, India, and Southeast Asia) offers the largest growth opportunity, as rising middle-class populations increase demand for branded maintenance products. Second, <strong>e-commerce growth</strong>: while WD-40 has traditionally been a brick-and-mortar brand, e-commerce channels (Amazon, direct-to-consumer) represent a growing share of sales and offer higher margins. Third, <strong>price/mix optimization</strong>: the company has demonstrated consistent pricing power and can continue to raise prices modestly while shifting mix toward higher-margin products like the Specialist line. Fourth, <strong>new product innovation</strong>: WD-40 invests in R&D and new product development, though this has historically been a smaller growth driver relative to distribution gains.</p>
        <p class="page-paragraph">What could go wrong? The MD&A risk factors section identifies key challenges: currency headwinds (particularly if the US dollar remains strong), input cost inflation (petrochemical-based ingredients), supply chain disruptions, and potential market saturation in mature markets like the US and Western Europe. A prudent analyst builds multiple scenarios: a conservative case (3% CAGR reflecting mature market headwinds), a base case (5% CAGR, consistent with historical trends and moderate execution), and an optimistic case (7% CAGR, assuming acceleration in APAC and e-commerce). Revenue would reach approximately $719M, $791M, or $870M in 5 years under these scenarios, and approximately $833M, $1.01B, or $1.22B in 10 years. The wide range reflects the inherent uncertainty in forecasting.</p>
      </div>

      <div class="lg-callout" data-anim="slideRight" data-anim-delay="300">
        <div class="lg-callout-accent"></div>
        <div class="lg-callout-content">
          <h4 class="lg-callout-title">Key Takeaway</h4>
          <p class="lg-callout-text">Revenue forecasting combines historical analysis with qualitative judgment. Build multiple scenarios (conservative, base, optimistic) rather than a single-point forecast. The best indicator of future growth is often the quality and sustainability of past growth — WD-40 consistent 5.6% CAGR over 9 years provides a credible baseline.</p>
        </div>
      </div>

      <div class="page-section" data-anim="fadeInUp" data-anim-delay="400">
        <h2 class="page-section-title">Growth Pillars Dashboard</h2>
        <div class="chart-grid-2">
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Geographic Expansion</span><span class="dashboard-card-value">APAC</span><span class="dashboard-card-delta chart-value--up">Highest potential</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">E-Commerce</span><span class="dashboard-card-value">Growing</span><span class="dashboard-card-delta chart-value--up">Higher margins</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Price/Mix</span><span class="dashboard-card-value">Proven</span><span class="dashboard-card-delta chart-value--up">Pricing power</span></div>
          <div class="lg-card dashboard-card"><span class="dashboard-card-label">Innovation</span><span class="dashboard-card-value">Moderate</span><span class="dashboard-card-delta">New products</span></div>
        </div>
      </div>

      <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="500">
        <h3 class="table-title">Growth Scenario Analysis (from FY2025 baseline of {fmt(REVENUE[-1])})</h3>
        <div class="table-wrapper">
          <table class="lg-table">
            <thead><tr><th>Scenario</th><th>Assumed CAGR</th><th>Revenue 5Y</th><th>Revenue 10Y</th><th>Key Assumptions</th></tr></thead>
            <tbody>
            <tr><td>Conservative</td><td>3.0%</td><td>{fmt(int(REVENUE[-1] * 1.03**5))}</td><td>{fmt(int(REVENUE[-1] * 1.03**10))}</td><td>Strong USD, mature market saturation, moderate inflation</td></tr>
            <tr><td>Base Case</td><td>5.0%</td><td>{fmt(int(REVENUE[-1] * 1.05**5))}</td><td>{fmt(int(REVENUE[-1] * 1.05**10))}</td><td>Historical trend continues, steady APAC growth, normal currency</td></tr>
            <tr><td>Optimistic</td><td>7.0%</td><td>{fmt(int(REVENUE[-1] * 1.07**5))}</td><td>{fmt(int(REVENUE[-1] * 1.07**10))}</td><td>APAC acceleration, e-commerce surge, weak USD, acquisitions</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="lg-card chart-card" data-anim="fadeInUp" data-anim-delay="400">
        <div class="chart-card-header">
          <h2 class="chart-card-title">Revenue Growth Scenarios</h2>
        </div>
        <div class="chart-card-headline">
          <span class="chart-headline-value">{fmt(REVENUE[-1])}</span>
          <span class="chart-headline-delta">Base Year FY2025</span>
        </div>
        <div class="chart-card-canvas">
          <canvas id="chart-outlook" width="800" height="280"></canvas>
        </div>
        <p class="chart-card-footnote">Three scenarios illustrate the range of possible outcomes. Historical CAGR of {cagr(REVENUE[-1], REVENUE[0], 9):.1f}% supports the base case.</p>
      </div>
      <script>
        document.addEventListener("DOMContentLoaded", function() {{
          if (typeof Chart !== "undefined" && typeof createAppleChart === "function") {{
            createAppleChart("chart-outlook", {{
              type: "multiLine",
              labels: ["2025", "2026", "2027", "2028", "2029", "2030", "2031", "2032", "2033", "2034", "2035"],
              datasets: [
                {{ label: "Conservative (3%)", color: "#FF3B30", values: [{", ".join(str(int(REVENUE[-1] * 1.03**i)) for i in range(11))}] }},
                {{ label: "Base (5%)", color: "#007AFF", values: [{", ".join(str(int(REVENUE[-1] * 1.05**i)) for i in range(11))}] }},
                {{ label: "Optimistic (7%)", color: "#34C759", values: [{", ".join(str(int(REVENUE[-1] * 1.07**i)) for i in range(11))}] }}
              ]
            }});
          }}
        }});
      </script>
    </article>'''
    return build_page(14, "Page 14: Revenue Outlook", "Chapter 02: Revenue & Growth",
                      "Chapter 2", "Outlook", content,
                      "page-12.html", "Revenue Concentration", True, "page-14.html", "",
                      "")


# ── MAIN ────────────────────────────────────────────────────────────────────

PAGES = {
    "index.html": page_index,
    "page-01.html": page_01,
    "page-02.html": page_02,
    "page-03.html": page_03,
    "page-04.html": page_04,
    "page-05.html": page_05,
    "page-06.html": page_06,
    "page-07.html": page_07,
    "page-08.html": page_08,
    "page-09.html": page_09,
    "page-10.html": page_10,
    "page-11.html": page_11,
    "page-12.html": page_12,
    "page-13.html": page_13,
}

def main():
    for filename, generator in PAGES.items():
        filepath = os.path.join(BASE, filename)
        html = generator()
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"  Written: {filename}")
    print("Done rewriting pages 1-14 educationally")

if __name__ == "__main__":
    main()
