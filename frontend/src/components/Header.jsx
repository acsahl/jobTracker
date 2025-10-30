import './Header.css'

function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <span className="logo-icon">💼</span>
          <h1>WakeMeUp</h1>
        </div>
        <p className="tagline">Job Application Tracker</p>
      </div>
    </header>
  )
}

export default Header

