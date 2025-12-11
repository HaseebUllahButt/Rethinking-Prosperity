import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Navigation from './components/Navigation'
import Home from './pages/Home'
import GlobalEDA from './pages/GlobalEDA'
import GroupDiscovery from './pages/GroupDiscovery'
import GroupAnalysis from './pages/GroupAnalysis'
import './App.css'

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gradient-to-b from-slate-50 to-slate-100">
        <Navigation />
        <main className="container py-8">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/global" element={<GlobalEDA />} />
            <Route path="/groups" element={<GroupDiscovery />} />
            <Route path="/group/:groupName" element={<GroupAnalysis />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}

export default App
