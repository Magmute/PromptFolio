'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Separator } from '@/components/ui/separator';
import { Alert, AlertDescription } from '@/components/ui/alert';
import {
  ArrowLeft,
  TrendingUp,
  TrendingDown,
  Minus,
  AlertTriangle,
  ExternalLink,
  Clock,
  CheckCircle,
  XCircle,
  Loader2
} from 'lucide-react';

interface Recommendation {
  ticker: string;
  action: 'buy' | 'sell' | 'hold' | 'bearish' | 'bullish' | 'neutral';
  confidence: number;
  reasoning: string;
  target_price?: number;
  time_horizon: 'short' | 'medium' | 'long';
}

interface ExecutionResult {
  summary: string;
  recommendations: Recommendation[];
  risk_factors: string[];
  market_outlook: string;
  data_sources_used: string[];
  detailed_analysis: string;
}

interface ExecutionDetails {
  id: string;
  status: 'completed' | 'failed' | 'running' | 'pending';
  created_at: string;
  updated_at: string;
  decision: any;
  context?: {
    error_message?: string;
  };
}

export default function ExecutionResultPage() {
  const params = useParams();
  const router = useRouter();
  const executionId = params.id as string;
  const projectId = params.projectId as string;

  const [execution, setExecution] = useState<ExecutionDetails | null>(null);
  const [result, setResult] = useState<ExecutionResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchExecutionDetails = async () => {
      try {
        setLoading(true);
        setError(null);

        // Fetch execution details
        const response = await fetch(`/api/v1/projects/${projectId}/analysis-task-executions/${executionId}`);
        if (!response.ok) {
          throw new Error(`Failed to fetch execution details: ${response.statusText}`);
        }

        const executionData = await response.json();
        setExecution(executionData);

        // Parse result data
        if (executionData.decision && typeof executionData.decision === 'object') {
          const decisionData = executionData.decision as any;

          if (decisionData.summary || decisionData.recommendations || decisionData.detailed_analysis) {
            setResult({
              summary: decisionData.summary || 'Analysis completed',
              recommendations: decisionData.recommendations || [],
              risk_factors: decisionData.risk_factors || [],
              market_outlook: decisionData.market_outlook || 'Data unavailable',
              data_sources_used: decisionData.data_sources_used || [],
              detailed_analysis: decisionData.detailed_analysis || decisionData.raw_response || 'Detailed analysis data unavailable'
            });
          } else if (decisionData.raw_response) {
            setResult({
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
            });
          } else if (decisionData.error) {
            setResult({
              summary: 'Execution failed',
              recommendations: [],
              risk_factors: [decisionData.error.message || 'Unknown error'],
              market_outlook: 'Unavailable',
              data_sources_used: [],
              detailed_analysis: `Error type: ${decisionData.error.type || 'Unknown'}`
            });
          }
        } else {
          setResult({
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
          });
        }
      } catch (err) {
        console.error('Error fetching execution details:', err);
        setError(err instanceof Error ? err.message : 'Failed to load execution details');
      } finally {
        setLoading(false);
      }
    };

    if (executionId) {
      fetchExecutionDetails();
    }
  }, [executionId]);

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="h-5 w-5 text-green-500" />;
      case 'failed':
        return <XCircle className="h-5 w-5 text-red-500" />;
      case 'running':
        return <Loader2 className="h-5 w-5 text-blue-500 animate-spin" />;
      default:
        return <Clock className="h-5 w-5 text-gray-500" />;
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

  const getActionIcon = (action: string) => {
    switch (action) {
      case 'buy':
      case 'bullish':
        return <TrendingUp className="h-4 w-4 text-green-600" />;
      case 'sell':
      case 'bearish':
        return <TrendingDown className="h-4 w-4 text-red-600" />;
      case 'hold':
      case 'neutral':
        return <Minus className="h-4 w-4 text-yellow-600" />;
      default:
        return <AlertTriangle className="h-4 w-4 text-gray-600" />;
    }
  };

  const getActionBadgeVariant = (action: string) => {
    switch (action) {
      case 'buy':
      case 'bullish':
        return 'default';
      case 'sell':
      case 'bearish':
        return 'destructive';
      case 'hold':
      case 'neutral':
        return 'secondary';
      default:
        return 'outline';
    }
  };

  const getTimeHorizonBadgeVariant = (horizon: string) => {
    switch (horizon) {
      case 'short':
        return 'bg-blue-100 text-blue-800 border-blue-200';
      case 'medium':
        return 'bg-purple-100 text-purple-800 border-purple-200';
      case 'long':
        return 'bg-green-100 text-green-800 border-green-200';
      default:
        return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  if (loading) {
    return (
      <div className="container mx-auto p-6">
        <div className="flex items-center justify-center min-h-[400px]">
          <Loader2 className="h-8 w-8 animate-spin mr-2" />
          Loading execution details...
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto p-6">
        <Alert variant="destructive">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>{error}</AlertDescription>
        </Alert>
      </div>
    );
  }

  if (!execution || !result) {
    return (
      <div className="container mx-auto p-6">
        <Alert>
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>Execution not found</AlertDescription>
        </Alert>
      </div>
    );
  }

  return (
    <div className="container mx-auto p-6 max-w-4xl">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center gap-4">
          <Button
            variant="ghost"
            onClick={() => router.back()}
            className="flex items-center gap-2"
          >
            <ArrowLeft className="h-4 w-4" />
            Back
          </Button>
          <h1 className="text-2xl font-bold">Analysis Execution Results</h1>
        </div>
        <div className="flex items-center gap-2">
          {getStatusIcon(execution.status)}
          {getStatusBadge(execution.status)}
        </div>
      </div>

      {/* Execution Details */}
      <Card className="mb-6">
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            {getStatusIcon(execution.status)}
            Execution Details
          </CardTitle>
          <CardDescription>
            Execution ID: {execution.id}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
            <div>
              <span className="font-medium">Created:</span>
              <div>{new Date(execution.created_at).toLocaleString()}</div>
            </div>
            <div>
              <span className="font-medium">Updated:</span>
              <div>{new Date(execution.updated_at).toLocaleString()}</div>
            </div>
            <div>
              <span className="font-medium">Status:</span>
              <div className="flex items-center gap-2 mt-1">
                {getStatusBadge(execution.status)}
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Analysis Summary */}
      <Card className="mb-6">
        <CardHeader>
          <CardTitle>Analysis Summary</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-gray-700 leading-relaxed">{result.summary}</p>
        </CardContent>
      </Card>

      {/* Recommendations */}
      {result.recommendations.length > 0 && (
        <Card className="mb-6">
          <CardHeader>
            <CardTitle>Investment Recommendations</CardTitle>
            <CardDescription>
              Based on the analysis, here are the recommended actions
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {result.recommendations.map((rec, index) => (
                <div key={index} className="border rounded-lg p-4">
                  <div className="flex items-start justify-between mb-3">
                    <div className="flex items-center gap-3">
                      {getActionIcon(rec.action)}
                      <span className="font-medium text-lg">{rec.ticker}</span>
                      <Badge variant={getActionBadgeVariant(rec.action)}>
                        {rec.action.toUpperCase()}
                      </Badge>
                      <Badge variant="outline" className={getTimeHorizonBadgeVariant(rec.time_horizon)}>
                        {rec.time_horizon.toUpperCase()}
                      </Badge>
                    </div>
                    <div className="text-right">
                      <div className="text-sm text-muted-foreground">Confidence</div>
                      <div className="text-lg font-medium">
                        {(rec.confidence * 100).toFixed(0)}%
                      </div>
                    </div>
                  </div>
                  <p className="text-gray-600 mb-3">{rec.reasoning}</p>
                  {rec.target_price && (
                    <div className="text-sm">
                      <span className="font-medium">Target Price: </span>
                      <span className="text-green-600 font-medium">${rec.target_price.toFixed(2)}</span>
                    </div>
                  )}
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}

      {/* Risk Factors */}
      {result.risk_factors.length > 0 && (
        <Card className="mb-6">
          <CardHeader>
            <CardTitle>Risk Factors</CardTitle>
            <CardDescription>
              Key risks and considerations for this analysis
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ul className="space-y-2">
              {result.risk_factors.map((risk, index) => (
                <li key={index} className="flex items-start gap-2">
                  <AlertTriangle className="h-4 w-4 text-yellow-500 mt-0.5 flex-shrink-0" />
                  <span className="text-gray-700">{risk}</span>
                </li>
              ))}
            </ul>
          </CardContent>
        </Card>
      )}

      {/* Market Outlook */}
      <Card className="mb-6">
        <CardHeader>
          <CardTitle>Market Outlook</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-gray-700 leading-relaxed">{result.market_outlook}</p>
        </CardContent>
      </Card>

      {/* Data Sources */}
      {result.data_sources_used.length > 0 && (
        <Card className="mb-6">
          <CardHeader>
            <CardTitle>Data Sources Used</CardTitle>
            <CardDescription>
              Data sources consulted for this analysis
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="flex flex-wrap gap-2">
              {result.data_sources_used.map((source, index) => (
                <Badge key={index} variant="outline" className="flex items-center gap-1">
                  <ExternalLink className="h-3 w-3" />
                  {source}
                </Badge>
              ))}
            </div>
          </CardContent>
        </Card>
      )}

      {/* Detailed Analysis */}
      <Card>
        <CardHeader>
          <CardTitle>Detailed Analysis</CardTitle>
          <CardDescription>
            Complete analysis report and methodology
          </CardDescription>
        </CardHeader>
        <CardContent>
          <ScrollArea className="h-[400px] pr-4">
            <div className="whitespace-pre-wrap text-gray-700 font-mono text-sm">
              {result.detailed_analysis}
            </div>
          </ScrollArea>
        </CardContent>
      </Card>
    </div>
  );
}