function Navbar() {
  return (
    <div style={{
      backgroundColor: '#0f0f23',
      borderBottom: '1px solid #2a2a4a',
      padding: '0 24px',
      height: '60px',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'space-between'
    }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
        <div style={{
          width: '32px', height: '32px',
          backgroundColor: '#6366f1',
          borderRadius: '8px',
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          color: 'white', fontWeight: 'bold', fontSize: '16px'
        }}>S</div>
        <span style={{ color: 'white', fontWeight: '600', fontSize: '18px' }}>
          SecureDeFiDAO
        </span>
      </div>
      <div style={{
        backgroundColor: '#1e1e3f',
        border: '1px solid #2a2a4a',
        borderRadius: '20px',
        padding: '6px 14px',
        color: '#a0a0ff',
        fontSize: '13px'
      }}>
        Analyste connecté
      </div>
    </div>
  )
}

export default Navbar