import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Sidebar from './components/layout/Sidebar'
import Topbar from './components/layout/Topbar'
import CommandCenter from './screens/CommandCenter'
import Forecasting from './screens/Forecasting'
import CustomerIntelligence from './screens/CustomerIntelligence'
import PricingOptimization from './screens/PricingOptimization'
import NarrativeIntelligence from './screens/NarrativeIntelligence'
import SimulationStudio from './screens/SimulationStudio'
import EmotionalCommerce from './screens/EmotionalCommerce'
import AIAdvisor from './screens/AIAdvisor'
import RouteOptimizer from './screens/RouteOptimizer'
import ActionCenter from './screens/ActionCenter'
import SentimentIntel from './screens/SentimentIntel'
import CompetitorMap from './screens/CompetitorMap'
import ShelfVision from './screens/ShelfVision'
import VoiceAssistant from './screens/VoiceAssistant'
import RetailerDNA from './screens/RetailerDNA'
import DemoStory from './screens/DemoStory'
import LiveFeed from './screens/LiveFeed'

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-bg">
        <Sidebar />
        <Topbar />
        <main className="ml-16 mt-[52px] p-6 min-h-[calc(100vh-52px)]">
          <Routes>
            <Route path="/" element={<CommandCenter />} />
            <Route path="/actions" element={<ActionCenter />} />
            <Route path="/forecast" element={<Forecasting />} />
            <Route path="/customers" element={<CustomerIntelligence />} />
            <Route path="/pricing" element={<PricingOptimization />} />
            <Route path="/narrative" element={<NarrativeIntelligence />} />
            <Route path="/simulation" element={<SimulationStudio />} />
            <Route path="/emotion" element={<EmotionalCommerce />} />
            <Route path="/advisor" element={<AIAdvisor />} />
            <Route path="/routes" element={<RouteOptimizer />} />
            <Route path="/sentiment" element={<SentimentIntel />} />
            <Route path="/competitors" element={<CompetitorMap />} />
            <Route path="/shelf" element={<ShelfVision />} />
            <Route path="/voice" element={<VoiceAssistant />} />
            <Route path="/onboarding" element={<RetailerDNA />} />
            <Route path="/demo" element={<DemoStory />} />
            <Route path="/live" element={<LiveFeed />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
