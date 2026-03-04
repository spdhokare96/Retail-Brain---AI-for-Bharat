import { motion, AnimatePresence } from 'framer-motion'
import { useLiveEvents, useLiveStats, useLiveScenarios, useGenerateEvents, useInjectEvent, useInjectScenario } from '../../api/queries'
import StatCard from '../../components/shared/StatCard'
import { Radio, Activity, Zap, AlertTriangle, ShoppingCart, Eye, Cloud, MessageCircle, Plus, Play, Send } from 'lucide-react'
import { useState, useEffect, useRef } from 'react'
import { formatCurrency } from '../../lib/formatters'

const iconMap: Record<string, React.ReactNode> = {
  'shopping-cart': <ShoppingCart size={14} />,
  'activity': <Activity size={14} />,
  'alert-triangle': <AlertTriangle size={14} />,
  'eye': <Eye size={14} />,
  'cloud': <Cloud size={14} />,
  'message-circle': <MessageCircle size={14} />,
  'zap': <Zap size={14} />,
}

const severityColors: Record<string, string> = {
  critical: 'border-l-coral bg-coral/5',
  warning: 'border-l-amber bg-amber/5',
  info: 'border-l-cyan bg-s2',
  low: 'border-l-green bg-s2',
}

const severityDots: Record<string, string> = {
  critical: 'bg-coral animate-pulse',
  warning: 'bg-amber',
  info: 'bg-cyan',
  low: 'bg-green',
}

