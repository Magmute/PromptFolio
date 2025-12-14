import { formatDistanceToNow } from 'date-fns';
import { CheckCircle2, XCircle, Clock, AlertCircle, Eye } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Skeleton } from '@/components/ui/skeleton';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Button } from '@/components/ui/button';
import { AnalysisTaskExecutionPublic } from '@/lib/api-types';
import { ExecutionResultCard } from '@/components/execution';

interface ExecutionHistoryTabProps {
  executions: AnalysisTaskExecutionPublic[];
  isLoading: boolean;
  error?: string;
  onExecutionSelect?: (executionId: string) => void;
  projectId?: string;
}

export default function ExecutionHistoryTab({
  executions,
  isLoading,
  error,
  onExecutionSelect,
  projectId
}: ExecutionHistoryTabProps) {
  if (error) {
    return (
      <Alert variant="destructive">
        <AlertCircle className="h-4 w-4" />
        <AlertDescription>{error}</AlertDescription>
      </Alert>
    );
  }

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Execution History</CardTitle>
          <CardDescription>Loading recent executions...</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {[...Array(3)].map((_, i) => (
              <div key={i} className="flex items-center space-x-4">
                <Skeleton className="h-12 w-12 rounded-full" />
                <div className="space-y-2 flex-1">
                  <Skeleton className="h-4 w-3/4" />
                  <Skeleton className="h-3 w-1/2" />
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  // Executions are already sorted by created_at in descending order (most recent first)
  const sortedExecutions = executions || [];

  if (!sortedExecutions || sortedExecutions.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Execution History</CardTitle>
          <CardDescription>No execution records found for this agent</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Clock className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
            <p className="text-muted-foreground">This agent hasn&apos;t been executed yet</p>
          </div>
        </CardContent>
      </Card>
    );
  }

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle2 className="h-5 w-5 text-green-500" />;
      case 'failed':
        return <XCircle className="h-5 w-5 text-red-500" />;
      case 'running':
        return <Clock className="h-5 w-5 text-blue-500 animate-spin" />;
      default:
        return <AlertCircle className="h-5 w-5 text-yellow-500" />;
    }
  };

  const getStatusBadge = (status: string) => {
    const variants = {
      completed: 'default',
      failed: 'destructive',
      running: 'secondary',
      pending: 'outline',
    } as const;

    return (
      <Badge variant={variants[status as keyof typeof variants] || 'outline'}>
        {status.charAt(0).toUpperCase() + status.slice(1)}
      </Badge>
    );
  };

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle>Execution History</CardTitle>
          <CardDescription>
            Recent executions of this agent ({sortedExecutions.length} total)
          </CardDescription>
        </CardHeader>
        <CardContent>
          <ScrollArea className="h-[400px] pr-4">
            <div className="space-y-4">
              {sortedExecutions.map((execution) => {
                // Parse the decision data if available
                let resultData = null;
                console.log('Processing execution:', execution.id, 'decision:', execution.decision);

                // Check if decision exists and is an object
                if (execution.decision && typeof execution.decision === 'object') {
                  const decisionData = execution.decision as any;
                  console.log('Decision data type:', typeof decisionData, 'keys:', Object.keys(decisionData));

                  // Case 1: Complete analysis result with structured data
                  if (decisionData.summary || decisionData.recommendations || decisionData.detailed_analysis) {
                    console.log('Found structured data');
                    resultData = {
                      summary: decisionData.summary || 'Analysis completed',
                      recommendations: decisionData.recommendations || [],
                      risk_factors: decisionData.risk_factors || [],
                      market_outlook: decisionData.market_outlook || 'Data unavailable',
                      data_sources_used: decisionData.data_sources_used || [],
                      detailed_analysis: decisionData.detailed_analysis || decisionData.raw_response || 'Detailed analysis data unavailable'
                    };
                  }
                  // Case 2: Only raw_response available (fallback from backend)
                  else if (decisionData.raw_response) {
                    console.log('Found raw_response');
                    resultData = {
                      summary: 'Analysis completed (raw response only)',
                      recommendations: [{
                        ticker: 'N/A',
                        action: 'hold',
                        confidence: 0.5,
                        reasoning: 'Analysis completed, but detailed structured data unavailable',
                        time_horizon: 'medium'
                      }],
                      risk_factors: ['Data parsing limitations'],
                      market_outlook: 'Cannot determine',
                      data_sources_used: ['Claude Code SDK'],
                      detailed_analysis: decisionData.raw_response
                    };
                  }
                  // Case 3: Error response
                  else if (decisionData.error) {
                    console.log('Found error response');
                    resultData = {
                      summary: 'Execution failed',
                      recommendations: [],
                      risk_factors: [decisionData.error.message || 'Unknown error'],
                      market_outlook: 'Unavailable',
                      data_sources_used: [],
                      detailed_analysis: `Error type: ${decisionData.error.type || 'Unknown'}`
                    };
                  }
                  // Case 4: Empty decision object
                  else if (Object.keys(decisionData).length === 0) {
                    console.log('Found empty decision object');
                    resultData = {
                      summary: 'Execution completed but no analysis results',
                      recommendations: [{
                        ticker: 'N/A',
                        action: 'hold',
                        confidence: 0.5,
                        reasoning: 'Execution completed but no analysis results were generated',
                        time_horizon: 'medium'
                      }],
                      risk_factors: ['No analysis data'],
                      market_outlook: 'Unknown',
                      data_sources_used: [],
                      detailed_analysis: 'This execution did not generate analysis result data.'
                    };
                  }
                  else {
                    console.log('Decision data structure not recognized:', decisionData);
                    // Try to create a result with whatever data we have
                    resultData = {
                      summary: 'Analysis data format anomaly',
                      recommendations: [{
                        ticker: 'N/A',
                        action: 'hold',
                        confidence: 0.5,
                        reasoning: 'Data format does not match expected format',
                        time_horizon: 'medium'
                      }],
                      risk_factors: ['Data format issues'],
                      market_outlook: 'Unable to determine',
                      data_sources_used: [],
                      detailed_analysis: JSON.stringify(decisionData, null, 2)
                    };
                  }
                }
                // Case 5: No decision field
                else {
                  console.log('No decision field found');
                  resultData = {
                    summary: 'No decision data',
                    recommendations: [{
                      ticker: 'N/A',
                      action: 'hold',
                      confidence: 0.5,
                      reasoning: 'This execution has no decision data',
                      time_horizon: 'medium'
                    }],
                    risk_factors: ['Missing decision data'],
                    market_outlook: 'Unknown',
                    data_sources_used: [],
                    detailed_analysis: 'This execution record lacks decision data fields.'
                  };
                }

                console.log('Final resultData for', execution.id, ':', resultData);
                console.log('About to render ExecutionResultCard with:', {
                  executionId: execution.id,
                  resultData: resultData,
                      resultDataIsNull: resultData === null,
                      resultDataHasRecommendations: resultData?.recommendations?.length > 0,
                      status: execution.status || 'pending'
                });

                return (
                  <ExecutionResultCard
                    key={execution.id}
                    result={resultData}
                    executionId={execution.id}
                    status={execution.status || 'pending'}
                    executionTime={formatDistanceToNow(
                      new Date(execution.created_at || ''),
                      { addSuffix: true }
                    )}
                    errorMessage={execution.context?.error_message}
                    compact={true}
                    projectId={projectId}
                  />
                );
              })}
            </div>
          </ScrollArea>
        </CardContent>
      </Card>

      {/* Quick Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <CheckCircle2 className="h-5 w-5 text-green-500" />
              <div>
                <p className="text-sm font-medium">Completed</p>
                <p className="text-2xl font-bold">
                  {sortedExecutions.filter(e => e.status === 'completed').length}
                </p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <Clock className="h-5 w-5 text-blue-500" />
              <div>
                <p className="text-sm font-medium">Running</p>
                <p className="text-2xl font-bold">
                  {sortedExecutions.filter(e => e.status === 'running').length}
                </p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <XCircle className="h-5 w-5 text-red-500" />
              <div>
                <p className="text-sm font-medium">Failed</p>
                <p className="text-2xl font-bold">
                  {sortedExecutions.filter(e => e.status === 'failed').length}
                </p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}