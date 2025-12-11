import { useData } from '../hooks/useData'
import { TrendChart } from '../components/Charts'

export default function GlobalEDA() {
  const { data: globalData, loading, error } = useData('global.json')

  if (loading) return <div className="text-center py-12">Loading global data...</div>
  if (error) return <div className="text-center py-12 text-red-600">Error: {error}</div>
  if (!globalData) return <div className="text-center py-12">No data available</div>

  const stats = globalData.statistics || {}

  return (
    <div className="space-y-8">
      <section>
        <h1 className="text-4xl font-bold text-slate-900 mb-2">Global Trends</h1>
        <p className="text-lg text-slate-600">
          73 years of data across 288 countries showing the relationship between economic growth, 
          inequality, and wellbeing
        </p>
      </section>

      {/* Global Statistics */}
      <section>
        <h2 className="text-2xl font-bold text-slate-900 mb-6">Global Averages</h2>
        <div className="stat-grid">
          {Object.entries(stats).map(([key, values]) => (
            <div key={key} className="card">
              <div className="metric-label capitalize">{key.replace(/_/g, ' ')}</div>
              <div className="metric-value">
                {values.mean?.toFixed(2) || 'N/A'}
              </div>
              <div className="text-xs text-slate-500 mt-2">
                Range: {values.min?.toFixed(2)} - {values.max?.toFixed(2)}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Trends Charts */}
      <section>
        <h2 className="text-2xl font-bold text-slate-900 mb-6">Trends Over Time</h2>
        <div className="grid lg:grid-cols-2 gap-6">
          {globalData.trends && Object.entries(globalData.trends).map(([key, data]) => (
            <TrendChart
              key={key}
              data={data}
              title={key.replace(/_/g, ' ')}
              color="#0284c7"
            />
          ))}
        </div>
      </section>

      {/* Insights */}
      <section className="bg-blue-50 rounded-xl p-8">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">Key Insights</h2>
        <ul className="space-y-3 text-slate-700">
          <li className="flex gap-3">
            <span className="text-xl">📈</span>
            <span>Global GDP per capita has increased dramatically since 1950, yet this growth hasn't translated uniformly into wellbeing improvements</span>
          </li>
          <li className="flex gap-3">
            <span className="text-xl">📊</span>
            <span>Inequality (measured by Gini index) has generally increased in wealthy nations despite absolute poverty reduction</span>
          </li>
          <li className="flex gap-3">
            <span className="text-xl">⚠️</span>
            <span>Mental health indicators show concerning trends in the world's wealthiest nations</span>
          </li>
          <li className="flex gap-3">
            <span className="text-xl">🌆</span>
            <span>Urbanization has accelerated dramatically, particularly in developing countries</span>
          </li>
        </ul>
      </section>
    </div>
  )
}
