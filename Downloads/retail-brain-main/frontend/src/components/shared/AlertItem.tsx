import { motion } from 'framer-motion'
import { AlertTriangle, AlertCircle, Info, Zap } from 'lucide-react'
import clsx from 'clsx'
import { severityColors } from '../../lib/colors'

interface AlertItemProps {
  title: string
  body: string
  severity: string
  type: string
  created_at: string
}

const iconMap: Record<string, React.ReactNode> = {
  anomaly: <Zap size={16} />,
  stockout: <AlertTriangle size={16} />,
  churn: <AlertCircle size={16} />,
  pricing: <Info size={16} />,
  narrative: <Info size={16} />,
}

export default function AlertItem({ title, body, severity, type, created_at }: AlertItemProps) {
  const color = severityColors[severity] || severityColors.low

  return (
    <motion.div
      initial={{ opacity: 0, x: -10 }}
      animate={{ opacity: 1, x: 0 }}
      className="flex items-start gap-3 py-3 border-b border-border last:border-0"
    >
      <div
        className="mt-1 p-1.5 rounded-md flex-shrink-0"
        style={{ backgroundColor: `${color}15`, color }}
      >
        {iconMap[type] || <Info size={16} />}
      </div>
      <div className="flex-1 min-w-0">
        <p className="text-sm text-text-primary font-medium leading-tight">{title}</p>
        <p className="text-xs text-muted-2 mt-1 line-clamp-2">{body}</p>
      </div>
      <span
        className={clsx(
          'text-[10px] font-azeret uppercase px-2 py-0.5 rounded-full flex-shrink-0',
        )}
        style={{ backgroundColor: `${color}20`, color }}
      >
        {severity}
      </span>
    </motion.div>
  )
}
