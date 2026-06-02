import { useParams } from 'react-router-dom'
import { useGroupData } from '../hooks/useData'
import { TrendChart } from '../components/Charts'

const GROUP_DESCRIPTIONS = {
  'High Cost Capitalism': {
    emoji: '🔴',
    color: '#d62728',
    description: `Low institutional support combined with weak social cohesion. These countries rely on market mechanisms for provision of services, 
    creating high costs of living and limiting access for lower-income populations. Family structures have broken down without replacement by institutional support.`,
    keyIssues: [
      'Housing unaffordability and debt-servitude',
      'Healthcare costs and medical bankruptcies',
      'Work intensification and time poverty',
      'Rising inequality despite high GDP',
      'Social atomization and isolation',
      'Elevated suicide rates despite wealth'
    ],
    countries: 'USA, UK, Canada, Australia, Chile, Argentina, Ireland, Israel, Spain'
  },
  'Traditional Societies': {
    emoji: '🟢',
    color: '#2ca02c',
    description: `Low institutional support but strong societal buffers. Extended families and community networks provide safety nets where governments don't. 
    Material poverty coexists with strong social support, resulting in better mental health outcomes despite lower GDP.`,
    keyIssues: [
      'Low material living standards',
      'Limited access to quality education and healthcare',
      'High infant and maternal mortality',
      'Agricultural dependence and climate vulnerability',
      'But: strong family bonds and community',
      'But: low suicide rates despite poverty'
    ],
    countries: 'India, Nigeria, Pakistan, Bangladesh, Kenya, Indonesia, Philippines, Vietnam'
  },
  'Nordic Paradox': {
    emoji: '🔵',
    color: '#1f77b4',
    description: `High institutional support but paradoxically high suicide rates. Universal healthcare, education, and welfare systems are excellent, 
    yet existential emptiness and isolation persist. Perfect institutions can't replace meaning and community.`,
    keyIssues: [
      'Perfect institutions yet rising mental health crisis',
      'Low material inequality but high existential strain',
      'Individual freedom without community belonging',
      'Dark winters and seasonal affective disorder',
      'Work-life balance excellent yet dissatisfaction remains',
      'Highest suicide rates among wealthy nations'
    ],
    countries: 'Sweden, Norway, Denmark, Finland, Austria, Germany, Belgium, France'
  },
  'Developmental Strain': {
    emoji: '🟠',
    color: '#ff7f0e',
    description: `Rapid economic growth outpacing institutional and social adaptation. Traditional family structures have collapsed before welfare systems matured. 
    Rising inequality and work intensity create demographic crisis (fertility collapse) and mental health deterioration.`,
    keyIssues: [
      'Explosive GDP growth (8-12% annually)',
      'Rapid rising inequality alongside growth',
      'Demographic collapse: fertility <1.0',
      'Extreme work hours (2000+ annually)',
      'Family structure breakdown during transition',
      'Rising suicide rates despite material progress'
    ],
    countries: 'China, Japan, South Korea, Vietnam, Poland, Chile, Brazil, Thailand'
  },
  'Ideal': {
    emoji: '🟣',
    color: '#9467bd',
    description: `The rare combination of high institutional support AND strong social cohesion. These countries balanced material growth with community preservation and institutional investment. 
    They prove that sustainable flourishing requires all three elements.`,
    keyIssues: [
      'Managed GDP growth (3-4% sustainably)',
      'Strong institutions WITH community bonds',
      'Lower inequality and wealth concentration',
      'Lowest suicide rates globally',
      'Work-life balance AND economic productivity',
      'Environmental stewardship alongside growth'
    ],
    countries: 'Costa Rica, New Zealand, Singapore, Iceland, Luxembourg, Cyprus, Malta'
  }
}

