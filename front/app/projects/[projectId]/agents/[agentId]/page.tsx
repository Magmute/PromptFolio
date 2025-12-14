import { notFound } from 'next/navigation';
import { Suspense } from 'react';
import AgentDetailClient from '@/components/agent-detail/agent-detail-client';

interface AgentDetailPageProps {
  params: {
    projectId: string;
    agentId: string;
  };
}

export default async function AgentDetailPage({ params }: AgentDetailPageProps) {
  const { projectId, agentId } = params;

  // Server-side validation logic can be added here
  if (!projectId || !agentId) {
    notFound();
  }

  return (
    <div className="container mx-auto py-6 px-4">
      <Suspense fallback={<AgentDetailSkeleton />}>
        <AgentDetailClient projectId={projectId} agentId={agentId} />
      </Suspense>
    </div>
  );
}

function AgentDetailSkeleton() {
  return (
    <div className="space-y-6">
      <div className="bg-card rounded-lg p-6 border">
        <div className="h-8 w-48 bg-muted animate-pulse rounded mb-2"></div>
        <div className="h-4 w-full bg-muted animate-pulse rounded mb-4"></div>
        <div className="h-4 w-32 bg-muted animate-pulse rounded"></div>
      </div>
      
      <div className="bg-card rounded-lg p-6 border">
        <div className="h-6 w-24 bg-muted animate-pulse rounded mb-4"></div>
        <div className="space-y-3">
          <div className="h-4 w-full bg-muted animate-pulse rounded"></div>
          <div className="h-4 w-3/4 bg-muted animate-pulse rounded"></div>
          <div className="h-4 w-1/2 bg-muted animate-pulse rounded"></div>
        </div>
      </div>
    </div>
  );
}