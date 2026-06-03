import { matches, localScreenings } from '../data';
import './Home.css';

function Home({ setActiveTab }) {
  const today = new Date();
  const offset = today.getTimezoneOffset();
  const localToday = new Date(today.getTime() - (offset * 60 * 1000));
  const localTodayString = localToday.toISOString().split('T')[0];

  const todaysMatches = matches.filter(m => m.date === localTodayString);
  
  // Find the first match that is today or in the future
  let nextMatchDate = null;
  const futureMatches = matches.filter(m => {
    if (m.date >= localTodayString) {
      if (!nextMatchDate) nextMatchDate = m.date;
      return m.date === nextMatchDate;
    }
    return false;
  });

  const displayMatches = todaysMatches.length > 0 ? todaysMatches : (futureMatches.length > 0 ? futureMatches : [matches[0]].filter(Boolean));
  const matchHeading = todaysMatches.length > 0 ? "Today's Matches" : "Upcoming Match";

  return (
    <div className="home-container container fade-in">
      <section className="hero-section glass-panel">
        <div className="hero-content">
          <h1 className="hero-title">Experience the 2026 World Cup <br/><span>with Bocca Juniors</span></h1>
          <p className="hero-subtitle">The ultimate hub for football fans in Kannur. Track matches, predict outcomes, and find local screenings!</p>
          <div className="hero-actions">
            <button className="btn-primary" onClick={() => setActiveTab('predictions')}>Start Predicting</button>
            <button className="btn-secondary" onClick={() => setActiveTab('schedule')}>View Full Schedule</button>
          </div>
        </div>
      </section>

      <section className="upcoming-match-section">
        <div className="section-header">
          <h2>{matchHeading}</h2>
          <p>Don't miss the action! (More details in the Schedule tab)</p>
        </div>
        <div className="matches-grid">
          {displayMatches.map(match => (
            <div key={match.id} className="match-card glass-panel" style={{ padding: '1.5rem', marginBottom: '1rem', borderRadius: '12px' }}>
              <div className="match-header" style={{ display: 'flex', justifyContent: 'space-between', color: '#a0a0a0', fontSize: '0.9rem', marginBottom: '1rem' }}>
                <span>{match.date} • {match.timeIST} (IST)</span>
                <span>{match.group}</span>
              </div>
              <div className="match-teams" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: '1.2rem', fontWeight: 'bold' }}>
                <span className="team">{match.team1}</span>
                <span className="vs" style={{ color: '#00e676', padding: '0 1rem' }}>VS</span>
                <span className="team">{match.team2}</span>
              </div>
              <div className="match-footer" style={{ marginTop: '1rem', fontSize: '0.85rem', color: '#bbb' }}>
                📍 {match.venue}
              </div>
            </div>
          ))}
        </div>
        {displayMatches.length > 0 && (
          <div style={{ textAlign: 'center', marginTop: '1rem' }}>
            <button className="btn-secondary" onClick={() => setActiveTab('schedule')}>View Full Schedule</button>
          </div>
        )}
      </section>

      <section className="screenings-section fade-in" style={{ animationDelay: '0.2s' }}>
        <div className="section-header">
          <h2>Local Screenings in Kannur</h2>
          <p>Find the best spots to watch the match live with the Bocca Juniors community!</p>
        </div>
        
        <div className="screenings-grid">
          {localScreenings.map(spot => (
            <div key={spot.id} className="screening-card glass-panel" style={{ display: 'flex', flexDirection: 'column', gap: '1rem', padding: '1.5rem', borderLeft: '4px solid #00E676' }}>
              <div className="spot-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                <h3 style={{ fontSize: '1.4rem', margin: 0, color: '#fff' }}>{spot.venue}</h3>
                <span className="badge" style={{ background: 'rgba(0, 230, 118, 0.2)', color: '#00E676', padding: '4px 10px', borderRadius: '20px', fontSize: '0.75rem', fontWeight: 'bold', textTransform: 'uppercase' }}>⭐ Official Partner</span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: '#a0a0a0', fontSize: '0.9rem' }}>
                <span style={{ fontSize: '1.2rem' }}>📍</span>
                <p style={{ margin: 0 }}>{spot.location}</p>
              </div>
              <div className="spot-offer" style={{ background: 'rgba(0,0,0,0.3)', padding: '1rem', borderRadius: '8px', marginTop: 'auto' }}>
                <strong style={{ color: '#00E676', display: 'block', marginBottom: '0.3rem' }}>🎉 Special Offer:</strong> 
                <span style={{ color: '#fff' }}>{spot.offer}</span>
              </div>
              <button className="btn-secondary" style={{ marginTop: '0.5rem', width: '100%', borderColor: 'rgba(255,255,255,0.2)' }}>Get Directions</button>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}

export default Home;
