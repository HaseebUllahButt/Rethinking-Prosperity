import { Link } from 'react-router-dom'

export default function Navigation() {
  return (
    <nav className="bg-white shadow-md">
      <div className="container py-4 flex items-center justify-between">
        <Link to="/" className="flex items-center gap-2">
          <div className="text-2xl font-bold text-primary-600">🌍</div>
          <div>
            <div className="font-bold text-slate-900">Prosperity Paradox</div>
            <div className="text-xs text-slate-500">Global Wellbeing Analysis</div>
          </div>
        </Link>
        
        <div className="flex items-center gap-6">
          <Link to="/global" className="text-slate-600 hover:text-primary-600">
            Global Trends
          </Link>
          <Link to="/groups" className="text-slate-600 hover:text-primary-600">
            Group Analysis
          </Link>
          <a href="#" className="text-slate-600 hover:text-primary-600">
            Data
          </a>
        </div>
      </div>
    </nav>
  )
}
