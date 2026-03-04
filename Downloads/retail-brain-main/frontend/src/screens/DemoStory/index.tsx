import { motion, AnimatePresence } from 'framer-motion'
import { useDemoStages, useDemoKPIComparison, useAdvanceDemo } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import ReasoningChain from '../../components/shared/ReasoningChain'
import { Play, ChevronRight, ChevronLeft, AlertTriangle, Zap, Check, User, TrendingUp, Cloud, Store } from 'lucide-react'
import { useState } from 'react'
import { formatCurrency } from '../../lib/formatters'

const stageIcons = [
  <Store size={20} />,
  <AlertTriangle size={20} />,
  <Zap size={20} />,
  <Check size={20} />,
  <TrendingUp size={20} />,
]

const stageColors = ['text-cyan', 'text-coral', 'text-amber', 'text-green', 'text-purple']

export default function DemoStory() {
  const { data: stages, isLoading } = useDemoStages()
  const { data: kpiComparison } = useDemoKPIComparison()
  const advanceDemo = useAdvanceDemo()
  const [currentStage, setCurrentStage] = useState(0)

  const stageList = stages || []
  const stage = stageList[currentStage] as Record<string, unknown> | undefined

  const goNext = () => {
    if (currentStage < stageList.length - 1) {
      advanceDemo.mutate(currentStage)
      setCurrentStage(prev => prev + 1)
    }
  }

  const goPrev = () => {
    if (currentStage > 0) setCurrentStage(prev => prev - 1)
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="heading text-xl flex items-center gap-2">
            <Play size={22} className="text-amber" /> Demo Story Mode
          </h1>
          <p className="text-xs text-muted-2 mt-1">Watch AI transform threats into opportunities — the story of Ravi's fashion chain</p>
        </div>
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 px-3 py-1.5 bg-s2 rounded-full">
            <User size={14} className="text-amber" />
            <span className="text-xs font-semibold">Ravi</span>
            <span className="text-[10px] text-muted-2">FreshMart Fashion, Pune</span>
          </div>
        </div>
      </div>

      {/* Stage Progress */}
      <div className="flex items-center gap-2">
        {stageList.map((_: unknown, i: number) => (
          <button
            key={i}
            onClick={() => setCurrentStage(i)}
            className={`flex items-center gap-2 px-3 py-2 rounded-xl text-xs transition-all ${i === currentStage ? 'bg-amber/20 text-amber border border-amber/30' : i < currentStage ? 'bg-green/10 text-green' : 'bg-s2 text-muted-2'}`}
          >
            <span className={i === currentStage ? stageColors[i] || 'text-amber' : ''}>{stageIcons[i]}</span>
            <span className="hidden lg:inline">Stage {i + 1}</span>
          </button>
        ))}
      </div>

      {/* Stage Content */}
      {isLoading ? <ChartSkeleton /> : (
        <AnimatePresence mode="wait">
          {stage && (
            <motion.div
              key={currentStage}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              className="space-y-6"
            >
              {/* Stage Header */}
              <div className="card border border-amber/20">
                <div className="flex items-center gap-3 mb-3">
                  <div className={`w-10 h-10 rounded-xl flex items-center justify-center bg-amber/10 ${stageColors[currentStage]}`}>
                    {stageIcons[currentStage]}
                  </div>
                  <div>
                    <h2 className="heading text-lg">{String(stage.title)}</h2>
                    <p className="text-xs text-muted-2">{String(stage.description)}</p>
                  </div>
                </div>

                {/* KPIs for this stage */}
                {!!stage.kpis && (
                  <div className="grid grid-cols-5 gap-3 mt-4">
                    {Object.entries(stage.kpis as Record<string, unknown>).map(([key, value]) => (
                      <div key={key} className="bg-s2 rounded-xl p-3 text-center">
                        <div className="text-[10px] text-muted-2 capitalize">{key.replace(/_/g, ' ')}</div>
                        <div className="text-sm font-azeret font-bold text-text-primary mt-1">
                          {typeof value === 'number' && (value as number) > 1000 ? formatCurrency(value as number) : String(value)}</div>
                      </div>
                    ))}
                  </div>
                )}
              </div>

              {/* Threats */}
              {(stage.threats as unknown[])?.length > 0 && (
                <div className="grid grid-cols-3 gap-4">
                  {(stage.threats as Array<Record<string, unknown>>).map((threat, i) => (
                    <motion.div key={i} initial={{ opacity: 0, scale: 0.95 }} animate={{ opacity: 1, scale: 1 }} transition={{ delay: i * 0.15 }} className="card border border-coral/20">
                      <div className="flex items-center gap-2 mb-2">
                        {String(threat.type) === 'competitor' && <Store size={16} className="text-coral" />}
                        {String(threat.type) === 'weather' && <Cloud size={16} className="text-cyan" />}
                        {String(threat.type) === 'inventory' && <AlertTriangle size={16} className="text-amber" />}
                        <span className="text-xs font-semibold">{String(threat.title)}</span>
                      </div>
                      <p className="text-[10px] text-muted-2">{String(threat.description)}</p>
                      <div className="mt-2 text-[10px] font-azeret text-coral">{String(threat.impact)}</div>
                    </motion.div>
                  ))}
                </div>
              )}

              {/* AI Actions */}
              {(stage.actions as unknown[])?.length > 0 && (
                <div className="grid grid-cols-2 gap-4">
                  {(stage.actions as Array<Record<string, unknown>>).map((action, i) => (
                    <motion.div key={i} initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }} className="card border border-amber/20">
                      <div className="flex items-center gap-2 mb-2">
                        <Zap size={14} className="text-amber" />
                        <span className="text-xs font-semibold">{String(action.title)}</span>
                      </div>
                      <p className="text-[10px] text-muted-2 mb-3">{String(action.description)}</p>
                      {!!action.reasoning && (
                        <ReasoningChain steps={action.reasoning as never[]} title="Why This Action" />
                      )}
                    </motion.div>
                  ))}
                </div>
              )}

              {/* KPI Comparison (final stage) */}
              {currentStage === stageList.length - 1 && kpiComparison && (
                <div className="card border border-green/20">
                  <h3 className="heading text-base mb-4 flex items-center gap-2">
                    <TrendingUp size={16} className="text-green" /> Before vs After
                  </h3>
                  <div className="grid grid-cols-5 gap-4">
                    {Object.entries(kpiComparison.before as Record<string, unknown> || {}).map(([key, beforeVal]) => {
                      const afterVal = (kpiComparison.after as Record<string, unknown>)?.[key]
                      const improved = Number(afterVal) > Number(beforeVal)
                      return (
                        <div key={key} className="bg-s2 rounded-xl p-3 text-center">
                          <div className="text-[10px] text-muted-2 capitalize mb-2">{key.replace(/_/g, ' ')}</div>
                          <div className="text-[10px] text-coral line-through">{String(beforeVal)}</div>
                          <div className={`text-sm font-azeret font-bold ${improved ? 'text-green' : 'text-coral'}`}>{String(afterVal)}</div>
                        </div>
                      )
                    })}
                  </div>
                </div>
              )}
            </motion.div>
          )}
        </AnimatePresence>
      )}

      {/* Navigation */}
      <div className="flex items-center justify-between">
        <button
          onClick={goPrev}
          disabled={currentStage === 0}
          className="flex items-center gap-2 px-4 py-2 bg-s2 rounded-xl text-xs hover:bg-s3 transition-colors disabled:opacity-30"
        >
          <ChevronLeft size={14} /> Previous
        </button>
        <span className="text-xs text-muted-2 font-azeret">Stage {currentStage + 1} of {stageList.length}</span>
        <button
          onClick={goNext}
          disabled={currentStage === stageList.length - 1}
          className="flex items-center gap-2 px-4 py-2 bg-amber/10 text-amber rounded-xl text-xs font-medium hover:bg-amber/20 transition-colors disabled:opacity-30"
        >
          Next <ChevronRight size={14} />
        </button>
      </div>
    </div>
  )
}
