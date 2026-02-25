import client from './client'
import type { PaginatedResponse, Project } from '../types/api'

export async function listProjects(page = 1, size = 20): Promise<PaginatedResponse<Project>> {
  const { data } = await client.get('/projects', { params: { page, size } })
  return data
}

export async function getProject(id: string): Promise<Project> {
  const { data } = await client.get(`/projects/${id}`)
  return data
}

export async function createProject(body: Partial<Project>): Promise<Project> {
  const { data } = await client.post('/projects', body)
  return data
}

export async function updateProject(id: string, body: Partial<Project>): Promise<Project> {
  const { data } = await client.put(`/projects/${id}`, body)
  return data
}

export async function deleteProject(id: string): Promise<void> {
  await client.delete(`/projects/${id}`)
}
