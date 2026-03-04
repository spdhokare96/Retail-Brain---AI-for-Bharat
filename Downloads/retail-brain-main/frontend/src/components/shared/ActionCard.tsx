import { motion } from 'framer-motion'
import { Check, X, AlertTriangle, ShoppingCart, Tag, DollarSign, Package, Users, Bell, ChevronDown, ChevronUp } from 'lucide-react'
import { useState } from 'react'
import { formatCurrency } from '../../lib/formatters'

interface ReasoningStep {
  step: number
  observation: string
  logic: string
  data_point: string
}

interface ActionCardData {
  id: string
  type: string
  priority: string
  status: string
  title: string
  description: string
  reasoning_chain: ReasoningStep[]
  expected_impact: {
    revenue_impact: number
    cost_impact: number
    risk_level: string
    confidence: number
  }
  prepared_execution: Record<string, unknown>
  created_at: string
  category: string
  affected_stores: string[]
  affected_products: string[]
}

interface ActionCardProps {
  action: ActionCardData
  onApprove?: (id: string) => void
  onReject?: (id: string) => void
}

const typeIcons: Record<string, React.ReactNode> = {
  purchase_order: <ShoppingCart size={16} />,
  promotion_draft: <Tag size={16} />,
  price_change: <DollarSign size={16} />,
  replenishment: <Package size={16} />,
  staff_allocation: <Users size={16} />,
  store_alert: <Bell size={16} />,
}

const priorityColors: Record<string, string> = {
  critical: 'bg-coral/20 text-coral border-coral/30',
  high: 'bg-amber/20 text-amber border-amber/30',
  medium: 'bg-cyan/20 text-cyan border-cyan/30',
  low: 'bg-green/20 text-green border-green/30',
}

const priorityDots: Record<string, string> = {
  critical: 'bg-coral',
  high: 'bg-amber',
  medium: 'bg-cyan',
  low: 'bg-green',
}

export default function ActionCard({ action, onApprove, onReject }: ActionCardProps) {
  const [expanded, setExpanded] = useState(false)

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="card border border-border/50 hover:border-amber/30 transition-colors"
    >
      {/* Header */}
      <div className="flex items-start justify-between mb-3">
        <div className="flex items-center gap-2">
          <div className={`w-2 h-2 rounded-full ${priorityDots[action.priority] || 'bg-muted'}`} />
          <span className="text-amber">{typeIcons[action.type] || <AlertTriangle size={16} />}</span>
          <h4 className="font-semibold text-sm text-text-primary">{action.title}</h4>
        </div>
        <span className={`text-[10px] px-2 py-0.5 rounded-full border font-azeret uppercase ${priorityColors[action.priority] || ''}`}>
          {action.priority}
        </span>
      </div>

      <p className="text-xs text-muted-2 mb-3">{action.description}</p>

      {/* Impact Preview */}
      <div className="grid grid-cols-3 gap-2 mb-3">
        <div className="bg-s2 rounded-lg p-2 text-center">
          <div className="text-[10px] text-muted-2">Revenue Impact</div>
          <div className={`text-xs font-azeret font-bold ${action.expected_impact.revenue_impact >= 0 ? 'text-green' : 'text-coral'}`}>
            {action.expected_impact.revenue_impact >= 0 ? '+' : ''}{formatCurrency(action.expected_impact.revenue_impact)}
          </div>
        </div>
        <div className="bg-s2 rounded-lg p-2 text-center">
          <div className="text-[10px] text-muted-2">Risk</div>
          <div className={`text-xs font-azeret font-bold ${action.expected_impact.risk_level === 'low' ? 'text-green' : action.expected_impact.risk_level === 'high' ? 'text-coral' : 'text-amber'}`}>
            {action.expected_impact.risk_level}
          </div>
        </div>
        <div className="bg-s2 rounded-lg p-2 text-center">
          <div className="text-[10px] text-muted-2">Confidence</div>
          <div className="text-xs font-azeret font-bold text-cyan">
            {action.expected_impact.confidence}%
          </div>
        </div>
      </div>

      {/* Reasoning Chain Toggle */}
      <button
        onClick={() => setExpanded(!expanded)}
        className="w-full flex items-center justify-between py-2 px-3 bg-s2 rounded-lg text-xs text-muted-2 hover:bg-s3 transition-colors mb-3"
      >
        <span className="font-medium">AI Reasoning ({action.reasoning_chain.length} steps)</span>
        {expanded ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
      </button>

      {/* Reasoning Chain */}
      {expanded && (
        <motion.div
          initial={{ opacity: 0, height: 0 }}
          animate={{ opacity: 1, height: 'auto' }}
          className="mb-3 space-y-2"
        >
          {action.reasoning_chain.map((step) => (
            <div key={step.step} className="flex gap-3 items-start">
              <div className="flex-shrink-0 w-6 h-6 rounded-full bg-amber/20 text-amber flex items-center justify-center text-[10px] font-azeret font-bold mt-0.5">
                {step.step}
              </div>
              <div className="flex-1 min-w-0">
                <p className="text-xs text-text-primary">{step.observation}</p>
                <p className="text-[10px] text-muted-2 mt-0.5">{step.logic}</p>
                <span className="text-[10px] font-azeret text-cyan">{step.data_point}</span>
              </div>
            </div>
          ))}
        </motion.div>
      )}

      {/* Affected Items */}
      {(action.affected_stores.length > 0 || action.affected_products.length > 0) && (
        <div className="flex flex-wrap gap-1 mb-3">
          {action.affected_stores.slice(0, 3).map((s) => (
            <span key={s} className="text-[9px] px-1.5 py-0.5 bg-s2 rounded text-muted-2 font-azeret">{s}</span>
          ))}
          {action.affected_products.slice(0, 3).map((p) => (
            <span key={p} className="text-[9px] px-1.5 py-0.5 bg-amber/10 rounded text-amber font-azeret">{p}</span>
          ))}
        </div>
      )}

      {/* Action Buttons */}
      {action.status === 'pending' && (
        <div className="flex gap-2">
          <button
            onClick={() => onApprove?.(action.id)}
            className="flex-1 py-2 bg-green/10 text-green rounded-lg text-xs font-medium flex items-center justify-center gap-1.5 hover:bg-green/20 transition-colors"
          >
            <Check size={14} /> Approve
          </button>
          <button
            onClick={() => onReject?.(action.id)}
            className="flex-1 py-2 bg-coral/10 text-coral rounded-lg text-xs font-medium flex items-center justify-center gap-1.5 hover:bg-coral/20 transition-colors"
          >
            <X size={14} /> Reject
          </button>
        </div>
      )}

      {action.status === 'approved' && (
        <div className="py-2 bg-green/10 text-green rounded-lg text-xs font-medium text-center">
          Approved — Executing
        </div>
      )}

      {action.status === 'rejected' && (
        <div className="py-2 bg-s2 text-muted rounded-lg text-xs font-medium text-center">
          Rejected
        </div>
      )}
    </motion.div>
  )
}
