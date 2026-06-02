import { useNavigate, useLocation } from 'react-router-dom'

const menuItems = [
  { label: 'Dashboard',     path: '/',             icon: '▦' },
  { label: 'Transactions',  path: '/transactions', icon: '⇄' },
  { label: 'DAO / Votes',   path: '/dao',          icon: '✔' },
  { label: 'Hedera',        path: '/hedera',       icon: '⬡' },
]

function Sidebar() {
  const navigate = useNavigate()
  const location = useLocation()

  return (
    <div style={{
      width: '220px',
      backgroundColor: '#0f0f23',
      borderRight: '1px solid #2a2a4a',
      minHeight: 'calc(100vh - 60px)',
      padding: '20px 12px'
    }}>
      {menuItems.map((item) => {
        const isActive = location.pathname === item.path
        return (
          <div
            key={item.path}
            onClick={() => navigate(item.path)}
            style={{
              display: 'flex', alignItems: 'center', gap: '12px',
              padding: '12px 16px',
              borderRadius: '8px',
              marginBottom: '4px',
              cursor: 'pointer',
              backgroundColor: isActive ? '#1e1e3f' : 'transparent',
              color: isActive ? '#6366f1' : '#a0a0b0',
              fontWeight: isActive ? '600' : '400',
              fontSize: '14px',
              transition: 'all 0.2s'
            }}
          >
            <span style={{ fontSize: '18px' }}>{item.icon}</span>
            {item.label}
          </div>
        )
      })}
    </div>
  )
}

export default Sidebar