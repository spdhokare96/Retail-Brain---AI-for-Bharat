import { motion } from 'framer-motion'
import {
  LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer,
  CartesianGrid, ScatterChart, Scatter, ZAxis
} from 'recharts'
import {
  useElasticity, useDiscountSensitivity, usePricingTiming,
  useCannibalization, useRLRecommendations, useRLStatus
} from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import { colors, categoryColors } from '../../lib/colors'
import { Bot, Activity, TrendingDown, TrendingUp } from 'lucide-react'

export default function PricingOptimization() {
  const { data: elasticity, isLoading: elastLoading } = useElasticity()
  const { data: sensitivity } = useDiscountSensitivity()
  const { data: timing } = usePricingTiming()
  const { data: cannibalization } = useCannibalization()
  const { data: rlRecs } = useRLRecommendations()
  const { data: rlStatus } = useRLStatus()

  // Group sensitivity by category for chart
  const categories = Array.from(new Set((sensitivity || []).map((s: { category: string }) => s.category))) as string[]

  return (
    <div className="space-y-6">
      {/* RL Agent Status Bar */}
      {rlStatus && (
        <motion.div
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          className="card flex items-center justify-between glow-cyan"
        >
          <div className="flex items-center gap-3">
            <div className="p-2 bg-cyan/15 rounded-lg">
              <Bot size={20} className="text-cyan" />
            </div>
            <div>
              <p className="text-sm font-semibold">RL Pricing Agent</p>
              <p className="text-xs text-muted-2">Q-Learning with epsilon-greedy exploration</p>
            </div>
          </div>
          <div className="flex items-center gap-6">
            <div className="text-center">
              <p className="font-azeret text-lg text-cyan">{rlStatus.episodes.toLocaleString()}</p>
              <p className="text-[10px] text-muted-2">Episodes</p>
            </div>
            <div className="text-center">
              <p className="font-azeret text-lg text-amber">{rlStatus.epsilon}</p>
              <p className="text-[10px] text-muted-2">Epsilon</p>
            </div>
            <div className="text-center">
              <p className="font-azeret text-lg text-green">{rlStatus.avg_reward}</p>
              <p className="text-[10px] text-muted-2">Avg Reward</p>
            </div>
            <div className="flex items-center gap-1.5 px-3 py-1.5 bg-green/10 rounded-full">
              <Activity size={12} className="text-green" />
              <span className="text-xs font-azeret text-green">{rlStatus.status}</span>
            </div>
          </div>
        </motion.div>
      )}

      <div className="grid grid-cols-2 gap-6">
        {/* Elasticity Table */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
          <h3 className="heading text-base mb-4">Price Elasticity</h3>
          {elastLoading ? (
            <div className="space-y-2">{Array.from({ length: 5 }).map((_, i) => <div key={i} className="h-8 bg-s2 rounded animate-pulse" />)}</div>
          ) : (
            <div className="max-h-[300px] overflow-y-auto">
              <table className="w-full text-xs">
                <thead className="sticky top-0 bg-s1">
                  <tr className="text-muted-2 border-b border-border">
                    <th className="text-left py-2 px-2">ID</th>
                    <th className="text-left py-2">Category</th>
                    <th className="text-right py-2">Price</th>
                    <th className="text-right py-2">Margin</th>
                    <th className="text-right py-2">Elasticity</th>
                    <th className="text-right py-2 px-2">Label</th>
                  </tr>
                </thead>
                <tbody>
                  {(elasticity || []).slice(0, 30).map((e: Record<string, unknown>) => (
                    <tr key={e.product_id as number} className="border-b border-border hover:bg-s2 transition-colors">
                      <td className="py-2 px-2 font-azeret">#{e.product_id as number}</td>
                      <td className="py-2">{e.category as string}</td>
                      <td className="py-2 text-right font-azeret">₹{(e.base_price as number).toFixed(0)}</td>
                      <td className="py-2 text-right font-azeret">{(e.margin_pct as number).toFixed(1)}%</td>
                      <td className="py-2 text-right font-azeret">{(e.elasticity as number).toFixed(4)}</td>
                      <td className="py-2 text-right px-2">
                        <span className={`px-1.5 py-0.5 rounded-full text-[10px] ${
                          e.sensitivity_label === 'high' ? 'bg-coral/20 text-coral' :
                          e.sensitivity_label === 'medium' ? 'bg-amber/20 text-amber' :
                          'bg-green/20 text-green'
                        }`}>
                          {e.sensitivity_label as string}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </motion.div>

        {/* Discount Response Curves */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
          <h3 className="heading text-base mb-4">Discount Response Curves</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart>
              <CartesianGrid strokeDasharray="3 3" stroke={colors.border} />
              <XAxis
                dataKey="discount_pct"
                type="number"
                tick={{ fill: colors.muted, fontSize: 10 }}
                label={{ value: 'Discount %', position: 'insideBottom', fill: colors.muted, fontSize: 10, offset: -5 }}
              />
              <YAxis tick={{ fill: colors.muted, fontSize: 10 }} />
              <Tooltip contentStyle={{ background: colors.s2, border: `1px solid ${colors.border}`, borderRadius: 8 }} />
              {categories.map((cat: string) => {
                const catData = (sensitivity || []).filter((s: { category: string }) => s.category === cat)
                return (
                  <Line
                    key={cat}
                    data={catData}
                    type="monotone"
                    dataKey="profit_index"
                    stroke={categoryColors[cat] || colors.amber}
                    strokeWidth={2}
                    dot={false}
                    name={cat}
                  />
                )
              })}
            </LineChart>
          </ResponsiveContainer>
        </motion.div>
      </div>

      {/* RL Recommendations */}
      {rlRecs && (
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }} className="card">
          <h3 className="heading text-base mb-4">RL Pricing Recommendations</h3>
          <div className="grid grid-cols-4 gap-3">
            {rlRecs.slice(0, 8).map((rec: Record<string, unknown>) => (
              <div key={rec.product_id as number} className="bg-s2 rounded-xl p-3">
                <div className="flex items-center justify-between mb-2">
                  <span className="font-azeret text-xs">#{rec.product_id as number}</span>
                  <span className={`flex items-center gap-1 text-[10px] ${
                    rec.action === 'raise_5%' ? 'text-green' :
                    rec.action === 'lower_5%' ? 'text-coral' :
                    'text-muted-2'
                  }`}>
                    {rec.action === 'raise_5%' ? <TrendingUp size={10} /> :
                     rec.action === 'lower_5%' ? <TrendingDown size={10} /> : null}
                    {rec.action as string}
                  </span>
                </div>
                <div className="flex items-baseline gap-2">
                  <span className="text-muted-2 line-through text-xs font-azeret">₹{(rec.current_price as number).toFixed(0)}</span>
                  <span className="font-azeret text-amber">₹{(rec.recommended_price as number).toFixed(0)}</span>
                </div>
                <p className="text-[10px] text-muted mt-2 line-clamp-2">{rec.reasoning as string}</p>
                <div className="mt-2 flex items-center gap-1">
                  <div className="h-1 flex-1 bg-s3 rounded-full">
                    <div className="h-full bg-cyan rounded-full" style={{ width: `${(rec.confidence as number) * 100}%` }} />
                  </div>
                  <span className="font-azeret text-[10px] text-muted-2">{((rec.confidence as number) * 100).toFixed(0)}%</span>
                </div>
              </div>
            ))}
          </div>
        </motion.div>
      )}

      {/* Cannibalization Risk */}
      {cannibalization && (
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.3 }} className="card">
          <h3 className="heading text-base mb-4">Cannibalization Risk</h3>
          <div className="grid grid-cols-4 gap-3">
            {cannibalization.map((c: Record<string, unknown>, i: number) => (
              <div key={i} className="bg-s2 rounded-lg p-3 flex items-center justify-between">
                <div>
                  <p className="text-xs">{c.subcategory as string}</p>
                  <p className="text-[10px] text-muted-2">{c.category as string}</p>
                </div>
                <span className={`px-2 py-0.5 rounded-full text-[10px] ${
                  c.risk_label === 'Halo effect' ? 'bg-green/20 text-green' :
                  c.risk_label === 'High risk' ? 'bg-coral/20 text-coral' :
                  'bg-amber/20 text-amber'
                }`}>
                  {c.risk_label as string}
                </span>
              </div>
            ))}
          </div>
        </motion.div>
      )}
    </div>
  )
}
