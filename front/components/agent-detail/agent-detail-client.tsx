'use client';

import { useState } from 'react';
import { AlertCircle } from 'lucide-react';
import { useAgentDetail, useAgentExecutions } from '@/hooks/use-agent';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Skeleton } from '@/components/ui/skeleton';
import AgentHeader from './agent-header';
import TabNavigation from './tab-navigation';
import OverviewTab from './overview-tab';
import ExecutionHistoryTab from './execution-history-tab';

interface AgentDetailClientProps {
  projectId: string;
  agentId: string;
}

export default function AgentDetailClient({ projectId, agentId }: AgentDetailClientProps) {
  const [activeTab, setActiveTab] = useState<'overview' | 'history'>('overview');
  
  const { data: agent, error: agentError, isLoading: agentLoading } = useAgentDetail(projectId, agentId);
  const { data: executions, error: executionsError, isLoading: executionsLoading } = useAgentExecutions(projectId, agentId);

  if (agentLoading) {
    return <AgentDetailSkeleton />;
  }

  if (agentError) {
    return (
      <Alert variant="destructive">
        <AlertCircle className="h-4 w-4" />
        <AlertDescription>
          {agentError.message === 'Agent not found' 
            ? 'Agent not found. It may have been deleted or you don\'t have access.'
            : 'Failed to load agent details. Please try again.'}
        </AlertDescription>
      </Alert>
    );
  }

  if (!agent) {
    return (
      <Alert variant="destructive">
        <AlertCircle className="h-4 w-4" />
        <AlertDescription>Agent not found</AlertDescription>
      </Alert>
    );
  }

  return (
    <div className="max-w-6xl mx-auto space-y-6">
      <AgentHeader agent={agent} projectId={projectId} />
      
      <TabNavigation activeTab={activeTab} onTabChange={setActiveTab} />
      
      <div className="mt-6">
        {activeTab === 'overview' ? (
          <OverviewTab agent={agent} projectId={projectId} />
        ) : (
          <ExecutionHistoryTab
            executions={executions || []}
            isLoading={executionsLoading}
            error={executionsError?.message}
            projectId={projectId}
          />
        )}
      </div>
    </div>
  );
}

function AgentDetailSkeleton() {
  return (
    <div className="space-y-6">
      <div className="bg-card rounded-lg p-6 border">
        <Skeleton className="h-8 w-48 mb-2" />
        <Skeleton className="h-4 w-full mb-4" />
        <Skeleton className="h-4 w-32" />
      </div>
      
      <div className="bg-card rounded-lg p-6 border">
        <Skeleton className="h-6 w-24 mb-4" />
        <div className="space-y-3">
          <Skeleton className="h-4 w-full" />
          <Skeleton className="h-4 w-3/4" />
          <Skeleton className="h-4 w-1/2" />
        </div>
      </div>
    </div>
  );
}