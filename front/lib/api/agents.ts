import { AgentDetail, AnalysisTaskPublic, AnalysisTaskExecutionPublic } from '@/lib/api-types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8055';

export async function getAgentDetail(projectId: string, agentId: string): Promise<AgentDetail> {
  const response = await fetch(`${API_BASE_URL}/api/v1/projects/${projectId}/agents/${agentId}`, {
    cache: 'no-store',
  });

  if (!response.ok) {
    if (response.status === 404) {
      throw new Error('Agent not found');
    }
    throw new Error('Failed to fetch agent details');
  }

  return response.json();
}

export async function getAgentExecutions(
  projectId: string, 
  agentId: string, 
  limit = 20, 
  offset = 0
): Promise<AnalysisTaskExecutionPublic[]> {
  const params = new URLSearchParams({
    agent_id: agentId,
    limit: limit.toString(),
    offset: offset.toString(),
  });

  const response = await fetch(
    `${API_BASE_URL}/api/v1/projects/${projectId}/analysis-task-executions?${params}`,
    { cache: 'no-store' }
  );

  if (!response.ok) {
    throw new Error('Failed to fetch agent executions');
  }

  const executions = await response.json();
  
  // Sort by created_at in descending order (most recent first)
  return executions.sort((a: AnalysisTaskExecutionPublic, b: AnalysisTaskExecutionPublic) => 
    new Date(b.created_at || '').getTime() - new Date(a.created_at || '').getTime()
  );
}
