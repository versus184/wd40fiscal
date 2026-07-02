import { useEffect } from 'react'
import pagesConfig from '../data/pages-config.js'
import { getBody } from '../data/bodies-index.js'
import TrendChart from '../components/TrendChart.jsx'
import DonutChart from '../components/DonutChart.jsx'
import TopBar from '../layout/TopBar.jsx'
import PageNav from '../layout/PageNav.jsx'

const PAGE_LINKS = [
  { route: '/page/01', title: 'About WD-40 Company' },
  { route: '/page/02', title: 'Company History & Milestones' },
  { route: '/page/03', title: 'The WD-40 Brand & Product Portfolio' },
  { route: '/page/04', title: 'Global Operations Footprint' },
  { route: '/page/05', title: 'Competitive Advantage & Strategy' },
  { route: '/page/06', title: 'Revenue Overview' },
  { route: '/page/07', title: 'Revenue by Geography: Americas' },
  { route: '/page/08', title: 'Revenue by Geography: EMEA' },
  { route: '/page/09', title: 'Revenue by Geography: APAC' },
  { route: '/page/10', title: 'Revenue Growth Drivers' },
  { route: '/page/11', title: 'Constant Currency Analysis' },
  { route: '/page/12', title: 'Quarterly Revenue Trends' },
  { route: '/page/13', title: 'Revenue Concentration & Risk' },
  { route: '/page/14', title: 'Cost of Goods Sold Deep Dive' },
  { route: '/page/15', title: 'Gross Margin Analysis' },
  { route: '/page/16', title: 'Operating Expenses Overview' },
  { route: '/page/17', title: 'SG&A & Advertising Spend' },
  { route: '/page/18', title: 'EBITDA & Operating Margin' },
  { route: '/page/19', title: 'Operating Leverage Analysis' },
  { route: '/page/20', title: 'Quarterly Margin Trends' },
  { route: '/page/21', title: 'From Revenue to Operating Income' },
  { route: '/page/22', title: 'Net Income Overview' },
  { route: '/page/23', title: 'Earnings Per Share (EPS)' },
  { route: '/page/24', title: 'Dividend History' },
  { route: '/page/25', title: 'Share Buybacks' },
  { route: '/page/26', title: 'Return on Equity (ROE)' },
  { route: '/page/27', title: 'Return on Invested Capital (ROIC)' },
  { route: '/page/28', title: 'Profitability Summary Dashboard' },
  { route: '/page/29', title: 'Quarterly Profit Trends' },
  { route: '/page/30', title: 'Balance Sheet Overview' },
  { route: '/page/31', title: 'Cash & Investments' },
  { route: '/page/32', title: 'Accounts Receivable' },
  { route: '/page/33', title: 'Inventory Analysis' },
  { route: '/page/34', title: 'Total Assets & Growth' },
  { route: '/page/35', title: 'Debt & Liabilities' },
  { route: '/page/36', title: "Shareholders' Equity" },
  { route: '/page/37', title: 'Working Capital & Liquidity' },
  { route: '/page/38', title: 'Cash Flow Overview' },
  { route: '/page/39', title: 'Operating Cash Flow' },
  { route: '/page/40', title: 'Free Cash Flow' },
  { route: '/page/41', title: 'Capital Expenditures' },
  { route: '/page/42', title: 'Cash Conversion Cycle' },
  { route: '/page/43', title: 'Cash Allocation Strategy' },
  { route: '/page/44', title: 'Valuation Overview' },
  { route: '/page/45', title: 'P/E Ratio History' },
  { route: '/page/46', title: 'EV/EBITDA Analysis' },
  { route: '/page/47', title: 'Dividend Yield & Payout Ratio' },
  { route: '/page/48', title: 'Peer Comparison' },
  { route: '/page/49', title: 'Intrinsic Value Estimation' },
  { route: '/page/50', title: 'Risk Factor Analysis' },
  { route: '/page/51', title: 'Foreign Exchange Exposure' },
  { route: '/page/52', title: 'Raw Material & Supply Chain' },
  { route: '/page/53', title: 'Management & Governance' },
  { route: '/page/54', title: 'The Complete Picture' },
]