export default function GroupAnalysis() {
  const { groupName } = useParams()
  const decodedGroupName = decodeURIComponent(groupName)
  const { groupData, loading, error } = useGroupData(decodedGroupName)
  const description = GROUP_DESCRIPTIONS[decodedGroupName]

  if (loading) return <div className="text-center py-12">Loading group data...</div>
  if (error) return <div className="text-center py-12 text-red-600">Error: {error}</div>
  if (!groupData) return <div className="text-center py-12">Group not found</div>

  return (
    <div className="space-y-8">
      {/* Header */}
      <section>
        <div className="flex items-center gap-4 mb-4">
          <span className="text-5xl">{description.emoji}</span>
          <div>
            <h1 className="text-4xl font-bold text-slate-900">{decodedGroupName}</h1>
            <p className="text-slate-600">{groupData.num_countries} countries</p>
          </div>
        </div>
        <p className="text-lg text-slate-700">
          {description.description}
        </p>
      </section>

      {/* Quick Stats */}
      <section>
        <h2 className="text-2xl font-bold text-slate-900 mb-6">Key Metrics</h2>
        <div className="stat-grid">
          {groupData.statistics && Object.entries(groupData.statistics).map(([key, values]) => (
            <div key={key} className="card">
              <div className="metric-label capitalize">{key.replace(/_/g, ' ')}</div>
              <div className="metric-value">{values.mean?.toFixed(2) || 'N/A'}</div>
              <div className="text-xs text-slate-500 mt-2">
                σ: {values.std?.toFixed(2)}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Trends */}
      <section>
        <h2 className="text-2xl font-bold text-slate-900 mb-6">Trends Over Time</h2>
        <div className="grid lg:grid-cols-2 gap-6">
          {groupData.trends && Object.entries(groupData.trends).map(([key, data]) => (
            <TrendChart
              key={key}
              data={data}
              title={key.replace(/_/g, ' ')}
              color={description.color}
            />
          ))}
        </div>
      </section>

      {/* Key Issues */}
      <section className="bg-slate-50 rounded-xl p-8">
        <h2 className="text-2xl font-bold text-slate-900 mb-6">Key Issues & Characteristics</h2>
        <ul className="space-y-3">
          {description.keyIssues.map((issue) => (
            <li key={issue} className="flex gap-3 text-slate-700">
              <span className="text-xl">•</span>
              <span>{issue}</span>
            </li>
          ))}
        </ul>
      </section>

      {/* Countries List */}
      <section>
        <h2 className="text-2xl font-bold text-slate-900 mb-4">Countries in This Group</h2>
        <div className="card">
          <p className="text-slate-700 mb-4">
            {description.countries}
          </p>
          {groupData.countries && (
            <div className="flex flex-wrap gap-2">
              {groupData.countries.map((country) => (
                <span
                  key={country}
                  className="px-3 py-1 bg-slate-200 text-slate-800 rounded-full text-sm"
                >
                  {country}
                </span>
              ))}
            </div>
          )}
        </div>
      </section>

      {/* Policy Implications */}
      <section className="bg-primary-50 rounded-xl p-8">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">💡 Policy Implications</h2>
        <p className="text-slate-700 mb-4">
          {decodedGroupName === 'High Cost Capitalism' && (
            `These nations need to invest in institutional support (universal healthcare, affordable housing, education funding) 
            while working to rebuild community structures and reduce inequality. The Nordic model demonstrates this is possible.`
          )}
          {decodedGroupName === 'Traditional Societies' && (
            `While community bonds are valuable, these nations need institutional investments in healthcare, education, and 
            governance to improve material living standards. The goal should be combining institutional support WITH preserved community cohesion.`
          )}
          {decodedGroupName === 'Nordic Paradox' && (
            `These societies have solved material problems but face existential ones. Strengthening community institutions 
            (local organizations, cultural participation) alongside institutional support may help address the isolation paradox.`
          )}
          {decodedGroupName === 'Developmental Strain' && (
            `There's a critical 10-year window to choose between High Cost Capitalism or Ideal development. Investing in 
            institutional support NOW while growth is still high can prevent family collapse. Slow growth slightly to let institutions catch up.`
          )}
          {decodedGroupName === 'Ideal' && (
            `These nations have found the winning formula. The challenge is to maintain it as they age and face new pressures. 
            Other countries should study their specific policy combinations: early institutional investment, managed growth, community preservation.`
          )}
        </p>
      </section>
    </div>
  )
}
