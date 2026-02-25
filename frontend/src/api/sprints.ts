import client from './client'
import type { PaginatedResponse, Sprint } from '../types/api'

export async function listSprints(projectId: string, page = 1, size = 20): Promise<PaginatedResponse<Sprint>> {
  const { data } = await client.get(`/projects/${projectId}/sprints`, { params: { page, size } })
  return data
}

export async function getSprint(id: string): Promise<Sprint> {
  const { data } = await client.get(`/sprints/${id}`)
  return data
}

export async function createSprint(projectId: string, body: Partial<Sprint>): Promise<Sprint> {
  const { data } = await client.post(`/projects/${projectId}/sprints`, body)
  return data
}

export async function updateSprint(id: string, body: Partial<Sprint>): Promise<Sprint> {
  const { data } = await client.put(`/sprints/${id}`, body)
  return data
}

export async function addStoryToSprint(sprintId: string, storyId: string): Promise<void> {
  await client.post(`/sprints/${sprintId}/stories`, { story_id: storyId })
}

export async function removeStoryFromSprint(sprintId: string, storyId: string): Promise<void> {
  await client.delete(`/sprints/${sprintId}/stories/${storyId}`)
}
