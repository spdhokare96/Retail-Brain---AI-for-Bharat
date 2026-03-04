import { motion } from 'framer-motion'
import { useStoreSentiment, useSentimentTimeline, useSentimentAlerts, useSentimentCorrelations } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import StatCard from '../../components/shared/StatCard'
import { MessageCircle, TrendingDown, AlertTriangle, BarChart3, Star } from 'lucide-react'
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, BarChart, Bar, Cell } from 'recharts'

const sentimentColor = (score: number) => {
  if (score >= 75) return '#00E5A0'
  if (score >= 50) return '#F5A623'
  return '#FF5F5F'
}

export default function SentimentIntel() {
  const { data: stores, isLoading } = useStoreSentiment()
  const { data: timeline } = useSentimentTimeline()
  const { data: alerts } = useSentimentAlerts()
  const { data: correlations } = useSentimentCorrelations()

  const avgSentiment = stores?.length
    ? Math.round((stores as Array<Record<string, number>>).reduce((a: number, s: Record<string, number>) => a + (s.sentiment_score || 0), 0) / stores.length)
    : 0

  const decliningStores = (stores || []).filter((s: Record<string, unknown>) => (s.trend as string) === 'declining').length

  return (
    <div className="space-y-6">
      <div>
        <h1 className="heading text-xl flex items-center gap-2">
          <MessageCircle size={22} className="text-purple" /> Sentiment & Social Intelligence
        </h1>
        <p className="text-xs text-muted-2 mt-1">Real-time social signals correlated with business performance</p>
      </div>

      {/* KPIs */}
      <div className="grid grid-cols-4 gap-4">
        <StatCard label="Avg Sentiment" value={`${avgSentiment}/100`} icon={<Star size={18} />} color="purple" />
        <StatCard label="Declining Stores" value={`${decliningStores}`} icon={<TrendingDown size={18} />} color="coral" />
        <StatCard label="Active Alerts" value={`${(alerts || []).length}`} icon={<AlertTriangle size={18} />} color="amber" />
        <StatCard label="Correlations Found" value={`${(correlations || []).length}`} icon={<BarChart3 size={18} />} color="cyan" />
      </div>

      <div className="grid grid-cols-3 gap-6">
        {/* Timeline Chart */}
        <div className="col-span-2">
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
            <h3 className="heading text-base mb-4">Sentiment Timeline (30 Days)</h3>
            {isLoading ? <ChartSkeleton /> : (
              <ResponsiveContainer width="100%" height={280}>
                <AreaChart data={timeline || []}>
                  <defs>
                    <linearGradient id="sentGrad" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#9B6FFF" stopOpacity={0.3} />
                      <stop offset="95%" stopColor="#9B6FFF" stopOpacity={0} />
                    </linearGradient>
                  </defs>
                  <XAxis dataKey="date" tick={{ fill: '#5A607A', fontSize: 10 }} tickLine={false} />
                  <YAxis domain={[0, 100]} tick={{ fill: '#5A607A', fontSize: 10 }} tickLine={false} />
                  <Tooltip contentStyle={{ background: '#0F1117', border: '1px solid #1E2030', borderRadius: 10, fontSize: 11 }} />
                  <Area type="monotone" dataKey="sentiment" stroke="#9B6FFF" fill="url(#sentGrad)" strokeWidth={2} />
                  <Area type="monotone" dataKey="sales_index" stroke="#00D4FF" fill="none" strokeWidth={1.5} strokeDasharray="4 2" />
                </AreaChart>
              </ResponsiveContainer>
            )}
            <div className="flex items-center gap-4 mt-2 text-[10px] text-muted-2">
              <span className="flex items-center gap-1"><span className="w-3 h-0.5 bg-purple inline-block" /> Sentiment</span>
              <span className="flex items-center gap-1"><span className="w-3 h-0.5 bg-cyan inline-block" style={{ borderTop: '1px dashed' }} /> Sales Index</span>
            </div>
          </motion.div>
        </div>

        {/* Alerts */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
          <h3 className="heading text-sm mb-4 flex items-center gap-2">
            <AlertTriangle size={16} className="text-coral" /> Sentiment Alerts
          </h3>
          <div className="space-y-3">
            {(alerts || []).slice(0, 5).map((alert: Record<string, unknown>, i: number) => (
              <div key={i} className="bg-s2 rounded-xl p-3">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-xs font-semibold text-text-primary">{String(alert.store)}</span>
                  <span className={`text-[10px] px-2 py-0.5 rounded-full font-azeret ${(alert.severity as string) === 'high' ? 'bg-coral/15 text-coral' : 'bg-amber/15 text-amber'}`}>
                    {String(alert.severity)}
                  </span>
                </div>
                <p className="text-[10px] text-muted-2">{String(alert.message)}</p>
                <p className="text-[9px] text-muted font-azeret mt-1">{String(alert.source)} — {String(alert.time_ago)}</p>
              </div>
            ))}
          </div>
        </motion.div>
      </div>

      {/* Store Sentiment Bars */}
      <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="card">
        <h3 className="heading text-base mb-4">Store Sentiment Scores</h3>
        <ResponsiveContainer width="100%" height={250}>
          <BarChart data={(stores || []).slice(0, 15)}>
            <XAxis dataKey="store_name" tick={{ fill: '#5A607A', fontSize: 9 }} tickLine={false} angle={-30} textAnchor="end" height={60} />
            <YAxis domain={[0, 100]} tick={{ fill: '#5A607A', fontSize: 10 }} tickLine={false} />
            <Tooltip contentStyle={{ background: '#0F1117', border: '1px solid #1E2030', borderRadius: 10, fontSize: 11 }} />
            <Bar dataKey="sentiment_score" radius={[4, 4, 0, 0]}>
              {(stores || []).slice(0, 15).map((_: unknown, i: number) => (
                <Cell key={i} fill={sentimentColor(((stores || []) as Array<Record<string, number>>)[i]?.sentiment_score || 0)} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </motion.div>

      {/* Correlations */}
      {correlations && (correlations as unknown[]).length > 0 && (
        <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="card">
          <h3 className="heading text-base mb-4">Sentiment → Sales Correlations</h3>
          <div className="grid grid-cols-2 gap-3">
            {(correlations as Array<Record<string, unknown>>).map((c, i) => (
              <div key={i} className="bg-s2 rounded-xl p-4 border border-border/30">
                <div className="flex items-center gap-2 mb-2">
                  <TrendingDown size={14} className="text-coral" />
                  <span className="text-xs font-semibold">{String(c.store)}</span>
                </div>
                <p className="text-[10px] text-muted-2">{String(c.insight)}</p>
                <div className="flex items-center gap-3 mt-2 text-[10px] font-azeret">
                  <span className="text-coral">Sentiment ↓{String(c.sentiment_drop)}%</span>
                  <span className="text-muted">→</span>
                  <span className="text-amber">Sales ↓{String(c.sales_drop)}% ({String(c.lag_hours)}h later)</span>
                </div>
              </div>
            ))}
          </div>
        </motion.div>
      )}
    </div>
  )
}
