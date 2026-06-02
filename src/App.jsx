import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Sidebar from './components/Sidebar'
import Dashboard from './pages/Dashboard'
import Transactions from './pages/Transactions'
import DAO from './pages/DAO'
import Hedera from './pages/Hedera'

function Layout({ children }) {
  return (
    <div style={{ backgroundColor: '#13132b', minHeight: '100vh' }}>
      <Navbar />
      <div style={{ display: 'flex' }}>
        <Sidebar />
        <div style={{ flex: 1, padding: '24px' }}>
          {children}
        </div>
      </div>
    </div>
  )
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout><Dashboard /></Layout>} />
        <Route path="/transactions" element={<Layout><Transactions /></Layout>} />
        <Route path="/dao" element={<Layout><DAO /></Layout>} />
        <Route path="/hedera" element={<Layout><Hedera /></Layout>} />
      </Routes>
    </BrowserRouter>
  )
}

export default App