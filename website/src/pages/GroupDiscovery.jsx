import { useData } from '../hooks/useData'
import { Link } from 'react-router-dom'

const GROUP_METADATA = {
  'High Cost Capitalism': {
    emoji: '🔴',
    color: '#d62728',
    problem: 'Wealthy yet miserable',
    characteristics: ['High GDP', 'Low institutions', 'Atomized societies', 'Rising mental health crisis']
  },
  'Traditional Societies': {
    emoji: '🟢',
    color: '#2ca02c',
    problem: 'Poor but content',
    characteristics: ['Low GDP', 'Strong family bonds', 'Community support', 'Low suicide rates']
  },
  'Nordic Paradox': {
    emoji: '🔵',
    color: '#1f77b4',
    problem: 'Perfect institutions, yet rising suicide',
    characteristics: ['High GDP', 'Strong institutions', 'Low inequality', 'Existential emptiness']
  },
  'Developmental Strain': {
    emoji: '🟠',
    color: '#ff7f0e',
    problem: 'Explosive growth, social breakdown',
    characteristics: ['Rapid growth', 'Rising inequality', 'Demographic crisis', 'Work exhaustion']
  },
  'Ideal': {
    emoji: '🟣',
    color: '#9467bd',
    problem: 'Growth WITH wellbeing',
    characteristics: ['Balanced growth', 'Strong institutions', 'Social cohesion', 'Low suicide rates']
  }
}

export default function GroupDiscovery() {
  const { data: allGroups, loading, error } = useData('groups.json')

  if (loading) return <div className="text-center py-12">Loading group data...</div>
  if (error) return <div className="text-center py-12 text-red-600">Error: {error}</div>
  if (!allGroups) return <div className="text-center py-12">No data available</div>

  return (
    <div className="space-y-8">
      <section>
        <h1 className="text-4xl font-bold text-slate-900 mb-2">Country Groups</h1>
        <p className="text-lg text-slate-600">
          Using Principal Component Analysis, we identified 5 distinct country archetypes 
          based on institutional support and social cohesion
        </p>
      </section>

      <div className="grid gap-6">
        {Object.entries(allGroups).map(([groupName, groupData]) => {
          const meta = GROUP_METADATA[groupName]
          return (
            <Link
              key={groupName}
              to={`/group/${encodeURIComponent(groupName)}`}
              className="group-card card"
            >
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center gap-3 mb-2">
                    <span className="text-4xl">{meta.emoji}</span>
                    <div>
                      <h3 className="text-2xl font-bold text-slate-900">
                        {groupName}
                      </h3>
                      <p className="text-sm text-slate-500">
                        {groupData.num_countries} countries
                      </p>
                    </div>
                  </div>
                  
                  <p className="text-lg font-semibold text-slate-700 mb-3">
                    {meta.problem}
                  </p>

                  <div className="flex flex-wrap gap-2 mb-4">
                    {meta.characteristics.map((char) => (
                      <span
                        key={char}
                        className="px-3 py-1 bg-slate-100 text-slate-700 rounded-full text-sm"
                      >
                        {char}
                      </span>
                    ))}
                  </div>

                  {groupData.statistics && (
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-4 pt-4 border-t">
                      {Object.entries(groupData.statistics).slice(0, 4).map(([stat, values]) => (
                        <div key={stat}>
                          <div className="text-xs text-slate-500 uppercase">{stat.replace(/_/g, ' ')}</div>
                          <div className="font-bold text-slate-900">
                            {values.mean?.toFixed(2) || 'N/A'}
                          </div>
                        </div>
                      ))}
                    </div>
                  )}
                </div>

                <div className="text-primary-600 text-2xl ml-4">
                  →
                </div>
              </div>
            </Link>
          )
        })}
      </div>

      {/* Comparison Table */}
      <section>
        <h2 className="text-2xl font-bold text-slate-900 mb-6">Quick Comparison</h2>
        <div className="card overflow-x-auto">
          <table className="w-full">
            <thead className="border-b">
              <tr>
                <th className="text-left py-3 px-4">Group</th>
                <th className="text-right py-3 px-4">Countries</th>
                <th className="text-right py-3 px-4">Avg GDP</th>
                <th className="text-right py-3 px-4">Gini Index</th>
                <th className="text-right py-3 px-4">Suicide Rate</th>
              </tr>
            </thead>
            <tbody>
              {Object.entries(allGroups).map(([groupName, groupData]) => (
                <tr key={groupName} className="border-b hover:bg-slate-50">
                  <td className="py-3 px-4 font-medium">{groupName}</td>
                  <td className="py-3 px-4 text-right">{groupData.num_countries}</td>
                  <td className="py-3 px-4 text-right">
                    ${groupData.statistics?.gdp_per_capita?.mean?.toFixed(0) || 'N/A'}
                  </td>
                  <td className="py-3 px-4 text-right">
                    {groupData.statistics?.gini?.mean?.toFixed(2) || 'N/A'}
                  </td>
                  <td className="py-3 px-4 text-right">
                    {groupData.statistics?.suicide_rate?.mean?.toFixed(1) || 'N/A'}/100k
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  )
}
