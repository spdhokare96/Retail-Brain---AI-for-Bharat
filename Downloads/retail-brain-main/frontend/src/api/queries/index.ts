import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import api from '../client'

// ── Dashboard ─────────────────────────────────────────
export const useDashboardKPIs = () =>
  useQuery({ queryKey: ['dashboard', 'kpis'], queryFn: () => api.get('/api/dashboard/kpis').then(r => r.data), refetchInterval: 8000 })

export const useDashboardAlerts = () =>
  useQuery({ queryKey: ['dashboard', 'alerts'], queryFn: () => api.get('/api/dashboard/alerts').then(r => r.data), refetchInterval: 15000 })

export const useModelHealth = () =>
  useQuery({ queryKey: ['dashboard', 'model-health'], queryFn: () => api.get('/api/dashboard/model-health').then(r => r.data), refetchInterval: 30000 })

export const useRegionalSnapshot = () =>
  useQuery({ queryKey: ['dashboard', 'regional'], queryFn: () => api.get('/api/dashboard/regional-snapshot').then(r => r.data), refetchInterval: 15000 })

export const useSalesTrend = () =>
  useQuery({ queryKey: ['dashboard', 'sales-trend'], queryFn: () => api.get('/api/dashboard/sales-trend').then(r => r.data), refetchInterval: 10000 })

// ── Forecast ──────────────────────────────────────────
export const useWeeklyForecast = () =>
  useQuery({ queryKey: ['forecast', 'weekly'], queryFn: () => api.get('/api/forecast/weekly').then(r => r.data) })

export const useCategoryForecast = (category: string) =>
  useQuery({ queryKey: ['forecast', 'category', category], queryFn: () => api.get(`/api/forecast/category/${category}`).then(r => r.data), enabled: !!category })

export const useForecastAccuracy = () =>
  useQuery({ queryKey: ['forecast', 'accuracy'], queryFn: () => api.get('/api/forecast/accuracy').then(r => r.data) })

export const useForecastSignals = () =>
  useQuery({ queryKey: ['forecast', 'signals'], queryFn: () => api.get('/api/forecast/signals').then(r => r.data) })

// ── Customers ─────────────────────────────────────────
export const useCustomerSegments = () =>
  useQuery({ queryKey: ['customers', 'segments'], queryFn: () => api.get('/api/customers/segments').then(r => r.data) })

export const useChurnData = () =>
  useQuery({ queryKey: ['customers', 'churn'], queryFn: () => api.get('/api/customers/churn').then(r => r.data) })

export const useCLVData = () =>
  useQuery({ queryKey: ['customers', 'clv'], queryFn: () => api.get('/api/customers/clv').then(r => r.data) })

export const useAffinity = () =>
  useQuery({ queryKey: ['customers', 'affinity'], queryFn: () => api.get('/api/customers/affinity').then(r => r.data) })

export const useRecommendations = () =>
  useQuery({ queryKey: ['customers', 'recommendations'], queryFn: () => api.get('/api/customers/recommendations').then(r => r.data) })

// ── Pricing ───────────────────────────────────────────
export const useElasticity = () =>
  useQuery({ queryKey: ['pricing', 'elasticity'], queryFn: () => api.get('/api/pricing/elasticity').then(r => r.data) })

export const useOptimalDiscounts = () =>
  useQuery({ queryKey: ['pricing', 'discounts'], queryFn: () => api.get('/api/pricing/optimal-discounts').then(r => r.data) })

export const useDiscountSensitivity = () =>
  useQuery({ queryKey: ['pricing', 'sensitivity'], queryFn: () => api.get('/api/pricing/sensitivity').then(r => r.data) })

export const usePricingTiming = () =>
  useQuery({ queryKey: ['pricing', 'timing'], queryFn: () => api.get('/api/pricing/timing').then(r => r.data) })

export const useCannibalization = () =>
  useQuery({ queryKey: ['pricing', 'cannibalization'], queryFn: () => api.get('/api/pricing/cannibalization').then(r => r.data) })

export const useRLRecommendations = () =>
  useQuery({ queryKey: ['pricing', 'rl-recs'], queryFn: () => api.get('/api/pricing/rl-recommendations').then(r => r.data) })

export const useRLStatus = () =>
  useQuery({ queryKey: ['pricing', 'rl-status'], queryFn: () => api.get('/api/pricing/rl-status').then(r => r.data), refetchInterval: 5000 })

// ── Narrative ─────────────────────────────────────────
export const useNarrativeSignals = () =>
  useQuery({ queryKey: ['narrative', 'signals'], queryFn: () => api.get('/api/narrative/signals').then(r => r.data) })

export const useNewsFeed = () =>
  useQuery({ queryKey: ['narrative', 'news'], queryFn: () => api.get('/api/narrative/news-feed').then(r => r.data) })

// ── Simulation ────────────────────────────────────────
export const useScenarios = () =>
  useQuery({ queryKey: ['simulation', 'scenarios'], queryFn: () => api.get('/api/simulation/scenarios').then(r => r.data) })

