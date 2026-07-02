import { useState, useEffect } from 'react'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { ThemeProvider } from './context/ThemeContext.jsx'
import Sidebar from './layout/Sidebar.jsx'
import PageTemplate from './pages/PageTemplate.jsx'
import Index from './pages/Index.jsx'

function AppShell() {
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const [scrollY, setScrollY] = useState(0)

  useEffect(() => {
    const onScroll = () => setScrollY(window.scrollY)
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  const toggleSidebar = () => setSidebarOpen(o => !o)

  return (
    <>
      <svg className="svg-filters" aria-hidden="true">
        <defs>
          <linearGradient id="sb-blue" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#1c5fc9" />
            <stop offset="100%" stopColor="#a855f7" />
          </linearGradient>
          <filter id="glass-blur">
            <feGaussianBlur stdDeviation="16" />
          </filter>
        </defs>
      </svg>

      <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      <div className="main-content">
        <div id="scroll-sentinel" />

        <button
          onClick={toggleSidebar}
          style={{
            position: 'fixed', top: '12px', left: '12px', zIndex: 200,
            width: '32px', height: '32px', borderRadius: '8px',
            background: 'var(--card)', border: '1px solid var(--border)',
            color: 'var(--text)', display: 'none', alignItems: 'center',
            justifyContent: 'center', cursor: 'pointer',
          }}
          className="sidebar-toggle-btn"
          aria-label="Toggle sidebar"
        >
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M3 12h18M3 6h18M3 18h18" strokeLinecap="round" />
          </svg>
        </button>

        <Routes>
          <Route path="/" element={<Index />} />
          {Array.from({ length: 54 }, (_, i) => i + 1).map(num => (
            <Route
              key={num}
              path={`/page/${String(num).padStart(2, '0')}`}
              element={<PageTemplate pageNum={num} />}
            />
          ))}
        </Routes>
      </div>

      <style>{`
        @media (max-width: 768px) {
          .sidebar-toggle-btn { display: flex !important; }
        }
      `}</style>
    </>
  )
}

export default function App() {
  return (
    <ThemeProvider>
      <BrowserRouter>
        <AppShell />
      </BrowserRouter>
    </ThemeProvider>
  )
}
