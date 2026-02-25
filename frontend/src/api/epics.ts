import client from './client'
import type { PaginatedResponse, Epic } from '../types/api'

export async function listEpics(initiativeId: string, page = 1, size = 20): Promise<PaginatedResponse<Epic>> {
  const { data } = await client.get(`/initiatives/${initiativeId}/epics`, { params: { page, size } })
  return data
}

export async function getEpic(id: string): Promise<Epic> {
  const { data } = await client.get(`/epics/${id}`)
  return data
}

export async function createEpic(initiativeId: string, body: Partial<Epic>): Promise<Epic> {
  const { data } = await client.post(`/initiatives/${initiativeId}/epics`, body)
  return data
}

export async function updateEpic(id: string, body: Partial<Epic>): Promise<Epic> {
  const { data } = await client.put(`/epics/${id}`, body)
  return data
}

export async function deleteEpic(id: string): Promise<void> {
  await client.delete(`/epics/${id}`)
}
