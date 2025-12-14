"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Wallet, TrendingUp, TrendingDown, Plus } from 'lucide-react';
import Link from 'next/link';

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
  current_price?: number;
  pnl?: number;
}

interface DashboardPortfolioProps {
  projectId?: string;
}

export function DashboardPortfolio({ projectId }: DashboardPortfolioProps) {
  const { data: portfolios, isLoading } = useQuery({
    queryKey: ['dashboard-portfolios', projectId],
    queryFn: async () => {
      if (!projectId) return [];
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios`);
      if (!response.ok) return [];
      return response.json();
    },
    enabled: !!projectId
  });

  // Calculate summary metrics
  const summary = portfolios ? {
    totalValue: portfolios.reduce((sum: number, p: Portfolio) => {
      const cash = p.cash || 0;
      const positionValue = p.positions ? p.positions.reduce((pSum, pos) => 
        pSum + ((pos.current_price || 0) * pos.quantity), 0) : 0;
      return sum + cash + positionValue;
    }, 0),
    totalPnL: portfolios.reduce((sum: number, p: Portfolio) => 
      sum + (p.positions ? p.positions.reduce((pSum, pos) => pSum + (pos.pnl || 0), 0) : 0), 0),
    portfolioCount: portfolios.length,
    positionCount: portfolios.reduce((sum: number, p: Portfolio) => 
      sum + (p.positions ? p.positions.length : 0), 0)
  } : null;

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Wallet className="w-5 h-5" />
            Portfolio
          </CardTitle>
          <CardDescription>Investment summary</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              {[1, 2, 3, 4].map((i) => (
                <div key={i} className="p-3 border rounded-lg animate-pulse">
                  <div className="h-3 bg-muted rounded w-16 mb-2"></div>
                  <div className="h-6 bg-muted rounded w-20"></div>
                </div>
              ))}
            </div>
            <div className="space-y-2">
              {[1, 2].map((i) => (
                <div key={i} className="h-16 bg-muted rounded animate-pulse"></div>
              ))}
            </div>
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!portfolios || portfolios.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Wallet className="w-5 h-5" />
            Portfolio
          </CardTitle>
          <CardDescription>Investment summary</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Wallet className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Portfolios</h3>
            <p className="text-muted-foreground mb-4">
              {projectId ? 'Create your first portfolio to start investing.' : 'Select a project to view portfolios.'}
            </p>
            {projectId && (
              <Button asChild>
                <Link href={`/projects/${projectId}/portfolio`}>
                  <Plus className="w-4 h-4 mr-2" />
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
            Portfolio
          </CardTitle>
          <CardDescription>Investment summary</CardDescription>
        </div>
        {projectId && (
          <Button variant="outline" size="sm" asChild>
            <Link href={`/projects/${projectId}/portfolio`}>
              Manage
            </Link>
          </Button>
        )}
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Summary Metrics */}
        {summary && (
          <div className="grid grid-cols-2 gap-4">
            <div className="p-3 border rounded-lg">
              <div className="text-sm text-muted-foreground">Total Value</div>
              <div className="text-lg font-semibold">
                ${summary.totalValue.toLocaleString()}
              </div>
            </div>
            <div className="p-3 border rounded-lg">
              <div className="text-sm text-muted-foreground">Total P&L</div>
              <div className="text-lg font-semibold">
                {summary.totalPnL >= 0 ? '+' : ''}${summary.totalPnL.toLocaleString()}
              </div>
            </div>
            <div className="p-3 border rounded-lg">
              <div className="text-sm text-muted-foreground">Portfolios</div>
              <div className="text-lg font-semibold">{summary.portfolioCount}</div>
            </div>
            <div className="p-3 border rounded-lg">
              <div className="text-sm text-muted-foreground">Positions</div>
              <div className="text-lg font-semibold">{summary.positionCount}</div>
            </div>
          </div>
        )}

        {/* Portfolio List */}
        <div className="space-y-2">
          {portfolios.slice(0, 3).map((portfolio: Portfolio) => (
            <div
              key={portfolio.id}
              className="flex items-center justify-between p-3 border rounded-lg hover:bg-muted/50 transition-colors"
            >
              <div className="flex-1">
                <div className="flex items-center gap-2">
                  <h4 className="font-medium">{portfolio.name}</h4>
                  <Badge variant="outline" className="text-xs">
                    {portfolio.positions?.length || 0} positions
                  </Badge>
                </div>
                <div className="text-sm text-muted-foreground">
                  Cash: ${(portfolio.cash || 0).toLocaleString()}
                </div>
              </div>
              <div className="text-right">
                <div className="font-medium">
                  ${((portfolio.cash || 0) + 
                    (portfolio.positions ? portfolio.positions.reduce((sum, pos) => 
                      sum + ((pos.current_price || 0) * pos.quantity), 0) : 0)
                  ).toLocaleString()}
                </div>
                {portfolio.positions && portfolio.positions.length > 0 && (
                  <div className="text-sm text-muted-foreground">
                    {portfolio.positions.reduce((sum, pos) => sum + (pos.pnl || 0), 0) >= 0 ? (
                      <TrendingUp className="w-3 h-3 inline mr-1 text-muted-foreground" />
                    ) : (
                      <TrendingDown className="w-3 h-3 inline mr-1 text-muted-foreground" />
                    )}
                    ${Math.abs(portfolio.positions.reduce((sum, pos) => sum + (pos.pnl || 0), 0)).toLocaleString()}
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>

        {portfolios.length > 3 && (
          <div className="text-center pt-2 border-t">
            <Button variant="ghost" size="sm" asChild>
              <Link href={`/projects/${projectId}/portfolio`}>
                View All ({portfolios.length} portfolios)
              </Link>
            </Button>
          </div>
        )}
      </CardContent>
    </Card>
  );
}