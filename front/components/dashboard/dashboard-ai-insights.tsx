"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Bot, TrendingUp, TrendingDown, Target, AlertCircle, CheckCircle, Clock } from 'lucide-react';
import Link from 'next/link';

interface AISignal {
  id: string;
  symbol: string;
  signal: 'strong_buy' | 'buy' | 'hold' | 'sell' | 'strong_sell';
  confidence: number;
  price_target?: number;
  current_price?: number;
  reason?: string;
  created_at?: string;
  execution_id?: string;
}

interface DashboardAIInsightsProps {
  projectId?: string;
}

export function DashboardAIInsights({ projectId }: DashboardAIInsightsProps) {
  const { data: signals, isLoading } = useQuery({
    queryKey: ['dashboard-ai-insights', projectId],
    queryFn: async () => {
      if (!projectId) return [];
      
      // Fetch recent analysis executions to get AI signals
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-task-executions`);
      if (!response.ok) return [];
      
      const executions = await response.json();
      if (!Array.isArray(executions)) return [];
      
      // Extract signals from recent executions
      const allSignals: AISignal[] = [];
      for (const execution of executions.slice(0, 10)) {
        if (execution.signals && Array.isArray(execution.signals)) {
          for (const signal of execution.signals) {
            allSignals.push({
              id: `${execution.id}_${signal.symbol}`,
              symbol: signal.symbol,
              signal: (signal.signal as 'buy' | 'sell' | 'hold' | 'strong_buy' | 'strong_sell') || 'hold',
              confidence: signal.confidence || 0.5,
              price_target: signal.price_target,
              current_price: signal.current_price,
              reason: signal.reason,
              created_at: execution.created_at,
              execution_id: execution.id
            });
          }
        }
      }
      
      // Sort by created_at descending and return top 6 unique symbols
      const uniqueSignals = allSignals
        .sort((a, b) => new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime())
        .filter((signal, index, arr) => 
          arr.findIndex(s => s.symbol === signal.symbol) === index
        )
        .slice(0, 6);
        
      return uniqueSignals;
    },
    enabled: !!projectId
  });

  const getSignalColor = (signal: string) => {
    switch (signal) {
      case 'strong_buy': return 'bg-green-100 text-green-800 border-green-200';
      case 'buy': return 'bg-green-50 text-green-700 border-green-100';
      case 'hold': return 'bg-yellow-50 text-yellow-700 border-yellow-100';
      case 'sell': return 'bg-red-50 text-red-700 border-red-100';
      case 'strong_sell': return 'bg-red-100 text-red-800 border-red-200';
      default: return 'bg-gray-50 text-gray-700 border-gray-100';
    }
  };

  const getSignalIcon = (signal: string) => {
    switch (signal) {
      case 'strong_buy': return <TrendingUp className="w-3 h-3" />;
      case 'buy': return <TrendingUp className="w-3 h-3" />;
      case 'hold': return <Target className="w-3 h-3" />;
      case 'sell': return <TrendingDown className="w-3 h-3" />;
      case 'strong_sell': return <TrendingDown className="w-3 h-3" />;
      default: return <Clock className="w-3 h-3" />;
    }
  };

  const getSignalLabel = (signal: string) => {
    return signal.replace('_', ' ').toUpperCase();
  };

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>AI Trading Signals</CardTitle>
          <CardDescription>Latest AI-generated trading recommendations</CardDescription>
        </CardHeader>
        <CardContent className="space-y-3">
          {[1, 2, 3, 4].map((i) => (
            <div key={i} className="flex items-center justify-between p-3 border rounded-lg animate-pulse">
              <div className="space-y-2">
                <div className="h-4 bg-muted rounded w-16"></div>
                <div className="h-3 bg-muted rounded w-24"></div>
              </div>
              <div className="h-6 bg-muted rounded w-20"></div>
            </div>
          ))}
        </CardContent>
      </Card>
    );
  }

  if (!signals || signals.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Bot className="w-5 h-5" />
            AI Trading Signals
          </CardTitle>
          <CardDescription>Latest AI-generated trading recommendations</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Bot className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Signals Available</h3>
            <p className="text-muted-foreground mb-4">
              {projectId ? 'Trading signals will appear here when analysis tasks are run.' : 'Select a project to view AI insights.'}
            </p>
          </div>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between">
        <div>
          <CardTitle className="flex items-center gap-2">
            <Bot className="w-5 h-5" />
            AI Trading Signals
          </CardTitle>
          <CardDescription>Latest AI-generated trading recommendations</CardDescription>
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
        {signals.map((signal) => (
          <div
            key={signal.id}
            className="flex items-center justify-between p-3 border rounded-lg hover:bg-muted/50 transition-colors"
          >
            <div className="flex-1">
              <div className="flex items-center gap-2 mb-1">
                <h4 className="font-medium text-sm">{signal.symbol}</h4>
                <Badge className={`text-xs border ${getSignalColor(signal.signal)}`}>
                  {getSignalIcon(signal.signal)}
                  {getSignalLabel(signal.signal)}
                </Badge>
                <Badge variant="outline" className="text-xs">
                  {Math.round(signal.confidence * 100)}% confidence
                </Badge>
              </div>
              {signal.price_target && signal.current_price && (
                <div className="text-xs text-muted-foreground">
                  Target: ${signal.price_target.toFixed(2)} | Current: ${signal.current_price.toFixed(2)}
                  {signal.price_target > signal.current_price && (
                    <span className="text-green-600 ml-2">
                      +{(((signal.price_target - signal.current_price) / signal.current_price) * 100).toFixed(1)}%
                    </span>
                  )}
                </div>
              )}
              {signal.reason && (
                <div className="text-xs text-muted-foreground mt-1 line-clamp-1">
                  {signal.reason}
                </div>
              )}
            </div>
            <div className="flex items-center gap-2">
              {signal.created_at && (
                <span className="text-xs text-muted-foreground">
                  {new Date(signal.created_at).toLocaleDateString()}
                </span>
              )}
              {projectId && signal.execution_id && (
                <Button variant="ghost" size="sm" asChild>
                  <Link href={`/projects/${projectId}/analysis/${signal.execution_id}`}>
                    <AlertCircle className="w-4 h-4" />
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