import { useState } from 'react';
import { groups, flagCodes, teamSquads } from '../data';
import './Teams.css';

function Teams() {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedTeam, setSelectedTeam] = useState(null);

  // Filter groups based on search query
  const filteredGroups = groups.map(group => {
    return {
      ...group,
      teams: group.teams.filter(team => 
        team.toLowerCase().includes(searchQuery.toLowerCase())
      )
    };
  }).filter(group => group.teams.length > 0);

  const closeSquadModal = () => setSelectedTeam(null);

  return (
    <div className="teams-container container fade-in">
      <div className="section-header">
        <h2>Groups & Teams</h2>
        <p>The 48 teams competing for glory in 2026. Click on a team to view their squad.</p>
      </div>

      <div className="search-container">
        <input 
          type="text" 
          placeholder="Search by country name..." 
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="team-search-input glass-panel"
        />
      </div>

      <div className="groups-grid">
        {filteredGroups.map((group, idx) => (
          <div key={idx} className="group-card glass-panel">
            <h3 className="group-title">{group.name}</h3>
            <ul className="teams-list">
              {group.teams.map((team, tIdx) => {
                const code = flagCodes[team];
                return (
                  <li key={tIdx} className="team-item" onClick={() => setSelectedTeam(team)} style={{cursor: 'pointer'}}>
                    {code ? (
                      <img src={`https://flagcdn.com/w40/${code}.png`} alt={`${team} flag`} className="team-flag" />
                    ) : (
                      <div className="team-flag placeholder-flag-small">?</div>
                    )}
                    <span className="team-name">{team}</span>
                  </li>
                );
              })}
            </ul>
          </div>
        ))}
        {filteredGroups.length === 0 && (
          <div className="no-results">No teams found matching "{searchQuery}"</div>
        )}
      </div>

      {selectedTeam && (
        <div className="modal-overlay" onClick={closeSquadModal}>
          <div className="modal-content glass-panel" onClick={e => e.stopPropagation()}>
            <button className="modal-close" onClick={closeSquadModal}>×</button>
            <div className="modal-header">
              {flagCodes[selectedTeam] && (
                <img src={`https://flagcdn.com/w80/${flagCodes[selectedTeam]}.png`} alt={`${selectedTeam} flag`} className="modal-flag" />
              )}
              <h3>{selectedTeam} Squad</h3>
            </div>
            <div className="squad-list">
              {teamSquads && teamSquads[selectedTeam] ? (
                <ul>
                  {teamSquads[selectedTeam].map((player, i) => (
                    <li key={i}>👤 {player}</li>
                  ))}
                </ul>
              ) : (
                <p>Squad details to be announced.</p>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default Teams;
