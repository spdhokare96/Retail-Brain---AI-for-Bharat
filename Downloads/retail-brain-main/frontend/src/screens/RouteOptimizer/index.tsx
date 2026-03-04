import { lazy, Suspense } from 'react'
import { motion } from 'framer-motion'
import { useOptimizedRoutes, useTransfers } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import StatCard from '../../components/shared/StatCard'
import { Route, Truck, ArrowRightLeft, Check, MapPin } from 'lucide-react'
import { formatCurrency } from '../../lib/formatters'

const RouteMap = lazy(() => import('../../components/charts/RouteMap'))

export default function RouteOptimizer() {
  const { data: routeData, isLoading } = useOptimizedRoutes()
  const { data: transfers } = useTransfers()

  const summary = routeData?.summary

  return (
    <div className="space-y-6">
      {/* KPIs */}
      {summary && (
        <div className="grid grid-cols-4 gap-4">
          <StatCard
            label="Routes Optimized"
            value={`${summary.total_routes}`}
            icon={<Route size={18} />}
            color="amber"
          />
          <StatCard
            label="Total Distance"
            value={`${summary.total_distance_km} km`}
            trend={`${summary.distance_saved_pct}% saved`}
            trendUp
            icon={<Truck size={18} />}
            color="cyan"
          />
          <StatCard
            label="Total Cost"
            value={formatCurrency(summary.total_cost)}
            trend={`${summary.cost_saved_pct}% saved`}
            trendUp
            icon={<Route size={18} />}
            color="green"
          />
          <StatCard
            label="Pending Transfers"
            value={`${(transfers || []).length}`}
            icon={<ArrowRightLeft size={18} />}
            color="coral"
          />
        </div>
      )}

      {/* Map */}
      {isLoading ? (
        <ChartSkeleton />
      ) : (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card p-0 overflow-hidden" style={{ height: 460 }}>
          <Suspense fallback={<ChartSkeleton />}>
            {routeData?.routes && (
              <RouteMap routes={routeData.routes} warehouse={routeData.warehouse} />
            )}
          </Suspense>
        </motion.div>
      )}

      <div className="grid grid-cols-3 gap-6">
        {/* Route List */}
        <div className="col-span-2">
          <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="card">
            <h3 className="heading text-base mb-4">Optimized Delivery Routes</h3>
            <div className="space-y-4">
              {(routeData?.routes || []).map((route: Record<string, unknown>) => (
                <div key={route.route_id as number} className="bg-s2 rounded-xl p-4">
                  <div className="flex items-center justify-between mb-3">
                    <div className="flex items-center gap-2">
                      <div
                        className="w-3 h-3 rounded-full"
                        style={{ backgroundColor: (route.color as string) || '#F5A623' }}
                      />
                      <Truck size={16} style={{ color: (route.color as string) || '#F5A623' }} />
                      <span className="font-semibold text-sm">{route.vehicle as string}</span>
                      <span className="text-[10px] text-muted-2 font-azeret">
                        Route #{route.route_id as number}
                      </span>
                    </div>
                    <div className="flex items-center gap-4 text-xs text-muted-2">
                      <span className="font-azeret">{route.total_distance_km as number} km</span>
                      <span className="font-azeret">{formatCurrency(route.estimated_cost as number)}</span>
                      <span className="font-azeret">{route.eta_hours as number}h ETA</span>
                    </div>
                  </div>

                  {/* Waypoints */}
                  <div className="flex items-center gap-2 overflow-x-auto pb-2">
                    {(route.waypoints as Array<Record<string, unknown>>).map((wp, j) => (
                      <div key={j} className="flex items-center gap-2 flex-shrink-0">
                        <div className="flex items-center gap-1.5 px-2 py-1 bg-s3 rounded-lg">
                          <MapPin size={10} style={{ color: (route.color as string) || '#F5A623' }} />
                          <span className="text-[10px] text-muted-2 whitespace-nowrap">{wp.store_name as string}</span>
                          <span className="text-[9px] text-muted font-azeret">({wp.city as string})</span>
                        </div>
                        {j < (route.waypoints as unknown[]).length - 1 && (
                          <div className="w-4 h-px" style={{ backgroundColor: `${(route.color as string) || '#F5A623'}50` }} />
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          </motion.div>
        </div>

        {/* Lateral Transshipment */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
          <h3 className="heading text-sm mb-4 flex items-center gap-2">
            <ArrowRightLeft size={16} className="text-cyan" /> Lateral Transshipments
          </h3>
          <div className="space-y-3">
            {(transfers || []).map((t: Record<string, unknown>) => (
              <div key={t.id as number} className="bg-s2 rounded-xl p-3">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-[10px] px-2 py-0.5 bg-amber/15 text-amber rounded-full font-azeret uppercase">
                    {t.status as string}
                  </span>
                  <span className="font-azeret text-xs text-green">+{formatCurrency(t.savings as number)}</span>
                </div>
                <div className="flex items-center gap-2 text-xs mb-2">
                  <span className="text-muted-2">{t.from_store as string}</span>
                  <ArrowRightLeft size={12} className="text-cyan" />
                  <span>{t.to_store as string}</span>
                </div>
                <p className="text-[10px] text-muted-2">{t.product as string} — {t.quantity as number} units</p>
                <p className="text-[10px] text-muted mt-1">{t.reason as string}</p>

                <button className="w-full mt-3 py-2 bg-green/10 text-green rounded-lg text-xs font-medium flex items-center justify-center gap-1.5 hover:bg-green/20 transition-colors">
                  <Check size={14} /> Approve Transfer
                </button>
              </div>
            ))}
          </div>
        </motion.div>
      </div>
    </div>
  )
}
