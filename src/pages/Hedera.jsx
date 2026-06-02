import { useState } from 'react'

const initialRecords = [
  {
    id: 'HCS-001', txId: 'TX-2001', propId: 'PROP-001',
    decision: 'FRAUD_CONFIRMED', score: 0.91,
    votes: { confirm: 3, reject: 0 },
    timestamp: '2026-06-01T22:14:33Z',
    topicId: '0.0.4938271',
    sequenceNumber: 42
  },
  {
    id: 'HCS-002', txId: 'TX-2003', propId: 'PROP-003',
    decision: 'FRAUD_CONFIRMED', score: 0.85,
    votes: { confirm: 3, reject: 0 },
    timestamp: '2026-06-01T21:50:12Z',
    topicId: '0.0.4938271',
    sequenceNumber: 41
  },
  {
    id: 'HCS-003', txId: 'TX-2004', propId: 'PROP-004',
    decision: 'FRAUD_REJECTED', score: 0.68,
    votes: { confirm: 0, reject: 2 },
    timestamp: '2026-06-01T20:30:05Z',
    topicId: '0.0.4938271',
    sequenceNumber: 40
  },
]

function Hedera() {
  const [records] = useState(initialRecords)
  const [selected, setSelected] = useState(null)

  const formatTime = (iso) => {
    const d = new Date(iso)
    return d.toLocaleString('fr-FR', { dateStyle: 'short', timeStyle: 'medium' })
  }

  return (
    <div>
      <div style={{ marginBottom: '24px', display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <div>
          <h1 style={{ color: 'white', fontSize: '24px', fontWeight: '700', margin: '0 0 4px' }}>
            Hedera
          </h1>
          <p style={{ color: '#a0a0c0', fontSize: '14px', margin: 0 }}>
            Historique immuable des decisions enregistrees sur Hedera Consensus Service
          </p>
        </div>
        <div style={{
          backgroundColor: '#0f1e2e', border: '1px solid #1a4a6a',
          borderRadius: '8px', padding: '10px 16px',
          color: '#22d3ee', fontSize: '12px', fontWeight: '600'
        }}>
          Hedera Testnet · Topic 0.0.4938271
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '16px', marginBottom: '24px' }}>
        {[
          { label: 'Decisions enregistrees', value: records.length, color: '#22d3ee' },
          { label: 'Fraudes confirmees', value: records.filter(r => r.decision === 'FRAUD_CONFIRMED').length, color: '#ef4444' },
          { label: 'Alertes rejetees', value: records.filter(r => r.decision === 'FRAUD_REJECTED').length, color: '#22c55e' },
        ].map((s, i) => (
          <div key={i} style={{
            backgroundColor: '#1a1a3e', border: '1px solid #2a2a5a',
            borderRadius: '12px', padding: '20px'
          }}>
            <p style={{ color: '#a0a0c0', fontSize: '13px', margin: '0 0 8px' }}>{s.label}</p>
            <p style={{ color: s.color, fontSize: '32px', fontWeight: '700', margin: 0 }}>{s.value}</p>
          </div>
        ))}
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
        {records.map(r => (
          <div key={r.id}>
            <div
              onClick={() => setSelected(selected === r.id ? null : r.id)}
              style={{
                backgroundColor: '#1a1a3e',
                border: '1px solid ' + (selected === r.id ? '#22d3ee' : '#2a2a5a'),
                borderRadius: selected === r.id ? '12px 12px 0 0' : '12px',
                padding: '16px 20px', cursor: 'pointer',
                display: 'flex', alignItems: 'center', justifyContent: 'space-between'
              }}
            >
              <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
                <div style={{
                  width: '36px', height: '36px', borderRadius: '8px',
                  backgroundColor: '#0f1e2e', border: '1px solid #1a4a6a',
                  display: 'flex', alignItems: 'center', justifyContent: 'center',
                  color: '#22d3ee', fontSize: '16px', flexShrink: 0
                }}>H</div>
                <div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '4px' }}>
                    <span style={{ color: '#22d3ee', fontWeight: '700', fontSize: '13px' }}>{r.id}</span>
                    <span style={{ color: '#a0a0ff', fontSize: '12px', fontFamily: 'monospace' }}>{r.txId}</span>
                    <span style={{
                      fontSize: '11px', fontWeight: '600', padding: '2px 8px', borderRadius: '20px',
                      backgroundColor: r.decision === 'FRAUD_CONFIRMED' ? '#2a1a1a' : '#1a2a1a',
                      color: r.decision === 'FRAUD_CONFIRMED' ? '#ef4444' : '#22c55e',
                      border: '1px solid ' + (r.decision === 'FRAUD_CONFIRMED' ? '#5a2a2a' : '#2a5a2a')
                    }}>
                      {r.decision === 'FRAUD_CONFIRMED' ? 'Fraude confirmee' : 'Alerte rejetee'}
                    </span>
                  </div>
                  <span style={{ color: '#606080', fontSize: '12px' }}>
                    {formatTime(r.timestamp)} · Sequence #{r.sequenceNumber}
                  </span>
                </div>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <span style={{ color: '#a0a0c0', fontSize: '12px' }}>
                  {r.votes.confirm} confirme / {r.votes.reject} rejete
                </span>
                <span style={{ color: '#404060', fontSize: '18px' }}>
                  {selected === r.id ? '-' : '+'}
                </span>
              </div>
            </div>

            {selected === r.id && (
              <div style={{
                backgroundColor: '#0f0f23',
                border: '1px solid #22d3ee',
                borderTop: 'none',
                borderRadius: '0 0 12px 12px',
                padding: '20px'
              }}>
                <p style={{ color: '#606080', fontSize: '11px', textTransform: 'uppercase', margin: '0 0 12px', fontWeight: '600' }}>
                  Donnees enregistrees sur HCS
                </p>
                <div style={{
                  backgroundColor: '#0a0a1a', borderRadius: '8px', padding: '16px',
                  fontFamily: 'monospace', fontSize: '12px', lineHeight: '1.8'
                }}>
                  {[
                    ['transaction_id',  r.txId],
                    ['proposal_id',     r.propId],
                    ['fraud_score',     (r.score * 100).toFixed(0) + '%'],
                    ['decision',        r.decision],
                    ['votes_confirm',   r.votes.confirm],
                    ['votes_reject',    r.votes.reject],
                    ['topic_id',        r.topicId],
                    ['sequence_number', r.sequenceNumber],
                    ['timestamp',       r.timestamp],
                  ].map(([k, v]) => (
                    <div key={k} style={{ display: 'flex', gap: '16px' }}>
                      <span style={{ color: '#6366f1', minWidth: '160px' }}>{k}:</span>
                      <span style={{ color: '#22d3ee' }}>{String(v)}</span>
                    </div>
                  ))}
                </div>
                <div style={{ marginTop: '12px' }}>
                  <button
                    onClick={() => window.open('https://hashscan.io/testnet/topic/' + r.topicId, '_blank')}
                    style={{
                      backgroundColor: '#0f1e2e', border: '1px solid #1a4a6a',
                      color: '#22d3ee', borderRadius: '6px', padding: '7px 14px',
                      fontSize: '12px', fontWeight: '600', cursor: 'pointer'
                    }}
                  >
                    Voir sur HashScan
                  </button>
                </div>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}

export default Hedera