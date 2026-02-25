import { useState, useCallback } from 'react'
import type { Story } from '../../types/api'
import KanbanColumn from './KanbanColumn'

const COLUMNS = [
  { title: 'Backlog', status: 'backlog' },
  { title: 'To Do', status: 'todo' },
  { title: 'In Progress', status: 'in_progress' },
  { title: 'In Review', status: 'in_review' },
  { title: 'Done', status: 'done' },
]

interface KanbanBoardProps {
  stories: Story[]
  onStatusChange: (storyId: string, newStatus: string) => void
}

export default function KanbanBoard({ stories, onStatusChange }: KanbanBoardProps) {
  const [localStories, setLocalStories] = useState(stories)

  // Sync from props when they change
  useState(() => { setLocalStories(stories) })

  const onDragStart = useCallback((e: React.DragEvent, storyId: string) => {
    e.dataTransfer.setData('text/plain', storyId)
    e.dataTransfer.effectAllowed = 'move'
  }, [])

  const onDragOver = useCallback((e: React.DragEvent) => {
    e.preventDefault()
    e.dataTransfer.dropEffect = 'move'
  }, [])

  const onDrop = useCallback((e: React.DragEvent, newStatus: string) => {
    e.preventDefault()
    const storyId = e.dataTransfer.getData('text/plain')
    if (!storyId) return

    // Optimistic update
    setLocalStories((prev) =>
      prev.map((s) => (s.id === storyId ? { ...s, status: newStatus } : s))
    )
    onStatusChange(storyId, newStatus)
  }, [onStatusChange])

  return (
    <div className="flex gap-4 overflow-x-auto pb-4">
      {COLUMNS.map((col) => (
        <KanbanColumn
          key={col.status}
          title={col.title}
          status={col.status}
          stories={localStories.filter((s) => s.status === col.status)}
          onDragStart={onDragStart}
          onDragOver={onDragOver}
          onDrop={onDrop}
        />
      ))}
    </div>
  )
}
