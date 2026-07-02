export default function TopBar({ pageNum, chapterLabel, shrunk }) {
  return (
    <header className={`top-bar${shrunk ? ' top-bar--shrunk' : ''}`}>
      <div className="top-bar-left">
        <span className="page-counter">Page {pageNum} of 55</span>
      </div>
      <div className="top-bar-center">
        <span className="chapter-label">{chapterLabel}</span>
      </div>
    </header>
  )
}
