import { useEffect, useRef, useState } from 'react'
import { WDFC_DATA } from '../data/financial-data.js'

const PARAMS = {
  revenue: { label: 'Revenue', data: WDFC_DATA.annual.revenue, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  grossProfit: { label: 'Gross profit', data: WDFC_DATA.annual.grossProfit, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  grossMargin: { label: 'Gross margin', data: WDFC_DATA.calculated.grossMargin, color: '#2997ff', fmt: v => v.toFixed(1) + '%' },
  operatingIncome: { label: 'Operating income', data: WDFC_DATA.annual.operatingIncome, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  operatingMargin: { label: 'Operating margin', data: WDFC_DATA.calculated.operatingMargin, color: '#2997ff', fmt: v => v.toFixed(1) + '%' },
  netIncome: { label: 'Net income', data: WDFC_DATA.annual.netIncome, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  netMargin: { label: 'Net margin', data: WDFC_DATA.calculated.netMargin, color: '#2997ff', fmt: v => v.toFixed(1) + '%' },
  dilutedEPS: { label: 'Diluted EPS', data: WDFC_DATA.annual.dilutedEPS, color: '#2997ff', fmt: v => '$' + v.toFixed(2) },
  dividendsPerShare: { label: 'Dividends per share', data: WDFC_DATA.annual.dividendsPerShare, color: '#2997ff', fmt: v => '$' + v.toFixed(2) },
  roe: { label: 'ROE', data: WDFC_DATA.calculated.roe, color: '#2997ff', fmt: v => v.toFixed(1) + '%' },
  roic: { label: 'ROIC', data: WDFC_DATA.calculated.roic, color: '#2997ff', fmt: v => v.toFixed(1) + '%' },
  americasRevenue: { label: 'Americas revenue', data: WDFC_DATA.segments.americasRevenue, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  emeaRevenue: { label: 'EMEA revenue', data: WDFC_DATA.segments.emeaRevenue, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  apacRevenue: { label: 'APAC revenue', data: WDFC_DATA.segments.apacRevenue, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  totalAssets: { label: 'Total assets', data: WDFC_DATA.balanceSheet.totalAssets, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  cash: { label: 'Cash', data: WDFC_DATA.balanceSheet.cashAndEquivalents, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  accountsReceivable: { label: 'Accounts receivable', data: WDFC_DATA.balanceSheet.accountsReceivable, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  inventory: { label: 'Inventory', data: WDFC_DATA.balanceSheet.inventory, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  totalEquity: { label: "Shareholders' equity", data: WDFC_DATA.balanceSheet.totalEquity, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  debtToEquity: { label: 'Debt to equity', data: WDFC_DATA.calculated.debtToEquity, color: '#2997ff', fmt: v => v ? v.toFixed(2) + 'x' : 'N/A' },
  currentRatio: { label: 'Current ratio', data: WDFC_DATA.calculated.currentRatio, color: '#2997ff', fmt: v => v.toFixed(2) + 'x' },
  operatingCashFlow: { label: 'Operating cash flow', data: WDFC_DATA.cashFlow.operatingCashFlow, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  freeCashFlow: { label: 'Free cash flow', data: WDFC_DATA.cashFlow.freeCashFlow, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
  capitalExpenditures: { label: 'Capital expenditures', data: WDFC_DATA.cashFlow.capitalExpenditures, color: '#2997ff', fmt: v => '$' + (v / 1000000).toFixed(0) + 'M' },
}

const years = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]

export default function TrendChart({ metricKey }) {
  const svgRef = useRef(null)
  const [anim, setAnim] = useState(false)
  const params = PARAMS[metricKey] || PARAMS.revenue
  const values = params.data.map(v => v != null ? v : 0)

  useEffect(() => {
    const timer = setTimeout(() => setAnim(true), 300)
    return () => clearTimeout(timer)
  }, [])

  const w = 900, h = 300
  const pad = { top: 20, right: 30, bottom: 50, left: 65 }
  const iw = w - pad.left - pad.right
  const ih = h - pad.top - pad.bottom

  const minVal = Math.min(...values) * 0.9
  const maxVal = Math.max(...values) * 1.1
  const range = maxVal - minVal || 1

  const xScale = (i) => pad.left + (i / (values.length - 1)) * iw
  const yScale = (v) => pad.top + ih - ((v - minVal) / range) * ih

  const pathD = values.map((v, i) => {
    const x = xScale(i)
    const y = yScale(v)
    return (i === 0 ? 'M' : 'L') + x.toFixed(1) + ',' + y.toFixed(1)
  }).join(' ')

  const fillPath = pathD + ' L' + xScale(values.length - 1).toFixed(1) + ',' + (pad.top + ih).toFixed(1) + ' L' + xScale(0).toFixed(1) + ',' + (pad.top + ih).toFixed(1) + ' Z'

  return (
    <svg ref={svgRef} className="trend-svg" width={w} height={h} viewBox={`0 0 ${w} ${h}`}>
      <defs>
        <linearGradient id="area-grad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={params.color} stopOpacity="0.2" />
          <stop offset="100%" stopColor={params.color} stopOpacity="0.02" />
        </linearGradient>
      </defs>
      {values.map((v, i) => (
        <text key={'g' + i} x={xScale(i)} y={pad.top + ih + 18} textAnchor="middle" fill="var(--text-dim2)" fontSize="11" fontFamily="var(--font)">{years[i]}</text>
      ))}
      <text x={pad.left - 10} y={pad.top + 12} textAnchor="end" fill="var(--text-dim2)" fontSize="11" fontFamily="var(--font)">{params.fmt(maxVal)}</text>
      <text x={pad.left - 10} y={pad.top + ih + 4} textAnchor="end" fill="var(--text-dim2)" fontSize="11" fontFamily="var(--font)">{params.fmt(minVal)}</text>
      <path d={anim ? fillPath : ''} fill="url(#area-grad)" style={{ transition: 'd 1.2s cubic-bezier(.16,1,.3,1)' }} />
      <path d={anim ? pathD : ''} fill="none" stroke={params.color} strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" style={{ transition: 'd 1.2s cubic-bezier(.16,1,.3,1)' }} />
      {anim && values.map((v, i) => (
        <circle key={'d' + i} cx={xScale(i)} cy={yScale(v)} r="4.5" fill={params.color} stroke="var(--bg)" strokeWidth="2" style={{ transition: 'all 1.2s cubic-bezier(.16,1,.3,1)', transitionDelay: (i * 0.03) + 's' }} />
      ))}
    </svg>
  )
}
