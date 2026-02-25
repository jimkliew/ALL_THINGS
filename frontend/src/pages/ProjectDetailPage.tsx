import { useParams, Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { getProject, updateProject } from '../api/projects'
import { listInitiatives } from '../api/initiatives'
import { listSprints } from '../api/sprints'
import { queryKeys } from '../utils/queryKeys'
import Breadcrumbs from '../components/common/Breadcrumbs'
import InlineEdit from '../components/common/InlineEdit'
import StatusBadge from '../components/common/StatusBadge'
import WorkItemList from '../components/work-items/WorkItemList'

export default function ProjectDetailPage() {
  const { projectId } = useParams<{ projectId: string }>()
  const qc = useQueryClient()

  const { data: project, isLoading } = useQuery({
    queryKey: queryKeys.project(projectId!),
    queryFn: () => getProject(projectId!),
  })

  const { data: initiatives } = useQuery({
    queryKey: queryKeys.initiatives(projectId!),
    queryFn: () => listInitiatives(projectId!, 1, 50),
    enabled: !!projectId,
  })

  const { data: sprints } = useQuery({
    queryKey: queryKeys.sprints(projectId!),
    queryFn: () => listSprints(projectId!, 1, 50),
    enabled: !!projectId,
  })

  const updateMutation = useMutation({
    mutationFn: (body: Record<string, string>) => updateProject(projectId!, body),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: queryKeys.project(projectId!) })
      qc.invalidateQueries({ queryKey: queryKeys.projects })
    },
  })

  if (isLoading || !project) return <div className="text-gray-400">Loading...</div>

  return (
    <div>
      <Breadcrumbs items={[
        { label: 'Projects', to: '/projects' },
        { label: project.name },
      ]} />

      <div className="flex items-center gap-3 mb-6">
        <h1 className="text-2xl font-bold">
          <InlineEdit value={project.name} onSave={(name) => updateMutation.mutate({ name })} />
        </h1>
        <StatusBadge status={project.status} />
      </div>

      <div className="grid grid-cols-3 gap-4 mb-8 text-sm">
        <div className="bg-white p-4 rounded shadow-sm border">
          <span className="text-gray-500">Agency</span>
          <p className="font-medium">{project.agency || '-'}</p>
        </div>
        <div className="bg-white p-4 rounded shadow-sm border">
          <span className="text-gray-500">Contract</span>
          <p className="font-medium">{project.contract_number || '-'}</p>
        </div>
        <div className="bg-white p-4 rounded shadow-sm border">
          <span className="text-gray-500">Platform</span>
          <p className="font-medium">{project.platform || '-'}</p>
        </div>
      </div>

      <div className="mb-8">
        <h2 className="text-lg font-semibold mb-3">Initiatives</h2>
        <WorkItemList
          items={(initiatives?.items || []) as any}
          linkPrefix="/initiatives"
          emptyMessage="No initiatives yet."
        />
      </div>

      <div>
        <h2 className="text-lg font-semibold mb-3">Sprints</h2>
        {sprints?.items && sprints.items.length > 0 ? (
          <div className="bg-white rounded-lg shadow border border-gray-100 overflow-hidden">
            <table className="w-full">
              <thead className="bg-gray-50 border-b">
                <tr>
                  <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Name</th>
                  <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Status</th>
                  <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Dates</th>
                  <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Points</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100">
                {sprints.items.map((s) => (
                  <tr key={s.id} className="hover:bg-gray-50">
                    <td className="px-4 py-3">
                      <Link to={`/sprints/${s.id}`} className="text-federal-500 hover:underline font-medium">
                        {s.name}
                      </Link>
                    </td>
                    <td className="px-4 py-3"><StatusBadge status={s.status} /></td>
                    <td className="px-4 py-3 text-sm text-gray-500">
                      {s.start_date || '?'} - {s.end_date || '?'}
                    </td>
                    <td className="px-4 py-3 text-sm text-gray-600">
                      {s.completed_points ?? 0} / {s.planned_points ?? 0}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="text-gray-400 text-center py-8">No sprints yet.</p>
        )}
      </div>
    </div>
  )
}
