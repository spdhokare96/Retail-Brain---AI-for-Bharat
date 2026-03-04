import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { useAdvisorQuery } from '../../api/queries'
import { Bot, Send, Zap, Clock, ArrowRight } from 'lucide-react'
import { colors } from '../../lib/colors'

const quickPrompts = [
  "Which customers are most likely to churn?",
  "What's the optimal discount for Electronics this week?",
  "Why did revenue dip last Monday?",
  "Which stores should get the Diwali promotion?",
  "What's FreshMart's forecast for next 7 days?",
  "Show me the RL agent pricing recommendations",
]

interface Message {
  role: 'user' | 'assistant'
  content: string
  confidence?: number
  reasoning?: string[]
  regret?: Record<string, unknown>
}

export default function AIAdvisor() {
  const [input, setInput] = useState('')
  const [messages, setMessages] = useState<Message[]>([])
  const mutation = useAdvisorQuery()

  const handleSend = async (query?: string) => {
    const q = query || input
    if (!q.trim()) return

    const userMsg: Message = { role: 'user', content: q }
    setMessages(prev => [...prev, userMsg])
    setInput('')

    try {
      const result = await mutation.mutateAsync({ query: q, mode: 'causal_analysis' })
      const assistantMsg: Message = {
        role: 'assistant',
        content: result.response,
        confidence: result.confidence,
        reasoning: result.reasoning_chain,
        regret: result.regret_analysis,
      }
      setMessages(prev => [...prev, assistantMsg])
    } catch {
      setMessages(prev => [...prev, { role: 'assistant', content: 'Failed to get response. Please try again.' }])
    }
  }

  return (
    <div className="h-[calc(100vh-100px)] flex flex-col">
      {/* Mode Indicator */}
      <div className="flex items-center gap-3 mb-4">
        <div className="flex items-center gap-2 px-3 py-1.5 bg-amber/10 rounded-full border border-amber/20">
          <Zap size={14} className="text-amber" />
          <span className="text-xs text-amber font-azeret">Causal Analysis</span>
        </div>
        <div className="flex items-center gap-2 px-3 py-1.5 bg-cyan/10 rounded-full border border-cyan/20">
          <Clock size={14} className="text-cyan" />
          <span className="text-xs text-cyan font-azeret">Regret Minimization</span>
        </div>
      </div>

      {/* Chat Messages */}
      <div className="flex-1 overflow-y-auto space-y-4 mb-4">
        {messages.length === 0 && (
          <div className="text-center py-12">
            <Bot size={48} className="text-amber/30 mx-auto mb-4" />
            <h3 className="heading text-lg mb-2">Ask Retail Brain Anything</h3>
            <p className="text-sm text-muted-2 mb-6">
              I have access to all pipeline outputs: forecasts, segments, pricing, churn predictions, and more.
            </p>
            <div className="grid grid-cols-2 gap-2 max-w-2xl mx-auto">
              {quickPrompts.map((prompt) => (
                <button
                  key={prompt}
                  onClick={() => handleSend(prompt)}
                  className="text-left p-3 bg-s1 border border-border rounded-xl text-xs text-muted-2 hover:text-text-primary hover:border-amber/30 transition-all"
                >
                  {prompt}
                </button>
              ))}
            </div>
          </div>
        )}

        <AnimatePresence>
          {messages.map((msg, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div className={`max-w-[80%] ${msg.role === 'user' ? 'bg-amber/10 border-amber/20' : 'bg-s1 border-border'} border rounded-2xl p-4`}>
                {msg.role === 'assistant' && (
                  <div className="flex items-center gap-2 mb-2">
                    <Bot size={14} className="text-amber" />
                    <span className="text-[10px] text-amber font-azeret">RETAIL BRAIN</span>
                    {msg.confidence && (
                      <span className="text-[10px] text-muted-2 font-azeret ml-auto">
                        Confidence: {(msg.confidence * 100).toFixed(0)}%
                      </span>
                    )}
                  </div>
                )}

                <div className="text-sm leading-relaxed whitespace-pre-wrap">{msg.content}</div>

                {/* Reasoning Chain */}
                {msg.reasoning && (
                  <div className="mt-3 pt-3 border-t border-border">
                    <p className="text-[10px] text-muted-2 mb-2">REASONING CHAIN</p>
                    {msg.reasoning.map((step, j) => (
                      <div key={j} className="flex items-start gap-2 mb-1">
                        <span className="text-[10px] font-azeret text-amber">{j + 1}.</span>
                        <span className="text-[10px] text-muted-2">{step}</span>
                      </div>
                    ))}
                  </div>
                )}

                {/* Regret Analysis */}
                {msg.regret && (
                  <div className="mt-3 grid grid-cols-2 gap-2">
                    <div className={`p-2 rounded-lg ${
                      (msg.regret as Record<string, unknown>).recommendation === 'act_now'
                        ? 'bg-green/10 border border-green/20'
                        : 'bg-s2 border border-border'
                    }`}>
                      <p className="text-[10px] font-semibold text-green mb-1">ACT NOW</p>
                      <p className="text-[10px]">{(msg.regret.act_now as Record<string, string>)?.expected_value}</p>
                      <p className="text-[9px] text-muted-2">{(msg.regret.act_now as Record<string, string>)?.risk}</p>
                    </div>
                    <div className={`p-2 rounded-lg ${
                      (msg.regret as Record<string, unknown>).recommendation === 'wait'
                        ? 'bg-amber/10 border border-amber/20'
                        : 'bg-s2 border border-border'
                    }`}>
                      <p className="text-[10px] font-semibold text-amber mb-1">WAIT</p>
                      <p className="text-[10px]">{(msg.regret.wait as Record<string, string>)?.expected_value}</p>
                      <p className="text-[9px] text-muted-2">{(msg.regret.wait as Record<string, string>)?.risk}</p>
                    </div>
                  </div>
                )}
              </div>
            </motion.div>
          ))}
        </AnimatePresence>

        {mutation.isPending && (
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex justify-start">
            <div className="bg-s1 border border-border rounded-2xl p-4">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-amber rounded-full animate-pulse" />
                <div className="w-2 h-2 bg-amber rounded-full animate-pulse" style={{ animationDelay: '0.2s' }} />
                <div className="w-2 h-2 bg-amber rounded-full animate-pulse" style={{ animationDelay: '0.4s' }} />
                <span className="text-xs text-muted-2 ml-2">Analyzing with pipeline data...</span>
              </div>
            </div>
          </motion.div>
        )}
      </div>

      {/* Input */}
      <div className="flex gap-3">
        <input
          type="text"
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && handleSend()}
          placeholder="Ask about forecasts, churn, pricing, promotions..."
          className="flex-1 bg-s1 border border-border rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-amber/40 placeholder:text-muted"
        />
        <button
          onClick={() => handleSend()}
          disabled={!input.trim() || mutation.isPending}
          className="px-5 py-3 bg-amber text-bg rounded-xl font-semibold text-sm flex items-center gap-2 hover:bg-amber-2 transition-colors disabled:opacity-50"
        >
          <Send size={16} />
        </button>
      </div>
    </div>
  )
}
