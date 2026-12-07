import { createBrowserRouter } from "react-router";

import AppLayout from "../components/layout/AppLayout";

import DashboardPage from "../features/meetings/pages/DashboardPage";
import MeetingsPage from "../features/meetings/pages/MeetingsPage";
import MeetingDetailsPage from "../features/meetings/pages/MeetingDetailsPage";

export const router = createBrowserRouter([
  {
    element: <AppLayout />,
    children: [
      {
        path: "/",
        element: <DashboardPage />,
      },
      {
        path: "/meetings",
        element: <MeetingsPage />,
      },
      {
        path: "/meetings/:meetingId",
        element: <MeetingDetailsPage />,
      },
    ],
  },
]);
