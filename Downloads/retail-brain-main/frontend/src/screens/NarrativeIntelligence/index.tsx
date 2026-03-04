import { motion } from 'framer-motion'
import { useNarrativeSignals, useNewsFeed } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import { Newspaper, MapPin, Clock, TrendingUp, TrendingDown, Minus, ExternalLink } from 'lucide-react'
import { colors } from '../../lib/colors'

const impactIcon: Record<string, React.ReactNode> = {
  positive: <TrendingUp size={14} className="text-green" />,
  negative: <TrendingDown size={14} className="text-coral" />,
  neutral: <Minus size={14} className="text-muted-2" />,
}

export default function NarrativeIntelligence() {
  const { data: signals, isLoading } = useNarrativeSignals()
  const { data: newsFeed } = useNewsFeed()

  return (
    <div className="space-y-6">
      {/* Feature Banner */}
      <motion.div
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        className="card bg-gradient-to-r from-s1 to-s2 glow-amber"
      >
        <div className="flex items-center gap-3">
          <div className="p-2 bg-amber/15 rounded-lg">
            <Newspaper size={20} className="text-amber" />
          </div>
          <div>
            <h2 className="heading text-base">Narrative Intelligence Engine</h2>
            <p className="text-xs text-muted-2 mt-1">
              Monitoring news, government gazettes, weather forecasts, and social signals.
              Extracts retail-relevant events 6–12 months before they impact sales.
            </p>
          </div>
        </div>
      </motion.div>

      <div className="grid grid-cols-3 gap-6">
        {/* Signal Cards */}
        <div className="col-span-2 space-y-4">
          {isLoading ? (
            <ChartSkeleton />
          ) : (
            (signals || []).map((sig: Record<string, unknown>, i: number) => (
              <motion.div
                key={sig.id as number}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.1 }}
                className="card"
              >
                <div className="flex items-start justify-between mb-3">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-1">
                      <span className={`text-[10px] px-2 py-0.5 rounded-full font-azeret uppercase ${
                        sig.event_type === 'infrastructure' ? 'bg-cyan/15 text-cyan' :
                        sig.event_type === 'regulatory' ? 'bg-purple/15 text-purple' :
                        sig.event_type === 'weather' ? 'bg-amber/15 text-amber' :
                        'bg-coral/15 text-coral'
                      }`}>
                        {sig.event_type as string}
                      </span>
                      {impactIcon[(sig.impact_type as string) || 'neutral']}
                    </div>
                    <h3 className="text-sm font-semibold leading-tight">{sig.headline as string}</h3>
                  </div>
                </div>

                <div className="flex items-center gap-4 text-xs text-muted-2 mb-3">
                  <span className="flex items-center gap-1"><MapPin size={12} /> {sig.location as string}</span>
                  <span className="flex items-center gap-1"><Clock size={12} /> {sig.horizon_days as number} days horizon</span>
                  <span className="font-azeret">Impact: {((sig.impact_magnitude as number) * 100).toFixed(0)}%</span>
                </div>

                {/* Causal Chain */}
                <div className="bg-s2 rounded-xl p-3 mb-3">
                  <p className="text-[10px] text-muted-2 mb-1">CAUSAL CHAIN</p>
                  <p className="text-xs text-amber">{sig.causal_chain as string}</p>
                </div>

                {/* Prep Plan */}
                <div className="bg-s2 rounded-xl p-3 mb-3">
                  <p className="text-[10px] text-muted-2 mb-1">PREPARATION PLAN</p>
                  <p className="text-xs text-green">{sig.prep_plan as string}</p>
                </div>

                {/* Affected Stores */}
                <div className="flex flex-wrap gap-1.5">
                  {(sig.affected_stores as string[]).map((store: string) => (
                    <span key={store} className="text-[10px] px-2 py-0.5 bg-s3 rounded-full text-muted-2">{store}</span>
                  ))}
                </div>
              </motion.div>
            ))
          )}
        </div>

        {/* News Feed */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.2 }} className="card">
          <h3 className="heading text-sm mb-3">Live News Feed</h3>
          <div className="space-y-3">
            {(newsFeed || []).map((news: Record<string, unknown>, i: number) => (
              <div key={i} className="p-3 bg-s2 rounded-xl">
                <p className="text-xs font-medium leading-tight mb-2">{news.title as string}</p>
                <div className="flex items-center justify-between">
                  <span className="text-[10px] text-muted-2">{news.source as string}</span>
                  <span className={`text-[10px] px-1.5 py-0.5 rounded-full ${
                    news.sentiment === 'positive' ? 'bg-green/15 text-green' : 'bg-coral/15 text-coral'
                  }`}>
                    {news.sentiment as string}
                  </span>
                </div>
                <div className="flex flex-wrap gap-1 mt-2">
                  {(news.entities as string[]).map((e: string) => (
                    <span key={e} className="text-[9px] px-1.5 py-0.5 bg-s3 rounded text-amber font-azeret">{e}</span>
                  ))}
                </div>
                <div className="mt-2 flex items-center gap-1">
                  <div className="h-1 flex-1 bg-s3 rounded-full">
                    <div className="h-full bg-amber rounded-full" style={{ width: `${(news.relevance_score as number) * 100}%` }} />
                  </div>
                  <span className="text-[9px] text-muted-2 font-azeret">{((news.relevance_score as number) * 100).toFixed(0)}%</span>
                </div>
              </div>
            ))}
          </div>

          <div className="mt-4 p-3 bg-s2 rounded-xl">
            <p className="text-[10px] text-muted-2 mb-2">SOURCES MONITORED</p>
            <div className="flex flex-wrap gap-1.5">
              {['NewsAPI', 'IMD Weather', 'Govt Gazette', 'Business Press'].map(s => (
                <span key={s} className="text-[10px] px-2 py-0.5 bg-s3 rounded-full text-muted-2">{s}</span>
              ))}
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  )
}
