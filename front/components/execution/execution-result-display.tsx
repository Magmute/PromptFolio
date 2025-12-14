'use client';

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Separator } from '@/components/ui/separator';
import { ScrollArea } from '@/components/ui/scroll-area';
import {
  TrendingUp,
  TrendingDown,
  Minus,
  AlertTriangle,
  Info,
  Database,
  Target,
  Clock,
  CheckCircle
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

interface ExecutionResultDisplayProps {
  result: ExecutionResult;
  executionId?: string;
  executionTime?: string;
}

export function ExecutionResultDisplay({
  result,
  executionId,
  executionTime
}: ExecutionResultDisplayProps) {
  // Defensive check - should not happen if parent components handle null properly
  if (!result) {
    return (
      <div className="text-center py-8">
        <AlertTriangle className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
        <p className="text-muted-foreground">
          No analysis results available to display.
        </p>
      </div>
    );
  }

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
        return <Info className="h-4 w-4 text-gray-600" />;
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
        return 'destructive';
      case 'medium':
        return 'default';
      case 'long':
        return 'secondary';
      default:
        return 'outline';
    }
  };

  const getConfidenceColor = (confidence: number) => {
    if (confidence >= 0.8) return 'text-green-600';
    if (confidence >= 0.6) return 'text-yellow-600';
    return 'text-red-600';
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle className="flex items-center gap-2">
              <CheckCircle className="h-5 w-5 text-green-600" />
              Analysis Results
            </CardTitle>
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
              {executionId && (
                <span>ID: {executionId}</span>
              )}
              {executionTime && (
                <>
                  <Separator orientation="vertical" className="h-4" />
                  <span className="flex items-center gap-1">
                    <Clock className="h-3 w-3" />
                    {executionTime}
                  </span>
                </>
              )}
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-lg font-medium">{result.summary}</p>
        </CardContent>
      </Card>

      {/* Recommendations */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Target className="h-5 w-5" />
            Investment Recommendations
          </CardTitle>
          <CardDescription>
            Detailed analysis and actionable recommendations for each ticker
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {result.recommendations.map((rec, index) => (
              <div key={index} className="border rounded-lg p-4">
                <div className="flex items-start justify-between mb-3">
                  <div className="flex items-center gap-3">
                    {getActionIcon(rec.action)}
                    <div>
                      <h3 className="font-semibold text-lg">{rec.ticker}</h3>
                      <div className="flex items-center gap-2 mt-1">
                        <Badge variant={getActionBadgeVariant(rec.action)}>
                          {rec.action.toUpperCase()}
                        </Badge>
                        <Badge variant={getTimeHorizonBadgeVariant(rec.time_horizon)}>
                          {rec.time_horizon} term
                        </Badge>
                        {rec.target_price && (
                          <span className="text-sm text-muted-foreground">
                            Target: ${rec.target_price.toFixed(2)}
                          </span>
                        )}
                      </div>
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="text-sm text-muted-foreground">Confidence</div>
                    <div className={`text-2xl font-bold ${getConfidenceColor(rec.confidence)}`}>
                      {(rec.confidence * 100).toFixed(0)}%
                    </div>
                  </div>
                </div>
                <p className="text-sm text-muted-foreground leading-relaxed">
                  {rec.reasoning}
                </p>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Risk Factors */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <AlertTriangle className="h-5 w-5" />
            Risk Factors
          </CardTitle>
        </CardHeader>
        <CardContent>
          <ul className="space-y-2">
            {result.risk_factors.map((risk, index) => (
              <li key={index} className="flex items-start gap-2">
                <div className="w-1.5 h-1.5 rounded-full bg-orange-500 mt-2 flex-shrink-0" />
                <span className="text-sm">{risk}</span>
              </li>
            ))}
          </ul>
        </CardContent>
      </Card>

      {/* Market Outlook */}
      <Card>
        <CardHeader>
          <CardTitle>Market Outlook</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm leading-relaxed">{result.market_outlook}</p>
        </CardContent>
      </Card>

      {/* Data Sources Used */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Database className="h-5 w-5" />
            Data Sources Used
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-2">
            {result.data_sources_used.map((source, index) => (
              <Badge key={index} variant="outline" className="mr-2">
                {source}
              </Badge>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Detailed Analysis */}
      <Card>
        <CardHeader>
          <CardTitle>Detailed Analysis</CardTitle>
          <CardDescription>
            Comprehensive analysis report and methodology
          </CardDescription>
        </CardHeader>
        <CardContent>
          <ScrollArea className="h-64 w-full rounded-md border p-4">
            <p className="text-sm leading-relaxed whitespace-pre-wrap">
              {result.detailed_analysis}
            </p>
          </ScrollArea>
        </CardContent>
      </Card>
    </div>
  );
}

// Export types for use in other components
export type { ExecutionResult, Recommendation };