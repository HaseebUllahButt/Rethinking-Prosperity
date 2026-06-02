import { Link } from 'react-router-dom'

const GROUPS = [
  {
    name: 'High Cost Capitalism',
    color: 'bg-red-500',
    emoji: '🔴',
    countries: 50,
    description: 'Wealthy but miserable - Low institutional support, atomized societies',
    examples: 'USA, UK, Canada, Australia'
  },
  {
    name: 'Traditional Societies',
    color: 'bg-green-500',
    emoji: '🟢',
    countries: 83,
    description: 'Poor but content - Strong family bonds despite weak institutions',
    examples: 'India, Nigeria, Kenya, Bangladesh'
  },
  {
    name: 'Nordic Paradox',
    color: 'bg-blue-500',
    emoji: '🔵',
    countries: 22,
    description: 'Nearly perfect institutions, yet rising suicide rates',
    examples: 'Sweden, Denmark, Norway, Austria'
  },
  {
    name: 'Developmental Strain',
    color: 'bg-orange-500',
    emoji: '🟠',
    countries: 22,
    description: 'Explosive growth with social collapse and demographic crisis',
    examples: 'China, Japan, Vietnam, South Korea'
  },
  {
    name: 'Ideal',
    color: 'bg-purple-500',
    emoji: '🟣',
    countries: 12,
    description: 'Balanced growth, strong institutions, and community cohesion',
    examples: 'New Zealand, Singapore, Costa Rica'
  }
]

export default function Home() {
  return (
    <div className="space-y-12">
      {/* Hero Section */}
      <section className="text-center py-12">
        <h1 className="text-5xl font-bold text-slate-900 mb-4">
          The Prosperity Paradox
        </h1>
        <p className="text-xl text-slate-600 mb-8 max-w-3xl mx-auto">
          Did money buy happiness? A 73-year analysis of 288 countries shows that material wealth alone doesn't guarantee wellbeing. Instead, what matters is the balance between economic growth, institutional quality, and social cohesion.
        </p>
        
        <div className="grid md:grid-cols-3 gap-8 mt-8">
          <div className="card">
            <div className="metric-value">288</div>
            <div className="metric-label">Countries Analyzed</div>
          </div>
          <div className="card">
            <div className="metric-value">73</div>
            <div className="metric-label">Years of Data (1950-2023)</div>
          </div>
          <div className="card">
            <div className="metric-value">5</div>
            <div className="metric-label">Distinct Country Groups</div>
          </div>
        </div>
      </section>

      {/* Key Finding */}
      <section className="bg-gradient-to-r from-primary-50 to-primary-100 rounded-xl p-8">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">🔍 The Central Finding</h2>
        <p className="text-lg text-slate-700 mb-4">
          <strong>Prosperity alone doesn't buy happiness. Equality does.</strong>
        </p>
        <p className="text-slate-600">
          But only when combined with strong institutions, social cohesion, and a sense of purpose. 
          Countries that achieved all three (the "Ideal" group) show the best wellbeing outcomes, 
          while wealthy nations with weak institutions (High Cost Capitalism) show surprisingly poor mental health despite material abundance.
        </p>
      </section>

      {/* Groups Overview */}
      <section>
        <h2 className="text-3xl font-bold text-slate-900 mb-8">The 5 Country Groups</h2>
        <div className="grid md:grid-cols-2 gap-6">
          {GROUPS.map((group) => (
            <Link 
              key={group.name}
              to={`/group/${encodeURIComponent(group.name)}`}
              className="group-card card hover:shadow-lg"
            >
              <div className="flex items-start gap-4">
                <div className="text-4xl">{group.emoji}</div>
                <div className="flex-1">
                  <h3 className="text-xl font-bold text-slate-900 mb-1">
                    {group.name}
                  </h3>
                  <p className="text-sm text-slate-600 mb-3">
                    {group.countries} countries
                  </p>
                  <p className="text-slate-700 mb-3">
                    {group.description}
                  </p>
                  <p className="text-xs text-slate-500">
                    Examples: {group.examples}
                  </p>
                  <div className="mt-4 text-primary-600 font-medium">
                    Explore →
                  </div>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </section>

      {/* Call to Action */}
      <section className="bg-slate-900 text-white rounded-xl p-8 text-center">
        <h2 className="text-2xl font-bold mb-4">Ready to Explore?</h2>
        <p className="text-slate-300 mb-6">
          Start with global trends or dive into specific country groups to understand how different societies experience prosperity.
        </p>
        <div className="flex gap-4 justify-center">
          <Link to="/global" className="btn btn-primary">
            View Global Trends
          </Link>
          <Link to="/groups" className="btn btn-secondary">
            Compare Groups
          </Link>
        </div>
      </section>
    </div>
  )
}
