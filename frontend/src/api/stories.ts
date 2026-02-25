import client from './client'
import type { PaginatedResponse, Story } from '../types/api'

export async function listStories(epicId: string, page = 1, size = 20): Promise<PaginatedResponse<Story>> {
  const { data } = await client.get(`/epics/${epicId}/stories`, { params: { page, size } })
  return data
}

export async function getStory(id: string): Promise<Story> {
  const { data } = await client.get(`/stories/${id}`)
  return data
}

export async function createStory(epicId: string, body: Partial<Story>): Promise<Story> {
  const { data } = await client.post(`/epics/${epicId}/stories`, body)
  return data
}

export async function updateStory(id: string, body: Partial<Story>): Promise<Story> {
  const { data } = await client.put(`/stories/${id}`, body)
  return data
}

export async function deleteStory(id: string): Promise<void> {
  await client.delete(`/stories/${id}`)
}
