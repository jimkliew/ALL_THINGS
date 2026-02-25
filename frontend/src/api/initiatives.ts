import client from './client'
import type { PaginatedResponse, Initiative } from '../types/api'

export async function listInitiatives(projectId: string, page = 1, size = 20): Promise<PaginatedResponse<Initiative>> {
  const { data } = await client.get(`/projects/${projectId}/initiatives`, { params: { page, size } })
  return data
}

export async function getInitiative(id: string): Promise<Initiative> {
  const { data } = await client.get(`/initiatives/${id}`)
  return data
}

export async function createInitiative(projectId: string, body: Partial<Initiative>): Promise<Initiative> {
  const { data } = await client.post(`/projects/${projectId}/initiatives`, body)
  return data
}

export async function updateInitiative(id: string, body: Partial<Initiative>): Promise<Initiative> {
  const { data } = await client.put(`/initiatives/${id}`, body)
  return data
}

export async function deleteInitiative(id: string): Promise<void> {
  await client.delete(`/initiatives/${id}`)
}
