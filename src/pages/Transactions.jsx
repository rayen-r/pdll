import { useState } from 'react'

const RISK_COLOR = (score) => {
  if (score >= 0.7) return '#ef4444'
  if (score >= 0.4) return '#f59e0b'
  return '#22c55e'
}

const RISK_LABEL = (score) => {
  if (score >= 0.7) return 'Élevé'
  if (score >= 0.4) return 'Moyen'
  return 'Faible'
}

const demoTransactions = [
  { id: 'TX-1001', type: 'Légitime', score: 0.12, label: 'LEGITIMATE' },
  { id: 'TX-1002', type: 'Légitime', score: 0.08, label: 'LEGITIMATE' },
  { id: 'TX-1003', type: 'Légitime', score: 0.23, label: 'LEGITIMATE' },
  { id: 'TX-2001', type: 'Suspect',  score: 0.91, label: 'FRAUD'      },
  { id: 'TX-2002', type: 'Suspect',  score: 0.76, label: 'FRAUD'      },
  { id: 'TX-2003', type: 'Suspect',  score: 0.85, label: 'FRAUD'      },
  { id: 'TX-1004', type: 'Légitime', score: null,  label: null         },
  { id: 'TX-1005', type: 'Légitime', score: null,  label: null         },
]

function Transactions() {
  const [transactions, setTransactions] = useState(demoTransactions)
  const [analyzing, setAnalyzing] = useState(null)

  const analyzeOne = (index) => {
    setAnalyzing(index)
    setTimeout(() => {
      const tx = transactions[index]
      const score = tx.type === 'Suspect'
        ? 0.7 + Math.random() * 0.3
        : Math.random() * 0.3
      setTransactions(prev => prev.map((t, i) =>
        i === index ? { ...t, score, label: score >= 0.5 ? 'FRAUD' : 'LEGITIMATE' } : t
      ))
      setAnalyzing(null)
    }, 1200)
  }

  return (
    <div>
      <div style={{ marginBottom: '24px' }}>
        <h1 style={{ color: 'white', fontSize: '24px', fontWeight: '700', margin: '0 0 4px' }}>
          Transactions
        </h1>
        <p style={{ color: '#a0a0c0', fontSize: '14px', margin: 0 }}>
          Analyse des transactions blockchain avec score de risque IA
        </p>
      </div>

      <div style={{
        backgroundColor: '#1a1a3e', border: '1px solid #2a2a5a',
        borderRadius: '12px', overflow: 'hidden'
      }}>
        {/* Header */}
        <div style={{
          display: 'grid',
          gridTemplateColumns: '130px 110px 200px 1fr 130px',
          padding: '12px 20px',
          backgroundColor: '#0f0f23',
          borderBottom: '1px solid #2a2a5a'
        }}>
          {['ID', 'Type', 'Résultat', 'Score de risque', 'Action'].map((h, i) => (
            <span key={i} style={{ color: '#6060a0', fontSize: '12px', fontWeight: '600', textTransform: 'uppercase' }}>
              {h}
            </span>
          ))}
        </div>

        {/* Rows */}
        {transactions.map((tx, i) => (
          <div key={tx.id} style={{
            display: 'grid',
            gridTemplateColumns: '130px 110px 200px 1fr 130px',
            padding: '16px 20px',
            borderBottom: i < transactions.length - 1 ? '1px solid #1a1a3a' : 'none',
            alignItems: 'center'
          }}>
            <span style={{ color: '#a0a0ff', fontSize: '13px', fontFamily: 'monospace' }}>{tx.id}</span>

            <span style={{
              fontSize: '11px', fontWeight: '600', padding: '3px 10px', borderRadius: '20px', width: 'fit-content',
              backgroundColor: tx.type === 'Suspect' ? '#2a1a1a' : '#1a2a1a',
              color: tx.type === 'Suspect' ? '#ef4444' : '#22c55e',
              border: `1px solid ${tx.type === 'Suspect' ? '#5a2a2a' : '#2a5a2a'}`
            }}>
              {tx.type}
            </span>

            <span style={{ fontSize: '13px' }}>
              {tx.label === 'FRAUD' && <span style={{ color: '#ef4444' }}>⚠ Fraude détectée</span>}
              {tx.label === 'LEGITIMATE' && <span style={{ color: '#22c55e' }}>✓ Légitime</span>}
              {!tx.label && <span style={{ color: '#404060' }}>Non analysée</span>}
            </span>

            <div>
              {tx.score !== null ? (
                <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                  <div style={{ width: '100px', height: '6px', backgroundColor: '#0f0f23', borderRadius: '3px' }}>
                    <div style={{
                      width: `${tx.score * 100}%`, height: '6px', borderRadius: '3px',
                      backgroundColor: RISK_COLOR(tx.score), transition: 'width 0.5s ease'
                    }} />
                  </div>
                  <span style={{ color: RISK_COLOR(tx.score), fontSize: '12px', fontWeight: '600' }}>
                    {(tx.score * 100).toFixed(0)}% — {RISK_LABEL(tx.score)}
                  </span>
                </div>
              ) : (
                <span style={{ color: '#404060', fontSize: '12px' }}>—</span>
              )}
            </div>

            <button
              onClick={() => analyzeOne(i)}
              disabled={analyzing === i}
              style={{
                backgroundColor: analyzing === i ? '#2a2a4a' : '#6366f1',
                color: 'white', border: 'none', borderRadius: '6px',
                padding: '7px 14px', fontSize: '12px',
                cursor: analyzing === i ? 'not-allowed' : 'pointer', fontWeight: '500'
              }}
            >
              {analyzing === i ? 'Analyse...' : 'Analyser ↗'}
            </button>
          </div>
        ))}
      </div>
    </div>
  )
}

export default Transactions