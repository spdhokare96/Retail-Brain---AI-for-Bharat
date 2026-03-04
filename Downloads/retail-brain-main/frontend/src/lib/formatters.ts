export function formatCurrency(value: number, currency = '₹'): string {
  if (value >= 1_00_00_000) return `${currency}${(value / 1_00_00_000).toFixed(1)}Cr`
  if (value >= 1_00_000) return `${currency}${(value / 1_00_000).toFixed(1)}L`
  if (value >= 1_000) return `${currency}${(value / 1_000).toFixed(1)}K`
  return `${currency}${value.toFixed(0)}`
}

export function formatPercent(value: number): string {
  const sign = value >= 0 ? '+' : ''
  return `${sign}${value.toFixed(1)}%`
}

export function formatNumber(value: number): string {
  return new Intl.NumberFormat('en-IN').format(value)
}

export function formatDate(dateStr: string): string {
  return new Date(dateStr).toLocaleDateString('en-IN', {
    day: 'numeric',
    month: 'short',
  })
}
