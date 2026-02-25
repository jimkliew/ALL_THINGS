import client from './client'
import type { PaginatedResponse, Task } from '../types/api'

export async function listTasks(storyId: string, page = 1, size = 20): Promise<PaginatedResponse<Task>> {
  const { data } = await client.get(`/stories/${storyId}/tasks`, { params: { page, size } })
  return data
}

export async function getTask(id: string): Promise<Task> {
  const { data } = await client.get(`/tasks/${id}`)
  return data
}

export async function createTask(storyId: string, body: Partial<Task>): Promise<Task> {
  const { data } = await client.post(`/stories/${storyId}/tasks`, body)
  return data
}

export async function updateTask(id: string, body: Partial<Task>): Promise<Task> {
  const { data } = await client.put(`/tasks/${id}`, body)
  return data
}

export async function deleteTask(id: string): Promise<void> {
  await client.delete(`/tasks/${id}`)
}