export default function LiveFeed() {
  const { data: events } = useLiveEvents()
  const { data: stats } = useLiveStats()
  const { data: scenariosData } = useLiveScenarios()
  const generateEvents = useGenerateEvents()
  const injectEvent = useInjectEvent()
  const injectScenario = useInjectScenario()

  const [customTitle, setCustomTitle] = useState('')
  const [customDetail, setCustomDetail] = useState('')
  const [customSeverity, setCustomSeverity] = useState('info')
  const [autoRefresh, setAutoRefresh] = useState(true)
  const feedRef = useRef<HTMLDivElement>(null)

  const eventList = (events || []) as Array<Record<string, unknown>>
  const scenarios = scenariosData?.scenarios || []

  // Auto-scroll to top on new events
  useEffect(() => {
    if (autoRefresh && feedRef.current) {
      feedRef.current.scrollTop = 0
    }
  }, [eventList.length, autoRefresh])

  const handleInjectCustom = () => {
    if (!customTitle.trim()) return
    injectEvent.mutate({
      event_type: 'custom',
      title: customTitle,
      detail: customDetail,
      severity: customSeverity,
    })
    setCustomTitle('')
    setCustomDetail('')
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="heading text-xl flex items-center gap-2">
            <Radio size={22} className="text-coral animate-pulse" /> Live Intelligence Feed
          </h1>
          <p className="text-xs text-muted-2 mt-1">Real-time events, AI insights, and data injection — the system is always watching</p>
        </div>
        <div className="flex items-center gap-3">
          <button
            onClick={() => setAutoRefresh(!autoRefresh)}
            className={`px-3 py-1.5 rounded-full text-xs transition-colors ${autoRefresh ? 'bg-green/20 text-green' : 'bg-s2 text-muted-2'}`}
          >
            {autoRefresh ? 'Live' : 'Paused'}
          </button>
          <button
            onClick={() => generateEvents.mutate(5)}
            className="flex items-center gap-1 px-3 py-1.5 bg-amber/10 text-amber rounded-full text-xs hover:bg-amber/20 transition-colors"
          >
            <Zap size={12} /> Generate Events
          </button>
        </div>
      </div>

      {/* Live Stats */}
      {stats && (
        <div className="grid grid-cols-5 gap-4">
          <StatCard label="Total Events" value={`${stats.total_events || 0}`} icon={<Activity size={18} />} color="cyan" />
          <StatCard label="Active Alerts" value={`${stats.active_alerts || 0}`} icon={<AlertTriangle size={18} />} color="coral" />
          <StatCard label="AI Insights" value={`${stats.ai_insights_generated || 0}`} icon={<Zap size={18} />} color="amber" />
          <StatCard label="Sales Captured" value={formatCurrency(stats.total_sales_amount || 0)} icon={<ShoppingCart size={18} />} color="green" />
          <StatCard label="Event Types" value={`${Object.keys(stats.events_by_type || {}).length}`} icon={<Radio size={18} />} color="purple" />
        </div>
      )}

      <div className="grid grid-cols-3 gap-6">
        {/* Event Feed */}
        <div className="col-span-2">
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card" style={{ height: 520 }}>
            <div className="flex items-center justify-between mb-4">
              <h3 className="heading text-base flex items-center gap-2">
                <span className={`w-2 h-2 rounded-full ${autoRefresh ? 'bg-green animate-pulse' : 'bg-muted'}`} />
                Event Stream
              </h3>
              <span className="text-[10px] text-muted-2 font-azeret">{eventList.length} events</span>
            </div>
            <div ref={feedRef} className="space-y-2 overflow-y-auto pr-2" style={{ height: 440 }}>
              <AnimatePresence>
                {eventList.slice().reverse().map((event, i) => (
                  <motion.div
                    key={String(event.id) || i}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    exit={{ opacity: 0, x: 20 }}
                    className={`border-l-2 rounded-lg p-3 ${severityColors[String(event.severity)] || 'bg-s2 border-l-border'}`}
                  >
                    <div className="flex items-start justify-between">
                      <div className="flex items-center gap-2">
                        <span className={`w-1.5 h-1.5 rounded-full flex-shrink-0 ${severityDots[String(event.severity)] || 'bg-muted'}`} />
                        <span className="text-muted-2">{iconMap[String(event.icon)] || <Activity size={14} />}</span>
                        <span className="text-xs font-semibold text-text-primary">{String(event.title)}</span>
                        {!!event.injected && <span className="text-[8px] px-1 py-0.5 bg-purple/20 text-purple rounded font-azeret">INJECTED</span>}
                      </div>
                      <span className="text-[9px] text-muted font-azeret flex-shrink-0 ml-2">
                        {String(event.timestamp).slice(11, 19)}
                      </span>
                    </div>
                    <p className="text-[10px] text-muted-2 mt-1 ml-6">{String(event.detail)}</p>
                  </motion.div>
                ))}
              </AnimatePresence>
            </div>
          </motion.div>
        </div>

        {/* Injection Panel */}
        <div className="space-y-4">
          {/* Scenario Injection */}
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
            <h3 className="heading text-sm mb-3 flex items-center gap-2">
              <Play size={14} className="text-amber" /> Inject Scenario
            </h3>
            <div className="space-y-2">
              {scenarios.map((s: Record<string, unknown>) => (
                <button
                  key={String(s.id)}
                  onClick={() => injectScenario.mutate(String(s.id))}
                  className="w-full text-left p-3 bg-s2 rounded-xl hover:bg-amber/10 transition-colors group"
                >
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-semibold group-hover:text-amber transition-colors">{String(s.name)}</span>
                    <span className={`text-[9px] px-1.5 py-0.5 rounded-full font-azeret uppercase ${String(s.severity) === 'critical' ? 'bg-coral/15 text-coral' : 'bg-amber/15 text-amber'}`}>
                      {String(s.severity)}
                    </span>
                  </div>
                  <p className="text-[10px] text-muted-2 mt-1">{String(s.description)}</p>
                </button>
              ))}
            </div>
          </motion.div>

          {/* Custom Event Injection */}
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.2 }} className="card">
            <h3 className="heading text-sm mb-3 flex items-center gap-2">
              <Plus size={14} className="text-cyan" /> Inject Custom Event
            </h3>
            <div className="space-y-2">
              <input
                type="text"
                value={customTitle}
                onChange={(e) => setCustomTitle(e.target.value)}
                placeholder="Event title..."
                className="w-full bg-s2 rounded-lg px-3 py-2 text-xs text-text-primary placeholder-muted-2 border border-border focus:border-amber/50 outline-none"
              />
              <input
                type="text"
                value={customDetail}
                onChange={(e) => setCustomDetail(e.target.value)}
                placeholder="Detail / description..."
                className="w-full bg-s2 rounded-lg px-3 py-2 text-xs text-text-primary placeholder-muted-2 border border-border focus:border-amber/50 outline-none"
              />
              <div className="flex gap-1">
                {['info', 'warning', 'critical'].map((sev) => (
                  <button
                    key={sev}
                    onClick={() => setCustomSeverity(sev)}
                    className={`flex-1 py-1.5 rounded-lg text-[10px] font-azeret uppercase transition-colors ${customSeverity === sev
                      ? sev === 'critical' ? 'bg-coral/20 text-coral' : sev === 'warning' ? 'bg-amber/20 text-amber' : 'bg-cyan/20 text-cyan'
                      : 'bg-s2 text-muted-2'
                    }`}
                  >
                    {sev}
                  </button>
                ))}
              </div>
              <button
                onClick={handleInjectCustom}
                disabled={!customTitle.trim()}
                className="w-full py-2 bg-cyan/10 text-cyan rounded-lg text-xs font-medium flex items-center justify-center gap-1.5 hover:bg-cyan/20 transition-colors disabled:opacity-30"
              >
                <Send size={12} /> Inject Event
              </button>
            </div>
          </motion.div>
        </div>
      </div>
    </div>
  )
}
