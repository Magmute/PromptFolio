import { useQuery } from '@tanstack/react-query';
import { getAgentDetail, getAgentExecutions } from '@/lib/api/agents';
import { AgentDetail, AnalysisTaskExecutionPublic } from '@/lib/api-types';

export function useAgentDetail(projectId: string, agentId: string) {
  return useQuery<AgentDetail, Error>({
    queryKey: ['agent', projectId, agentId],
    queryFn: () => getAgentDetail(projectId, agentId),
    enabled: !!projectId && !!agentId,
    staleTime: 5 * 60 * 1000, // 5 minutes
  });
}

export function useAgentExecutions(
  projectId: string, 
  agentId: string, 
  limit = 20, 
  offset = 0
) {
  return useQuery<AnalysisTaskExecutionPublic[], Error>({
    queryKey: ['agent-executions', projectId, agentId, limit, offset],
    queryFn: () => getAgentExecutions(projectId, agentId, limit, offset),
    enabled: !!projectId && !!agentId,
    staleTime: 60 * 1000, // 1 minute
  });
}