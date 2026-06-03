import './Header.css';

function Header({ activeTab, setActiveTab }) {
  return (
    <header className="header glass-panel">
      <div className="header-content container">
        <div className="logo-section">
          <div className="logo-icon">⚽</div>
          <div className="logo-text">
            <h1>Bocca Juniors</h1>
            <span className="subtitle">World Cup '26 Hub - Kannur</span>
          </div>
        </div>

        <nav className="desktop-nav">
          {/* <button 
            className={`nav-link ${activeTab === 'home' ? 'active' : ''}`}
            onClick={() => setActiveTab('home')}
          >
            Home
          </button> */}
          <button
            className={`nav-link ${activeTab === 'schedule' ? 'active' : ''}`}
            onClick={() => setActiveTab('schedule')}
          >
            Matches
          </button>
          <button
            className={`nav-link ${activeTab === 'teams' ? 'active' : ''}`}
            onClick={() => setActiveTab('teams')}
          >
            Groups & Teams
          </button>
          <button
            className={`nav-link ${activeTab === 'predictions' ? 'active' : ''}`}
            onClick={() => setActiveTab('predictions')}
          >
            Predictions
          </button>
        </nav>
      </div>
    </header>
  );
}

export default Header;
