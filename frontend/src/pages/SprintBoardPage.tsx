import { useParams } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { getSprint } from '../api/sprints'
import { updateStory } from '../api/stories'
import { queryKeys } from '../utils/queryKeys'
import Breadcrumbs from '../components/common/Breadcrumbs'
import StatusBadge from '../components/common/StatusBadge'
import KanbanBoard from '../components/kanban/KanbanBoard'
import client from '../api/client'
import type { Story, PaginatedResponse } from '../types/api'

export default function SprintBoardPage() {
  const { sprintId } = useParams<{ sprintId: string }>()
  const qc = useQueryClient()

  const { data: sprint, isLoading: sprintLoading } = useQuery({
    queryKey: queryKeys.sprint(sprintId!),
    queryFn: () => getSprint(sprintId!),
  })

  // Fetch stories for all epics in this sprint's project
  // For now we fetch all stories and filter client-side
  const { data: stories, isLoading: storiesLoading } = useQuery({
    queryKey: ['sprint-stories', sprintId],
    queryFn: async () => {
      // Get stories associated with this sprint via a broader query
      // Since sprint_stories M2M isn't exposed as a dedicated endpoint yet,
      // we fetch all stories for the project and show them on the board
      if (!sprint) return []
      const { data } = await client.get<PaginatedResponse<Story>>(`/projects/${sprint.project_id}/initiatives`, {
        params: { size: 50 },
      })
      // For a simplified approach, fetch stories across all epics
      const allStories: Story[] = []
      for (const init of data.items) {
        const epicsResp = await client.get<PaginatedResponse<{ id: string }>>(`/initiatives/${init.id}/epics`, {
          params: { size: 50 },
        })
        for (const epic of epicsResp.data.items) {
          const storiesResp = await client.get<PaginatedResponse<Story>>(`/epics/${epic.id}/stories`, {
            params: { size: 50 },
          })
          allStories.push(...storiesResp.data.items)
        }
      }
      return allStories
    },
    enabled: !!sprint,
  })

  const statusMutation = useMutation({
    mutationFn: ({ storyId, status }: { storyId: string; status: string }) =>
      updateStory(storyId, { status } as any),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ['sprint-stories', sprintId] })
    },
  })

  if (sprintLoading || !sprint) return <div className="text-gray-400">Loading...</div>

  return (
    <div>
      <Breadcrumbs items={[
        { label: 'Projects', to: '/projects' },
        { label: 'Project', to: `/projects/${sprint.project_id}` },
        { label: sprint.name },
      ]} />

      <div className="flex items-center gap-3 mb-2">
        <h1 className="text-2xl font-bold">{sprint.name}</h1>
        <StatusBadge status={sprint.status} />
      </div>

      {sprint.goal && <p className="text-gray-600 mb-4">{sprint.goal}</p>}

      <div className="flex gap-4 text-sm text-gray-500 mb-6">
        <span>{sprint.start_date} - {sprint.end_date}</span>
        <span>Planned: {sprint.planned_points ?? 0} pts</span>
        <span>Completed: {sprint.completed_points ?? 0} pts</span>
      </div>

      {storiesLoading ? (
        <div className="text-gray-400">Loading stories...</div>
      ) : (
        <KanbanBoard
          stories={stories || []}
          onStatusChange={(storyId, status) => statusMutation.mutate({ storyId, status })}
        />
      )}
    </div>
  )
}
