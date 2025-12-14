"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Activity, Bot, CheckCircle, Clock, AlertCircle } from 'lucide-react';
import Link from 'next/link';

interface Recommendation {
  ticker: string;
  action: 'buy' | 'sell' | 'hold' | 'bearish' | 'bullish' | 'neutral';
  confidence: number;
  reasoning: string;
  target_price?: number;
  time_horizon: 'short' | 'medium' | 'long';
}

interface AnalysisExecution {
  id: string;
  task_id?: string;
  status: string;
  created_at?: string;
  updated_at?: string;
  decision?: any;
  signals?: Array<{
    symbol: string;
    signal: string;
    confidence?: number;
  }>;
}

interface DashboardAnalysisProps {
  projectId?: string;
}

const parseTradingSignals = (execution: AnalysisExecution): string[] => {
  const signals: string[] = [];

  // First try to parse from decision data
  if (execution.decision && typeof execution.decision === 'object') {
    const decisionData = execution.decision as any;

    if (decisionData.recommendations && Array.isArray(decisionData.recommendations)) {
      // Group recommendations by action and format as "ACTION ticker1, ticker2"
      const groupedSignals = decisionData.recommendations.reduce((acc: Record<string, string[]>, rec: Recommendation) => {
        const action = rec.action.toUpperCase().replace('BULLISH', 'BUY').replace('BEARISH', 'SELL').replace('NEUTRAL', 'HOLD');
        if (!acc[action]) {
          acc[action] = [];
        }
        acc[action].push(rec.ticker);
        return acc;
      }, {});

      // Format as "ACTION ticker1, ticker2"
      Object.entries(groupedSignals).forEach(([action, tickers]) => {
        const tickerText = tickers.slice(0, 2).join(', '); // Limit to 2 tickers per action
        const moreText = tickers.length > 2 ? ` +${tickers.length - 2}` : '';
        signals.push(`${action} ${tickerText}${moreText}`);
      });
    }
  }

  // Fallback to old signals format if available
  if (signals.length === 0 && execution.signals && execution.signals.length > 0) {
    const groupedSignals = execution.signals.reduce((acc: Record<string, string[]>, signal) => {
      const action = signal.signal.toUpperCase().replace('STRONG_', '').replace('BUY', 'BUY').replace('SELL', 'SELL');
      if (!acc[action]) {
        acc[action] = [];
      }
      acc[action].push(signal.symbol);
      return acc;
    }, {});

    Object.entries(groupedSignals).forEach(([action, tickers]) => {
      const tickerText = tickers.slice(0, 2).join(', ');
      const moreText = tickers.length > 2 ? ` +${tickers.length - 2}` : '';
      signals.push(`${action} ${tickerText}${moreText}`);
    });
  }

  return signals;
};

export function DashboardAnalysis({ projectId }: DashboardAnalysisProps) {
  const { data: executions, isLoading } = useQuery({
    queryKey: ['dashboard-analysis', projectId],
    queryFn: async () => {
      if (!projectId) return [];
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-task-executions`);
      if (!response.ok) return [];
      const data = await response.json();

      return Array.isArray(data) ?
        data.sort((a, b) => new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()).slice(0, 4) :
        [];
    },
    enabled: !!projectId
  });

  const getStatusColor = (status: string) => {
    return 'bg-muted text-muted-foreground border-border';
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed': return <CheckCircle className="w-3 h-3" />;
      case 'running': return <Activity className="w-3 h-3" />;
      case 'failed': return <AlertCircle className="w-3 h-3" />;
      case 'pending': return <Clock className="w-3 h-3" />;
      default: return <Clock className="w-3 h-3" />;
    }
  };

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Bot className="w-5 h-5" />
            Analysis
          </CardTitle>
          <CardDescription>Recent AI analysis</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {[1, 2, 3].map((i) => (
              <div key={i} className="flex items-center justify-between p-3 border rounded-lg animate-pulse">
                <div className="space-y-2">
                  <div className="h-4 bg-muted rounded w-32"></div>
                  <div className="h-3 bg-muted rounded w-20"></div>
                </div>
                <div className="h-5 bg-muted rounded w-16"></div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!executions || executions.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Bot className="w-5 h-5" />
            Analysis
          </CardTitle>
          <CardDescription>Recent AI analysis</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Bot className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Analysis Yet</h3>
            <p className="text-muted-foreground mb-4">
              {projectId ? 'Analysis tasks will appear here when available.' : 'Select a project to view analysis.'}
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
          <Bot className="w-5 h-5" />
          Analysis
        </CardTitle>
        <CardDescription>Recent AI analysis</CardDescription>
      </CardHeader>
      <CardContent className="space-y-3">
        {executions.map((execution: AnalysisExecution) => {
          const tradingSignals = parseTradingSignals(execution);

          return (
            <Link
              key={execution.id}
              href={`/execution-results/${projectId}/${execution.id}`}
              className="block"
            >
              <div className="p-3 border rounded-lg hover:bg-muted/50 transition-colors">
                <div className="flex items-center justify-between mb-2">
                  <Badge className={`text-xs border ${getStatusColor(execution.status)}`}>
                    {getStatusIcon(execution.status)}
                    {execution.status}
                  </Badge>
                  <div className="flex items-center gap-2 text-xs text-muted-foreground">
                    <Clock className="w-3 h-3" />
                    {execution.created_at ? new Date(execution.created_at).toLocaleDateString() : 'Recent'}
                  </div>
                </div>

                {/* Trading Signals Display */}
                {tradingSignals.length > 0 && (
                  <div className="text-sm font-mono space-y-1 mb-2">
                    {tradingSignals.map((signal, index) => (
                      <div key={index} className="flex items-center gap-2">
                        <span className="font-medium">{signal}</span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </Link>
          );
        })}
      </CardContent>
    </Card>
  );
}