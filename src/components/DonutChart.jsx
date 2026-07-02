import { useEffect, useState } from 'react'

const segments = [
  { label: 'Americas', value: 290599000, color: '#1c5fc9' },
  { label: 'EMEA', value: 236434000, color: '#ffc72c' },
  { label: 'APAC', value: 92952000, color: '#d5301f' },
]

const total = segments.reduce((s, seg) => s + seg.value, 0)
const cx = 110, cy = 110, r = 85, sw = 36
const circ = 2 * Math.PI * r

export default function DonutChart({ title = 'FY2025', subtitle = '$620.0M' }) {
  const [anim, setAnim] = useState(false)

  useEffect(() => {
    const timer = setTimeout(() => setAnim(true), 400)
    return () => clearTimeout(timer)
  }, [])

  let cumulative = 0
  const arcs = segments.map(seg => {
    const pct = seg.value / total
    const offset = cumulative * circ
    const length = pct * circ
    cumulative += pct
    return { ...seg, pct, offset, length, pctDisplay: (pct * 100).toFixed(1) + '%' }
  })

  return (
    <div className="donut-wrap">
      <svg width="220" height="220" viewBox="0 0 220 220">
        <circle cx={cx} cy={cy} r={r} fill="none" stroke="var(--border)" strokeWidth={sw} />
        {arcs.map((seg, i) => (
          <circle
            key={i}
            cx={cx}
            cy={cy}
            r={r}
            fill="none"
            stroke={seg.color}
            strokeWidth={sw}
            strokeDasharray={`${anim ? seg.length : 0} ${circ - (anim ? seg.length : 0)}`}
            strokeDashoffset={-seg.offset}
            strokeLinecap="butt"
            transform={`rotate(-90 ${cx} ${cy})`}
            style={{ transition: `stroke-dasharray 1.3s cubic-bezier(.16,1,.3,1) ${i * 0.08}s` }}
          />
        ))}
        <text x={cx} y={cy - 6} textAnchor="middle" fill="var(--text)" fontSize="18" fontWeight="700" fontFamily="var(--font)">{subtitle}</text>
        <text x={cx} y={cy + 14} textAnchor="middle" fill="var(--text-dim2)" fontSize="11" fontWeight="500" fontFamily="var(--font)">{title}</text>
      </svg>
      <div className="donut-legend">
        {arcs.map((seg, i) => (
          <div key={i} className="leg-item">
            <span className="leg-dot" style={{ background: seg.color }} />
            <span>{seg.label} — <strong>${(seg.value / 1000000).toFixed(1)}M</strong> ({seg.pctDisplay})</span>
          </div>
        ))}
      </div>
    </div>
  )
}
