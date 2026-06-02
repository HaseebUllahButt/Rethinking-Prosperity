import { Link } from 'react-router-dom'

export default function KeyInsights() {
  return (
    <div className="space-y-8">
      <section>
        <h1 className="text-4xl font-bold text-slate-900 mb-4">Key Insights</h1>
        <p className="text-lg text-slate-600">
          What the data reveals about prosperity, wellbeing, and the choices countries have made
        </p>
      </section>

      {/* Insight 1 */}
      <section className="card border-l-4 border-primary-600">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">1. GDP Growth Doesn't Buy Happiness</h2>
        <p className="text-slate-700 mb-4">
          Despite tripling in real terms since 1950, global GDP per capita has not produced proportional 
          improvements in mental health, life satisfaction, or social cohesion. In fact, the wealthiest nations 
          often show WORSE mental health outcomes than middle-income countries with stronger community structures.
        </p>
        <p className="text-slate-700">
          <strong>The Easterlin Paradox is real:</strong> After basic needs are met, additional income produces 
          minimal happiness gains. But the poorest countries still benefit enormously from development.
        </p>
      </section>

      {/* Insight 2 */}
      <section className="card border-l-4 border-red-600">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">2. High Cost Capitalism is a Trap</h2>
        <p className="text-slate-700 mb-4">
          Countries that pursued market-driven development without institutional support (USA, UK, Australia) 
          ended up with:
        </p>
        <ul className="list-disc list-inside space-y-2 text-slate-700 mb-4">
          <li>Unaffordable housing (price-to-income ratios doubled in 50 years)</li>
          <li>Healthcare costs as leading cause of bankruptcy</li>
          <li>Elevated suicide rates despite the highest material wealth</li>
          <li>Atomized families and communities</li>
          <li>Rising inequality despite absolute poverty reduction</li>
        </ul>
        <p className="text-slate-700">
          <strong>The problem:</strong> Market mechanisms are efficient but not equitable. They work for those with capital, 
          but leave others in debt servitude chasing consumption.
        </p>
      </section>

      {/* Insight 3 */}
      <section className="card border-l-4 border-green-600">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">3. Traditional Communities Have Something We Lost</h2>
        <p className="text-slate-700 mb-4">
          The poorest countries (India, Nigeria, Bangladesh) show LOWER suicide rates than the richest (USA, Japan, South Korea) 
          despite enormous material deprivation. Why?
        </p>
        <p className="text-slate-700 mb-4">
          <strong>Social cohesion and meaning.</strong> Strong family networks, community obligations, and religious/cultural structures 
          provide psychological support that no amount of wealth can buy.
        </p>
        <p className="text-slate-700">
          <strong>The challenge:</strong> As these countries modernize, they risk losing community before institutions mature to replace it.
        </p>
      </section>

      {/* Insight 4 */}
      <section className="card border-l-4 border-blue-600">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">4. The Nordic Paradox: Perfect Institutions, Yet Rising Suicide</h2>
        <p className="text-slate-700 mb-4">
          Sweden, Denmark, and Norway have solved virtually every material problem: universal healthcare, affordable housing, 
          excellent education, low corruption, strong safety nets, and impressive work-life balance.
        </p>
        <p className="text-slate-700 mb-4">
          Yet they have among the HIGHEST suicide rates in the world (especially in winter months).
        </p>
        <p className="text-slate-700">
          <strong>The insight:</strong> Institutions can eliminate material suffering, but they can't create meaning. 
          Something has been lost in the transition from traditional communities to bureaucratic welfare states: purpose, belonging, 
          and the feeling of being needed.
        </p>
      </section>

      {/* Insight 5 */}
      <section className="card border-l-4 border-orange-600">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">5. Developmental Strain: The Critical Window</h2>
        <p className="text-slate-700 mb-4">
          China, South Korea, Japan, and Vietnam are experiencing explosive economic growth (8-12% annually) but also:
        </p>
        <ul className="list-disc list-inside space-y-2 text-slate-700 mb-4">
          <li>Fertility rates below 1.0 (demographic collapse)</li>
          <li>The longest work hours globally (2000+ annually)</li>
          <li>Rising inequality despite growth</li>
          <li>Family breakdown without institutional replacement</li>
          <li>Rising suicide rates despite economic progress</li>
        </ul>
        <p className="text-slate-700">
          <strong>The critical moment:</strong> These countries have maybe 10 years to choose: follow High Cost Capitalism 
          (the trap) or pivot toward Ideal development (balance). Once inequality solidifies and family structures fully erode, 
          it becomes much harder to change course.
        </p>
      </section>

      {/* Insight 6 */}
      <section className="card border-l-4 border-purple-600">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">6. The Ideal Model Exists (But It's Rare)</h2>
        <p className="text-slate-700 mb-4">
          A small number of countries (Costa Rica, New Zealand, Singapore) have achieved what seemed impossible: 
          strong economic growth PLUS strong institutions PLUS preserved community cohesion.
        </p>
        <p className="text-slate-700 mb-4">
          Their success factors:
        </p>
        <ul className="list-disc list-inside space-y-2 text-slate-700 mb-4">
          <li>Early investment in education and healthcare (before rapid growth)</li>
          <li>Managed growth rates (3-4% sustainably, not 10% explosively)</li>
          <li>Progressive taxation and wealth redistribution</li>
          <li>Community institutions and cultural preservation</li>
          <li>Environmental stewardship (not extractive growth)</li>
          <li>Work-life balance policies from the start</li>
        </ul>
        <p className="text-slate-700">
          <strong>The lesson:</strong> The Ideal model is achievable—but requires deliberate policy choices from the start. 
          Once you're locked into High Cost Capitalism, pivoting back is extremely difficult.
        </p>
      </section>

      {/* Insight 7 */}
      <section className="card border-l-4 border-slate-600">
        <h2 className="text-2xl font-bold text-slate-900 mb-4">7. The Formula: GDP + Institutions + Community</h2>
        <p className="text-slate-700 mb-4">
          Across all 288 countries, wellbeing (measured by life expectancy, mental health, subjective satisfaction) 
          depends on ALL THREE factors:
        </p>
        <div className="grid md:grid-cols-3 gap-4 my-6">
          <div className="bg-primary-50 p-4 rounded-lg">
            <h3 className="font-bold text-primary-900 mb-2">Economic Prosperity</h3>
            <p className="text-sm text-slate-700">
              GDP above subsistence level is important. Absolute poverty is terrible. But returns diminish rapidly.
            </p>
          </div>
          <div className="bg-blue-50 p-4 rounded-lg">
            <h3 className="font-bold text-blue-900 mb-2">Institutions</h3>
            <p className="text-sm text-slate-700">
              Healthcare, education, governance, safety nets. These prevent material catastrophe and enable opportunity.
            </p>
          </div>
          <div className="bg-green-50 p-4 rounded-lg">
            <h3 className="font-bold text-green-900 mb-2">Community</h3>
            <p className="text-sm text-slate-700">
              Belonging, purpose, mutual support. These are irreplaceable by any amount of wealth or bureaucracy.
            </p>
          </div>
        </div>
        <p className="text-slate-700">
          <strong>None of these alone is sufficient.</strong> The Ideal countries balanced all three. 
          High Cost Capitalism maximizes prosperity while losing community. Traditional societies have community but lack institutions. 
          Nordic countries have prosperity + institutions but lost community. The pattern is clear.
        </p>
      </section>

      {/* Call to Action */}
      <section className="bg-slate-900 text-white rounded-xl p-8">
        <h2 className="text-2xl font-bold mb-4">What Should We Do?</h2>
        <div className="space-y-4 mb-6">
          <p>
            <strong>For High Cost Capitalism countries:</strong> Invest heavily in universal healthcare, affordable housing, 
            and education. Work to reduce inequality. Rebuild community institutions. Study the Nordic model.
          </p>
          <p>
            <strong>For Traditional Societies:</strong> Invest in institutions while preserving community. Don't follow High Cost Capitalism. 
            Use your community strength as an advantage while building institutions.
          </p>
          <p>
            <strong>For Nordic countries:</strong> Strengthen local community institutions and cultural participation. 
            The welfare state is amazing, but it can't replace meaning. Reconnect institutions with purpose and belonging.
          </p>
          <p>
            <strong>For Developmental Strain countries:</strong> Slow growth slightly. Invest in institutions NOW while momentum is high. 
            Protect family structures. Choose the Ideal path, not the High Cost trap.
          </p>
        </div>
        <div className="flex gap-4">
          <Link to="/global" className="btn btn-primary">
            Explore Data
          </Link>
          <Link to="/groups" className="btn btn-secondary">
            Compare Groups
          </Link>
        </div>
      </section>
    </div>
  )
}
