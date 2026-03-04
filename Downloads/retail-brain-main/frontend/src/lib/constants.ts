export const API_BASE = import.meta.env.VITE_API_URL || ''
export const WS_BASE = import.meta.env.VITE_WS_URL || `ws://${window.location.host}`

export const CATEGORIES = ['Beauty', 'Clothing', 'Electronics', 'Home', 'Sports'] as const
export type Category = typeof CATEGORIES[number]

export const SEGMENTS = ['Loyal', 'Regular', 'Bargain Hunter', 'Inactive'] as const

export const NAV_ITEMS = [
  { path: '/', label: 'Command Center', icon: 'LayoutDashboard' },
  { path: '/forecast', label: 'Forecasting', icon: 'TrendingUp' },
  { path: '/customers', label: 'Customer Intelligence', icon: 'Users' },
  { path: '/pricing', label: 'Pricing Optimization', icon: 'DollarSign' },
  { path: '/narrative', label: 'Narrative Intelligence', icon: 'Newspaper' },
  { path: '/simulation', label: 'Simulation Studio', icon: 'FlaskConical' },
  { path: '/emotion', label: 'Emotional Commerce', icon: 'Heart' },
  { path: '/advisor', label: 'AI Advisor', icon: 'Bot' },
  { path: '/routes', label: 'Route Optimizer', icon: 'Route' },
] as const
