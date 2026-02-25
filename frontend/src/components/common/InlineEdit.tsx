import { useState, useRef, useEffect, KeyboardEvent } from 'react'

interface InlineEditProps {
  value: string
  onSave: (value: string) => void
  className?: string
}

export default function InlineEdit({ value, onSave, className = '' }: InlineEditProps) {
  const [editing, setEditing] = useState(false)
  const [draft, setDraft] = useState(value)
  const inputRef = useRef<HTMLInputElement>(null)

  useEffect(() => {
    if (editing) inputRef.current?.focus()
  }, [editing])

  useEffect(() => {
    setDraft(value)
  }, [value])

  const save = () => {
    setEditing(false)
    if (draft.trim() && draft !== value) {
      onSave(draft.trim())
    } else {
      setDraft(value)
    }
  }

  const handleKeyDown = (e: KeyboardEvent) => {
    if (e.key === 'Enter') save()
    if (e.key === 'Escape') {
      setDraft(value)
      setEditing(false)
    }
  }

  if (editing) {
    return (
      <input
        ref={inputRef}
        value={draft}
        onChange={(e) => setDraft(e.target.value)}
        onBlur={save}
        onKeyDown={handleKeyDown}
        className={`border border-federal-300 rounded px-2 py-1 focus:outline-none focus:ring-2 focus:ring-federal-500 ${className}`}
      />
    )
  }

  return (
    <span
      onClick={() => setEditing(true)}
      className={`cursor-pointer hover:bg-gray-100 rounded px-1 -mx-1 ${className}`}
      title="Click to edit"
    >
      {value}
    </span>
  )
}
