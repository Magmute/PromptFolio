"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Activity, Calendar, TrendingUp, Bot, MoreHorizontal } from 'lucide-react';
import Link from 'next/link';

interface DashboardRecentAnalysisProps {
  projectId?: string;
}

export function DashboardRecentAnalysis({ projectId }: DashboardRecentAnalysisProps) {
  const { data: executions, isLoading } = useQuery({
    queryKey: ['dashboard-recent-analysis', projectId],
    queryFn: async () => {
      if (!projectId) return [];
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-task-executions`);
      if (!response.ok) throw new Error('Failed to fetch analysis executions');
      const data = await response.json();
      
      // Sort by created_at descending and take the most recent
      return Array.isArray(data) ? 
        data.sort((a, b) => new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()).slice(0, 6) : 
        [];
    },
    enabled: !!projectId
  });

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Recent Analysis</CardTitle>
          <CardDescription>Latest AI-powered market analysis</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {[1, 2, 3].map((i) => (
            <div key={i} className="flex items-center justify-between p-3 border rounded-lg animate-pulse">
              <div className="space-y-2">
                <div className="h-4 bg-muted rounded w-32"></div>
                <div className="h-3 bg-muted rounded w-20"></div>
              </div>
              <div className="h-5 bg-muted rounded w-16"></div>
            </div>
          ))}
        </CardContent>
      </Card>
    );
  }

  if (!executions || executions.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Activity className="w-5 h-5" />
            Recent Analysis
          </CardTitle>
          <CardDescription>Latest AI-powered market analysis</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Bot className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Analysis Yet</h3>
            <p className="text-muted-foreground mb-4">
              {projectId ? 'Recent analysis tasks will appear here when available.' : 'Select a project to view analysis history.'}
            </p>
          </div>
        </CardContent>
      </Card>
    );
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed': return 'bg-green-100 text-green-800 border-green-200';
      case 'running': return 'bg-blue-100 text-blue-800 border-blue-200';
      case 'failed': return 'bg-red-100 text-red-800 border-red-200';
      case 'pending': return 'bg-yellow-100 text-yellow-800 border-yellow-200';
      default: return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed': return <TrendingUp className="w-3 h-3" />;
      case 'running': return <Activity className="w-3 h-3" />;
      case 'failed': return <div className="w-3 h-3 bg-current rounded-full" />;
      case 'pending': return <Calendar className="w-3 h-3" />;
      default: return <div className="w-3 h-3 bg-current rounded-full" />;
    }
  };

  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between">
        <div>
          <CardTitle className="flex items-center gap-2">
            <Activity className="w-5 h-5" />
            Recent Analysis
          </CardTitle>
          <CardDescription>Latest AI-powered market analysis</CardDescription>
        </div>
        {projectId && (
          <Button variant="outline" size="sm" asChild>
            <Link href={`/projects/${projectId}/analysis`}>
              View All
            </Link>
          </Button>
        )}
      </CardHeader>
      <CardContent className="space-y-3">
        {executions.map((execution: any) => (
          <div
            key={execution.id}
            className="flex items-center justify-between p-3 border rounded-lg hover:bg-muted/50 transition-colors"
          >
            <div className="flex-1">
              <div className="flex items-center gap-2">
                <h4 className="font-medium text-sm">
                  Analysis: {execution.tickers?.slice(0, 2).join(', ')}
                  {execution.tickers?.length > 2 && ` +${execution.tickers.length - 2}`}
                </h4>
                <Badge className={`text-xs border ${getStatusColor(execution.status)}`}>
                  {getStatusIcon(execution.status)}
                  {execution.status}
                </Badge>
              </div>
              <div className="flex items-center gap-2 text-xs text-muted-foreground">
                <Calendar className="w-3 h-3" />
                {execution.created_at ? new Date(execution.created_at).toLocaleDateString() : 'Recent'}
                {execution.signals && execution.signals.length > 0 && (
                  <>
                    <span>•</span>
                    <span>{execution.signals.length} signals</span>
                  </>
                )}
              </div>
            </div>
            <div className="flex items-center gap-2">
              {execution.signals && execution.signals.length > 0 && (
                <Badge variant="outline" className="text-xs">
                  {execution.signals.filter((s: any) => s.signal === 'buy' || s.signal === 'strong_buy').length} Buy
                </Badge>
              )}
              {projectId && execution.task_id && (
                <Button variant="ghost" size="sm" asChild>
                  <Link href={`/projects/${projectId}/analysis/${execution.task_id}`}>
                    <MoreHorizontal className="w-4 h-4" />
                  </Link>
                </Button>
              )}
            </div>
          </div>
        ))}
      </CardContent>
    </Card>
  );
}