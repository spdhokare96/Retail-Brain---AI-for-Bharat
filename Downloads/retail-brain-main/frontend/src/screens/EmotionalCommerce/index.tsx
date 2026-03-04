import { motion } from 'framer-motion'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, LineChart, Line } from 'recharts'
import { useEmotionDistribution, useEmotionProducts, useEmotionTimeline } from '../../api/queries'
import { ChartSkeleton } from '../../components/shared/Skeleton'
import { colors } from '../../lib/colors'
import { Heart, Smile, Frown, Angry, Zap, Meh } from 'lucide-react'

const emotionIcons: Record<string, React.ReactNode> = {
  joy: <Smile size={16} />,
  surprise: <Zap size={16} />,
  neutral: <Meh size={16} />,
  sadness: <Frown size={16} />,
  anger: <Angry size={16} />,
  fear: <Heart size={16} />,
}

export default function EmotionalCommerce() {
  const { data: distribution, isLoading } = useEmotionDistribution()
  const { data: products } = useEmotionProducts()
  const { data: timeline } = useEmotionTimeline()

  return (
    <div className="space-y-6">
      {/* Banner */}
      <motion.div initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} className="card" style={{ boxShadow: '0 0 30px rgba(155, 111, 255, 0.15)' }}>
        <div className="flex items-center gap-3">
          <div className="p-2 bg-purple/15 rounded-lg">
            <Heart size={20} className="text-purple" />
          </div>
          <div>
            <h2 className="heading text-base">Emotional Commerce Analysis</h2>
            <p className="text-xs text-muted-2 mt-1">
              HuggingFace distilbert emotion classifier on customer reviews — mapping emotions to products and actions
            </p>
          </div>
        </div>
      </motion.div>

      <div className="grid grid-cols-2 gap-6">
        {/* Emotion Distribution */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="card">
          <h3 className="heading text-sm mb-4">Emotion Distribution</h3>
          {isLoading ? (
            <div className="h-48 animate-pulse bg-s2 rounded-lg" />
          ) : (
            <>
              <ResponsiveContainer width="100%" height={220}>
                <BarChart data={distribution} layout="vertical">
                  <CartesianGrid strokeDasharray="3 3" stroke={colors.border} />
                  <XAxis type="number" tick={{ fill: colors.muted, fontSize: 10 }} />
                  <YAxis type="category" dataKey="mapped" tick={{ fill: colors.muted, fontSize: 10 }} width={80} />
                  <Tooltip contentStyle={{ background: colors.s2, border: `1px solid ${colors.border}`, borderRadius: 8 }} />
                  <Bar dataKey="count" radius={[0, 4, 4, 0]}>
                    {(distribution || []).map((entry: { color: string }, i: number) => (
                      <motion.rect key={i} fill={entry.color} initial={{ width: 0 }} animate={{ width: 'auto' }} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>

              <div className="grid grid-cols-3 gap-2 mt-4">
                {(distribution || []).map((e: Record<string, unknown>) => (
                  <div key={e.emotion as string} className="flex items-center gap-2 p-2 bg-s2 rounded-lg">
                    <span style={{ color: e.color as string }}>{emotionIcons[e.emotion as string]}</span>
                    <div>
                      <p className="text-xs font-medium">{e.mapped as string}</p>
                      <p className="font-azeret text-[10px] text-muted-2">{e.percentage as number}%</p>
                    </div>
                  </div>
                ))}
              </div>
            </>
          )}
        </motion.div>

        {/* Emotion Timeline */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="card">
          <h3 className="heading text-sm mb-4">Emotion Trends (Week over Week)</h3>
          {timeline && (
            <ResponsiveContainer width="100%" height={280}>
              <LineChart data={timeline}>
                <CartesianGrid strokeDasharray="3 3" stroke={colors.border} />
                <XAxis dataKey="week" tick={{ fill: colors.muted, fontSize: 10 }} />
                <YAxis tick={{ fill: colors.muted, fontSize: 10 }} />
                <Tooltip contentStyle={{ background: colors.s2, border: `1px solid ${colors.border}`, borderRadius: 8 }} />
                <Line type="monotone" dataKey="joy" stroke={colors.green} strokeWidth={2} dot={false} />
                <Line type="monotone" dataKey="surprise" stroke={colors.amber} strokeWidth={2} dot={false} />
                <Line type="monotone" dataKey="neutral" stroke={colors.muted2} strokeWidth={2} dot={false} />
                <Line type="monotone" dataKey="sadness" stroke={colors.cyan} strokeWidth={2} dot={false} />
                <Line type="monotone" dataKey="anger" stroke={colors.coral} strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          )}
        </motion.div>
      </div>

      {/* Top Trigger Products */}
      {products && (
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }} className="card">
          <h3 className="heading text-base mb-4">Top Trigger Products by Emotion</h3>
          <div className="grid grid-cols-3 gap-4">
            {['joy', 'anger', 'surprise'].map(emotion => (
              <div key={emotion} className="bg-s2 rounded-xl p-4">
                <div className="flex items-center gap-2 mb-3">
                  <span className={emotion === 'joy' ? 'text-green' : emotion === 'anger' ? 'text-coral' : 'text-amber'}>
                    {emotionIcons[emotion]}
                  </span>
                  <h4 className="text-sm font-semibold capitalize">{emotion}</h4>
                </div>
                <div className="space-y-2">
                  {(products[emotion] || []).map((p: Record<string, unknown>, i: number) => (
                    <div key={i} className="flex items-center justify-between p-2 bg-s3 rounded-lg">
                      <div>
                        <p className="text-xs">{p.product as string}</p>
                        <p className="text-[10px] text-muted-2">{p.category as string}</p>
                      </div>
                      <div className="text-right">
                        <p className="font-azeret text-xs">{p.count as number}</p>
                        <p className="text-[10px] text-muted-2">{((p.intensity as number) * 100).toFixed(0)}%</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </motion.div>
      )}
    </div>
  )
}
