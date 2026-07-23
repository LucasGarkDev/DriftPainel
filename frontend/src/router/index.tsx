import { createBrowserRouter } from 'react-router-dom';
import { AppShell } from '../components/layout/AppShell';
import { AboutPage } from '../pages/AboutPage';
import { AlertsPage } from '../pages/AlertsPage';
import { DashboardPage } from '../pages/DashboardPage';
import { DriftRunDetailsPage } from '../pages/DriftRunDetailsPage';
import { FeatureDetailPage } from '../pages/FeatureDetailPage';
import { FeatureRankingPage } from '../pages/FeatureRankingPage';
import { HistoryPage } from '../pages/HistoryPage';
import { ProjectDetailPage } from '../pages/ProjectDetailPage';
import { ProjectsPage } from '../pages/ProjectsPage';
import { ReportsPage } from '../pages/ReportsPage';
import { SettingsPage } from '../pages/SettingsPage';
import { UploadDatasetsPage } from '../pages/UploadDatasetsPage';

export const router = createBrowserRouter([
  {
    path: '/',
    element: <AppShell />,
    children: [
      { index: true, element: <DashboardPage /> },
      { path: 'projects', element: <ProjectsPage /> },
      { path: 'projects/:projectId', element: <ProjectDetailPage /> },
      { path: 'projects/:projectId/upload', element: <UploadDatasetsPage /> },
      { path: 'projects/:projectId/runs/:runId', element: <DriftRunDetailsPage /> },
      { path: 'projects/:projectId/runs/:runId/features', element: <FeatureRankingPage /> },
      { path: 'projects/:projectId/runs/:runId/features/:featureName', element: <FeatureDetailPage /> },
      { path: 'projects/:projectId/reports', element: <ReportsPage /> },
      { path: 'projects/:projectId/alerts', element: <AlertsPage /> },
      { path: 'history', element: <HistoryPage /> },
      { path: 'settings', element: <SettingsPage /> },
      { path: 'about', element: <AboutPage /> }
    ]
  }
]);
