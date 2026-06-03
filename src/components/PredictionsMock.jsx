import './PredictionsMock.css';

function PredictionsMock() {
  return (
    <div className="predictions-container container fade-in">
      <div className="section-header">
        <h2>Fan Predictions</h2>
        <p>Coming Soon: Predict matches and climb the Bocca Juniors leaderboard!</p>
      </div>

      <div className="predictions-mockup glass-panel">
        <div className="coming-soon-badge">Phase 2 Feature</div>
        
        <div className="mock-match">
          <h3>USA vs Wales</h3>
          <div className="prediction-inputs">
            <div className="team-input">
              <span>USA</span>
              <input type="number" placeholder="0" disabled />
            </div>
            <span className="divider">-</span>
            <div className="team-input">
              <input type="number" placeholder="0" disabled />
              <span>Wales</span>
            </div>
          </div>
          
          <div className="extra-predictions">
            <select disabled>
              <option>First Goal Scorer</option>
            </select>
            <select disabled>
              <option>Man of the Match</option>
            </select>
          </div>
          
          <button className="btn-primary" disabled style={{opacity: 0.5}}>Submit Prediction (Coming Soon)</button>
        </div>
      </div>
    </div>
  );
}

export default PredictionsMock;
