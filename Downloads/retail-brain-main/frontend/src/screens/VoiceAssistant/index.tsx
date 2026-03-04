import { motion, AnimatePresence } from 'framer-motion'
import { useVoiceQuery, useVoiceSuggestions } from '../../api/queries'
import { Mic, Send, Volume2, TrendingUp, AlertTriangle, DollarSign, Package, Award, Activity, Users, Eye } from 'lucide-react'
import { useState, useRef, useEffect, useCallback } from 'react'

// Web Speech API types
interface SpeechRecognitionEvent {
  results: { [index: number]: { [index: number]: { transcript: string } }; length: number }
  resultIndex: number
}
interface SpeechRecognitionInstance extends EventTarget {
  lang: string
  interimResults: boolean
  continuous: boolean
  start(): void
  stop(): void
  abort(): void
  onresult: ((ev: SpeechRecognitionEvent) => void) | null
  onend: (() => void) | null
  onerror: ((ev: { error: string }) => void) | null
  onstart: (() => void) | null
}
declare global {
  interface Window {
    SpeechRecognition: new () => SpeechRecognitionInstance
    webkitSpeechRecognition: new () => SpeechRecognitionInstance
  }
}

const iconMap: Record<string, React.ReactNode> = {
  'trending-up': <TrendingUp size={14} />,
  'alert-triangle': <AlertTriangle size={14} />,
  'dollar-sign': <DollarSign size={14} />,
  'package': <Package size={14} />,
  'award': <Award size={14} />,
  'activity': <Activity size={14} />,
  'users': <Users size={14} />,
  'eye': <Eye size={14} />,
}

interface Message {
  role: 'user' | 'assistant'
  text: string
  data_points?: Array<{ label: string; value: string }>
  suggested_followups?: string[]
  timestamp: string
}

