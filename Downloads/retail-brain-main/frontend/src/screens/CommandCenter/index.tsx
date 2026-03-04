import { motion } from 'framer-motion'
import { TrendingUp, AlertTriangle, Bot, Target } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'
import StatCard from '../../components/shared/StatCard'
import AlertItem from '../../components/shared/AlertItem'
import { CardSkeleton, ChartSkeleton } from '../../components/shared/Skeleton'
import { useDashboardKPIs, useDashboardAlerts, useSalesTrend, useModelHealth } from '../../api/queries'
import { formatCurrency } from '../../lib/formatters'
import { colors } from '../../lib/colors'

export default function CommandCenter() {
  const { data: kpis, isLoading: kpisLoading } = useDashboardKPIs()
  const { data: alerts, isLoading: alertsLoading } = useDashboardAlerts()
  const { data: salesTrend, isLoading: salesLoading } = useSalesTrend()
  const { data: modelHealth } = useModelHealth()

  return (
    <div className="space-y-6">
      {/* KPI Cards */}
      <div className="grid grid-cols-4 gap-4">
        {kpisLoading ? (
          Array.from({ length: 4 }).map((_, i) => <CardSkeleton key={i} />)
        ) : (
          <>
            <StatCard
              label="Today's Revenue"
              value={formatCurrency(kpis?.today_revenue || 0)}
              trend={`+${kpis?.revenue_trend || 0}% vs last week`}
              trendUp
              icon={<TrendingUp size={18} />}
              color="amber"
            />
            <StatCard
              label="Churn Risk Count"
              value={`${(kpis?.churn_risk_count || 0).toLocaleString()}`}
              trend="142 high-value at risk"
              trendUp={false}
              icon={<AlertTriangle size={18} />}
              color="coral"
            />
            <StatCard
              label="RL Agent Savings"
              value={formatCurrency(kpis?.rl_agent_savings || 0)}
              trend="18 opportunities found"
              trendUp
              icon={<Bot size={18} />}
              color="cyan"
            />
            <StatCard
              label="Forecast Accuracy"
              value={`${kpis?.forecast_accuracy || 0}%`}
              trend="NBEATSx MAPE: 14.7%"
              trendUp
              icon={<Target size={18} />}
              color="green"
            />
          </>
        )}
      </div>

      {/* Main content grid */}
      <div className="grid grid-cols-3 gap-6">
        {/* Sales Trend Chart */}
        <div className="col-span-2">
          {salesLoading ? (
            <ChartSkeleton />
          ) : (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="card"
            >
              <h3 className="heading text-base mb-4">Revenue Forecast — 30 Day</h3>
              <ResponsiveContainer width="100%" height={280}>
                <BarChart data={salesTrend?.slice(0, 30) || []}>
                  <CartesianGrid strokeDasharray="3 3" stroke={colors.border} />
                  <XAxis
                    dataKey="date"
                    tick={{ fill: colors.muted, fontSize: 10 }}
                    tickFormatter={(v: string) => v.slice(5)}
                  />
                  <YAxis tick={{ fill: colors.muted, fontSize: 10 }} tickFormatter={(v: number) => `${(v / 1000).toFixed(0)}K`} />
                  <Tooltip
                    contentStyle={{ background: colors.s2, border: `1px solid ${colors.border}`, borderRadius: 8 }}
                    labelStyle={{ color: colors.text }}
                    formatter={(value: number) => [`₹${value.toLocaleString()}`, 'Revenue']}
                  />
                  <Bar dataKey="revenue" fill={colors.amber} radius={[4, 4, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </motion.div>
          )}
        </div>

        {/* Alert Queue */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="card"
        >
          <h3 className="heading text-base mb-3">Priority Alerts</h3>
          {alertsLoading ? (
            <div className="space-y-3">
              {Array.from({ length: 3 }).map((_, i) => (
                <div key={i} className="animate-pulse h-16 bg-s2 rounded-lg" />
              ))}
            </div>
          ) : (
            <div className="max-h-[300px] overflow-y-auto">
              {(alerts || []).map((alert: Record<string, string>) => (
                <AlertItem key={alert.id} {...alert as any} />
              ))}
            </div>
          )}
        </motion.div>
      </div>

      {/* Model Health Panel */}
      {modelHealth && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="card"
        >
          <h3 className="heading text-base mb-4">ML Model Health</h3>
          <div className="grid grid-cols-4 gap-4">
            {/* NBEATSx MAPE */}
            <div className="bg-s2 rounded-xl p-4">
              <p className="text-xs text-muted-2 mb-2">NBEATSx MAPE</p>
              <p className="font-azeret text-xl text-amber">{modelHealth.nbeats_mape.overall}%</p>
              <div className="mt-2 space-y-1">
                {Object.entries(modelHealth.nbeats_mape as Record<string, number>)
                  .filter(([k]) => k !== 'overall')
                  .map(([cat, mape]) => (
                    <div key={cat} className="flex justify-between text-xs">
                      <span className="text-muted-2">{cat}</span>
                      <span className="font-azeret text-text-primary">{mape}%</span>
                    </div>
                  ))}
              </div>
            </div>

            {/* Churn AUC */}
            <div className="bg-s2 rounded-xl p-4">
              <p className="text-xs text-muted-2 mb-2">Churn Model AUC</p>
              <p className="font-azeret text-xl text-green">{modelHealth.churn_auc}</p>
              <div className="mt-3">
                <div className="h-2 bg-s3 rounded-full overflow-hidden">
                  <div className="h-full bg-green rounded-full" style={{ width: `${modelHealth.churn_auc * 100}%` }} />
                </div>
              </div>
            </div>

            {/* RL Accuracy */}
            <div className="bg-s2 rounded-xl p-4">
              <p className="text-xs text-muted-2 mb-2">RL Agent Accuracy</p>
              <p className="font-azeret text-xl text-cyan">{(modelHealth.rl_accuracy * 100).toFixed(0)}%</p>
              <p className="text-xs text-muted mt-2">14,200 episodes</p>
            </div>

            {/* Emotion F1 */}
            <div className="bg-s2 rounded-xl p-4">
              <p className="text-xs text-muted-2 mb-2">Emotion Classifier F1</p>
              <p className="font-azeret text-xl text-purple">{modelHealth.emotion_f1}</p>
              <p className="text-xs text-muted mt-2">distilbert-base</p>
            </div>
          </div>
        </motion.div>
      )}
    </div>
  )
}
