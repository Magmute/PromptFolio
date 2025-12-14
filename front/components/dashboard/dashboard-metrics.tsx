"use client";

import { useQuery } from '@tanstack/react-query';
import { IconTrendingDown, IconTrendingUp, IconWallet, IconTarget, IconActivity, IconUsers } from "@tabler/icons-react";
import { Badge } from "@/components/ui/badge";
import { Card, CardAction, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";

interface Position {
  id: string;
  symbol?: string;
  quantity?: number;
}

interface Portfolio {
  id: string;
  cash?: number;
  positions?: Array<Position>;
}

interface Task {
  id: string;
  status: string;
}

interface Agent {
  id: string;
  name: string;
}

interface DashboardMetricsProps {
  projectId?: string;
}

export function DashboardMetrics({ projectId }: DashboardMetricsProps) {
  // Fetch dashboard metrics data
  const { data: metrics, isLoading } = useQuery({
    queryKey: ['dashboard-metrics', projectId],
    queryFn: async () => {
      if (!projectId) return null;
      
      // Fetch multiple endpoints to build comprehensive metrics
      const [portfoliosRes, tasksRes, agentsRes] = await Promise.all([
        fetch(`/api/v1/projects/${projectId}/portfolios`),
        fetch(`/api/v1/projects/${projectId}/analysis-tasks`),
        fetch(`/api/v1/projects/${projectId}/agents`)
      ]);

      const portfolios = portfoliosRes.ok ? await portfoliosRes.json() : [];
      const tasks = tasksRes.ok ? await tasksRes.json() : [];
      const agents = agentsRes.ok ? await agentsRes.json() : [];

      // Calculate metrics
      const totalValue = portfolios.reduce((sum: number, p: Portfolio) => sum + (p.cash || 0), 0);
      const totalPositions = portfolios.reduce((sum: number, p: Portfolio) => sum + (p.positions?.length || 0), 0);
      const activeTasks = tasks.filter((t: Task) => t.status === 'active').length;
      const totalAgents = agents.length;

      return {
        totalValue,
        totalPositions,
        activeTasks,
        totalAgents,
        portfolios: portfolios.length,
        tasks: tasks.length
      };
    },
    enabled: !!projectId
  });

  if (isLoading) {
    return (
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {[1, 2, 3, 4].map((i) => (
          <Card key={i} className="animate-pulse">
            <CardHeader>
              <div className="h-4 bg-muted rounded w-24"></div>
              <div className="h-8 bg-muted rounded w-16"></div>
            </CardHeader>
          </Card>
        ))}
      </div>
    );
  }

  if (!metrics || !projectId) {
    return (
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card className="@container/card">
          <CardHeader>
            <CardDescription>Portfolio Value</CardDescription>
            <CardTitle className="text-2xl font-semibold tabular-nums @[250px]/card:text-3xl">
              $0.00
            </CardTitle>
            <CardAction>
              <Badge variant="outline">
                <IconWallet className="w-4 h-4" />
                No Data
              </Badge>
            </CardAction>
          </CardHeader>
          <CardFooter className="flex-col items-start gap-1.5 text-sm">
            <div className="text-muted-foreground">
              Select a project to view metrics
            </div>
          </CardFooter>
        </Card>
      </div>
    );
  }

  return (
    <div className="*:data-[slot=card]:from-primary/5 *:data-[slot=card]:to-card dark:*:data-[slot=card]:bg-card grid grid-cols-1 gap-4 *:data-[slot=card]:bg-gradient-to-t *:data-[slot=card]:shadow-xs sm:grid-cols-2 lg:grid-cols-4">
      {/* Total Portfolio Value */}
      <Card className="@container/card">
        <CardHeader>
          <CardDescription>Total Portfolio Value</CardDescription>
          <CardTitle className="text-2xl font-semibold tabular-nums @[250px]/card:text-3xl">
            ${metrics.totalValue.toLocaleString()}
          </CardTitle>
          <CardAction>
            <Badge variant="outline">
              <IconWallet className="w-4 h-4" />
              {metrics.portfolios} Portfolios
            </Badge>
          </CardAction>
        </CardHeader>
        <CardFooter className="flex-col items-start gap-1.5 text-sm">
          <div className="line-clamp-1 flex gap-2 font-medium">
            Available Cash <IconTrendingUp className="size-4" />
          </div>
          <div className="text-muted-foreground">
            Across {metrics.portfolios} active portfolios
          </div>
        </CardFooter>
      </Card>

      {/* Active Positions */}
      <Card className="@container/card">
        <CardHeader>
          <CardDescription>Active Positions</CardDescription>
          <CardTitle className="text-2xl font-semibold tabular-nums @[250px]/card:text-3xl">
            {metrics.totalPositions}
          </CardTitle>
          <CardAction>
            <Badge variant="outline">
              <IconActivity className="w-4 h-4" />
              Holdings
            </Badge>
          </CardAction>
        </CardHeader>
        <CardFooter className="flex-col items-start gap-1.5 text-sm">
          <div className="line-clamp-1 flex gap-2 font-medium">
            Investment positions <IconTarget className="size-4" />
          </div>
          <div className="text-muted-foreground">
            Total open market positions
          </div>
        </CardFooter>
      </Card>

      {/* Analysis Tasks */}
      <Card className="@container/card">
        <CardHeader>
          <CardDescription>Analysis Tasks</CardDescription>
          <CardTitle className="text-2xl font-semibold tabular-nums @[250px]/card:text-3xl">
            {metrics.activeTasks}
          </CardTitle>
          <CardAction>
            <Badge variant="outline">
              <IconTrendingUp className="w-4 h-4" />
              {metrics.tasks} Total
            </Badge>
          </CardAction>
        </CardHeader>
        <CardFooter className="flex-col items-start gap-1.5 text-sm">
          <div className="line-clamp-1 flex gap-2 font-medium">
            Active automation <IconActivity className="size-4" />
          </div>
          <div className="text-muted-foreground">
            Scheduled analysis tasks running
          </div>
        </CardFooter>
      </Card>

      {/* AI Agents */}
      <Card className="@container/card">
        <CardHeader>
          <CardDescription>AI Agents</CardDescription>
          <CardTitle className="text-2xl font-semibold tabular-nums @[250px]/card:text-3xl">
            {metrics.totalAgents}
          </CardTitle>
          <CardAction>
            <Badge variant="outline">
              <IconUsers className="w-4 h-4" />
              Configured
            </Badge>
          </CardAction>
        </CardHeader>
        <CardFooter className="flex-col items-start gap-1.5 text-sm">
          <div className="line-clamp-1 flex gap-2 font-medium">
            AI-powered analysis <IconTrendingUp className="size-4" />
          </div>
          <div className="text-muted-foreground">
            Ready for market analysis
          </div>
        </CardFooter>
      </Card>
    </div>
  );
}