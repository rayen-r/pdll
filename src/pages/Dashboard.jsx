import { useEffect, useState } from 'react'
import { getSampleTransactions, getModelInfo } from '../services/transactionService'

const cardStyle = {
  backgroundColor: '#1a1a3e',
  border: '1px solid #2a2a5a',
  borderRadius: '12px',
  padding: '20px'
}

function StatCard({ title, value, subtitle, color }) {
  return (
    <div style={cardStyle}>
      <p style={{ color: '#a0a0c0', fontSize: '13px', margin: '0 0 8px' }}>{title}</p>
      <p style={{ color: color || 'white', fontSize: '32px', fontWeight: '700', margin: '0 0 4px' }}>{value}</p>
      <p style={{ color: '#606080', fontSize: '12px', margin: 0 }}>{subtitle}</p>
    </div>
  )
}

function Dashboard() {
  const [modelInfo, setModelInfo] = useState(null)
  const [samples, setSamples] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [info, sampleData] = await Promise.all([
          getModelInfo(),
          getSampleTransactions()
        ])
        setModelInfo(info)
        setSamples(sampleData)
      } catch (err) {
        setError("L'API de Rayen n'est pas encore lancée. Lance python app.py dans rayen-ai/")
      } finally {
        setLoading(false)
      }
    }
    fetchData()
  }, [])

  return (
    <div>
      <div style={{ marginBottom: '24px' }}>
        <h1 style={{ color: 'white', fontSize: '24px', fontWeight: '700', margin: '0 0 4px' }}>
          Dashboard
        </h1>
        <p style={{ color: '#a0a0c0', fontSize: '14px', margin: 0 }}>
          Vue générale du système SecureDeFiDAO
        </p>
      </div>

      {error && (
        <div style={{
          backgroundColor: '#2a1a1a', border: '1px solid #5a2a2a',
          borderRadius: '8px', padding: '14px 18px',
          color: '#ff8080', fontSize: '13px', marginBottom: '24px'
        }}>
          ⚠ {error}
        </div>
      )}

      {/* Stats */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '16px', marginBottom: '24px' }}>
        <StatCard
          title="Précision du modèle"
          value="98.98%"
          subtitle="Random Forest"
          color="#6366f1"
        />
        <StatCard
          title="Transactions analysées"
          value={loading ? '...' : samples.length > 0 ? '9,841' : '0'}
          subtitle="Dataset Ethereum"
          color="#22c55e"
        />
        <StatCard
          title="Fraudes détectées"
          value="436"
          subtitle="dans le dataset"
          color="#f59e0b"
        />
        <StatCard
          title="Statut API"
          value={error ? 'Hors ligne' : loading ? '...' : 'En ligne'}
          subtitle={error ? 'Lance python app.py' : 'Connecté à Rayen'}
          color={error ? '#ef4444' : '#22c55e'}
        />
      </div>

      {/* Features importantes */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
        <div style={cardStyle}>
          <h2 style={{ color: 'white', fontSize: '16px', fontWeight: '600', margin: '0 0 16px' }}>
            Top features du modèle IA
          </h2>
          {loading ? (
            <p style={{ color: '#606080' }}>Chargement...</p>
          ) : modelInfo ? (
            modelInfo.top_features?.slice(0, 6).map((f, i) => (
              <div key={i} style={{ marginBottom: '12px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                  <span style={{ color: '#c0c0e0', fontSize: '12px' }}>{f.feature?.slice(0, 35)}</span>
                  <span style={{ color: '#6366f1', fontSize: '12px', fontWeight: '600' }}>
                    {(f.importance * 100).toFixed(1)}%
                  </span>
                </div>
                <div style={{ backgroundColor: '#0f0f23', borderRadius: '4px', height: '6px' }}>
                  <div style={{
                    width: `${(f.importance * 100 / modelInfo.top_features[0].importance)}%`,
                    backgroundColor: '#6366f1',
                    height: '6px', borderRadius: '4px'
                  }} />
                </div>
              </div>
            ))
          ) : (
            [
              { label: 'ERC20 most sent token type', pct: 100 },
              { label: 'ERC20 most rec token type',  pct: 98  },
              { label: 'Time Diff first/last (Mins)', pct: 40 },
            ].map((f, i) => (
              <div key={i} style={{ marginBottom: '12px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                  <span style={{ color: '#c0c0e0', fontSize: '12px' }}>{f.label}</span>
                  <span style={{ color: '#6366f1', fontSize: '12px' }}>{f.pct}%</span>
                </div>
                <div style={{ backgroundColor: '#0f0f23', borderRadius: '4px', height: '6px' }}>
                  <div style={{ width: `${f.pct}%`, backgroundColor: '#6366f1', height: '6px', borderRadius: '4px' }} />
                </div>
              </div>
            ))
          )}
        </div>

        <div style={cardStyle}>
          <h2 style={{ color: 'white', fontSize: '16px', fontWeight: '600', margin: '0 0 16px' }}>
            Performance du modèle
          </h2>
          {[
            { label: 'Accuracy',  value: '98.98%', color: '#22c55e' },
            { label: 'Precision', value: '100%',   color: '#6366f1' },
            { label: 'Recall',    value: '95.41%', color: '#f59e0b' },
            { label: 'ROC AUC',   value: '0.9989', color: '#22d3ee' },
          ].map((m, i) => (
            <div key={i} style={{
              display: 'flex', justifyContent: 'space-between', alignItems: 'center',
              padding: '12px 0',
              borderBottom: i < 3 ? '1px solid #2a2a4a' : 'none'
            }}>
              <span style={{ color: '#a0a0c0', fontSize: '14px' }}>{m.label}</span>
              <span style={{ color: m.color, fontSize: '20px', fontWeight: '700' }}>{m.value}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default Dashboard