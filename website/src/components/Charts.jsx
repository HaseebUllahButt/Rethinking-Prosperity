import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'

export function TrendChart({ data, title, dataKey, color = '#0284c7' }) {
  if (!data || Object.keys(data).length === 0) {
    return <div className="text-slate-500 text-center py-8">No data available</div>
  }

  const chartData = Object.entries(data).map(([year, value]) => ({
    year: parseInt(year),
    value: parseFloat(value)
  })).sort((a, b) => a.year - b.year)

  return (
    <div className="card">
      <h3 className="text-lg font-semibold mb-4">{title}</h3>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="year" />
          <YAxis />
          <Tooltip />
          <Line 
            type="monotone" 
            dataKey="value" 
            stroke={color} 
            dot={false}
            strokeWidth={2}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}

export function BarChart({ data, title }) {
  if (!data || Object.keys(data).length === 0) {
    return <div className="text-slate-500 text-center py-8">No data available</div>
  }

  const chartData = Object.entries(data).map(([label, value]) => ({
    label,
    value: parseFloat(value)
  }))

  return (
    <div className="card">
      <h3 className="text-lg font-semibold mb-4">{title}</h3>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="label" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="value" fill="#0284c7" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
