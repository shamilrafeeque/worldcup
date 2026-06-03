css = """
.search-container {
  margin-bottom: 2rem;
  display: flex;
  justify-content: center;
}

.team-search-input {
  width: 100%;
  max-width: 500px;
  padding: 12px 20px;
  border-radius: 25px;
  border: 1px solid var(--border-color);
  background: rgba(255, 255, 255, 0.05);
  color: #fff;
  font-size: 1.1rem;
  outline: none;
  transition: all 0.3s;
}

.team-search-input:focus {
  border-color: var(--accent-green);
  box-shadow: 0 0 10px rgba(0, 230, 118, 0.2);
}

.team-search-input::placeholder {
  color: rgba(255, 255, 255, 0.5);
}

.no-results {
  text-align: center;
  color: #a0a0a0;
  grid-column: 1 / -1;
  padding: 2rem;
  font-size: 1.2rem;
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(5px);
}

.modal-content {
  width: 90%;
  max-width: 500px;
  max-height: 80vh;
  overflow-y: auto;
  position: relative;
  padding: 2rem;
  border-radius: 12px;
  border: 1px solid var(--border-color);
  background: #111;
}

.modal-close {
  position: absolute;
  top: 15px;
  right: 20px;
  background: none;
  border: none;
  color: #fff;
  font-size: 2rem;
  cursor: pointer;
  line-height: 1;
}

.modal-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
  margin-bottom: 20px;
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 20px;
}

.modal-flag {
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.5);
}

.squad-list ul {
  list-style: none;
  padding: 0;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

.squad-list li {
  background: rgba(255,255,255,0.05);
  padding: 10px;
  border-radius: 8px;
  font-size: 0.95rem;
}
"""

with open("src/components/Teams.css", "a") as f:
    f.write(css)

print("CSS appended.")
