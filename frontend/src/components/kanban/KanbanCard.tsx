import { Link } from 'react-router-dom'
import type { Story } from '../../types/api'
import StatusBadge from '../common/StatusBadge'

interface KanbanCardProps {
  story: Story
  onDragStart: (e: React.DragEvent, storyId: string) => void
}

export default function KanbanCard({ story, onDragStart }: KanbanCardProps) {
  return (
    <div
      draggable
      onDragStart={(e) => onDragStart(e, story.id)}
      className="bg-white rounded border border-gray-200 p-3 mb-2 cursor-grab active:cursor-grabbing shadow-sm hover:shadow transition-shadow"
    >
      <Link to={`/stories/${story.id}`} className="text-sm font-medium text-gray-900 hover:text-federal-500">
        {story.title}
      </Link>
      <div className="flex items-center gap-2 mt-2">
        <StatusBadge status={story.priority} />
        {story.story_points && (
          <span className="text-xs bg-gray-100 text-gray-600 px-1.5 py-0.5 rounded">
            {story.story_points} pts
          </span>
        )}
      </div>
    </div>
  )
}
