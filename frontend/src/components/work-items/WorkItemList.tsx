import { Link } from 'react-router-dom'
import StatusBadge from '../common/StatusBadge'
import EmptyState from '../common/EmptyState'

interface WorkItem {
  id: string
  title: string
  status: string
  [key: string]: unknown
}

interface WorkItemListProps {
  items: WorkItem[]
  linkPrefix: string
  emptyMessage?: string
  extraColumns?: { key: string; label: string }[]
}

export default function WorkItemList({ items, linkPrefix, emptyMessage, extraColumns = [] }: WorkItemListProps) {
  if (items.length === 0) {
    return <EmptyState message={emptyMessage} />
  }

  return (
    <div className="bg-white rounded-lg shadow border border-gray-100 overflow-hidden">
      <table className="w-full">
        <thead className="bg-gray-50 border-b">
          <tr>
            <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Title</th>
            <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Status</th>
            {extraColumns.map((col) => (
              <th key={col.key} className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">
                {col.label}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-100">
          {items.map((item) => (
            <tr key={item.id} className="hover:bg-gray-50 transition-colors">
              <td className="px-4 py-3">
                <Link to={`${linkPrefix}/${item.id}`} className="text-federal-500 hover:underline font-medium">
                  {item.title}
                </Link>
              </td>
              <td className="px-4 py-3">
                <StatusBadge status={item.status} />
              </td>
              {extraColumns.map((col) => (
                <td key={col.key} className="px-4 py-3 text-sm text-gray-600">
                  {String(item[col.key] ?? '-')}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
