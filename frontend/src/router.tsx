import { createBrowserRouter } from 'react-router-dom'
import AppLayout from './components/layout/AppLayout'
import LoginPage from './pages/LoginPage'
import DashboardPage from './pages/DashboardPage'
import ProjectListPage from './pages/ProjectListPage'
import ProjectDetailPage from './pages/ProjectDetailPage'
import InitiativeDetailPage from './pages/InitiativeDetailPage'
import EpicDetailPage from './pages/EpicDetailPage'
import StoryDetailPage from './pages/StoryDetailPage'
import SprintBoardPage from './pages/SprintBoardPage'

export const router = createBrowserRouter([
  { path: '/login', element: <LoginPage /> },
  {
    element: <AppLayout />,
    children: [
      { path: '/', element: <DashboardPage /> },
      { path: '/projects', element: <ProjectListPage /> },
      { path: '/projects/:projectId', element: <ProjectDetailPage /> },
      { path: '/initiatives/:initiativeId', element: <InitiativeDetailPage /> },
      { path: '/epics/:epicId', element: <EpicDetailPage /> },
      { path: '/stories/:storyId', element: <StoryDetailPage /> },
      { path: '/sprints/:sprintId', element: <SprintBoardPage /> },
    ],
  },
])
