/**
 * App.jsx — React entry point for the Bio-Chip Workspace.
 *
 * The full simulation runs as a standalone HTML file (Virtual Organ-on-chip.html).
 * This React shell is the foundation for a component-based version that connects
 * to the FastAPI backend via Supabase or direct API calls.
 *
 * To run the full simulation now, open Virtual Organ-on-chip.html directly in a browser.
 */

import { useEffect, useState } from 'react'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [health, setHealth] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetch(`${API_BASE}/api/health`)
      .then(r => r.json())
      .then(setHealth)
      .catch(e => setError(e.message))
  }, [])

  return (
    <main style={{ fontFamily: 'Inter, sans-serif', maxWidth: 720, margin: '40px auto', padding: '0 16px' }}>
      <h1>Bio-Chip Workspace</h1>
      <p>
        The interactive simulation is in{' '}
        <strong>Virtual Organ-on-chip.html</strong>. Open that file in your
        browser to run the full 3-D organ-on-chip simulation with AI monitoring.
      </p>

      <section>
        <h2>Backend status</h2>
        {error && <p style={{ color: 'red' }}>Could not reach the backend: {error}</p>}
        {health ? (
          <pre style={{ background: '#f4f7f8', padding: 12, borderRadius: 6 }}>
            {JSON.stringify(health, null, 2)}
          </pre>
        ) : !error ? (
          <p>Connecting to backend…</p>
        ) : null}
      </section>

      <section>
        <h2>Quick links</h2>
        <ul>
          <li><a href={`${API_BASE}/docs`} target="_blank" rel="noopener noreferrer">FastAPI interactive docs</a></li>
          <li><a href={`${API_BASE}/api/telemetry/latest`} target="_blank" rel="noopener noreferrer">Latest telemetry</a></li>
          <li><a href={`${API_BASE}/api/dashboard`} target="_blank" rel="noopener noreferrer">Dashboard summary</a></li>
        </ul>
      </section>
    </main>
  )
}

export default App
