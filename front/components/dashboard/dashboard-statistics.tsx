"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { BarChart3, Users, Target, Activity } from 'lucide-react';

interface DashboardStatisticsProps {
  projectId?: string;
}

interface Statistics {
  projectCount: number;
  agentCount: number;
  taskCount: number;
  executionCount: number;
}

export function DashboardStatistics({ projectId }: DashboardStatisticsProps) {
  const { data: stats, isLoading } = useQuery({
    queryKey: ['dashboard-statistics', projectId],
    queryFn: async () => {
      // Fetch global statistics
      const [projectsRes, agentsRes, tasksRes, executionsRes] = await Promise.all([
        fetch('/api/v1/projects'),
        projectId ? fetch(`/api/v1/projects/${projectId}/agents`) : null,
        projectId ? fetch(`/api/v1/projects/${projectId}/analysis-tasks`) : null,
        projectId ? fetch(`/api/v1/projects/${projectId}/analysis-task-executions`) : null
      ]);

      const projects = projectsRes.ok ? await projectsRes.json() : [];
      const agents = agentsRes?.ok ? await agentsRes.json() : [];
      const tasks = tasksRes?.ok ? await tasksRes.json() : [];
      const executions = executionsRes?.ok ? await executionsRes.json() : [];

      const statistics: Statistics = {
        projectCount: Array.isArray(projects) ? projects.length : 0,
        agentCount: Array.isArray(agents) ? agents.length : 0,
        taskCount: Array.isArray(tasks) ? tasks.length : 0,
        executionCount: Array.isArray(executions) ? executions.length : 0
      };

      return statistics;
    }
  });

  if (isLoading) {
    return (
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {[1, 2, 3, 4].map((i) => (
          <Card key={i} className="animate-pulse">
            <CardHeader className="pb-2">
              <div className="h-4 bg-muted rounded w-16"></div>
            </CardHeader>
            <CardContent>
              <div className="h-8 bg-muted rounded w-12"></div>
            </CardContent>
          </Card>
        ))}
      </div>
    );
  }

  if (!stats) {
    return (
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {[
          { title: 'Projects', value: 0, icon: BarChart3 },
          { title: 'Agents', value: 0, icon: Users },
          { title: 'Tasks', value: 0, icon: Target },
          { title: 'Executions', value: 0, icon: Activity }
        ].map((stat) => (
          <Card key={stat.title}>
            <CardHeader className="pb-2">
              <CardDescription className="flex items-center gap-2">
                <stat.icon className="w-4 h-4" />
                {stat.title}
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">-</div>
            </CardContent>
          </Card>
        ))}
      </div>
    );
  }

  const statItems = [
    {
      title: 'Projects',
      value: stats.projectCount,
      icon: BarChart3,
      color: 'text-muted-foreground'
    },
    {
      title: 'Agents',
      value: stats.agentCount,
      icon: Users,
      color: 'text-muted-foreground'
    },
    {
      title: 'Tasks',
      value: stats.taskCount,
      icon: Target,
      color: 'text-muted-foreground'
    },
    {
      title: 'Executions',
      value: stats.executionCount,
      icon: Activity,
      color: 'text-muted-foreground'
    }
  ];

  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
      {statItems.map((stat) => (
        <Card key={stat.title} className="hover:bg-muted/50 transition-colors">
          <CardHeader className="pb-2">
            <CardDescription className="flex items-center gap-2">
              <stat.icon className={`w-4 h-4 ${stat.color}`} />
              {stat.title}
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stat.value.toLocaleString()}</div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}