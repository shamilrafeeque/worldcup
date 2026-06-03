import { useState } from 'react';
import Header from './components/Header';
import Home from './components/Home';
import MatchCalendar from './components/MatchCalendar';
import Teams from './components/Teams';
import PredictionsMock from './components/PredictionsMock';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('schedule');

  return (
    <div className="app-wrapper">
      <Header activeTab={activeTab} setActiveTab={setActiveTab} />

      <main className="main-content">
        {/* {activeTab === 'home' && <Home setActiveTab={setActiveTab} />} */}
        {activeTab === 'schedule' && <MatchCalendar />}
        {activeTab === 'teams' && <Teams />}
        {activeTab === 'predictions' && <PredictionsMock />}
      </main>

      <footer className="footer">
        <div className="footer-content container">
          <div className="footer-info">
            <p>© 2026 Bocca Juniors Sports Club, Ezhara Kannur.</p>
            <p className="footer-sub">A community initiative for football lovers.</p>
            <a href="https://instagram.com/boca_juniours" target="_blank" rel="noopener noreferrer" className="insta-link">
              📸 Follow us on Instagram
            </a>
          </div>
          <div className="footer-qr">
            <p>Scan to join our community!</p>
            <img
              src="https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=https://instagram.com/boca_juniours"
              alt="Bocca Juniors Instagram QR Code"
              className="qr-code"
            />
            <p style={{ marginTop: '5px', fontWeight: 'bold' }}>BOCCA_JUNIOURS</p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;
