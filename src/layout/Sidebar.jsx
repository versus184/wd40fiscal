import { useState } from 'react'
import { NavLink, useLocation } from 'react-router-dom'
import { useTheme } from '../context/ThemeContext'

const CHAPTERS = [
  { num: 1, name: 'Company Foundation', pages: [
    { n: '01', title: 'About WD-40 Company', route: '/page/01' },
    { n: '02', title: 'Company History & Milestones', route: '/page/02' },
    { n: '03', title: 'The WD-40 Brand & Product Portfolio', route: '/page/03' },
    { n: '04', title: 'Global Operations Footprint', route: '/page/04' },
    { n: '05', title: 'Competitive Advantage & Strategy', route: '/page/05' },
  ]},
  { num: 2, name: 'Revenue & Growth', pages: [
    { n: '06', title: 'Revenue Overview', route: '/page/06' },
    { n: '07', title: 'Revenue by Geography: Americas', route: '/page/07' },
    { n: '08', title: 'Revenue by Geography: EMEA', route: '/page/08' },
    { n: '09', title: 'Revenue by Geography: APAC', route: '/page/09' },
    { n: '10', title: 'Revenue Growth Drivers', route: '/page/10' },
    { n: '11', title: 'Constant Currency Analysis', route: '/page/11' },
    { n: '12', title: 'Segment Revenue Deep Dive', route: '/page/12' },
  ]},
  { num: 3, name: 'Costs & Margins', pages: [
    { n: '13', title: 'Cost of Goods Sold', route: '/page/13' },
    { n: '14', title: 'SG&A & Advertising Efficiency', route: '/page/14' },
    { n: '15', title: 'Gross Margin Analysis', route: '/page/15' },
    { n: '16', title: 'Operating Margin Trends', route: '/page/16' },
    { n: '17', title: 'Net Income Margin', route: '/page/17' },
    { n: '18', title: 'Segment Margin Comparison', route: '/page/18' },
    { n: '19', title: 'Cost Structure Evolution', route: '/page/19' },
    { n: '20', title: 'Quarterly Margin Trends', route: '/page/20' },
  ]},
  { num: 4, name: 'Profitability', pages: [
    { n: '21', title: 'Operating Income Analysis', route: '/page/21' },
    { n: '22', title: 'Net Income Analysis', route: '/page/22' },
    { n: '23', title: 'Earnings Per Share', route: '/page/23' },
    { n: '24', title: 'Dividend Analysis', route: '/page/24' },
    { n: '25', title: 'Share Buybacks', route: '/page/25' },
    { n: '26', title: 'Return on Equity', route: '/page/26' },
    { n: '27', title: 'Return on Invested Capital', route: '/page/27' },
    { n: '28', title: 'Payout Ratio & Sustainability', route: '/page/28' },
  ]},
  { num: 5, name: 'Balance Sheet', pages: [
    { n: '29', title: 'Balance Sheet Overview', route: '/page/29' },
    { n: '30', title: 'Cash & Liquidity', route: '/page/30' },
    { n: '31', title: 'Accounts Receivable', route: '/page/31' },
    { n: '32', title: 'Inventory Analysis', route: '/page/32' },
    { n: '33', title: 'Current Assets & Working Capital', route: '/page/33' },
    { n: '34', title: 'Property, Plant & Equipment', route: '/page/34' },
    { n: '35', title: 'Debt & Liabilities', route: '/page/35' },
    { n: '36', title: 'Shareholders Equity', route: '/page/36' },
  ]},
  { num: 6, name: 'Cash Flow', pages: [
    { n: '37', title: 'Cash Flow Overview', route: '/page/37' },
    { n: '38', title: 'Operating Cash Flow', route: '/page/38' },
    { n: '39', title: 'Investing & Capital Expenditure', route: '/page/39' },
    { n: '40', title: 'Free Cash Flow', route: '/page/40' },
    { n: '41', title: 'Cash Conversion Cycle', route: '/page/41' },
    { n: '42', title: 'Financing Cash Flow', route: '/page/42' },
  ]},
  { num: 7, name: 'Valuation & Ratios', pages: [
    { n: '43', title: 'Valuation Overview', route: '/page/43' },
    { n: '44', title: 'Revenue & Earnings Multiples', route: '/page/44' },
    { n: '45', title: "P/E Ratio History", route: '/page/45' },
    { n: '46', title: 'Enterprise Value Analysis', route: '/page/46' },
    { n: '47', title: 'Dividend Yield & Total Return', route: '/page/47' },
    { n: '48', title: 'Peer Comparison', route: '/page/48' },
  ]},
  { num: 8, name: 'Risk & Outlook', pages: [
    { n: '49', title: 'Risk Factor Analysis', route: '/page/49' },
    { n: '50', title: 'Industry & Competitive Risks', route: '/page/50' },
    { n: '51', title: 'Financial Risk Assessment', route: '/page/51' },
    { n: '52', title: 'Growth Outlook', route: '/page/52' },
    { n: '53', title: 'Investment Thesis', route: '/page/53' },
    { n: '54', title: 'The Complete Picture', route: '/page/54' },
  ]},
]

