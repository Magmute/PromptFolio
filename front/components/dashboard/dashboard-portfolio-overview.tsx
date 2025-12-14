"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Wallet, TrendingUp, TrendingDown, MoreHorizontal, DollarSign, Percent, BarChart3 } from 'lucide-react';
import Link from 'next/link';

interface Position {
  id: string;
  symbol: string;
  quantity: number;
  current_price?: number;
  pnl?: number;
}

interface Portfolio {
  id: string;
  name: string;
  cash?: number;
  margin_requirement?: number;
  positions?: Position[];
}

interface PortfolioSummary {
  totalValue: number;
  totalCash: number;
  totalPositionValue: number;
  totalPnL: number;
  totalPnLPercent: number;
  portfolioCount: number;
  positionCount: number;
  topPositions: Array<{
    symbol: string;
    value: number;
    percentage: number;
    pnl?: number;
  }>;
}

interface DashboardPortfolioOverviewProps {
  projectId?: string;
}

export function DashboardPortfolioOverview({ projectId }: DashboardPortfolioOverviewProps) {
  const { data: portfolioSummary, isLoading } = useQuery({
    queryKey: ['dashboard-portfolio-summary', projectId],
    queryFn: async () => {
      if (!projectId) return null;
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios`);
      if (!response.ok) return null;
      
      const portfolios: Portfolio[] = await response.json();
      if (!Array.isArray(portfolios)) return null;
      
      let totalCash = 0;
      let totalPositionValue = 0;
      let totalPnL = 0;
      let positionCount = 0;
      const allPositions: Array<Position & { portfolioName: string }> = [];
      
      // Aggregate portfolio data
      for (const portfolio of portfolios) {
        totalCash += portfolio.cash || 0;
        
        if (portfolio.positions) {
          for (const position of portfolio.positions) {
            const positionValue = (position.current_price || 0) * position.quantity;
            totalPositionValue += positionValue;
            totalPnL += position.pnl || 0;
            positionCount++;
            
            allPositions.push({
              ...position,
              portfolioName: portfolio.name
            });
          }
        }
      }
      
      const totalValue = totalCash + totalPositionValue;
      const totalPnLPercent = totalPositionValue > 0 ? (totalPnL / totalPositionValue) * 100 : 0;
      
      // Calculate top positions by value
      const positionValues = allPositions.reduce((acc, pos) => {
        const value = (pos.current_price || 0) * pos.quantity;
        const existing = acc.find(p => p.symbol === pos.symbol);
        
        if (existing) {
          existing.value += value;
          existing.pnl = (existing.pnl || 0) + (pos.pnl || 0);
        } else {
          acc.push({
            symbol: pos.symbol,
            value,
            percentage: 0, // Will calculate below
            pnl: pos.pnl
          });
        }
        
        return acc;
      }, [] as PortfolioSummary['topPositions']);
      
      // Calculate percentages and sort
      const topPositions = positionValues
        .map(pos => ({
          ...pos,
          percentage: totalValue > 0 ? (pos.value / totalValue) * 100 : 0
        }))
        .sort((a, b) => b.value - a.value)
        .slice(0, 5);
      
      const summary: PortfolioSummary = {
        totalValue,
        totalCash,
        totalPositionValue,
        totalPnL,
        totalPnLPercent,
        portfolioCount: portfolios.length,
        positionCount,
        topPositions
      };
      
      return summary;
    },
    enabled: !!projectId
  });

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Portfolio Summary</CardTitle>
          <CardDescription>Total portfolio value and performance</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="p-3 border rounded-lg animate-pulse">
                <div className="h-3 bg-muted rounded w-16 mb-2"></div>
                <div className="h-6 bg-muted rounded w-20"></div>
              </div>
            ))}
          </div>
          <div className="space-y-2">
            {[1, 2, 3].map((i) => (
              <div key={i} className="h-12 bg-muted rounded animate-pulse"></div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!portfolioSummary || !projectId) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Wallet className="w-5 h-5" />
            Portfolio Summary
          </CardTitle>
          <CardDescription>Total portfolio value and performance</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Wallet className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Portfolio Data</h3>
            <p className="text-muted-foreground mb-4">
              {projectId ? 'Create portfolios to start tracking your investments.' : 'Select a project to view portfolio data.'}
            </p>
            {projectId && (
              <Button asChild>
                <Link href={`/projects/${projectId}/portfolio`}>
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
            <Wallet className="w-5 h-5" />
            Portfolio Summary
          </CardTitle>
          <CardDescription>Total portfolio value and performance</CardDescription>
        </div>
        {projectId && (
          <Button variant="outline" size="sm" asChild>
            <Link href={`/projects/${projectId}/portfolio`}>
              View Details
            </Link>
          </Button>
        )}
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Key Metrics */}
        <div className="grid grid-cols-2 gap-4">
          <div className="p-3 border rounded-lg">
            <div className="flex items-center gap-2 mb-1">
              <DollarSign className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Total Value</span>
            </div>
            <div className="font-semibold text-lg">
              ${portfolioSummary.totalValue.toLocaleString()}
            </div>
            <div className="text-xs text-muted-foreground">
              {portfolioSummary.portfolioCount} portfolios
            </div>
          </div>
          
          <div className="p-3 border rounded-lg">
            <div className="flex items-center gap-2 mb-1">
              <TrendingUp className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Total P&L</span>
            </div>
            <div className={`font-semibold text-lg ${
              portfolioSummary.totalPnL >= 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {portfolioSummary.totalPnL >= 0 ? '+' : ''}${portfolioSummary.totalPnL.toLocaleString()}
            </div>
            <div className={`text-xs flex items-center gap-1 ${
              portfolioSummary.totalPnLPercent >= 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {portfolioSummary.totalPnLPercent >= 0 ? (
                <TrendingUp className="w-3 h-3" />
              ) : (
                <TrendingDown className="w-3 h-3" />
              )}
              {portfolioSummary.totalPnLPercent >= 0 ? '+' : ''}{portfolioSummary.totalPnLPercent.toFixed(2)}%
            </div>
          </div>
          
          <div className="p-3 border rounded-lg">
            <div className="flex items-center gap-2 mb-1">
              <Wallet className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Cash</span>
            </div>
            <div className="font-semibold">
              ${portfolioSummary.totalCash.toLocaleString()}
            </div>
            <div className="text-xs text-muted-foreground">
              {portfolioSummary.totalValue > 0 
                ? ((portfolioSummary.totalCash / portfolioSummary.totalValue) * 100).toFixed(1)
                : 0}% allocation
            </div>
          </div>
          
          <div className="p-3 border rounded-lg">
            <div className="flex items-center gap-2 mb-1">
              <BarChart3 className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Positions</span>
            </div>
            <div className="font-semibold">
              {portfolioSummary.positionCount}
            </div>
            <div className="text-xs text-muted-foreground">
              Active holdings
            </div>
          </div>
        </div>
        
        {/* Top Positions */}
        {portfolioSummary.topPositions.length > 0 && (
          <div>
            <h4 className="text-sm font-medium mb-3">Top Holdings</h4>
            <div className="space-y-2">
              {portfolioSummary.topPositions.map((position) => (
                <div
                  key={position.symbol}
                  className="flex items-center justify-between p-2 border rounded-lg"
                >
                  <div className="flex items-center gap-2">
                    <span className="font-medium text-sm">{position.symbol}</span>
                    <Badge variant="outline" className="text-xs">
                      {position.percentage.toFixed(1)}%
                    </Badge>
                  </div>
                  <div className="text-right">
                    <div className="font-medium text-sm">
                      ${position.value.toLocaleString()}
                    </div>
                    {position.pnl !== undefined && (
                      <div className={`text-xs ${
                        position.pnl >= 0 ? 'text-green-600' : 'text-red-600'
                      }`}>
                        {position.pnl >= 0 ? '+' : ''}${position.pnl.toLocaleString()}
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </CardContent>
    </Card>
  );
}