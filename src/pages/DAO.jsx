import { useState } from 'react'

const initialProposals = [
  { id: 'PROP-001', txId: 'TX-2001', score: 0.91, votes: { confirm: 2, reject: 0 }, status: 'open',   myVote: null },
  { id: 'PROP-002', txId: 'TX-2002', score: 0.76, votes: { confirm: 1, reject: 1 }, status: 'open',   myVote: null },
  { id: 'PROP-003', txId: 'TX-2003', score: 0.85, votes: { confirm: 3, reject: 0 }, status: 'closed', myVote: 'confirm' },
  { id: 'PROP-004', txId: 'TX-2004', score: 0.68, votes: { confirm: 0, reject: 2 }, status: 'closed', myVote: 'reject' },
]

function ScoreBadge({ score }) {
  const color = score >= 0.7 ? '#ef4444' : score >= 0.4 ? '#f59e0b' : '#22c55e'
  const label = score >= 0.7 ? 'Élevé' : score >= 0.4 ? 'Moyen' : 'Faible'
  return (
    <span style={{
      backgroundColor: color + '22', color, border: `1px solid ${color}55`,
      borderRadius: '20px', padding: '3px 10px', fontSize: '12px', fontWeight: '600'
    }}>
      {(score * 100).toFixed(0)}% — {label}
    </span>
  )
}

function VoteBar({ confirm, reject }) {
  const total = confirm + reject
  const pct = total === 0 ? 0 : (confirm / total) * 100
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
      <span style={{ color: '#22c55e', fontSize: '12px', minWidth: '20px' }}>{confirm}✓</span>
      <div style={{ flex: 1, height: '6px', backgroundColor: '#0f0f23', borderRadius: '3px', minWidth: '80px' }}>
        <div style={{
          width: `${pct}%`, height: '6px', borderRadius: '3px',
          backgroundColor: '#22c55e', transition: 'width 0.4s ease'
        }} />
      </div>
      <span style={{ color: '#ef4444', fontSize: '12px', minWidth: '20px' }}>{reject}✗</span>
    </div>
  )
}

function DAO() {
  const [proposals, setProposals] = useState(initialProposals)
  const [filter, setFilter] = useState('all')

  const vote = (propId, choice) => {
    setProposals(prev => prev.map(p => {
      if (p.id !== propId || p.status === 'closed' || p.myVote) return p
      return {
        ...p,
        myVote: choice,
        votes: {
          ...p.votes,
          [choice]: p.votes[choice] + 1
        }
      }
    }))
  }

  const filtered = proposals.filter(p =>
    filter === 'all' ? true : filter === 'open' ? p.status === 'open' : p.status === 'closed'
  )

  const openCount = proposals.filter(p => p.status === 'open').length

  return (
    <div>
      {/* Header */}
      <div style={{ marginBottom: '24px', display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <div>
          <h1 style={{ color: 'white', fontSize: '24px', fontWeight: '700', margin: '0 0 4px' }}>
            DAO / Votes
          </h1>
          <p style={{ color: '#a0a0c0', fontSize: '14px', margin: 0 }}>
            Validation collaborative des transactions suspectes
          </p>
        </div>
        <div style={{
          backgroundColor: '#2a1a1a', border: '1px solid #5a2a2a',
          borderRadius: '8px', padding: '10px 16px',
          color: '#f59e0b', fontSize: '13px', fontWeight: '600'
        }}>
          {openCount} proposition{openCount > 1 ? 's' : ''} en attente
        </div>
      </div>

      {/* Filter tabs */}
      <div style={{ display: 'flex', gap: '8px', marginBottom: '20px' }}>
        {[['all', 'Toutes'], ['open', 'En cours'], ['closed', 'Clôturées']].map(([val, label]) => (
          <button key={val} onClick={() => setFilter(val)} style={{
            backgroundColor: filter === val ? '#6366f1' : '#1a1a3e',
            color: filter === val ? 'white' : '#a0a0c0',
            border: `1px solid ${filter === val ? '#6366f1' : '#2a2a5a'}`,
            borderRadius: '8px', padding: '8px 16px', fontSize: '13px',
            cursor: 'pointer', fontWeight: filter === val ? '600' : '400'
          }}>
            {label}
          </button>
        ))}
      </div>

      {/* Proposals */}
      <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
        {filtered.map(p => (
          <div key={p.id} style={{
            backgroundColor: '#1a1a3e', border: `1px solid ${p.status === 'open' ? '#3a3a6a' : '#2a2a4a'}`,
            borderRadius: '12px', padding: '20px',
            opacity: p.status === 'closed' ? 0.75 : 1
          }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <span style={{ color: '#6366f1', fontWeight: '700', fontSize: '14px' }}>{p.id}</span>
                <span style={{ color: '#a0a0ff', fontSize: '13px', fontFamily: 'monospace' }}>→ {p.txId}</span>
                <ScoreBadge score={p.score} />
              </div>
              <span style={{
                fontSize: '11px', fontWeight: '600', padding: '4px 10px', borderRadius: '20px',
                backgroundColor: p.status === 'open' ? '#1a2a1a' : '#1a1a2a',
                color: p.status === 'open' ? '#22c55e' : '#6060a0',
                border: `1px solid ${p.status === 'open' ? '#2a5a2a' : '#2a2a4a'}`
              }}>
                {p.status === 'open' ? '● En cours' : '✓ Clôturée'}
              </span>
            </div>

            <div style={{ display: 'flex', alignItems: 'center', gap: '24px' }}>
              <div style={{ flex: 1 }}>
                <p style={{ color: '#6060a0', fontSize: '11px', margin: '0 0 6px', textTransform: 'uppercase' }}>
                  Résultat du vote
                </p>
                <VoteBar confirm={p.votes.confirm} reject={p.votes.reject} />
              </div>

              {p.status === 'open' && !p.myVote && (
                <div style={{ display: 'flex', gap: '8px' }}>
                  <button onClick={() => vote(p.id, 'confirm')} style={{
                    backgroundColor: '#14532d', border: '1px solid #22c55e',
                    color: '#22c55e', borderRadius: '8px', padding: '8px 18px',
                    fontSize: '13px', fontWeight: '600', cursor: 'pointer'
                  }}>
                    ✓ Confirmer
                  </button>
                  <button onClick={() => vote(p.id, 'reject')} style={{
                    backgroundColor: '#450a0a', border: '1px solid #ef4444',
                    color: '#ef4444', borderRadius: '8px', padding: '8px 18px',
                    fontSize: '13px', fontWeight: '600', cursor: 'pointer'
                  }}>
                    ✗ Rejeter
                  </button>
                </div>
              )}

              {p.myVote && (
                <div style={{
                  backgroundColor: p.myVote === 'confirm' ? '#14532d' : '#450a0a',
                  border: `1px solid ${p.myVote === 'confirm' ? '#22c55e' : '#ef4444'}`,
                  borderRadius: '8px', padding: '8px 16px',
                  color: p.myVote === 'confirm' ? '#22c55e' : '#ef4444',
                  fontSize: '13px', fontWeight: '600'
                }}>
                  {p.myVote === 'confirm' ? '✓ Vous avez confirmé' : '✗ Vous avez rejeté'}
                </div>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default DAO