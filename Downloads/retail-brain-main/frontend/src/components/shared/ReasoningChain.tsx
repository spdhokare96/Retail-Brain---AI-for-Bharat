import { motion } from 'framer-motion'

interface ReasoningStep {
  step: number
  observation: string
  logic: string
  data_point: string
}

interface ReasoningChainProps {
  steps: ReasoningStep[]
  title?: string
}

export default function ReasoningChain({ steps, title = 'AI Reasoning' }: ReasoningChainProps) {
  return (
    <div className="space-y-1">
      {title && (
        <h4 className="text-xs font-semibold text-amber mb-3 uppercase tracking-wider">{title}</h4>
      )}
      <div className="relative">
        {/* Vertical line */}
        <div className="absolute left-[11px] top-3 bottom-3 w-px bg-amber/20" />

        {steps.map((step, i) => (
          <motion.div
            key={step.step}
            initial={{ opacity: 0, x: -10 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: i * 0.1 }}
            className="flex gap-3 items-start mb-4 last:mb-0 relative"
          >
            {/* Step number circle */}
            <div className="flex-shrink-0 w-6 h-6 rounded-full bg-amber/20 text-amber flex items-center justify-center text-[10px] font-azeret font-bold z-10">
              {step.step}
            </div>

            {/* Content */}
            <div className="flex-1 bg-s2 rounded-xl p-3 min-w-0">
              <p className="text-xs text-text-primary font-medium">{step.observation}</p>
              <p className="text-[10px] text-muted-2 mt-1">{step.logic}</p>
              <div className="mt-1.5 inline-block px-2 py-0.5 bg-s3 rounded text-[10px] font-azeret text-cyan">
                {step.data_point}
              </div>
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  )
}
