import type { Story } from '../../types/api'
import KanbanCard from './KanbanCard'

interface KanbanColumnProps {
  title: string
  status: string
  stories: Story[]
  onDragStart: (e: React.DragEvent, storyId: string) => void
  onDragOver: (e: React.DragEvent) => void
  onDrop: (e: React.DragEvent, status: string) => void
}

export default function KanbanColumn({ title, status, stories, onDragStart, onDragOver, onDrop }: KanbanColumnProps) {
  return (
    <div
      className="flex-1 min-w-[250px] bg-gray-100 rounded-lg p-3"
      onDragOver={onDragOver}
      onDrop={(e) => onDrop(e, status)}
    >
      <div className="flex items-center justify-between mb-3">
        <h3 className="text-sm font-semibold text-gray-700 uppercase">{title}</h3>
        <span className="text-xs bg-gray-200 text-gray-600 px-2 py-0.5 rounded-full">
          {stories.length}
        </span>
      </div>
      <div className="min-h-[200px]">
        {stories.map((story) => (
          <KanbanCard key={story.id} story={story} onDragStart={onDragStart} />
        ))}
      </div>
    </div>
  )
}