export default function VoiceAssistant() {
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState('')
  const [isListening, setIsListening] = useState(false)
  const [transcript, setTranscript] = useState('')
  const [speechSupported, setSpeechSupported] = useState(true)
  const voiceQuery = useVoiceQuery()
  const { data: suggestions } = useVoiceSuggestions()
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const recognitionRef = useRef<SpeechRecognitionInstance | null>(null)

  // Check browser support
  useEffect(() => {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition
    if (!SR) setSpeechSupported(false)
  }, [])

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const sendQuery = useCallback((query: string) => {
    if (!query.trim()) return

    const userMsg: Message = { role: 'user', text: query, timestamp: new Date().toLocaleTimeString() }
    setMessages(prev => [...prev, userMsg])
    setInput('')
    setTranscript('')

    voiceQuery.mutate({ query }, {
      onSuccess: (data) => {
        const responseText = data.text_response || 'I processed your request.'
        const assistantMsg: Message = {
          role: 'assistant',
          text: responseText,
          data_points: data.data_points || [],
          suggested_followups: data.suggested_followups || [],
          timestamp: new Date().toLocaleTimeString(),
        }
        setMessages(prev => [...prev, assistantMsg])
        // Speak the response
        speakResponse(responseText)
      }
    })
  }, [voiceQuery])

  const speakResponse = (text: string) => {
    if (!window.speechSynthesis) return
    window.speechSynthesis.cancel()
    const utterance = new SpeechSynthesisUtterance(text)
    utterance.rate = 1.05
    utterance.pitch = 1
    utterance.lang = 'en-IN'
    window.speechSynthesis.speak(utterance)
  }

  const toggleListening = () => {
    if (isListening) {
      // Stop listening
      recognitionRef.current?.stop()
      setIsListening(false)
      return
    }

    const SR = window.SpeechRecognition || window.webkitSpeechRecognition
    if (!SR) {
      setSpeechSupported(false)
      return
    }

    const recognition = new SR()
    recognition.lang = 'en-IN'
    recognition.interimResults = true
    recognition.continuous = false
    recognitionRef.current = recognition

    recognition.onstart = () => {
      setIsListening(true)
      setTranscript('')
    }

    recognition.onresult = (event: SpeechRecognitionEvent) => {
      let finalTranscript = ''
      let interimTranscript = ''
      for (let i = event.resultIndex; i < event.results.length; i++) {
        const result = event.results[i]
        if (result[0]) {
          // Check if result is final by trying to access isFinal
          const isFinal = (result as unknown as { isFinal: boolean }).isFinal
          if (isFinal) {
            finalTranscript += result[0].transcript
          } else {
            interimTranscript += result[0].transcript
          }
        }
      }
      if (finalTranscript) {
        setTranscript(finalTranscript)
        setInput(finalTranscript)
      } else if (interimTranscript) {
        setTranscript(interimTranscript)
        setInput(interimTranscript)
      }
    }

    recognition.onend = () => {
      setIsListening(false)
      // Auto-send if we got a transcript
      const currentInput = document.querySelector<HTMLInputElement>('input[placeholder*="speak"]')
      const val = currentInput?.value?.trim()
      if (val) {
        sendQuery(val)
      }
    }

    recognition.onerror = (event: { error: string }) => {
      setIsListening(false)
      if (event.error === 'not-allowed') {
        setSpeechSupported(false)
      }
    }

    recognition.start()
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="heading text-xl flex items-center gap-2">
          <Mic size={22} className="text-purple" /> Voice Assistant
        </h1>
        <p className="text-xs text-muted-2 mt-1">Ask anything about your business. Designed for mobile-first, hands-free usage.</p>
      </div>

      <div className="grid grid-cols-3 gap-6">
        {/* Chat Area */}
        <div className="col-span-2">
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card flex flex-col" style={{ height: 560 }}>
            {/* Messages */}
            <div className="flex-1 overflow-y-auto space-y-4 mb-4 pr-2">
              {messages.length === 0 && (
                <div className="flex flex-col items-center justify-center h-full text-center">
                  <div className="w-16 h-16 rounded-full bg-purple/10 flex items-center justify-center mb-4">
                    <Mic size={28} className="text-purple" />
                  </div>
                  <h3 className="text-sm font-semibold text-text-primary mb-1">Ready to help</h3>
                  <p className="text-xs text-muted-2 max-w-xs">Ask about sales, inventory, staff needs, or any business question. Tap the mic for voice input.</p>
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
                    <div className={`max-w-[80%] rounded-2xl px-4 py-3 ${msg.role === 'user' ? 'bg-amber/20 text-text-primary' : 'bg-s2'}`}>
                      <p className="text-xs">{msg.text}</p>

                      {/* Data Points */}
                      {msg.data_points && msg.data_points.length > 0 && (
                        <div className="mt-2 space-y-1">
                          {msg.data_points.map((dp, j) => (
                            <div key={j} className="flex items-center justify-between bg-s3 rounded-lg px-2 py-1">
                              <span className="text-[10px] text-muted-2">{dp.label}</span>
                              <span className="text-[10px] font-azeret text-amber font-bold">{dp.value}</span>
                            </div>
                          ))}
                        </div>
                      )}

                      {/* Follow-ups */}
                      {msg.suggested_followups && msg.suggested_followups.length > 0 && (
                        <div className="mt-2 flex flex-wrap gap-1">
                          {msg.suggested_followups.map((followup, j) => (
                            <button
                              key={j}
                              onClick={() => sendQuery(followup)}
                              className="text-[10px] px-2 py-0.5 bg-s3 rounded-full text-cyan hover:bg-cyan/20 transition-colors"
                            >
                              {followup}
                            </button>
                          ))}
                        </div>
                      )}

                      <span className="text-[9px] text-muted mt-1 block">{msg.timestamp}</span>
                    </div>
                  </motion.div>
                ))}
              </AnimatePresence>
              <div ref={messagesEndRef} />
            </div>

            {/* Input Area */}
            <div className="flex items-center gap-2 pt-3 border-t border-border">
              <button
                onClick={toggleListening}
                disabled={!speechSupported}
                title={!speechSupported ? 'Speech recognition not supported in this browser' : isListening ? 'Stop listening' : 'Start listening'}
                className={`w-10 h-10 rounded-full flex items-center justify-center transition-colors ${isListening ? 'bg-coral/20 text-coral animate-pulse' : 'bg-purple/10 text-purple hover:bg-purple/20'} disabled:opacity-30`}
              >
                <Mic size={18} />
              </button>
              {isListening && <span className="text-[10px] text-coral animate-pulse">Listening...</span>}
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && sendQuery(input)}
                placeholder="Type or speak your question..."
                className="flex-1 bg-s2 rounded-xl px-4 py-2.5 text-xs text-text-primary placeholder-muted-2 border border-border focus:border-amber/50 outline-none"
              />
              <button
                onClick={() => sendQuery(input)}
                disabled={!input.trim()}
                className="w-10 h-10 rounded-full bg-amber/10 text-amber flex items-center justify-center hover:bg-amber/20 transition-colors disabled:opacity-30"
              >
                <Send size={16} />
              </button>
              <button
                onClick={() => {
                  const last = [...messages].reverse().find(m => m.role === 'assistant')
                  if (last) speakResponse(last.text)
                }}
                title="Replay last response"
                className="w-10 h-10 rounded-full bg-s2 text-muted-2 flex items-center justify-center hover:bg-s3 transition-colors"
              >
                <Volume2 size={16} />
              </button>
            </div>
          </motion.div>
        </div>

        {/* Quick Commands */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
          <h3 className="heading text-sm mb-4">Quick Commands</h3>
          <div className="space-y-2">
            {(suggestions?.suggestions || []).map((s: Record<string, string>, i: number) => (
              <button
                key={i}
                onClick={() => sendQuery(s.text)}
                className="w-full flex items-center gap-3 p-3 bg-s2 rounded-xl hover:bg-s3 transition-colors text-left group"
              >
                <span className="text-purple">{iconMap[s.icon] || <Mic size={14} />}</span>
                <span className="text-xs text-muted-2 group-hover:text-text-primary transition-colors">{s.text}</span>
              </button>
            ))}
          </div>
        </motion.div>
      </div>
    </div>
  )
}
