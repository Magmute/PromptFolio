"use client";

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import {
  Plus,
  Bot,
  Database,
  TrendingUp,
  FileText,
  Settings,
  Play,
  Eye,
  Wallet,
  BarChart3,
  Shield,
  Clock,
  Target
} from 'lucide-react';
import Link from 'next/link';

interface QuickAction {
  title: string;
  description: string;
  icon: React.ElementType;
  href: string;
  color: string;
  disabled: boolean;
  category: 'primary' | 'secondary' | 'analysis' | 'management';
}

interface DashboardQuickActionsProps {
  projectId?: string;
}

export function DashboardQuickActions({ projectId }: DashboardQuickActionsProps) {
  const actions: QuickAction[] = [
    // Primary Actions
    {
      title: 'Create Portfolio',
      description: 'Start a new investment portfolio',
      icon: Wallet,
      href: projectId ? `/projects/${projectId}/portfolio` : '/portfolio',
      color: 'bg-blue-50 text-blue-700 border-blue-200 hover:bg-blue-100',
      disabled: !projectId,
      category: 'primary'
    },
    {
      title: 'New Analysis',
      description: 'Run AI-powered market analysis',
      icon: Bot,
      href: projectId ? `/projects/${projectId}/analysis` : '/analysis',
      color: 'bg-green-50 text-green-700 border-green-200 hover:bg-green-100',
      disabled: !projectId,
      category: 'primary'
    },
    {
      title: 'Add Data Source',
      description: 'Connect financial data APIs',
      icon: Database,
      href: projectId ? `/projects/${projectId}/data-sources` : '/data-sources',
      color: 'bg-purple-50 text-purple-700 border-purple-200 hover:bg-purple-100',
      disabled: !projectId,
      category: 'primary'
    },

    // Analysis Actions
    {
      title: 'Strategy Builder',
      description: 'Design custom trading strategies',
      icon: TrendingUp,
      href: projectId ? `/projects/${projectId}/agents` : '/agents',
      color: 'bg-orange-50 text-orange-700 border-orange-200 hover:bg-orange-100',
      disabled: !projectId,
      category: 'analysis'
    },
    {
      title: 'Risk Analysis',
      description: 'Evaluate portfolio risk metrics',
      icon: Shield,
      href: projectId ? `/projects/${projectId}/risk` : '/risk',
      color: 'bg-red-50 text-red-700 border-red-200 hover:bg-red-100',
      disabled: !projectId,
      category: 'analysis'
    },
    {
      title: 'Performance Report',
      description: 'Generate detailed analytics',
      icon: BarChart3,
      href: projectId ? `/projects/${projectId}/reports` : '/reports',
      color: 'bg-indigo-50 text-indigo-700 border-indigo-200 hover:bg-indigo-100',
      disabled: !projectId,
      category: 'analysis'
    },

    // Management Actions
    {
      title: 'Manage Watchlist',
      description: 'Track market movements',
      icon: Eye,
      href: projectId ? `/projects/${projectId}/watchlist` : '/watchlist',
      color: 'bg-teal-50 text-teal-700 border-teal-200 hover:bg-teal-100',
      disabled: !projectId,
      category: 'management'
    },
    {
      title: 'Task Scheduler',
      description: 'Automate analysis tasks',
      icon: Clock,
      href: projectId ? `/projects/${projectId}/scheduler` : '/scheduler',
      color: 'bg-yellow-50 text-yellow-700 border-yellow-200 hover:bg-yellow-100',
      disabled: !projectId,
      category: 'management'
    },
    {
      title: 'Project Settings',
      description: 'Configure project preferences',
      icon: Settings,
      href: projectId ? `/projects/${projectId}/settings` : '/settings',
      color: 'bg-gray-50 text-gray-700 border-gray-200 hover:bg-gray-100',
      disabled: !projectId,
      category: 'management'
    }
  ];

  const primaryActions = actions.filter(action => action.category === 'primary');
  const analysisActions = actions.filter(action => action.category === 'analysis');
  const managementActions = actions.filter(action => action.category === 'management');

  if (!projectId) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Target className="w-5 h-5" />
            Quick Actions
          </CardTitle>
          <CardDescription>Common workflows and shortcuts</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Target className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">Select a Project</h3>
            <p className="text-muted-foreground">
              Choose a project above to access quick actions and workflows.
            </p>
          </div>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Target className="w-5 h-5" />
          Quick Actions
        </CardTitle>
        <CardDescription>Common workflows and shortcuts</CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Primary Actions */}
        <div>
          <h4 className="text-sm font-medium mb-3 text-muted-foreground">ESSENTIAL</h4>
          <div className="grid grid-cols-1 gap-3">
            {primaryActions.map((action) => {
              const IconComponent = action.icon;
              return (
                <Button
                  key={action.title}
                  variant="outline"
                  className={`h-auto p-4 justify-start ${action.color}`}
                  asChild
                >
                  <Link href={action.href} className="flex items-center gap-3">
                    <IconComponent className="w-5 h-5" />
                    <div className="text-left">
                      <div className="font-medium text-sm">{action.title}</div>
                      <div className="text-xs opacity-70">{action.description}</div>
                    </div>
                  </Link>
                </Button>
              );
            })}
          </div>
        </div>

        {/* Analysis Actions */}
        <div>
          <h4 className="text-sm font-medium mb-3 text-muted-foreground">ANALYSIS</h4>
          <div className="grid grid-cols-1 gap-2">
            {analysisActions.map((action) => {
              const IconComponent = action.icon;
              return (
                <Button
                  key={action.title}
                  variant="ghost"
                  size="sm"
                  className="h-auto p-3 justify-start hover:bg-muted/50"
                  asChild
                >
                  <Link href={action.href} className="flex items-center gap-3">
                    <IconComponent className="w-4 h-4" />
                    <div className="text-left">
                      <div className="font-medium text-sm">{action.title}</div>
                      <div className="text-xs text-muted-foreground">{action.description}</div>
                    </div>
                  </Link>
                </Button>
              );
            })}
          </div>
        </div>

        {/* Management Actions */}
        <div>
          <h4 className="text-sm font-medium mb-3 text-muted-foreground">MANAGEMENT</h4>
          <div className="grid grid-cols-1 gap-2">
            {managementActions.map((action) => {
              const IconComponent = action.icon;
              return (
                <Button
                  key={action.title}
                  variant="ghost"
                  size="sm"
                  className="h-auto p-3 justify-start hover:bg-muted/50"
                  asChild
                >
                  <Link href={action.href} className="flex items-center gap-3">
                    <IconComponent className="w-4 h-4" />
                    <div className="text-left">
                      <div className="font-medium text-sm">{action.title}</div>
                      <div className="text-xs text-muted-foreground">{action.description}</div>
                    </div>
                  </Link>
                </Button>
              );
            })}
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
