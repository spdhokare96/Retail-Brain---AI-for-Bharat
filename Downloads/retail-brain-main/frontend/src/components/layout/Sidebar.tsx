import { NavLink } from 'react-router-dom'
import { motion } from 'framer-motion'
import {
  LayoutDashboard, TrendingUp, Users, DollarSign, Newspaper,
  FlaskConical, Heart, Bot, Route, Brain, Zap, MessageCircle,
  Map, Eye, Mic, User, Play, Radio
} from 'lucide-react'
import clsx from 'clsx'

const iconMap: Record<string, React.ReactNode> = {
  LayoutDashboard: <LayoutDashboard size={18} />,
  Zap: <Zap size={18} />,
  TrendingUp: <TrendingUp size={18} />,
  Users: <Users size={18} />,
  DollarSign: <DollarSign size={18} />,
  Newspaper: <Newspaper size={18} />,
  FlaskConical: <FlaskConical size={18} />,
  Heart: <Heart size={18} />,
  Bot: <Bot size={18} />,
  Route: <Route size={18} />,
  MessageCircle: <MessageCircle size={18} />,
  Map: <Map size={18} />,
  Eye: <Eye size={18} />,
  Mic: <Mic size={18} />,
  User: <User size={18} />,
  Play: <Play size={18} />,
  Radio: <Radio size={18} />,
}

const navItems = [
  { path: '/', label: 'Command Center', icon: 'LayoutDashboard' },
  { path: '/actions', label: 'Action Engine', icon: 'Zap' },
  { path: '/forecast', label: 'Forecasting', icon: 'TrendingUp' },
  { path: '/customers', label: 'Customers', icon: 'Users' },
  { path: '/pricing', label: 'Pricing', icon: 'DollarSign' },
  { path: '/narrative', label: 'Narrative', icon: 'Newspaper' },
  { path: '/simulation', label: 'Simulation', icon: 'FlaskConical' },
  { path: '/emotion', label: 'Emotion', icon: 'Heart' },
  { path: '/advisor', label: 'AI Advisor', icon: 'Bot' },
  { path: '/routes', label: 'Routes', icon: 'Route' },
  { path: '/sentiment', label: 'Sentiment', icon: 'MessageCircle' },
  { path: '/competitors', label: 'Competitors', icon: 'Map' },
  { path: '/shelf', label: 'Shelf Vision', icon: 'Eye' },
  { path: '/voice', label: 'Voice', icon: 'Mic' },
  { path: '/onboarding', label: 'Retailer DNA', icon: 'User' },
  { path: '/live', label: 'Live Feed', icon: 'Radio' },
  { path: '/demo', label: 'Demo Story', icon: 'Play' },
]

export default function Sidebar() {
  return (
    <aside className="fixed left-0 top-0 bottom-0 w-16 bg-s1 border-r border-border flex flex-col items-center py-3 z-50 overflow-y-auto scrollbar-hide">
      <div className="mb-4 text-amber flex-shrink-0">
        <Brain size={24} />
      </div>

      <nav className="flex-1 flex flex-col gap-0.5 w-full px-2">
        {navItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            end={item.path === '/'}
            className={({ isActive }) =>
              clsx(
                'relative flex items-center justify-center w-12 h-10 rounded-xl transition-all group flex-shrink-0',
                isActive
                  ? 'bg-amber/10 text-amber'
                  : 'text-muted hover:text-text-primary hover:bg-s2'
              )
            }
          >
            {({ isActive }) => (
              <>
                {isActive && (
                  <motion.div
                    layoutId="sidebar-active"
                    className="absolute left-0 top-1/2 -translate-y-1/2 w-[3px] h-5 bg-amber rounded-r-full"
                  />
                )}
                {iconMap[item.icon]}
                <div className="absolute left-14 px-2 py-1 bg-s3 rounded-md text-xs text-text-primary whitespace-nowrap opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none z-50">
                  {item.label}
                </div>
              </>
            )}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}
