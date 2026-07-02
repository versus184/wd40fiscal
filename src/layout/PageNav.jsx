import { Link } from 'react-router-dom'

export default function PageNav({ prev, next }) {
  return (
    <footer className="page-nav">
      {prev ? (
        <Link className="nav-btn" to={prev.route}>
          <svg className="nav-icon" viewBox="0 0 24 24" fill="none">
            <path d="M15 18l-6-6 6-6" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
          <span className="nav-label">Previous</span>
          <span className="nav-title">{prev.title}</span>
        </Link>
      ) : <div />}
      {next ? (
        <Link className="nav-btn" to={next.route}>
          <span className="nav-label">Next</span>
          <span className="nav-title">{next.title}</span>
          <svg className="nav-icon" viewBox="0 0 24 24" fill="none">
            <path d="M9 18l6-6-6-6" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
        </Link>
      ) : <div />}
    </footer>
  )
}
