import { lazy, Suspense, useState } from 'react'
import { motion } from 'framer-motion'
import { useCompetitorMap, useCompetitorAlerts, usePriceSignals, useCompetitiveLandscape } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import StatCard from '../../components/shared/StatCard'
import { Map, AlertTriangle, DollarSign, Store, Eye, TrendingDown } from 'lucide-react'
import { formatCurrency } from '../../lib/formatters'

const CompetitorMapView = lazy(() => import('../../components/charts/CompetitorMapView'))

export default function CompetitorMap() {
  const { data: mapData, isLoading } = useCompetitorMap()
  const { data: alerts } = useCompetitorAlerts()
  const { data: priceSignals } = usePriceSignals()
  const { data: landscape } = useCompetitiveLandscape()
  const [selectedBrand, setSelectedBrand] = useState<string>('all')

  const ownCount = mapData?.own_stores?.length || 0
  const compCount = mapData?.competitor_stores?.length || 0
  const alertCount = (alerts || []).length

  return (
    <div className="space-y-6">
      <div>
        <h1 className="heading text-xl flex items-center gap-2">
          <Eye size={22} className="text-cyan" /> Competitor Intelligence
        </h1>
        <p className="text-xs text-muted-2 mt-1">Monitor competitor activity, pricing signals, and geographic coverage</p>
      </div>

      {/* KPIs */}
      <div className="grid grid-cols-4 gap-4">
        <StatCard label="Our Stores" value={`${ownCount}`} icon={<Store size={18} />} color="amber" />
        <StatCard label="Competitor Stores" value={`${compCount}`} icon={<Map size={18} />} color="coral" />
        <StatCard label="Price Alerts" value={`${alertCount}`} icon={<AlertTriangle size={18} />} color="cyan" />
        <StatCard label="Avg Price Gap" value={landscape?.avg_price_gap ? `${landscape.avg_price_gap}%` : '—'} icon={<DollarSign size={18} />} color="green" />
      </div>

      {/* Map */}
      <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card p-0 overflow-hidden" style={{ height: 460 }}>
        {isLoading ? <ChartSkeleton /> : (
          <Suspense fallback={<ChartSkeleton />}>
            {mapData && (
              <CompetitorMapView
                ownStores={mapData.own_stores || []}
                competitorStores={(mapData.competitor_stores || []).filter((s: Record<string, unknown>) => selectedBrand === 'all' || s.brand === selectedBrand)}
              />
            )}
          </Suspense>
        )}
      </motion.div>

      {/* Brand Filter */}
      <div className="flex items-center gap-2 flex-wrap">
        <span className="text-xs text-muted-2">Filter:</span>
        {['all', ...(landscape?.brands || [])].map((brand: string) => (
          <button
            key={brand}
            onClick={() => setSelectedBrand(brand)}
            className={`px-3 py-1 rounded-full text-xs transition-colors ${selectedBrand === brand ? 'bg-cyan/20 text-cyan' : 'bg-s2 text-muted-2 hover:bg-s3'}`}
          >
            {brand}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-3 gap-6">
        {/* Price Signals */}
        <div className="col-span-2">
          <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="card">
            <h3 className="heading text-base mb-4 flex items-center gap-2">
              <DollarSign size={16} className="text-amber" /> Price Movement Signals
            </h3>
            <div className="space-y-3">
              {(priceSignals || []).slice(0, 8).map((signal: Record<string, unknown>, i: number) => (
                <div key={i} className="bg-s2 rounded-xl p-3 flex items-center justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-1">
                      <span className="text-xs font-semibold">{String(signal.product)}</span>
                      <span className="text-[10px] text-muted-2 font-azeret">@ {String(signal.competitor)}</span>
                    </div>
                    <div className="flex items-center gap-3 text-[10px] font-azeret">
                      <span className="text-muted-2">Our price: {formatCurrency(signal.our_price as number)}</span>
                      <span className="text-muted">→</span>
                      <span className={`${(signal.price_diff as number) < 0 ? 'text-coral' : 'text-green'}`}>
                        Their price: {formatCurrency(signal.their_price as number)}
                      </span>
                    </div>
                  </div>
                  <div className={`text-xs font-azeret font-bold ${(signal.price_diff as number) < 0 ? 'text-coral' : 'text-green'}`}>
                    {(signal.price_diff as number) > 0 ? '+' : ''}{String(signal.price_diff)}%
                  </div>
                </div>
              ))}
            </div>
          </motion.div>
        </div>

        {/* Alerts */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
          <h3 className="heading text-sm mb-4 flex items-center gap-2">
            <AlertTriangle size={16} className="text-coral" /> Competitor Alerts
          </h3>
          <div className="space-y-3">
            {(alerts || []).slice(0, 6).map((alert: Record<string, unknown>, i: number) => (
              <div key={i} className="bg-s2 rounded-xl p-3">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-[10px] px-2 py-0.5 bg-coral/15 text-coral rounded-full font-azeret uppercase">
                    {String(alert.type)}
                  </span>
                  <span className="text-[9px] text-muted font-azeret">{String(alert.distance)}</span>
                </div>
                <p className="text-xs font-semibold text-text-primary mt-1">{String(alert.title)}</p>
                <p className="text-[10px] text-muted-2 mt-0.5">{String(alert.description)}</p>
                <div className="flex items-center gap-1 mt-1">
                  <TrendingDown size={10} className="text-amber" />
                  <span className="text-[10px] text-amber font-azeret">{String(alert.impact)}</span>
                </div>
              </div>
            ))}
          </div>
        </motion.div>
      </div>
    </div>
  )
}