export default function Sidebar({ open, onClose }) {
  const { theme, toggleTheme } = useTheme()
  const location = useLocation()
  const [collapsed, setCollapsed] = useState({})

  const toggleChapter = (num) => {
    setCollapsed(prev => ({ ...prev, [num]: !prev[num] }))
  }

  const handleNav = () => {
    if (window.innerWidth <= 768) onClose()
  }

  return (
    <nav className={`sidebar${open ? ' open' : ''}`}>
      <div className="sidebar-header">
        <svg className="sidebar-icon" viewBox="0 0 20 20" fill="none">
          <rect width="20" height="20" rx="4" fill="url(#sb-blue)" />
          <text x="10" y="14" textAnchor="middle" fill="white" fontSize="11" fontWeight="800">W</text>
        </svg>
        <div className="sidebar-titles">
          <span className="sidebar-title">WD-40 Company</span>
          <span className="sidebar-subtitle">Financial Intelligence</span>
        </div>
        <span className="sidebar-tag">WDFC</span>
      </div>
      <div className="sidebar-scroll">
        {CHAPTERS.map(ch => (
          <div key={ch.num} className={`sidebar-chapter${collapsed[ch.num] ? ' chapter-collapsed' : ''}`}>
            <button className="sidebar-chapter-header" onClick={() => toggleChapter(ch.num)}>
              <span className="chapter-number">{String(ch.num).padStart(2, '0')}</span>
              <span className="chapter-name">{ch.name}</span>
              <svg className="chapter-chevron" viewBox="0 0 24 24" fill="none">
                <path d="M9 18l6-6-6-6" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
            </button>
            <div className="sidebar-chapter-pages">
              <div className="sidebar-chapter-pages-inner">
                {ch.pages.map(p => {
                  const isActive = location.pathname === p.route
                  return (
                    <NavLink
                      key={p.n}
                      to={p.route}
                      className={`sidebar-page-link${isActive ? ' active' : ''}`}
                      onClick={handleNav}
                    >
                      <span className="page-dot" />
                      <span className="page-num">{p.n}</span>
                      <span className="page-title">{p.title}</span>
                    </NavLink>
                  )
                })}
              </div>
            </div>
          </div>
        ))}
      </div>
      <div className="sidebar-footer">
        <div className="sidebar-footer-group">
          <button className="sidebar-theme-btn" onClick={toggleTheme} aria-label="Toggle theme">
            <svg className="theme-icon-sun" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="1.5">
              <circle cx="12" cy="12" r="5" />
              <path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42" strokeLinecap="round" />
            </svg>
            <svg className="theme-icon-moon" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="1.5">
              <path d="M21 12.79A9 9 0 1111.21 3a7 7 0 1011.21 3z" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
          </button>
          <span className="sidebar-version">2016–2025</span>
        </div>
        <div className="sidebar-footer-group">
          <span className="sidebar-version">55 pages</span>
        </div>
      </div>
    </nav>
  )
}
