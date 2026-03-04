import { motion } from 'framer-motion'
import {
  PieChart, Pie, Cell, ResponsiveContainer, Tooltip,
  BarChart, Bar, XAxis, YAxis, CartesianGrid
} from 'recharts'
import { useCustomerSegments, useChurnData, useAffinity, useRecommendations } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import { colors } from '../../lib/colors'
import { formatCurrency, formatNumber } from '../../lib/formatters'
import { Users, AlertTriangle, Zap, ArrowRight } from 'lucide-react'

const segmentColors = [colors.green, colors.amber, colors.cyan, colors.coral]

export default function CustomerIntelligence() {
  const { data: segments, isLoading: segLoading } = useCustomerSegments()
  const { data: churnData } = useChurnData()
  const { data: affinity } = useAffinity()
  const { data: recommendations } = useRecommendations()

  const pieData = (segments || []).map((s: Record<string, unknown>, i: number) => ({
    name: s.segment,
    value: s.customer_count as number,
    color: segmentColors[i % segmentColors.length],
  }))

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-3 gap-6">
        {/* Segment Distribution */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
          <h3 className="heading text-base mb-4 flex items-center gap-2">
            <Users size={18} className="text-amber" /> Segment Distribution
          </h3>
          {segLoading ? (
            <div className="h-48 animate-pulse bg-s2 rounded-lg" />
          ) : (
            <>
              <ResponsiveContainer width="100%" height={200}>
                <PieChart>
                  <Pie
                    data={pieData}
                    cx="50%"
                    cy="50%"
                    innerRadius={55}
                    outerRadius={80}
                    dataKey="value"
                    strokeWidth={0}
                  >
                    {pieData.map((entry: { color: string }, i: number) => (
                      <Cell key={i} fill={entry.color} />
                    ))}
                  </Pie>
                  <Tooltip
                    contentStyle={{ background: colors.s2, border: `1px solid ${colors.border}`, borderRadius: 8 }}
                    formatter={(value: number) => [formatNumber(value), 'Customers']}
                  />
                </PieChart>
              </ResponsiveContainer>
              <div className="space-y-2 mt-4">
                {(segments || []).map((s: Record<string, unknown>, i: number) => (
                  <div key={s.segment as string} className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <div className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: segmentColors[i] }} />
                      <span className="text-sm">{s.segment as string}</span>
                    </div>
                    <span className="font-azeret text-xs text-muted-2">
                      {formatNumber(s.customer_count as number)} ({String(s.pct_of_total)}%)
                    </span>
                  </div>
                ))}
              </div>
            </>
          )}
        </motion.div>

        {/* Churn Risk Panel */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
          <h3 className="heading text-base mb-4 flex items-center gap-2">
            <AlertTriangle size={18} className="text-coral" /> Churn Risk
          </h3>
          {churnData && (
            <>
              <div className="text-center mb-4 p-4 bg-coral/10 rounded-xl">
                <p className="font-azeret text-3xl text-coral">{formatNumber(churnData.total_at_risk)}</p>
                <p className="text-xs text-muted-2 mt-1">Customers at risk</p>
              </div>
              <div className="space-y-3">
                {churnData.distribution.map((d: Record<string, unknown>) => (
                  <div key={d.segment as string} className="flex items-center justify-between p-2 bg-s2 rounded-lg">
                    <div>
                      <span className="text-sm">{d.segment as string}</span>
                      <span className={`ml-2 text-[10px] px-1.5 py-0.5 rounded-full ${
                        d.risk_tier === 'High' ? 'bg-coral/20 text-coral' :
                        d.risk_tier === 'Medium' ? 'bg-amber/20 text-amber' :
                        'bg-green/20 text-green'
                      }`}>
                        {d.risk_tier as string}
                      </span>
                    </div>
                    <span className="font-azeret text-xs">{(d.avg_churn_probability as number * 100).toFixed(0)}%</span>
                  </div>
                ))}
              </div>

              {/* Feature Importance */}
              <h4 className="text-xs text-muted-2 mt-4 mb-2">Feature Importance</h4>
              <div className="space-y-1">
                {churnData.feature_importance.slice(0, 5).map((f: { feature: string; importance: number }) => (
                  <div key={f.feature} className="flex items-center gap-2">
                    <span className="text-[10px] text-muted-2 w-24 truncate">{f.feature}</span>
                    <div className="flex-1 h-1.5 bg-s3 rounded-full">
                      <div className="h-full bg-amber rounded-full" style={{ width: `${f.importance * 400}%` }} />
                    </div>
                    <span className="font-azeret text-[10px] w-8">{(f.importance * 100).toFixed(0)}%</span>
                  </div>
                ))}
              </div>
            </>
          )}
        </motion.div>

        {/* Category Affinity */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.2 }} className="card">
          <h3 className="heading text-base mb-4 flex items-center gap-2">
            <Zap size={18} className="text-cyan" /> Category Affinity
          </h3>
          {affinity && (
            <div className="overflow-x-auto">
              <table className="w-full text-xs">
                <thead>
                  <tr className="text-muted-2">
                    <th className="text-left py-2">Segment</th>
                    <th className="text-left py-2">Category</th>
                    <th className="text-right py-2">Wallet %</th>
                  </tr>
                </thead>
                <tbody>
                  {affinity.map((a: Record<string, unknown>, i: number) => (
                    <tr key={i} className="border-t border-border">
                      <td className="py-2 text-muted-2">{a.segment as string}</td>
                      <td className="py-2">{a.category as string}</td>
                      <td className="py-2 text-right font-azeret">{(a.share_of_wallet as number).toFixed(1)}%</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </motion.div>
      </div>

      {/* Re-engagement Recommendations */}
      {recommendations && (
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.3 }} className="card">
          <h3 className="heading text-base mb-4">Re-engagement Recommendations</h3>
          <div className="grid grid-cols-2 gap-4">
            {recommendations.map((r: Record<string, string>) => (
              <div key={r.segment} className="bg-s2 rounded-xl p-4">
                <div className="flex items-center justify-between mb-2">
                  <span className="font-syne font-semibold text-amber">{r.segment}</span>
                  <span className="text-[10px] text-muted-2 bg-s3 px-2 py-0.5 rounded-full">{r.recommended_timing}</span>
                </div>
                <p className="text-sm text-muted-2 leading-relaxed">{r.recommended_action}</p>
                <div className="flex items-center gap-1 mt-2 text-xs text-cyan">
                  <ArrowRight size={12} />
                  <span>Top affinity: {r.top_affinity_category}</span>
                </div>
              </div>
            ))}
          </div>
        </motion.div>
      )}
    </div>
  )
}
