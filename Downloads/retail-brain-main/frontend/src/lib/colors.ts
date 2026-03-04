export const colors = {
  bg: '#07080D',
  s1: '#0D0F18',
  s2: '#121520',
  s3: '#181C2A',
  border: 'rgba(255,255,255,0.07)',
  amber: '#F5A623',
  amber2: '#FFD580',
  cyan: '#00D4FF',
  coral: '#FF5F5F',
  green: '#00E5A0',
  purple: '#9B6FFF',
  text: '#EEF0FF',
  muted: '#5A607A',
  muted2: '#8892AA',
} as const

export const categoryColors: Record<string, string> = {
  Beauty: '#9B6FFF',
  Clothing: '#00D4FF',
  Electronics: '#F5A623',
  Home: '#00E5A0',
  Sports: '#FF5F5F',
  Groceries: '#FFD580',
}

export const severityColors: Record<string, string> = {
  critical: '#FF5F5F',
  high: '#FF5F5F',
  medium: '#F5A623',
  low: '#00E5A0',
}
