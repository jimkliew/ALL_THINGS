import { useParams } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { getInitiative, updateInitiative } from '../api/initiatives'
import { listEpics } from '../api/epics'
import { queryKeys } from '../utils/queryKeys'
import Breadcrumbs from '../components/common/Breadcrumbs'
import InlineEdit from '../components/common/InlineEdit'
import StatusBadge from '../components/common/StatusBadge'
import WorkItemList from '../components/work-items/WorkItemList'

export default function InitiativeDetailPage() {
  const { initiativeId } = useParams<{ initiativeId: string }>()
  const qc = useQueryClient()

  const { data: initiative, isLoading } = useQuery({
    queryKey: queryKeys.initiative(initiativeId!),
    queryFn: () => getInitiative(initiativeId!),
  })

  const { data: epics } = useQuery({
    queryKey: queryKeys.epics(initiativeId!),
    queryFn: () => listEpics(initiativeId!, 1, 50),
    enabled: !!initiativeId,
  })

  const updateMutation = useMutation({
    mutationFn: (body: Record<string, string>) => updateInitiative(initiativeId!, body),
    onSuccess: () => qc.invalidateQueries({ queryKey: queryKeys.initiative(initiativeId!) }),
  })

  if (isLoading || !initiative) return <div className="text-gray-400">Loading...</div>

  return (
    <div>
      <Breadcrumbs items={[
        { label: 'Projects', to: '/projects' },
        { label: 'Project', to: `/projects/${initiative.project_id}` },
        { label: initiative.title },
      ]} />

      <div className="flex items-center gap-3 mb-6">
        <h1 className="text-2xl font-bold">
          <InlineEdit value={initiative.title} onSave={(title) => updateMutation.mutate({ title })} />
        </h1>
        <StatusBadge status={initiative.status} />
      </div>

      {initiative.description && (
        <p className="text-gray-600 mb-6">{initiative.description}</p>
      )}

      <div className="grid grid-cols-2 gap-4 mb-8 text-sm">
        {initiative.start_date && (
          <div className="bg-white p-4 rounded shadow-sm border">
            <span className="text-gray-500">Start Date</span>
            <p className="font-medium">{initiative.start_date}</p>
          </div>
        )}
        {initiative.target_date && (
          <div className="bg-white p-4 rounded shadow-sm border">
            <span className="text-gray-500">Target Date</span>
            <p className="font-medium">{initiative.target_date}</p>
          </div>
        )}
      </div>

      <h2 className="text-lg font-semibold mb-3">Epics</h2>
      <WorkItemList
        items={(epics?.items || []) as any}
        linkPrefix="/epics"
        emptyMessage="No epics yet."
      />
    </div>
  )
}
