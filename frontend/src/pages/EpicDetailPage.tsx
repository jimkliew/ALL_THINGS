import { useParams } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { getEpic, updateEpic } from '../api/epics'
import { listStories } from '../api/stories'
import { queryKeys } from '../utils/queryKeys'
import Breadcrumbs from '../components/common/Breadcrumbs'
import InlineEdit from '../components/common/InlineEdit'
import StatusBadge from '../components/common/StatusBadge'
import WorkItemList from '../components/work-items/WorkItemList'

export default function EpicDetailPage() {
  const { epicId } = useParams<{ epicId: string }>()
  const qc = useQueryClient()

  const { data: epic, isLoading } = useQuery({
    queryKey: queryKeys.epic(epicId!),
    queryFn: () => getEpic(epicId!),
  })

  const { data: stories } = useQuery({
    queryKey: queryKeys.stories(epicId!),
    queryFn: () => listStories(epicId!, 1, 50),
    enabled: !!epicId,
  })

  const updateMutation = useMutation({
    mutationFn: (body: Record<string, string>) => updateEpic(epicId!, body),
    onSuccess: () => qc.invalidateQueries({ queryKey: queryKeys.epic(epicId!) }),
  })

  if (isLoading || !epic) return <div className="text-gray-400">Loading...</div>

  return (
    <div>
      <Breadcrumbs items={[
        { label: 'Projects', to: '/projects' },
        { label: 'Initiative', to: `/initiatives/${epic.initiative_id}` },
        { label: epic.title },
      ]} />

      <div className="flex items-center gap-3 mb-4">
        <h1 className="text-2xl font-bold">
          <InlineEdit value={epic.title} onSave={(title) => updateMutation.mutate({ title })} />
        </h1>
        <StatusBadge status={epic.status} />
      </div>

      {epic.description && <p className="text-gray-600 mb-4">{epic.description}</p>}

      {epic.acceptance_criteria && epic.acceptance_criteria.length > 0 && (
        <div className="bg-white p-4 rounded shadow-sm border mb-6">
          <h3 className="text-sm font-medium text-gray-500 mb-2">Acceptance Criteria</h3>
          <ul className="list-disc list-inside text-sm text-gray-700 space-y-1">
            {epic.acceptance_criteria.map((c, i) => <li key={i}>{c}</li>)}
          </ul>
        </div>
      )}

      <h2 className="text-lg font-semibold mb-3">Stories</h2>
      <WorkItemList
        items={(stories?.items || []) as any}
        linkPrefix="/stories"
        emptyMessage="No stories yet."
        extraColumns={[
          { key: 'priority', label: 'Priority' },
          { key: 'story_points', label: 'Points' },
        ]}
      />
    </div>
  )
}
