import type { Config } from 'tailwindcss'

export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        bg: '#07080D',
        s1: '#0D0F18',
        s2: '#121520',
        s3: '#181C2A',
        border: 'rgba(255,255,255,0.07)',
        amber: '#F5A623',
        'amber-2': '#FFD580',
        cyan: '#00D4FF',
        coral: '#FF5F5F',
        green: '#00E5A0',
        purple: '#9B6FFF',
        'text-primary': '#EEF0FF',
        muted: '#5A607A',
        'muted-2': '#8892AA',
      },
      fontFamily: {
        syne: ['Syne', 'sans-serif'],
        azeret: ['Azeret Mono', 'monospace'],
        jakarta: ['Plus Jakarta Sans', 'sans-serif'],
      },
      borderRadius: {
        card: '14px',
      },
    },
  },
  plugins: [],
} satisfies Config