export const useRunSimulation = () =>
  useMutation({ mutationFn: (params: Record<string, unknown>) => api.post('/api/simulation/run', params).then(r => r.data) })

// ── Emotion ───────────────────────────────────────────
export const useEmotionDistribution = () =>
  useQuery({ queryKey: ['emotion', 'distribution'], queryFn: () => api.get('/api/emotion/distribution').then(r => r.data) })

export const useEmotionProducts = () =>
  useQuery({ queryKey: ['emotion', 'products'], queryFn: () => api.get('/api/emotion/products').then(r => r.data) })

export const useEmotionTimeline = () =>
  useQuery({ queryKey: ['emotion', 'timeline'], queryFn: () => api.get('/api/emotion/timeline').then(r => r.data) })

// ── Advisor ───────────────────────────────────────────
export const useAdvisorQuery = () =>
  useMutation({ mutationFn: (params: { query: string; mode?: string }) => api.post('/api/advisor/query', params).then(r => r.data) })

// ── Routes ────────────────────────────────────────────
export const useOptimizedRoutes = () =>
  useQuery({ queryKey: ['routes', 'optimized'], queryFn: () => api.get('/api/routes/optimized').then(r => r.data) })

export const useTransfers = () =>
  useQuery({ queryKey: ['routes', 'transfers'], queryFn: () => api.get('/api/routes/transfers').then(r => r.data) })

// ── Actions (Autonomous Engine) ──────────────────────
export const useActions = () =>
  useQuery({ queryKey: ['actions'], queryFn: () => api.get('/api/actions').then(r => r.data), refetchInterval: 10000 })

export const useActionSummary = () =>
  useQuery({ queryKey: ['actions', 'summary'], queryFn: () => api.get('/api/actions/summary').then(r => r.data), refetchInterval: 10000 })

export const usePendingActions = () =>
  useQuery({ queryKey: ['actions', 'pending'], queryFn: () => api.get('/api/actions/pending').then(r => r.data), refetchInterval: 10000 })

export const useApproveAction = () => {
  const qc = useQueryClient()
  return useMutation({
    mutationFn: (id: string) => api.post(`/api/actions/${id}/approve`).then(r => r.data),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ['actions'] }) },
  })
}

export const useRejectAction = () => {
  const qc = useQueryClient()
  return useMutation({
    mutationFn: (id: string) => api.post(`/api/actions/${id}/reject`).then(r => r.data),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ['actions'] }) },
  })
}

// ── Sentiment ────────────────────────────────────────
export const useStoreSentiment = () =>
  useQuery({ queryKey: ['sentiment', 'stores'], queryFn: () => api.get('/api/sentiment/stores').then(r => r.data), refetchInterval: 12000 })

export const useSentimentTimeline = () =>
  useQuery({ queryKey: ['sentiment', 'timeline'], queryFn: () => api.get('/api/sentiment/timeline').then(r => r.data) })

export const useSentimentAlerts = () =>
  useQuery({ queryKey: ['sentiment', 'alerts'], queryFn: () => api.get('/api/sentiment/alerts').then(r => r.data), refetchInterval: 15000 })

export const useSentimentCorrelations = () =>
  useQuery({ queryKey: ['sentiment', 'correlations'], queryFn: () => api.get('/api/sentiment/correlations').then(r => r.data) })

// ── Competitor Intelligence ──────────────────────────
export const useCompetitorMap = () =>
  useQuery({ queryKey: ['competitor', 'map'], queryFn: () => api.get('/api/competitor/map').then(r => r.data) })

export const useCompetitorAlerts = () =>
  useQuery({ queryKey: ['competitor', 'alerts'], queryFn: () => api.get('/api/competitor/alerts').then(r => r.data), refetchInterval: 20000 })

export const usePriceSignals = () =>
  useQuery({ queryKey: ['competitor', 'price-signals'], queryFn: () => api.get('/api/competitor/price-signals').then(r => r.data), refetchInterval: 15000 })

export const useCompetitiveLandscape = () =>
  useQuery({ queryKey: ['competitor', 'landscape'], queryFn: () => api.get('/api/competitor/landscape').then(r => r.data) })

// ── Shelf Intelligence ───────────────────────────────
export const usePlanogramStatus = () =>
  useQuery({ queryKey: ['shelf', 'planogram'], queryFn: () => api.get('/api/shelf/planogram').then(r => r.data) })

export const useShelfGaps = () =>
  useQuery({ queryKey: ['shelf', 'gaps'], queryFn: () => api.get('/api/shelf/gaps').then(r => r.data) })

export const useComplianceScores = () =>
  useQuery({ queryKey: ['shelf', 'compliance'], queryFn: () => api.get('/api/shelf/compliance').then(r => r.data) })

// ── Voice Assistant ──────────────────────────────────
export const useVoiceQuery = () =>
  useMutation({ mutationFn: (params: { query: string; store_id?: string }) => api.post('/api/voice/query', params).then(r => r.data) })

