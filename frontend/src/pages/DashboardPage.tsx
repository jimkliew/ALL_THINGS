import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { listProjects } from '../api/projects'
import { queryKeys } from '../utils/queryKeys'
import StatusBadge from '../components/common/StatusBadge'

export default function DashboardPage() {
  const { data, isLoading } = useQuery({
    queryKey: queryKeys.projects,
    queryFn: () => listProjects(1, 50),
  })

  return (
    <div>
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Dashboard</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {isLoading && <div className="text-gray-400">Loading projects...</div>}
        {data?.items.map((project) => (
          <Link
            key={project.id}
            to={`/projects/${project.id}`}
            className="bg-white rounded-lg shadow p-5 hover:shadow-md transition-shadow border border-gray-100"
          >
            <div className="flex justify-between items-start mb-2">
              <h3 className="font-semibold text-gray-900">{project.name}</h3>
              <StatusBadge status={project.status} />
            </div>
            {project.agency && (
              <p className="text-sm text-gray-500">Agency: {project.agency}</p>
            )}
            {project.contract_number && (
              <p className="text-sm text-gray-400 mt-1">{project.contract_number}</p>
            )}
          </Link>
        ))}
      </div>
      {data && data.items.length === 0 && (
        <p className="text-gray-400 text-center mt-8">No projects yet.</p>
      )}
    </div>
  )
}
