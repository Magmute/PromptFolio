'use client';

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ExecutionResultDisplay, ExecutionResult } from './execution-result-display';
import {
  Clock,
  CheckCircle,
  XCircle,
  Loader2
} from 'lucide-react';
import { useRouter } from 'next/navigation';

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

interface ExecutionResultCardProps {
  result: ExecutionResult | null;
  executionId: string;
  status: 'completed' | 'failed' | 'running';
  executionTime?: string;
  errorMessage?: string;
  compact?: boolean;
  projectId?: string;
}

export function ExecutionResultCard({
  result,
  executionId,
  status,
  executionTime,
  errorMessage,
  compact = false,
  projectId
}: ExecutionResultCardProps) {
  const router = useRouter();

  // Debug: Log what we received
  console.log('ExecutionResultCard received:', {
    executionId,
    status,
    result,
    resultType: typeof result,
    hasResult: !!result,
    hasRecommendations: result?.recommendations?.length > 0
  });

  const handleCardClick = () => {
    if (result && (status === 'completed' || status === 'failed')) {
      const url = projectId
        ? `/execution-results/${projectId}/${executionId}`
        : `/execution-results/${executionId}`;
      router.push(url);
    }
  };

  const getStatusIcon = () => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="h-4 w-4 text-green-600" />;
      case 'failed':
        return <XCircle className="h-4 w-4 text-red-600" />;
      case 'running':
        return <Loader2 className="h-4 w-4 text-blue-600 animate-spin" />;
      default:
        return <Clock className="h-4 w-4 text-gray-600" />;
    }
  };

  const getStatusColor = () => {
    switch (status) {
      case 'completed':
        return 'text-green-600';
      case 'failed':
        return 'text-red-600';
      case 'running':
        return 'text-blue-600';
      default:
        return 'text-gray-600';
    }
  };

  
  
  // Handle case where result is null (no analysis data available)
  if (!result) {
    return (
      <Card className={`${compact ? 'p-4' : ''} ${status === 'completed' || status === 'failed' ? 'cursor-pointer hover:shadow-md transition-all duration-200 hover:scale-[1.02]' : ''}`}
                onClick={status === 'completed' || status === 'failed' ? handleCardClick : undefined}>
        <CardHeader className={compact ? 'pb-3' : ''}>
          <div className="flex items-center justify-between">
            <CardTitle className="text-lg flex items-center gap-2">
              {getStatusIcon()}
              {status === 'completed' ? 'Analysis Complete' : 'Processing...'}
            </CardTitle>
            <Badge variant={status === 'completed' ? 'default' : 'secondary'}>
              {status === 'completed' ? 'Success' : status}
            </Badge>
          </div>
          {executionTime && (
            <CardDescription className="mt-2">
              Executed {executionTime}
            </CardDescription>
          )}
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            <p className="text-sm text-muted-foreground">
              {status === 'completed'
                ? 'Analysis completed, but result data could not be parsed.'
                : 'Analysis is currently in progress.'}
            </p>
            {status === 'completed' && (
              <div className="text-xs text-muted-foreground bg-amber-50 border border-amber-200 p-3 rounded">
                <p className="font-medium text-amber-800 mb-2">Debug Information:</p>
                <p>Execution ID: {executionId}</p>
                <p>Status: {status}</p>
                <p className="mt-2">Open browser console (F12) to see the actual data structure.</p>
                <p className="mt-1">Look for "Execution decision data" logs.</p>
              </div>
            )}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (status === 'failed') {
    return (
      <Card className={`${compact ? 'p-4' : ''} cursor-pointer hover:shadow-md transition-all duration-200 hover:scale-[1.02]`}
                onClick={handleCardClick}>
        <CardHeader className={compact ? 'pb-3' : ''}>
          <div className="flex items-center justify-between">
            <CardTitle className="text-lg flex items-center gap-2">
              {getStatusIcon()}
              Execution Failed
            </CardTitle>
            <Badge variant="destructive">Error</Badge>
          </div>
        </CardHeader>
        <CardContent>
          {errorMessage && (
            <p className="text-sm text-red-600">{errorMessage}</p>
          )}
        </CardContent>
      </Card>
    );
  }

  if (status === 'running') {
    return (
      <Card className={`${compact ? 'p-4' : ''} opacity-75`}>
        <CardHeader className={compact ? 'pb-3' : ''}>
          <div className="flex items-center justify-between">
            <CardTitle className="text-lg flex items-center gap-2">
              {getStatusIcon()}
              Analysis in Progress...
            </CardTitle>
            <Badge variant="secondary">Running</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">
            Claude AI is analyzing the selected tickers and generating investment recommendations.
          </p>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card className={`${compact ? 'p-4' : ''} cursor-pointer hover:shadow-md transition-all duration-200 hover:scale-[1.02]`}
                onClick={handleCardClick}>
      <CardHeader className={compact ? 'pb-3' : ''}>
        <div className="flex items-center justify-between">
          <CardTitle className="text-lg flex items-center gap-2">
            {getStatusIcon()}
            Analysis Complete
          </CardTitle>
          <div className="flex items-center gap-2">
            <Badge variant="default">Success</Badge>
            {executionTime && (
              <span className="text-sm text-muted-foreground flex items-center gap-1">
                <Clock className="h-3 w-3" />
                {executionTime}
              </span>
            )}
          </div>
        </div>
        {!compact && result.summary && (
          <CardDescription className="mt-2">
            {result.summary.length > 100 ? `${result.summary.substring(0, 100)}...` : result.summary}
          </CardDescription>
        )}
      </CardHeader>
      <CardContent>
        {/* Trading Signals */}
        <div className="space-y-2">
          {(() => {
            // Group recommendations by action
            const groupedSignals = result.recommendations.reduce((acc, rec) => {
              const action = rec.action.toUpperCase();
              if (!acc[action]) {
                acc[action] = [];
              }
              acc[action].push(rec.ticker);
              return acc;
            }, {} as Record<string, string[]>);

            // Display signals inline, grouped by action
            const signalElements = Object.entries(groupedSignals).map(([action, tickers]) => {
              const getActionStyle = (action: string) => {
                switch (action) {
                  case 'BUY':
                  case 'BULLISH':
                    return 'text-green-700 bg-green-100 px-2 py-1 rounded text-xs font-medium';
                  case 'SELL':
                  case 'BEARISH':
                    return 'text-red-700 bg-red-100 px-2 py-1 rounded text-xs font-medium';
                  case 'HOLD':
                  case 'NEUTRAL':
                    return 'text-yellow-700 bg-yellow-100 px-2 py-1 rounded text-xs font-medium';
                  default:
                    return 'text-gray-700 bg-gray-100 px-2 py-1 rounded text-xs font-medium';
                }
              };

              const tickerText = tickers.slice(0, 3).join(', ');
              const moreText = tickers.length > 3 ? ` +${tickers.length - 3}` : '';

              return (
                <span key={action} className="inline-flex items-center mr-3 mb-1">
                  <span className={`mr-2 ${getActionStyle(action)}`}>
                    {action.replace('BULLISH', 'BUY').replace('BEARISH', 'SELL').replace('NEUTRAL', 'HOLD')}
                  </span>
                  <span className="text-sm font-medium">
                    {tickerText}{moreText}
                  </span>
                </span>
              );
            });

            // Show more signals indicator if we have more than 8 total signals
            const totalSignals = result.recommendations.length;
            const displayedSignals = Math.min(totalSignals, 8);

            return (
              <div className="flex flex-wrap items-center">
                {signalElements}
                {totalSignals > 8 && (
                  <span className="text-xs text-muted-foreground ml-2">
                    +{totalSignals - 8} more signals
                  </span>
                )}
              </div>
            );
          })()}
        </div>
      </CardContent>
    </Card>
  );
}