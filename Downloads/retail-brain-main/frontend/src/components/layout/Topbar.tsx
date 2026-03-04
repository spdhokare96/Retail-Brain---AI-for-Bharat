import { useLocation } from 'react-router-dom'
import { Activity } from 'lucide-react'

const titleMap: Record<string, string> = {
  '/': 'Command Center',
  '/forecast': 'Demand Forecasting',
  '/customers': 'Customer Intelligence',
  '/pricing': 'Pricing Optimization',
  '/narrative': 'Narrative Intelligence',
  '/simulation': 'Simulation Studio',
  '/emotion': 'Emotional Commerce',
  '/advisor': 'AI Advisor',
  '/routes': 'Route Optimizer',
}

export default function Topbar() {
  const { pathname } = useLocation()
  const title = titleMap[pathname] || 'Retail Brain OS'

  return (
    <header className="fixed top-0 left-16 right-0 h-[52px] bg-s1/80 backdrop-blur-md border-b border-border flex items-center justify-between px-6 z-40">
      <div className="flex items-center gap-3">
        <h1 className="font-syne text-lg font-bold text-text-primary">{title}</h1>
      </div>

      <div className="flex items-center gap-4">
        <div className="flex items-center gap-2 px-3 py-1 bg-green/10 rounded-full">
          <Activity size={12} className="text-green" />
          <span className="text-xs font-azeret text-green">LIVE</span>
        </div>
        <div className="text-xs text-muted-2 font-azeret">
          FreshMart India
        </div>
      </div>
    </header>
  )
}