export const useVoiceSuggestions = () =>
  useQuery({ queryKey: ['voice', 'suggestions'], queryFn: () => api.get('/api/voice/suggestions').then(r => r.data) })

// ── Retailer DNA / Onboarding ────────────────────────
export const useOnboardingQuestions = () =>
  useQuery({ queryKey: ['onboarding', 'questions'], queryFn: () => api.get('/api/onboarding/questions').then(r => r.data) })

export const useRetailerProfile = () =>
  useQuery({ queryKey: ['onboarding', 'profile'], queryFn: () => api.get('/api/onboarding/profile').then(r => r.data) })

export const usePersonalizedInsights = () =>
  useQuery({ queryKey: ['onboarding', 'insights'], queryFn: () => api.get('/api/onboarding/insights').then(r => r.data) })

export const useSaveProfile = () => {
  const qc = useQueryClient()
  return useMutation({
    mutationFn: (params: { answers: Record<string, string> }) => api.post('/api/onboarding/profile', params).then(r => r.data),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ['onboarding', 'profile'] })
      qc.invalidateQueries({ queryKey: ['onboarding', 'insights'] })
    },
  })
}

// ── Demo Story Mode ──────────────────────────────────
export const useDemoStages = () =>
  useQuery({ queryKey: ['demo', 'stages'], queryFn: () => api.get('/api/demo/stages').then(r => r.data) })

export const useDemoKPIComparison = () =>
  useQuery({ queryKey: ['demo', 'kpi-comparison'], queryFn: () => api.get('/api/demo/kpi-comparison').then(r => r.data) })

export const useAdvanceDemo = () => {
  const qc = useQueryClient()
  return useMutation({
    mutationFn: (stage: number) => api.post(`/api/demo/advance/${stage}`).then(r => r.data),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ['demo'] })
    },
  })
}

// ── Anomaly + Innovative Features ────────────────────
export const useDemandAnomalies = () =>
  useQuery({ queryKey: ['anomaly', 'demand'], queryFn: () => api.get('/api/anomaly/demand').then(r => r.data) })

export const useDeadInventory = () =>
  useQuery({ queryKey: ['anomaly', 'dead-inventory'], queryFn: () => api.get('/api/anomaly/dead-inventory').then(r => r.data) })

export const useStoreFatigue = () =>
  useQuery({ queryKey: ['anomaly', 'store-fatigue'], queryFn: () => api.get('/api/anomaly/store-fatigue').then(r => r.data) })

export const useWeatherDemand = () =>
  useQuery({ queryKey: ['anomaly', 'weather-demand'], queryFn: () => api.get('/api/anomaly/weather-demand').then(r => r.data) })

// ── Dynamic Retail Data ──────────────────────────────
export const useRetailHierarchy = () =>
  useQuery({ queryKey: ['retail', 'hierarchy'], queryFn: () => api.get('/api/retail/hierarchy').then(r => r.data) })

export const useDynamicProducts = () =>
  useQuery({ queryKey: ['retail', 'products'], queryFn: () => api.get('/api/retail/products').then(r => r.data) })

export const useDynamicStores = () =>
  useQuery({ queryKey: ['retail', 'stores'], queryFn: () => api.get('/api/retail/stores').then(r => r.data) })

// ── Live Data Engine ─────────────────────────────────
export const useLiveEvents = () =>
  useQuery({ queryKey: ['live', 'events'], queryFn: () => api.get('/api/live/events?limit=30').then(r => r.data), refetchInterval: 3000 })

export const useLiveStats = () =>
  useQuery({ queryKey: ['live', 'stats'], queryFn: () => api.get('/api/live/stats').then(r => r.data), refetchInterval: 3000 })

export const useLiveScenarios = () =>
  useQuery({ queryKey: ['live', 'scenarios'], queryFn: () => api.get('/api/live/scenarios').then(r => r.data) })

export const useGenerateEvents = () => {
  const qc = useQueryClient()
  return useMutation({
    mutationFn: (count: number) => api.post(`/api/live/generate?count=${count}`).then(r => r.data),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ['live', 'events'] })
      qc.invalidateQueries({ queryKey: ['live', 'stats'] })
    },
  })
}

export const useInjectEvent = () => {
  const qc = useQueryClient()
  return useMutation({
    mutationFn: (params: { event_type: string; title: string; detail: string; severity: string }) => api.post('/api/live/inject', params).then(r => r.data),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ['live', 'events'] })
      qc.invalidateQueries({ queryKey: ['live', 'stats'] })
    },
  })
}

export const useInjectScenario = () => {
  const qc = useQueryClient()
  return useMutation({
    mutationFn: (scenario: string) => api.post('/api/live/scenario', { scenario }).then(r => r.data),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ['live', 'events'] })
      qc.invalidateQueries({ queryKey: ['live', 'stats'] })
    },
  })
}
