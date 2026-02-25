const statusColors: Record<string, string> = {
  active: 'bg-green-100 text-green-800',
  in_progress: 'bg-blue-100 text-blue-800',
  todo: 'bg-gray-100 text-gray-800',
  backlog: 'bg-gray-100 text-gray-600',
  done: 'bg-green-100 text-green-800',
  completed: 'bg-green-100 text-green-800',
  draft: 'bg-yellow-100 text-yellow-800',
  on_hold: 'bg-orange-100 text-orange-800',
  cancelled: 'bg-red-100 text-red-800',
  blocked: 'bg-red-100 text-red-800',
  in_review: 'bg-purple-100 text-purple-800',
  planning: 'bg-yellow-100 text-yellow-800',
  critical: 'bg-red-100 text-red-800',
  high: 'bg-orange-100 text-orange-800',
  medium: 'bg-yellow-100 text-yellow-800',
  low: 'bg-gray-100 text-gray-600',
}

export default function StatusBadge({ status }: { status: string }) {
  const color = statusColors[status] || 'bg-gray-100 text-gray-800'
  return (
    <span className={`inline-flex items-center px-2 py-0.5 rounded text-xs font-medium ${color}`}>
      {status.replace(/_/g, ' ')}
    </span>
  )
}
