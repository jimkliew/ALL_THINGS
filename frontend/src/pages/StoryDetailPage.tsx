import { useParams } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { getStory, updateStory } from '../api/stories'
import { listTasks } from '../api/tasks'
import { queryKeys } from '../utils/queryKeys'
import Breadcrumbs from '../components/common/Breadcrumbs'
import InlineEdit from '../components/common/InlineEdit'
import StatusBadge from '../components/common/StatusBadge'
import EmptyState from '../components/common/EmptyState'

export default function StoryDetailPage() {
  const { storyId } = useParams<{ storyId: string }>()
  const qc = useQueryClient()

  const { data: story, isLoading } = useQuery({
    queryKey: queryKeys.story(storyId!),
    queryFn: () => getStory(storyId!),
  })

  const { data: tasks } = useQuery({
    queryKey: queryKeys.tasks(storyId!),
    queryFn: () => listTasks(storyId!, 1, 50),
    enabled: !!storyId,
  })

  const updateMutation = useMutation({
    mutationFn: (body: Record<string, unknown>) => updateStory(storyId!, body),
    onSuccess: () => qc.invalidateQueries({ queryKey: queryKeys.story(storyId!) }),
  })

  if (isLoading || !story) return <div className="text-gray-400">Loading...</div>

  return (
    <div>
      <Breadcrumbs items={[
        { label: 'Projects', to: '/projects' },
        { label: 'Epic', to: `/epics/${story.epic_id}` },
        { label: story.title },
      ]} />

      <div className="flex items-center gap-3 mb-4">
        <h1 className="text-2xl font-bold">
          <InlineEdit value={story.title} onSave={(title) => updateMutation.mutate({ title })} />
        </h1>
        <StatusBadge status={story.status} />
        <StatusBadge status={story.priority} />
      </div>

      {story.description && <p className="text-gray-600 mb-4">{story.description}</p>}

      <div className="grid grid-cols-3 gap-4 mb-6 text-sm">
        <div className="bg-white p-4 rounded shadow-sm border">
          <span className="text-gray-500">Story Points</span>
          <p className="font-medium text-lg">{story.story_points ?? '-'}</p>
        </div>
        <div className="bg-white p-4 rounded shadow-sm border">
          <span className="text-gray-500">Status</span>
          <p className="font-medium">{story.status.replace(/_/g, ' ')}</p>
        </div>
        <div className="bg-white p-4 rounded shadow-sm border">
          <span className="text-gray-500">Priority</span>
          <p className="font-medium">{story.priority}</p>
        </div>
      </div>

      {story.acceptance_criteria && story.acceptance_criteria.length > 0 && (
        <div className="bg-white p-4 rounded shadow-sm border mb-6">
          <h3 className="text-sm font-medium text-gray-500 mb-2">Acceptance Criteria</h3>
          <ul className="list-disc list-inside text-sm text-gray-700 space-y-1">
            {story.acceptance_criteria.map((c, i) => <li key={i}>{c}</li>)}
          </ul>
        </div>
      )}

      <h2 className="text-lg font-semibold mb-3">Tasks</h2>
      {tasks?.items && tasks.items.length > 0 ? (
        <div className="bg-white rounded-lg shadow border border-gray-100 overflow-hidden">
          <table className="w-full">
            <thead className="bg-gray-50 border-b">
              <tr>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Title</th>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Status</th>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Est. Hours</th>
                <th className="text-left px-4 py-3 text-xs font-medium text-gray-500 uppercase">Actual Hours</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {tasks.items.map((t) => (
                <tr key={t.id} className="hover:bg-gray-50">
                  <td className="px-4 py-3 font-medium text-gray-900">{t.title}</td>
                  <td className="px-4 py-3"><StatusBadge status={t.status} /></td>
                  <td className="px-4 py-3 text-sm text-gray-600">{t.estimated_hours ?? '-'}</td>
                  <td className="px-4 py-3 text-sm text-gray-600">{t.actual_hours ?? '-'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <EmptyState message="No tasks yet." />
      )}
    </div>
  )
}
