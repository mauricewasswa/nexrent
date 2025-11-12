// App.tsx
import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import { Toaster } from "@/components/ui/sonner"; // or "@/components/ui/toaster" depending on your setup
import LoginPage from "./app/auth/login";
import { ThemeProvider } from "./components/theme-provider";
import DashboardPage from "./app/dashboard/dashboard";

function App() {
  return (
    <ThemeProvider defaultTheme="light" storageKey="vite-ui-theme">
        <Router>
          {/* ✅ Toaster must be outside <Routes> */}
          <Toaster position="top-right" richColors theme="system" />

          <Routes>
            {/* Public routes */}
            <Route path="/" element={<LoginPage />} />
            <Route path="/dashboard" element={<DashboardPage />} />

            {/* Future protected routes example */}
            {/* <Route path="/dashboard" element={<Dashboard />} /> */}
          </Routes>
        </Router>
    </ThemeProvider>
  );
}

export default App;
