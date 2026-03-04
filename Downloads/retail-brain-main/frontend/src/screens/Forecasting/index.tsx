import { useState } from 'react'
import { motion } from 'framer-motion'
import {
  LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer,
  CartesianGrid, Area, AreaChart
} from 'recharts'
import { useWeeklyForecast, useForecastAccuracy, useForecastSignals } from '../../api/queries'
import { CardSkeleton, ChartSkeleton } from '../../components/shared/Skeleton'
import { colors, categoryColors } from '../../lib/colors'
import { Cloud, Tag, Calendar, Sun } from 'lucide-react'
import { CATEGORIES } from '../../lib/constants'

const signalIcons: Record<string, React.ReactNode> = {
  weather: <Cloud size={16} />,
  promotion: <Tag size={16} />,
  holiday: <Calendar size={16} />,
  weekend: <Sun size={16} />,
}

export default function Forecasting() {
  const [selectedCat, setSelectedCat] = useState<string>('All')
  const { data: forecasts, isLoading } = useWeeklyForecast()
  const { data: accuracy } = useForecastAccuracy()
  const { data: signals } = useForecastSignals()

  const categories = ['All', ...CATEGORIES]

  // Build chart data for selected category
  const chartData = (() => {
    if (!forecasts) return []
    if (selectedCat === 'All') {
      // Aggregate all categories by date
      const dateMap: Record<string, number> = {}
      for (const cat of forecasts) {
        for (const f of cat.forecasts) {
          dateMap[f.date] = (dateMap[f.date] || 0) + f.predicted_revenue
        }
      }
      return Object.entries(dateMap).map(([date, revenue]) => ({
        date, revenue: Math.round(revenue),
        lower: Math.round(revenue * 0.85),
        upper: Math.round(revenue * 1.15),
      }))
    }
    const cat = forecasts.find((c: { category: string }) => c.category === selectedCat)
    return (cat?.forecasts || []).map((f: { date: string; predicted_revenue: number }) => ({
      date: f.date,
      revenue: Math.round(f.predicted_revenue),
      lower: Math.round(f.predicted_revenue * 0.85),
      upper: Math.round(f.predicted_revenue * 1.15),
    }))
  })()

  return (
    <div className="space-y-6">
      {/* Category Tabs */}
      <div className="flex gap-2">
        {categories.map((cat) => (
          <button
            key={cat}
            onClick={() => setSelectedCat(cat)}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
              selectedCat === cat
                ? 'bg-amber/15 text-amber border border-amber/30'
                : 'bg-s1 text-muted-2 border border-border hover:text-text-primary'
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-3 gap-6">
        {/* Main Forecast Chart */}
        <div className="col-span-2">
          {isLoading ? (
            <ChartSkeleton />
          ) : (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
              <h3 className="heading text-base mb-4">
                {selectedCat === 'All' ? 'Total' : selectedCat} Revenue Forecast
              </h3>
              <ResponsiveContainer width="100%" height={320}>
                <AreaChart data={chartData}>
                  <defs>
                    <linearGradient id="forecastGrad" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="0%" stopColor={colors.amber} stopOpacity={0.3} />
                      <stop offset="100%" stopColor={colors.amber} stopOpacity={0} />
                    </linearGradient>
                  </defs>
                  <CartesianGrid strokeDasharray="3 3" stroke={colors.border} />
                  <XAxis dataKey="date" tick={{ fill: colors.muted, fontSize: 10 }} tickFormatter={(v: string) => v.slice(5)} />
                  <YAxis tick={{ fill: colors.muted, fontSize: 10 }} tickFormatter={(v: number) => `${(v / 1000).toFixed(0)}K`} />
                  <Tooltip
                    contentStyle={{ background: colors.s2, border: `1px solid ${colors.border}`, borderRadius: 8 }}
                    formatter={(value: number) => [`₹${value.toLocaleString()}`, '']}
                  />
                  <Area type="monotone" dataKey="upper" stroke="none" fill={`${colors.amber}15`} />
                  <Area type="monotone" dataKey="lower" stroke="none" fill={colors.bg} />
                  <Line type="monotone" dataKey="revenue" stroke={colors.amber} strokeWidth={2} dot={false} />
                </AreaChart>
              </ResponsiveContainer>
            </motion.div>
          )}
        </div>

        {/* Signals Panel */}
        <div className="space-y-4">
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
            <h3 className="heading text-sm mb-3">Forecast Signals</h3>
            <div className="space-y-3">
              {(signals || []).map((sig: Record<string, string>, i: number) => (
                <div key={i} className="flex items-start gap-3 p-3 bg-s2 rounded-xl">
                  <div className="text-amber mt-0.5">{signalIcons[sig.type]}</div>
                  <div>
                    <p className="text-sm font-medium">{sig.label}</p>
                    <p className="text-xs text-cyan font-azeret mt-1">{sig.impact}</p>
                    <p className="text-xs text-muted-2 mt-1">{sig.detail}</p>
                  </div>
                </div>
              ))}
            </div>
          </motion.div>

          {/* Accuracy Table */}
          {accuracy && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
              <h3 className="heading text-sm mb-3">Model Accuracy (MAPE)</h3>
              <div className="space-y-2">
                {accuracy.map((a: { category: string; mape: number }) => (
                  <div key={a.category} className="flex justify-between items-center">
                    <span className="text-sm text-muted-2">{a.category}</span>
                    <div className="flex items-center gap-2">
                      <div className="w-20 h-1.5 bg-s3 rounded-full overflow-hidden">
                        <div
                          className="h-full rounded-full"
                          style={{
                            width: `${Math.max(0, 100 - a.mape * 3)}%`,
                            backgroundColor: a.mape < 13 ? colors.green : a.mape < 17 ? colors.amber : colors.coral,
                          }}
                        />
                      </div>
                      <span className="font-azeret text-xs w-12 text-right">{a.mape}%</span>
                    </div>
                  </div>
                ))}
              </div>
            </motion.div>
          )}
        </div>
      </div>
    </div>
  )
}
