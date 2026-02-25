export interface User {
  id: string
  name: string
  email: string
  role: string
  agency?: string
  created_at: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  size: number
}

export interface Project {
  id: string
  name: string
  agency?: string
  contract_number?: string
  contract_type?: string
  platform?: string
  status: string
  created_at: string
  updated_at: string
}

export interface Initiative {
  id: string
  project_id: string
  title: string
  description?: string
  contract_reference?: string
  agency?: string
  status: string
  owner_id?: string
  kpis?: Record<string, unknown>
  definition_of_done?: string
  start_date?: string
  target_date?: string
  created_at: string
  updated_at: string
}

export interface Epic {
  id: string
  initiative_id: string
  title: string
  description?: string
  status: string
  owner_id?: string
  definition_of_done?: string
  kpis?: Record<string, unknown>
  acceptance_criteria?: string[]
  start_date?: string
  target_date?: string
  jira_epic_key?: string
  created_at: string
  updated_at: string
}

export interface Story {
  id: string
  epic_id: string
  title: string
  description?: string
  acceptance_criteria?: string[]
  story_points?: number
  definition_of_done?: string
  status: string
  assignee_id?: string
  priority: string
  jira_issue_key?: string
  github_pr_urls?: string[]
  created_at: string
  updated_at: string
}

export interface Task {
  id: string
  story_id: string
  title: string
  description?: string
  status: string
  assignee_id?: string
  estimated_hours?: number
  actual_hours?: number
  blocked_by?: string[]
  github_branch?: string
  created_at: string
  updated_at: string
}

export interface Sprint {
  id: string
  project_id: string
  name: string
  goal?: string
  start_date?: string
  end_date?: string
  status: string
  velocity?: number
  planned_points?: number
  completed_points?: number
  created_at: string
  updated_at: string
}