export default function PageTemplate({ pageNum }) {
  const info = pagesConfig.find(p => p.num === pageNum)
  const bodyHtml = getBody(pageNum)

  useEffect(() => {
    window.scrollTo(0, 0)
  }, [pageNum])

  if (!info) return <div className="page-content"><p>Page not found</p></div>

  const prevLink = pageNum > 1 ? PAGE_LINKS[pageNum - 2] : null
  const nextLink = pageNum < 54 ? PAGE_LINKS[pageNum] : null

  const deltaClass = info.metricDirection === 'down' ? 'metric-hero-delta--down' : 'metric-hero-delta--up'

  return (
    <>
      <TopBar pageNum={info.pageNum} chapterLabel={info.chapterLabel} />
      <div className="page-content">
        <div className="eyebrow">{info.eyebrow}</div>
        <h2 className="sec-title">{info.title}</h2>
        <p className="sec-sub">{info.subtitle}</p>

        <div className="glass metric-hero">
          <span className="metric-hero-label">{info.metricLabel}</span>
          <span className="metric-hero-value">{info.metricVal}</span>
          <span className={`metric-hero-delta ${deltaClass}`}>{info.metricDelta}</span>
          <span className="metric-hero-annotation">{info.metricAnnotation}</span>
        </div>

        <div className="ov-grid">
          <div>
            <p className="lead">{info.subtitle}</p>
            <div className="body-copy" dangerouslySetInnerHTML={{ __html: bodyHtml }} />
          </div>
          <div className="glass facts-card">
            <h4>Filing Data Snapshot</h4>
            {info.facts.map((f, i) => (
              <div key={i} className="fact-row">
                <span className="fact-icon" style={{ background: f.icon }} />
                <p dangerouslySetInnerHTML={{ __html: f.text }} />
              </div>
            ))}
          </div>
        </div>

        <div className="glass" style={{ padding: '34px 30px', marginBottom: '36px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '24px', flexWrap: 'wrap', gap: '14px' }}>
            <div>
              <div className="eyebrow" style={{ marginBottom: '4px' }}>Ten-Year Series</div>
              <h4 style={{ fontSize: '20px', fontWeight: 700, color: 'var(--text)', margin: 0 }}>{info.metricLabel.replace('FY2025', '').trim()} — FY2016 to FY2025</h4>
            </div>
            <div className="trend-legend">
              <span><span className="trend-dot" style={{ background: '#2997ff' }} />{info.metricLabel.replace('FY2025', '').trim()}</span>
            </div>
          </div>
          <TrendChart metricKey={info.metricKey} />
        </div>

        <div className="glass" style={{ padding: '34px 30px', marginBottom: '36px' }}>
          <div className="eyebrow" style={{ marginBottom: '4px' }}>Revenue Mix</div>
          <h4 style={{ fontSize: '20px', fontWeight: 700, color: 'var(--text)', margin: '0 0 22px' }}>FY2025 Segment Revenue</h4>
          <DonutChart />
        </div>

        <div className="glass" style={{ padding: '10px 26px', overflowX: 'auto', marginBottom: '36px' }}>
          <table className="data-table">
            {info.tableHeaders.length > 0 && (
              <thead>
                <tr>{info.tableHeaders.map((h, i) => <th key={i}>{h}</th>)}</tr>
              </thead>
            )}
            {info.tableRows.length > 0 && (
              <tbody>
                {info.tableRows.map((row, ri) => (
                  <tr key={ri}>{row.map((cell, ci) => (
                    <td key={ci} dangerouslySetInnerHTML={{ __html: cell }} />
                  ))}</tr>
                ))}
              </tbody>
            )}
          </table>
        </div>

        <div className="glass callout-card">
          <div className="callout-num">SEC</div>
          <div className="callout-body">
            <h5>Source Discipline</h5>
            <p>Local filing set: WD-40 Company SEC filings under filings/2016 through filings/2025, especially annual reports, quarterly reports, proxy statements, and shareholder reports; numeric series are the extracted values stored in assets/js/financial-data.js.</p>
          </div>
        </div>
      </div>
      <PageNav prev={prevLink} next={nextLink} />
    </>
  )
}
