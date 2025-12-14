"use client";

import { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { DashboardStatistics } from '@/components/dashboard/dashboard-statistics';
import { DashboardWatchlist } from '@/components/dashboard/dashboard-watchlist';
import { DashboardPortfolio } from '@/components/dashboard/dashboard-portfolio';
import { DashboardAnalysis } from '@/components/dashboard/dashboard-analysis';

interface Project {
  id: string;
  name: string;
  description?: string;
}

export default function DashboardPage() {
  const [selectedProjectId, setSelectedProjectId] = useState<string | null>(null);

  const { data: projects } = useQuery({
    queryKey: ['projects'],
    queryFn: async () => {
      const response = await fetch('/api/v1/projects');
      if (!response.ok) throw new Error('Failed to fetch projects');
      return response.json() as Promise<Project[]>;
    }
  });

  // Auto-select first project if none selected
  useEffect(() => {
    if (!selectedProjectId && projects && projects.length > 0) {
      setSelectedProjectId(projects[0].id);
    }
  }, [projects, selectedProjectId]);

  return (
    <div className="p-4 md:p-6 space-y-6">
      {/* Statistics Overview */}
      <section>
        <DashboardStatistics projectId={selectedProjectId || undefined} />
      </section>

      {/* Main Content - 2 Column Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Left Column */}
        <div className="space-y-6">
          <DashboardWatchlist projectId={selectedProjectId || undefined} />
          <DashboardPortfolio projectId={selectedProjectId || undefined} />
        </div>
        
        {/* Right Column */}
        <div className="space-y-6">
          <DashboardAnalysis projectId={selectedProjectId || undefined} />
        </div>
      </div>
    </div>
  );
}
