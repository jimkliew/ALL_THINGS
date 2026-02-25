import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { listProjects } from '../api/projects'
import { queryKeys } from '../utils/queryKeys'
import StatusBadge from '../components/common/StatusBadge'
import EmptyState from '../components/common/EmptyState'

export default function ProjectListPage() {
  const { data, isLoading } = useQuery({
    queryKey: queryKeys.projects,
    queryFn: () => listProjects(1, 50),
  })

  return (
    <div>
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Projects</h1>
      {isLoading && <div className="text-gray-400">Loading...</div>}
      {data && data.items.length === 0 && <EmptyState message="No projects yet." />}
      {data && data.items.length > 0 && (
        <div className="bg-white rounded-lg shadow border border-gray-100 overflow-hidden">
          <table className="w-full">
            <thead className="bg-gray-50 border-b">
              <tr>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Name</th>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Agency</th>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Contract</th>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {data.items.map((p) => (
                <tr key={p.id} className="hover:bg-gray-50">
                  <td className="px-4 py-3">
                    <Link to={`/projects/${p.id}`} className="text-federal-500 hover:underline font-medium">
                      {p.name}
                    </Link>
                  </td>
                  <td className="px-4 py-3 text-sm text-gray-600">{p.agency || '-'}</td>
                  <td className="px-4 py-3 text-sm text-gray-500">{p.contract_number || '-'}</td>
                  <td className="px-4 py-3"><StatusBadge status={p.status} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}
