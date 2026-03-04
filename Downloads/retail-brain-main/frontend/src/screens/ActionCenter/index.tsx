import { motion } from 'framer-motion'
import { useActions, useActionSummary, useApproveAction, useRejectAction } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import StatCard from '../../components/shared/StatCard'
import ActionCard from '../../components/shared/ActionCard'
import { Zap, CheckCircle, Clock, AlertTriangle, Filter } from 'lucide-react'
import { useState } from 'react'

export default function ActionCenter() {
  const { data: actions, isLoading, refetch } = useActions()
  const { data: summary } = useActionSummary()
  const approve = useApproveAction()
  const reject = useRejectAction()
  const [filter, setFilter] = useState<string>('all')

  const handleApprove = (id: string) => {
    approve.mutate(id, { onSuccess: () => refetch() })
  }

  const handleReject = (id: string) => {
    reject.mutate(id, { onSuccess: () => refetch() })
  }

  const filteredActions = (actions || []).filter((a: Record<string, unknown>) => {
    if (filter === 'all') return true
    if (filter === 'pending') return a.status === 'pending'
    return a.type === filter
  })

  const pendingCount = (actions || []).filter((a: Record<string, unknown>) => a.status === 'pending').length

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="heading text-xl flex items-center gap-2">
            <Zap size={22} className="text-amber" /> Autonomous Action Engine
          </h1>
          <p className="text-xs text-muted-2 mt-1">AI-generated actions awaiting your approval. AI never executes without human consent.</p>
        </div>
        <div className="flex items-center gap-2">
          <span className="px-3 py-1.5 bg-amber/10 text-amber rounded-full text-xs font-azeret">
            {pendingCount} pending
          </span>
        </div>
      </div>

      {/* KPIs */}
      {summary && (
        <div className="grid grid-cols-4 gap-4">
          <StatCard
            label="Pending Actions"
            value={`${summary.pending || 0}`}
            icon={<Clock size={18} />}
            color="amber"
          />
          <StatCard
            label="Approved Today"
            value={`${summary.approved || 0}`}
            icon={<CheckCircle size={18} />}
            color="green"
          />
          <StatCard
            label="Critical Alerts"
            value={`${summary.critical || 0}`}
            icon={<AlertTriangle size={18} />}
            color="coral"
          />
          <StatCard
            label="Potential Revenue"
            value={`₹${((summary.total_revenue_impact || 0) / 1000).toFixed(0)}K`}
            icon={<Zap size={18} />}
            color="cyan"
          />
        </div>
      )}

      {/* Filter Tabs */}
      <div className="flex items-center gap-2">
        <Filter size={14} className="text-muted-2" />
        {['all', 'pending', 'purchase_order', 'promotion_draft', 'price_change', 'replenishment', 'store_alert'].map((f) => (
          <button
            key={f}
            onClick={() => setFilter(f)}
            className={`px-3 py-1 rounded-full text-xs transition-colors ${filter === f ? 'bg-amber/20 text-amber' : 'bg-s2 text-muted-2 hover:bg-s3'}`}
          >
            {f.replace('_', ' ')}
          </button>
        ))}
      </div>

      {/* Action Cards */}
      {isLoading ? (
        <ChartSkeleton />
      ) : (
        <div className="grid grid-cols-2 gap-4">
          {filteredActions.map((action: Record<string, unknown>) => (
            <ActionCard
              key={action.id as string}
              action={action as never}
              onApprove={handleApprove}
              onReject={handleReject}
            />
          ))}
          {filteredActions.length === 0 && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="col-span-2 card text-center py-12">
              <Zap size={32} className="text-muted mx-auto mb-3" />
              <p className="text-muted-2 text-sm">No actions match this filter</p>
            </motion.div>
          )}
        </div>
      )}
    </div>
  )
}
