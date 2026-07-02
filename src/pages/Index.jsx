import { Link } from 'react-router-dom'

const CHAPTERS = [
  { num: '01', name: 'Company Foundation', pages: 5, desc: 'Business model, brand, history, global footprint, and competitive strategy.', color: '#2997ff' },
  { num: '02', name: 'Revenue & Growth', pages: 8, desc: 'Top-line quality, geographic breakdown, growth drivers, seasonality, and concentration.', color: '#30d158' },
  { num: '03', name: 'Costs & Margins', pages: 8, desc: 'COGS, SG&A, gross/operating margin, leverage, and the revenue-to-income bridge.', color: '#ff9f0a' },
  { num: '04', name: 'Profitability', pages: 9, desc: 'Net income, EPS, dividends, buybacks, ROE, ROIC, and payout sustainability.', color: '#ff375f' },
  { num: '05', name: 'Balance Sheet', pages: 8, desc: 'Assets, liabilities, working capital, debt, equity, and liquidity ratios.', color: '#a855f7' },
  { num: '06', name: 'Cash Flow', pages: 7, desc: 'Operating cash flow, capex, free cash flow, cash conversion, and allocation.', color: '#1c5fc9' },
  { num: '07', name: 'Valuation & Ratios', pages: 6, desc: 'P/E, EV/EBITDA, dividend yield, peer comparison, and intrinsic value.', color: '#ffc72c' },
  { num: '08', name: 'Risk & Outlook', pages: 6, desc: 'Risk factors, FX exposure, supply chain, governance, and the complete thesis.', color: '#ff453a' },
]

const stats = [
  { label: 'Revenue FY2025', value: '$620.0M', delta: '+5.0%', up: true },
  { label: 'Net Income FY2025', value: '$91.0M', delta: '+30.7%', up: true },
  { label: 'Gross Margin', value: '55.1%', delta: '+3.1pp', up: true },
  { label: 'FCF FY2025', value: '$83.4M', delta: '+48.9%', up: true },
]

export default function Index() {
  return (
    <>
      <section className="hero-section">
        <div className="hero-bg">
          <div className="hero-orb hero-orb1" />
          <div className="hero-orb hero-orb2" />
          <div className="hero-orb hero-orb3" />
        </div>
        <div className="page-content" style={{ position: 'relative', zIndex: 1 }}>
          <div className="eyebrow" style={{ fontSize: '14px', marginBottom: '22px' }}>WD-40 Company (WDFC)</div>
          <h1 className="grad-text" style={{ fontSize: 'clamp(42px,7vw,80px)', fontWeight: 800, letterSpacing: '-0.04em', lineHeight: 0.98, marginBottom: '18px' }}>
            Financial<br />Intelligence
          </h1>
          <p className="sec-sub" style={{ fontSize: 'clamp(17px,1.8vw,22px)', maxWidth: '560px', marginBottom: '36px' }}>
            An eight-chapter, 55-page filing-based financial analysis of WD-40 Company.
            Every number is drawn from the SEC filings — no estimates, no guesses.
          </p>

          <div className="hero-stats">
            {stats.map((s, i) => (
              <div key={i} className="hstat">
                <div className="lbl">{s.label}</div>
                <div className="val">{s.value}</div>
                <div className={`delta ${s.up ? 'up' : 'down'}`}>{s.delta}</div>
              </div>
            ))}
          </div>

          <div className="chapter-rail">
            {CHAPTERS.map(ch => (
              <Link key={ch.num} to={`/page/${String(CHAPTERS.indexOf(ch) * 0 + 1).padStart(2, '0')}`} className="chapter-tile" style={{ borderTop: `3px solid ${ch.color}` }}>
                <small>Chapter {ch.num}</small>
                <strong>{ch.name}</strong>
                <span>{ch.pages} pages — {ch.desc}</span>
              </Link>
            ))}
          </div>

          <div style={{ textAlign: 'center', padding: '40px 0' }}>
            <Link to="/page/01" className="glass" style={{ display: 'inline-flex', alignItems: 'center', gap: '12px', padding: '16px 32px', fontSize: '17px', fontWeight: 600, borderRadius: '100px', textDecoration: 'none' }}>
              Start Reading
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M5 12h14M12 5l7 7-7 7" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
            </Link>
          </div>
        </div>
      </section>

      <div className="page-content" style={{ paddingTop: 0 }}>
        <div className="lp-section">
          <div className="lp-section-head">
            <h2>Why This Exists</h2>
            <p>Most financial analysis treats WD-40 as a consumer-staples ticker. This site treats it as a filing-based case study — each page anchors a specific financial concept to the actual SEC data.</p>
          </div>
          <div className="story-grid">
            <div className="story-card wide">
              <div>
                <h3>From the filings up</h3>
                <p>Every page starts with a single financial metric from the FY2016–FY2025 data set and reads it through revenue, margin, cash flow, balance sheet, capital allocation, and risk — never losing sight of the original filing number.</p>
                <p><strong>55 pages. 10 fiscal years. 1 company.</strong></p>
              </div>
            </div>
            <div className="story-card">
              <h3>The method</h3>
              <p>Each page follows the same analytical sequence: identify the metric, test it against the income statement, verify with cash flow, anchor with the balance sheet, and frame with risk.</p>
            </div>
            <div className="story-card">
              <h3>The data</h3>
              <p>All numbers come from WD-40 Company's SEC filings — 10-Ks, 10-Qs, proxy statements, and shareholder reports. No broker estimates, no third-party databases.</p>
            </div>
            <div className="story-card">
              <h3>The structure</h3>
              <p>Eight chapters progress from company foundation through revenue, costs, profitability, balance sheet, cash flow, valuation, and risk — building a complete financial picture.</p>
            </div>
          </div>
        </div>

        <footer className="lp-footer">
          <span>WD-40 Financial Intelligence</span>
          <span>Data sourced from SEC filings (FY2016–FY2025)</span>
        </footer>
      </div>
    </>
  )
}
