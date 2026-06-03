import { useState, useMemo } from 'react';
import { matches, groups, flagCodes } from '../data';
import './MatchCalendar.css';

function MatchCalendar() {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedStage, setSelectedStage] = useState('All');
  const [selectedGroup, setSelectedGroup] = useState('All');

  const stages = ['All', 'Group Stage', 'Round of 32', 'Round of 16', 'Quarterfinals', 'Semifinals', 'Third Place', 'Final'];

  const filteredMatches = useMemo(() => {
    return matches.filter(match => {
      const matchSearch = match.team1.toLowerCase().includes(searchTerm.toLowerCase()) || 
                          match.team2.toLowerCase().includes(searchTerm.toLowerCase()) ||
                          match.venue.toLowerCase().includes(searchTerm.toLowerCase());
      
      const stageMatch = selectedStage === 'All' || match.stage === selectedStage;
      const groupMatch = selectedGroup === 'All' || match.group === selectedGroup;

      return matchSearch && stageMatch && groupMatch;
    });
  }, [searchTerm, selectedStage, selectedGroup]);

  return (
    <div className="calendar-container container fade-in">
      <div className="section-header">
        <h2>Full Match Schedule</h2>
        <p>All 104 matches with timings in Indian Standard Time (IST) 🇮🇳</p>
      </div>

      <div className="filters-container glass-panel" style={{ padding: '1.5rem', marginBottom: '2rem', borderRadius: '12px', display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
        <input 
          type="text" 
          placeholder="Search by team or venue..." 
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
          style={{ flex: 1, padding: '0.8rem', borderRadius: '8px', border: '1px solid #333', background: '#222', color: '#fff' }}
        />
        
        <select 
          value={selectedStage} 
          onChange={(e) => setSelectedStage(e.target.value)}
          className="filter-select"
          style={{ padding: '0.8rem', borderRadius: '8px', border: '1px solid #333', background: '#222', color: '#fff' }}
        >
          {stages.map(stage => (
            <option key={stage} value={stage}>{stage}</option>
          ))}
        </select>

        <select 
          value={selectedGroup} 
          onChange={(e) => setSelectedGroup(e.target.value)}
          className="filter-select"
          style={{ padding: '0.8rem', borderRadius: '8px', border: '1px solid #333', background: '#222', color: '#fff' }}
          disabled={selectedStage !== 'All' && selectedStage !== 'Group Stage'}
        >
          <option value="All">All Groups</option>
          {groups.map(group => (
            <option key={group.name} value={group.name}>{group.name}</option>
          ))}
        </select>
      </div>

      <div className="matches-grid">
        {filteredMatches.length > 0 ? (
          filteredMatches.map((match) => (
            <div key={match.id} className="match-card glass-panel">
              <div className="match-header">
                <span className="match-group">{match.stage === 'Group Stage' ? match.group : match.stage}</span>
                <span className="match-number">Match {match.matchNumber}</span>
              </div>
              
              <div className="match-teams">
                <div className="team">
                  {flagCodes[match.team1] ? (
                    <img src={`https://flagcdn.com/w40/${flagCodes[match.team1]}.png`} alt="flag" className="team-flag" />
                  ) : (
                    <div className="team-flag placeholder-flag">?</div>
                  )}
                  <h3>{match.team1}</h3>
                </div>
                <div className="vs-badge">VS</div>
                <div className="team">
                  {flagCodes[match.team2] ? (
                    <img src={`https://flagcdn.com/w40/${flagCodes[match.team2]}.png`} alt="flag" className="team-flag" />
                  ) : (
                    <div className="team-flag placeholder-flag">?</div>
                  )}
                  <h3>{match.team2}</h3>
                </div>
              </div>

              <div className="match-details">
                <div className="detail-item">
                  <span className="icon">📅</span>
                  <span>{match.date}</span>
                </div>
                <div className="detail-item time-ist">
                  <span className="icon">⏰</span>
                  <span>{match.timeIST} (IST)</span>
                </div>
                <div className="detail-item">
                  <span className="icon">🏟️</span>
                  <span>{match.venue}</span>
                </div>
              </div>

              <button className="btn-secondary predict-btn">Predict Outcome</button>
            </div>
          ))
        ) : (
          <div className="no-matches" style={{ gridColumn: '1 / -1', textAlign: 'center', padding: '3rem', color: '#888' }}>
            <h3>No matches found</h3>
            <p>Try adjusting your search or filters.</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default MatchCalendar;
