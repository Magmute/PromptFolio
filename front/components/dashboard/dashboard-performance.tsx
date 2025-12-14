"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { BarChart3, TrendingUp, TrendingDown, DollarSign, Percent } from 'lucide-react';
import Link from 'next/link';

interface DashboardPerformanceProps {
  projectId?: string;
}

interface PerformanceMetrics {
  totalValue: number;
  totalReturn: number;
  totalReturnPercent: number;
  todayReturn: number;
  todayReturnPercent: number;
  bestPerformer: {
    symbol: string;
    return: number;
    returnPercent: number;
  } | null;
  worstPerformer: {
    symbol: string;
    return: number;
    returnPercent: number;
  } | null;
  portfolioCount: number;
  activePositions: number;
}

interface Portfolio {
  id: string;
  name: string;
  cash?: number;
  positions?: Position[];
}

interface Position {
  id: string;
  symbol: string;
  quantity: number;
  current_price: number;
  pnl: number;
}

export function DashboardPerformance({ projectId }: DashboardPerformanceProps) {
  const { data: performance, isLoading } = useQuery({
    queryKey: ['dashboard-performance', projectId],
    queryFn: async (): Promise<PerformanceMetrics | null> => {
      if (!projectId) return null;
      
      // Fetch portfolios with holdings data
      const portfoliosResponse = await fetch(`/api/v1/projects/${projectId}/portfolios`);
      if (!portfoliosResponse.ok) return null;
      
      const portfolios = await portfoliosResponse.json();
      if (!Array.isArray(portfolios) || portfolios.length === 0) return null;

      // Calculate aggregate metrics
      let totalValue = 0;
      let totalReturn = 0;
      let activePositions = 0;
      const performers: Array<{ symbol: string; return: number; returnPercent: number }> = [];

      portfolios.forEach((portfolio: Portfolio) => {
        totalValue += portfolio.cash || 0;
        activePositions += portfolio.positions?.length || 0;
        
        // Calculate position returns (mock calculation for demo)
        if (portfolio.positions) {
          portfolio.positions.forEach((position: Position) => {
            const positionValue = (position.quantity || 0) * (position.current_price || 0);
            const positionReturn = position.pnl || 0;
            
            totalReturn += positionReturn;
            
            if (position.symbol) {
              performers.push({
                symbol: position.symbol,
                return: positionReturn,
                returnPercent: positionValue > 0 ? (positionReturn / positionValue) * 100 : 0
              });
            }
          });
        }
      });

      // Sort performers
      performers.sort((a, b) => b.returnPercent - a.returnPercent);
      
      const totalReturnPercent = totalValue > 0 ? (totalReturn / totalValue) * 100 : 0;
      
      return {
        totalValue,
        totalReturn,
        totalReturnPercent,
        todayReturn: totalReturn * 0.1, // Mock today's return as 10% of total
        todayReturnPercent: totalReturnPercent * 0.1,
        bestPerformer: performers.length > 0 ? performers[0] : null,
        worstPerformer: performers.length > 0 ? performers[performers.length - 1] : null,
        portfolioCount: portfolios.length,
        activePositions
      };
    },
    enabled: !!projectId
  });

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Performance Analytics</CardTitle>
          <CardDescription>Portfolio performance and market insights</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="p-4 border rounded-lg animate-pulse">
                <div className="h-4 bg-muted rounded w-20 mb-2"></div>
                <div className="h-6 bg-muted rounded w-16 mb-1"></div>
                <div className="h-3 bg-muted rounded w-12"></div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!performance) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <BarChart3 className="w-5 h-5" />
            Performance Analytics
          </CardTitle>
          <CardDescription>Portfolio performance and market insights</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <BarChart3 className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Performance Data</h3>
            <p className="text-muted-foreground mb-4">
              Create portfolios with positions to view performance analytics.
            </p>
            {projectId && (
              <Button asChild>
                <Link href={`/portfolio?project=${projectId}`}>
                  Create Portfolio
                </Link>
              </Button>
            )}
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
            <BarChart3 className="w-5 h-5" />
            Performance Analytics
          </CardTitle>
          <CardDescription>Portfolio performance and market insights</CardDescription>
        </div>
        <Button variant="outline" size="sm" asChild>
          <Link href={`/portfolio?project=${projectId}`}>
            View Details
          </Link>
        </Button>
      </CardHeader>
      <CardContent>
        {/* Key Metrics */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          {/* Total Return */}
          <div className="p-4 border rounded-lg">
            <div className="flex items-center gap-2 mb-2">
              <DollarSign className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Total Return</span>
            </div>
            <div className="font-semibold text-lg">
              ${performance.totalReturn.toLocaleString()}
            </div>
            <div className={`text-xs flex items-center gap-1 ${
              performance.totalReturnPercent >= 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {performance.totalReturnPercent >= 0 ? (
                <TrendingUp className="w-3 h-3" />
              ) : (
                <TrendingDown className="w-3 h-3" />
              )}
              {performance.totalReturnPercent >= 0 ? '+' : ''}{performance.totalReturnPercent.toFixed(2)}%
            </div>
          </div>

          {/* Today's Return */}
          <div className="p-4 border rounded-lg">
            <div className="flex items-center gap-2 mb-2">
              <Percent className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Today</span>
            </div>
            <div className="font-semibold text-lg">
              ${performance.todayReturn.toLocaleString()}
            </div>
            <div className={`text-xs flex items-center gap-1 ${
              performance.todayReturnPercent >= 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {performance.todayReturnPercent >= 0 ? (
                <TrendingUp className="w-3 h-3" />
              ) : (
                <TrendingDown className="w-3 h-3" />
              )}
              {performance.todayReturnPercent >= 0 ? '+' : ''}{performance.todayReturnPercent.toFixed(2)}%
            </div>
          </div>

          {/* Portfolios */}
          <div className="p-4 border rounded-lg">
            <div className="text-sm text-muted-foreground mb-2">Portfolios</div>
            <div className="font-semibold text-lg">{performance.portfolioCount}</div>
            <div className="text-xs text-muted-foreground">
              {performance.activePositions} positions
            </div>
          </div>

          {/* Total Value */}
          <div className="p-4 border rounded-lg">
            <div className="text-sm text-muted-foreground mb-2">Total Value</div>
            <div className="font-semibold text-lg">
              ${performance.totalValue.toLocaleString()}
            </div>
            <div className="text-xs text-muted-foreground">Cash</div>
          </div>
        </div>

        {/* Top/Bottom Performers */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {/* Best Performer */}
          {performance.bestPerformer && (
            <div className="p-4 border rounded-lg border-green-200 bg-green-50/50">
              <div className="flex items-center gap-2 mb-2">
                <TrendingUp className="w-4 h-4 text-green-600" />
                <span className="text-sm font-medium text-green-700">Best Performer</span>
              </div>
              <div className="font-semibold">{performance.bestPerformer.symbol}</div>
              <div className="text-green-600 font-medium">
                +${performance.bestPerformer.return.toLocaleString()} 
                ({performance.bestPerformer.returnPercent.toFixed(2)}%)
              </div>
            </div>
          )}

          {/* Worst Performer */}
          {performance.worstPerformer && performance.worstPerformer.return < 0 && (
            <div className="p-4 border rounded-lg border-red-200 bg-red-50/50">
              <div className="flex items-center gap-2 mb-2">
                <TrendingDown className="w-4 h-4 text-red-600" />
                <span className="text-sm font-medium text-red-700">Needs Attention</span>
              </div>
              <div className="font-semibold">{performance.worstPerformer.symbol}</div>
              <div className="text-red-600 font-medium">
                ${performance.worstPerformer.return.toLocaleString()} 
                ({performance.worstPerformer.returnPercent.toFixed(2)}%)
              </div>
            </div>
          )}
        </div>
      </CardContent>
    </Card>
  );
}