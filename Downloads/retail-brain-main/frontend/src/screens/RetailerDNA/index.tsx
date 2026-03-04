import { motion, AnimatePresence } from 'framer-motion'
import { useOnboardingQuestions, useRetailerProfile, usePersonalizedInsights, useSaveProfile } from '../../api/queries'
import StatCard from '../../components/shared/StatCard'
import { User, Target, TrendingUp, Shield, ChevronRight, Check, Sparkles } from 'lucide-react'
import { useState } from 'react'

export default function RetailerDNA() {
  const { data: questions } = useOnboardingQuestions()
  const { data: profile } = useRetailerProfile()
  const { data: insights } = usePersonalizedInsights()
  const saveProfile = useSaveProfile()
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [currentQ, setCurrentQ] = useState(0)
  const [showOnboarding, setShowOnboarding] = useState(false)

  const questionList = questions?.questions || []
  const hasProfile = profile && profile.name

  const handleAnswer = (questionId: string, answer: string) => {
    setAnswers(prev => ({ ...prev, [questionId]: answer }))
    if (currentQ < questionList.length - 1) {
      setCurrentQ(prev => prev + 1)
    } else {
      saveProfile.mutate({ answers: { ...answers, [questionId]: answer } })
      setShowOnboarding(false)
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="heading text-xl flex items-center gap-2">
            <User size={22} className="text-amber" /> Retailer DNA
          </h1>
          <p className="text-xs text-muted-2 mt-1">Your business profile powers personalized AI recommendations</p>
        </div>
        {hasProfile && (
          <button
            onClick={() => { setShowOnboarding(true); setCurrentQ(0); setAnswers({}) }}
            className="px-4 py-2 bg-amber/10 text-amber rounded-xl text-xs font-medium hover:bg-amber/20 transition-colors"
          >
            Re-run Onboarding
          </button>
        )}
      </div>

      {/* Onboarding Flow */}
      {(!hasProfile || showOnboarding) && questionList.length > 0 && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card max-w-2xl mx-auto">
          <div className="text-center mb-6">
            <div className="w-14 h-14 rounded-full bg-amber/10 flex items-center justify-center mx-auto mb-3">
              <Sparkles size={24} className="text-amber" />
            </div>
            <h2 className="heading text-lg">Let AI know your business</h2>
            <p className="text-xs text-muted-2 mt-1">Answer a few questions so we can personalize everything for you</p>
          </div>

          {/* Progress */}
          <div className="flex items-center gap-1 mb-6">
            {questionList.map((_: unknown, i: number) => (
              <div key={i} className={`h-1 flex-1 rounded-full ${i <= currentQ ? 'bg-amber' : 'bg-s3'}`} />
            ))}
          </div>

          <AnimatePresence mode="wait">
            <motion.div
              key={currentQ}
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -20 }}
            >
              {questionList[currentQ] && (() => {
                const q = questionList[currentQ] as Record<string, unknown>
                const opts = (q.options as string[]) || []
                const qType = q.type as string || 'text'
                const qId = q.id as string

                return (
                  <div>
                    <h3 className="text-sm font-semibold text-text-primary mb-4">{q.question as string}</h3>
                    {opts.length > 0 ? (
                      <div className="space-y-2">
                        {opts.map((opt: string) => (
                          <button
                            key={opt}
                            onClick={() => handleAnswer(qId, opt)}
                            className="w-full flex items-center justify-between p-3 bg-s2 rounded-xl hover:bg-amber/10 hover:border-amber/30 border border-transparent transition-all text-left"
                          >
                            <span className="text-xs">{opt}</span>
                            <ChevronRight size={14} className="text-muted" />
                          </button>
                        ))}
                      </div>
                    ) : (
                      <div className="flex gap-2">
                        <input
                          type={qType === 'number' ? 'number' : 'text'}
                          placeholder={`Enter your ${qType === 'number' ? 'number' : 'answer'}...`}
                          className="flex-1 bg-s2 rounded-xl px-4 py-3 text-xs text-text-primary placeholder-muted-2 border border-border focus:border-amber/50 outline-none"
                          onKeyDown={(e) => {
                            if (e.key === 'Enter' && (e.target as HTMLInputElement).value) {
                              handleAnswer(qId, (e.target as HTMLInputElement).value)
                            }
                          }}
                        />
                        <button
                          onClick={(e) => {
                            const input = (e.target as HTMLElement).parentElement?.querySelector('input') as HTMLInputElement
                            if (input?.value) handleAnswer(qId, input.value)
                          }}
                          className="px-4 py-3 bg-amber/10 text-amber rounded-xl text-xs font-medium hover:bg-amber/20 transition-colors"
                        >
                          Next <ChevronRight size={14} className="inline" />
                        </button>
                      </div>
                    )}
                  </div>
                )
              })()}
            </motion.div>
          </AnimatePresence>
        </motion.div>
      )}

      {/* Profile Display */}
      {hasProfile && !showOnboarding && (
        <>
          <div className="grid grid-cols-4 gap-4">
            <StatCard label="Business" value={profile.business_name || profile.name || '—'} icon={<User size={18} />} color="amber" />
            <StatCard label="Focus Category" value={profile.strongest_category || '—'} icon={<Target size={18} />} color="cyan" />
            <StatCard label="Stores" value={`${profile.store_count || '—'}`} icon={<TrendingUp size={18} />} color="green" />
            <StatCard label="City" value={profile.city || '—'} icon={<Shield size={18} />} color="coral" />
          </div>

          {/* Profile Details */}
          <div className="grid grid-cols-2 gap-6">
            <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="card">
              <h3 className="heading text-base mb-4">Business Profile</h3>
              <div className="space-y-3">
                {Object.entries(profile as Record<string, unknown>).filter(([k]) => !['id', 'created_at'].includes(k)).map(([key, value]) => (
                  <div key={key} className="flex items-center justify-between bg-s2 rounded-lg p-3">
                    <span className="text-xs text-muted-2 capitalize">{key.replace(/_/g, ' ')}</span>
                    <span className="text-xs font-azeret text-text-primary">{String(value)}</span>
                  </div>
                ))}
              </div>
            </motion.div>

            {/* Personalized Insights */}
            <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.1 }} className="card">
              <h3 className="heading text-base mb-4 flex items-center gap-2">
                <Sparkles size={16} className="text-amber" /> AI Insights for You
              </h3>
              <div className="space-y-3">
                {(insights || []).map((insight: Record<string, unknown>, i: number) => (
                  <div key={i} className="bg-s2 rounded-xl p-4 border-l-2 border-amber">
                    <div className="flex items-center gap-2 mb-1">
                      <span className={`text-[10px] px-2 py-0.5 rounded-full font-azeret uppercase ${(insight.priority as string) === 'high' ? 'bg-coral/15 text-coral' : 'bg-cyan/15 text-cyan'}`}>
                        {String(insight.priority)}
                      </span>
                      <span className="text-xs font-semibold">{String(insight.title)}</span>
                    </div>
                    <p className="text-[10px] text-muted-2 mt-1">{String(insight.description)}</p>
                    <div className="flex items-center gap-1 mt-2">
                      <Check size={10} className="text-green" />
                      <span className="text-[10px] text-green">{String(insight.action)}</span>
                    </div>
                  </div>
                ))}
              </div>
            </motion.div>
          </div>
        </>
      )}
    </div>
  )
}
