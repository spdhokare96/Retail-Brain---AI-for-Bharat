import { useState } from 'react'
import { motion } from 'framer-motion'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'
import { useScenarios, useRunSimulation } from '../../api/queries'
import { FlaskConical, Play, Zap } from 'lucide-react'
import { colors } from '../../lib/colors'
import { formatCurrency } from '../../lib/formatters'

export default function SimulationStudio() {
  const { data: scenarios } = useScenarios()
  const mutation = useRunSimulation()
  const [selectedScenario, setSelectedScenario] = useState('promotion_campaign')
  const [params, setParams] = useState({
    discount_depth: 15,
    stores_affected: 20,
    duration_days: 14,
    category: 'Electronics',
  })

  const results = mutation.data

  const handleRun = () => {
    mutation.mutate({ scenario_type: selectedScenario, ...params })
  }

  return (
    <div className="space-y-6">
      {/* Banner */}
      <motion.div
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        className="card glow-amber"
      >
        <div className="flex items-center gap-3">
          <div className="p-2 bg-amber/15 rounded-lg">
            <FlaskConical size={20} className="text-amber" />
          </div>
          <div>
            <h2 className="heading text-base">Simulation Studio</h2>
            <p className="text-xs text-muted-2 mt-1">
              Monte Carlo simulations grounded in existing elasticity + timing pipeline outputs
            </p>
          </div>
        </div>
      </motion.div>

      <div className="grid grid-cols-3 gap-6">
        {/* Parameter Controls */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
          <h3 className="heading text-sm mb-4">Scenario Configuration</h3>

          {/* Scenario Selector */}
          <div className="space-y-3 mb-4">
            {(scenarios || []).map((s: Record<string, string>) => (
              <button
                key={s.id}
                onClick={() => setSelectedScenario(s.id)}
                className={`w-full text-left p-3 rounded-xl text-sm transition-all ${
                  selectedScenario === s.id
                    ? 'bg-amber/10 border border-amber/30 text-amber'
                    : 'bg-s2 border border-transparent hover:border-border text-muted-2'
                }`}
              >
                <p className="font-medium">{s.name}</p>
                <p className="text-[10px] mt-1 opacity-70">{s.description}</p>
              </button>
            ))}
          </div>

          {/* Parameter Sliders */}
          <div className="space-y-4">
            <div>
              <label className="text-xs text-muted-2 block mb-1">Discount Depth: {params.discount_depth}%</label>
              <input
                type="range" min={5} max={40} step={5}
                value={params.discount_depth}
                onChange={e => setParams(p => ({ ...p, discount_depth: +e.target.value }))}
                className="w-full accent-amber"
              />
            </div>
            <div>
              <label className="text-xs text-muted-2 block mb-1">Stores: {params.stores_affected}</label>
              <input
                type="range" min={5} max={100} step={5}
                value={params.stores_affected}
                onChange={e => setParams(p => ({ ...p, stores_affected: +e.target.value }))}
                className="w-full accent-amber"
              />
            </div>
            <div>
              <label className="text-xs text-muted-2 block mb-1">Duration: {params.duration_days} days</label>
              <input
                type="range" min={7} max={30} step={1}
                value={params.duration_days}
                onChange={e => setParams(p => ({ ...p, duration_days: +e.target.value }))}
                className="w-full accent-amber"
              />
            </div>
            <div>
              <label className="text-xs text-muted-2 block mb-1">Category</label>
              <select
                value={params.category}
                onChange={e => setParams(p => ({ ...p, category: e.target.value }))}
                className="w-full bg-s2 border border-border rounded-lg px-3 py-2 text-sm"
              >
                {['Electronics', 'Clothing', 'Beauty', 'Home', 'Sports'].map(c => (
                  <option key={c} value={c}>{c}</option>
                ))}
              </select>
            </div>
          </div>

          <button
            onClick={handleRun}
            disabled={mutation.isPending}
            className="w-full mt-4 py-3 bg-amber text-bg font-semibold rounded-xl flex items-center justify-center gap-2 hover:bg-amber-2 transition-colors disabled:opacity-50"
          >
            {mutation.isPending ? (
              <span className="animate-spin">...</span>
            ) : (
              <>
                <Play size={16} /> Run Simulation (1,000 trials)
              </>
            )}
          </button>
        </motion.div>

        {/* Results */}
        <div className="col-span-2 space-y-4">
          {results ? (
            <>
              {/* Outcome Cards */}
              <div className="grid grid-cols-4 gap-3">
                {results.outcome_cards.map((card: Record<string, string>, i: number) => (
                  <motion.div
                    key={i}
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: i * 0.05 }}
                    className="bg-s1 border border-border rounded-card p-4 text-center"
                  >
                    <p className="text-xs text-muted-2 mb-1">{card.label}</p>
                    <p className={`font-azeret text-xl ${
                      card.color === 'green' ? 'text-green' :
                      card.color === 'amber' ? 'text-amber' :
                      card.color === 'coral' ? 'text-coral' :
                      'text-cyan'
                    }`}>
                      {card.value}
                    </p>
                  </motion.div>
                ))}
              </div>

              {/* Distribution Chart */}
              <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
                <h3 className="heading text-sm mb-3">Monte Carlo Revenue Distribution (1,000 simulations)</h3>
                <ResponsiveContainer width="100%" height={250}>
                  <BarChart data={results.distribution}>
                    <CartesianGrid strokeDasharray="3 3" stroke={colors.border} />
                    <XAxis dataKey="bin" tick={{ fill: colors.muted, fontSize: 9 }} tickFormatter={(v: number) => `${(v / 1000).toFixed(0)}K`} />
                    <YAxis tick={{ fill: colors.muted, fontSize: 10 }} />
                    <Tooltip contentStyle={{ background: colors.s2, border: `1px solid ${colors.border}`, borderRadius: 8 }} />
                    <Bar dataKey="count" fill={colors.amber} radius={[2, 2, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </motion.div>

              {/* Percentile Summary */}
              <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
                <h3 className="heading text-sm mb-3">Percentile Summary</h3>
                <div className="grid grid-cols-3 gap-4">
                  {(['p5', 'p50', 'p95'] as const).map(p => (
                    <div key={p} className="bg-s2 rounded-xl p-3 text-center">
                      <p className="text-xs text-muted-2">{p.toUpperCase()}</p>
                      <p className="font-azeret text-lg text-amber mt-1">{formatCurrency(results.results.revenue[p])}</p>
                    </div>
                  ))}
                </div>
              </motion.div>

              {/* Causal Chain */}
              <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
                <h3 className="heading text-sm mb-3">Causal Chain</h3>
                <div className="flex flex-col gap-2">
                  {results.causal_chain.map((step: string, i: number) => (
                    <div key={i} className="flex items-center gap-3">
                      <div className="w-6 h-6 rounded-full bg-amber/15 text-amber flex items-center justify-center text-xs font-azeret">{i + 1}</div>
                      <p className="text-sm text-muted-2">{step}</p>
                    </div>
                  ))}
                </div>
              </motion.div>
            </>
          ) : (
            <div className="card flex items-center justify-center h-[400px] text-muted-2">
              <div className="text-center">
                <Zap size={40} className="mx-auto mb-3 opacity-30" />
                <p className="text-sm">Configure parameters and run a simulation</p>
                <p className="text-xs mt-1 text-muted">Results use existing elasticity + timing data as priors</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
