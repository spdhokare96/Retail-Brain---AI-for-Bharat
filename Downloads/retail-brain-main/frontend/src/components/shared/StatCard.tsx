import { motion } from 'framer-motion'
import clsx from 'clsx'

interface StatCardProps {
  label: string
  value: string
  trend?: string
  trendUp?: boolean
  icon?: React.ReactNode
  color?: 'amber' | 'cyan' | 'coral' | 'green' | 'purple'
}

const glowMap = {
  amber: 'glow-amber',
  cyan: 'glow-cyan',
  coral: 'glow-coral',
  green: 'glow-green',
  purple: '',
}

const colorMap = {
  amber: 'text-amber',
  cyan: 'text-cyan',
  coral: 'text-coral',
  green: 'text-green',
  purple: 'text-purple',
}

export default function StatCard({ label, value, trend, trendUp, icon, color = 'amber' }: StatCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className={clsx('card', glowMap[color])}
    >
      <div className="flex items-start justify-between mb-3">
        <span className="text-muted-2 text-sm font-jakarta">{label}</span>
        {icon && <span className={colorMap[color]}>{icon}</span>}
      </div>
      <div className={clsx('stat-number', colorMap[color])}>{value}</div>
      {trend && (
        <div className={clsx('text-xs mt-2 font-azeret', trendUp ? 'text-green' : 'text-coral')}>
          {trend}
        </div>
      )}
    </motion.div>
  )
}
