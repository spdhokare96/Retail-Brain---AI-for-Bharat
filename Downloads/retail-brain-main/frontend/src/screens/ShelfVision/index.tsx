import { motion } from 'framer-motion'
import { usePlanogramStatus, useShelfGaps, useComplianceScores } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import StatCard from '../../components/shared/StatCard'
import { Eye, AlertTriangle, CheckCircle, DollarSign, Grid3X3, Upload } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts'
import { formatCurrency } from '../../lib/formatters'

export default function ShelfVision() {
  const { data: planogram, isLoading } = usePlanogramStatus()
  const { data: gaps } = useShelfGaps()
  const { data: compliance } = useComplianceScores()

  const avgCompliance = compliance?.length
    ? Math.round((compliance as Array<Record<string, number>>).reduce((a: number, c: Record<string, number>) => a + (c.compliance_pct || 0), 0) / compliance.length)
    : 0

  const totalGaps = (gaps || []).length
  const totalRevenueLoss = (gaps || []).reduce((a: number, g: Record<string, unknown>) => a + (g.revenue_loss as number || 0), 0)

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="heading text-xl flex items-center gap-2">
            <Eye size={22} className="text-green" /> Shelf Intelligence
          </h1>
          <p className="text-xs text-muted-2 mt-1">Planogram compliance, gap detection, and shelf optimization</p>
        </div>
        <button className="flex items-center gap-2 px-4 py-2 bg-amber/10 text-amber rounded-xl text-xs font-medium hover:bg-amber/20 transition-colors">
          <Upload size={14} /> Upload Shelf Photo
        </button>
      </div>

      {/* KPIs */}
      <div className="grid grid-cols-4 gap-4">
        <StatCard label="Avg Compliance" value={`${avgCompliance}%`} icon={<CheckCircle size={18} />} color="green" />
        <StatCard label="Shelf Gaps" value={`${totalGaps}`} icon={<AlertTriangle size={18} />} color="coral" />
        <StatCard label="Revenue at Risk" value={formatCurrency(totalRevenueLoss)} icon={<DollarSign size={18} />} color="amber" />
        <StatCard label="Zones Monitored" value={`${(planogram || []).length}`} icon={<Grid3X3 size={18} />} color="cyan" />
      </div>

      <div className="grid grid-cols-3 gap-6">
        {/* Planogram Status */}
        <div className="col-span-2">
          <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="card">
            <h3 className="heading text-base mb-4">Planogram Status</h3>
            {isLoading ? <ChartSkeleton /> : (
              <div className="space-y-3">
                {(planogram || []).slice(0, 8).map((zone: Record<string, unknown>, i: number) => (
                  <div key={i} className="bg-s2 rounded-xl p-4">
                    <div className="flex items-center justify-between mb-2">
                      <div className="flex items-center gap-2">
                        <Grid3X3 size={14} className="text-amber" />
                        <span className="text-xs font-semibold">{String(zone.zone_name)}</span>
                        <span className="text-[10px] text-muted-2 font-azeret">{String(zone.fixture_type)}</span>
                      </div>
                      <span className={`text-xs font-azeret font-bold ${(zone.fill_rate as number) >= 85 ? 'text-green' : (zone.fill_rate as number) >= 60 ? 'text-amber' : 'text-coral'}`}>
                        {String(zone.fill_rate)}% filled
                      </span>
                    </div>
                    {/* Fill bar */}
                    <div className="w-full h-2 bg-s3 rounded-full overflow-hidden">
                      <div
                        className="h-full rounded-full transition-all"
                        style={{
                          width: `${zone.fill_rate as number}%`,
                          background: (zone.fill_rate as number) >= 85 ? '#00E5A0' : (zone.fill_rate as number) >= 60 ? '#F5A623' : '#FF5F5F'
                        }}
                      />
                    </div>
                    <div className="flex items-center gap-4 mt-2 text-[10px] text-muted-2">
                      <span>Expected: {String(zone.expected_products)} products</span>
                      <span>Actual: {String(zone.actual_products)} products</span>
                      {(zone.revenue_loss as number) > 0 && (
                        <span className="text-coral">Loss: {formatCurrency(zone.revenue_loss as number)}/day</span>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </motion.div>
        </div>

        {/* Compliance Scores + Gaps */}
        <div className="space-y-6">
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
            <h3 className="heading text-sm mb-4">Store Compliance</h3>
            <ResponsiveContainer width="100%" height={200}>
              <BarChart data={(compliance || []).slice(0, 10)} layout="vertical">
                <XAxis type="number" domain={[0, 100]} tick={{ fill: '#5A607A', fontSize: 10 }} tickLine={false} />
                <YAxis dataKey="store_name" type="category" tick={{ fill: '#5A607A', fontSize: 9 }} tickLine={false} width={80} />
                <Tooltip contentStyle={{ background: '#0F1117', border: '1px solid #1E2030', borderRadius: 10, fontSize: 11 }} />
                <Bar dataKey="compliance_pct" radius={[0, 4, 4, 0]}>
                  {(compliance || []).slice(0, 10).map((_: unknown, i: number) => {
                    const val = ((compliance || []) as Array<Record<string, number>>)[i]?.compliance_pct || 0
                    return <Cell key={i} fill={val >= 85 ? '#00E5A0' : val >= 60 ? '#F5A623' : '#FF5F5F'} />
                  })}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </motion.div>

          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.2 }} className="card">
            <h3 className="heading text-sm mb-4 flex items-center gap-2">
              <AlertTriangle size={14} className="text-coral" /> Top Gaps
            </h3>
            <div className="space-y-2">
              {(gaps || []).slice(0, 5).map((gap: Record<string, unknown>, i: number) => (
                <div key={i} className="bg-s2 rounded-lg p-2">
                  <div className="text-xs font-semibold">{String(gap.zone)}</div>
                  <div className="text-[10px] text-muted-2">{String(gap.product)} — {String(gap.store)}</div>
                  <div className="text-[10px] text-coral font-azeret">{formatCurrency(gap.revenue_loss as number)}/day lost</div>
                </div>
              ))}
            </div>
          </motion.div>
        </div>
      </div>
    </div>
  )
}
