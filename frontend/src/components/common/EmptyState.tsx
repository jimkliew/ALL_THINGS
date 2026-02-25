export default function EmptyState({ message = 'No items yet.' }: { message?: string }) {
  return (
    <div className="text-center py-12 text-gray-400">
      <p>{message}</p>
    </div>
  )
}
