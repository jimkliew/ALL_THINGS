export const queryKeys = {
  projects: ['projects'] as const,
  project: (id: string) => ['projects', id] as const,
  initiatives: (projectId: string) => ['initiatives', projectId] as const,
  initiative: (id: string) => ['initiative', id] as const,
  epics: (initiativeId: string) => ['epics', initiativeId] as const,
  epic: (id: string) => ['epic', id] as const,
  stories: (epicId: string) => ['stories', epicId] as const,
  story: (id: string) => ['story', id] as const,
  tasks: (storyId: string) => ['tasks', storyId] as const,
  task: (id: string) => ['task', id] as const,
  sprints: (projectId: string) => ['sprints', projectId] as const,
  sprint: (id: string) => ['sprint', id] as const,
}
