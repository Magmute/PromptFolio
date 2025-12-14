"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { AlertTriangle, Shield, Target, TrendingDown, AlertCircle, CheckCircle } from 'lucide-react';
import Link from 'next/link';

interface Portfolio {
  id: string;
  name: string;
  cash?: number;
  margin_requirement?: number;
  positions?: Position[];
}

interface Position {
  id: string;
  symbol: string;
  quantity: number;
  current_price?: number;
  pnl?: number;
}

interface RiskMetrics {
  portfolioCount: number;
  totalExposure: number;
  marginUtilization: number;
  portfolioConcentration: number;
  largestPosition: {
    symbol: string;
    percentage: number;
  } | null;
  riskAlerts: Array<{
    type: 'high_concentration' | 'margin_risk' | 'large_loss' | 'low_diversification';
    message: string;
    severity: 'low' | 'medium' | 'high';
    portfolio?: string;
  }>;
}

interface DashboardRiskMonitoringProps {
  projectId?: string;
}

export function DashboardRiskMonitoring({ projectId }: DashboardRiskMonitoringProps) {
  const { data: riskMetrics, isLoading } = useQuery({
    queryKey: ['dashboard-risk-monitoring', projectId],
    queryFn: async () => {
      if (!projectId) return null;
      
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios`);
      if (!response.ok) return null;
      
      const portfolios: Portfolio[] = await response.json();
      if (!Array.isArray(portfolios)) return null;

      let totalExposure = 0;
      let totalMarginUsed = 0;
      const allPositions: Array<Position & { portfolioName: string }> = [];
      
      // Calculate aggregated metrics
      for (const portfolio of portfolios) {
        const portfolioValue = (portfolio.cash || 0);
        totalExposure += portfolioValue;
        
        if (portfolio.positions) {
          for (const position of portfolio.positions) {
            const positionValue = (position.current_price || 0) * position.quantity;
            totalExposure += positionValue;
            allPositions.push({
              ...position,
              portfolioName: portfolio.name
            });
          }
        }
        
        // Estimate margin usage
        if (portfolio.margin_requirement) {
          totalMarginUsed += portfolioValue * (portfolio.margin_requirement / 100);
        }
      }

      // Calculate concentration risk
      const positionValues = allPositions.map(pos => ({
        symbol: pos.symbol,
        value: (pos.current_price || 0) * pos.quantity,
        portfolioName: pos.portfolioName
      }));
      
      const symbolTotals = positionValues.reduce((acc, pos) => {
        acc[pos.symbol] = (acc[pos.symbol] || 0) + pos.value;
        return acc;
      }, {} as Record<string, number>);
      
      const largestPosition = Object.entries(symbolTotals).length > 0 
        ? Object.entries(symbolTotals).reduce((max, [symbol, value]) => 
            value > max.value ? { symbol, value } : max
          , { symbol: '', value: 0 })
        : null;
      
      const portfolioConcentration = largestPosition && totalExposure > 0 
        ? (largestPosition.value / totalExposure) * 100 
        : 0;

      // Generate risk alerts
      const riskAlerts: RiskMetrics['riskAlerts'] = [];
      
      if (portfolioConcentration > 30) {
        riskAlerts.push({
          type: 'high_concentration',
          message: `High concentration in ${largestPosition?.symbol} (${portfolioConcentration.toFixed(1)}%)`,
          severity: portfolioConcentration > 50 ? 'high' : 'medium'
        });
      }
      
      const marginUtilization = totalExposure > 0 ? (totalMarginUsed / totalExposure) * 100 : 0;
      if (marginUtilization > 70) {
        riskAlerts.push({
          type: 'margin_risk',
          message: `High margin utilization (${marginUtilization.toFixed(1)}%)`,
          severity: marginUtilization > 85 ? 'high' : 'medium'
        });
      }
      
      // Check for large losses
      const largeLosingPositions = allPositions.filter(pos => 
        pos.pnl && pos.pnl < -1000 // Losses greater than $1000
      );
      
      if (largeLosingPositions.length > 0) {
        const totalLoss = largeLosingPositions.reduce((sum, pos) => sum + (pos.pnl || 0), 0);
        riskAlerts.push({
          type: 'large_loss',
          message: `Large unrealized losses: $${Math.abs(totalLoss).toLocaleString()}`,
          severity: Math.abs(totalLoss) > 10000 ? 'high' : 'medium'
        });
      }
      
      // Check diversification
      const uniqueSymbols = Object.keys(symbolTotals).length;
      if (uniqueSymbols < 5 && uniqueSymbols > 0) {
        riskAlerts.push({
          type: 'low_diversification',
          message: `Low diversification: Only ${uniqueSymbols} unique positions`,
          severity: uniqueSymbols < 3 ? 'high' : 'low'
        });
      }

      const metrics: RiskMetrics = {
        portfolioCount: portfolios.length,
        totalExposure,
        marginUtilization,
        portfolioConcentration,
        largestPosition: largestPosition ? {
          symbol: largestPosition.symbol,
          percentage: portfolioConcentration
        } : null,
        riskAlerts
      };

      return metrics;
    },
    enabled: !!projectId
  });

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'high': return 'bg-red-100 text-red-800 border-red-200';
      case 'medium': return 'bg-yellow-100 text-yellow-800 border-yellow-200';
      case 'low': return 'bg-blue-100 text-blue-800 border-blue-200';
      default: return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  const getSeverityIcon = (severity: string) => {
    switch (severity) {
      case 'high': return <AlertTriangle className="w-3 h-3" />;
      case 'medium': return <AlertCircle className="w-3 h-3" />;
      case 'low': return <CheckCircle className="w-3 h-3" />;
      default: return <Shield className="w-3 h-3" />;
    }
  };

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Risk Monitoring</CardTitle>
          <CardDescription>Portfolio risk metrics and alerts</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            {[1, 2].map((i) => (
              <div key={i} className="p-3 border rounded-lg animate-pulse">
                <div className="h-4 bg-muted rounded w-20 mb-2"></div>
                <div className="h-6 bg-muted rounded w-12"></div>
              </div>
            ))}
          </div>
          <div className="space-y-2">
            {[1, 2].map((i) => (
              <div key={i} className="h-12 bg-muted rounded animate-pulse"></div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!riskMetrics || !projectId) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Shield className="w-5 h-5" />
            Risk Monitoring
          </CardTitle>
          <CardDescription>Portfolio risk metrics and alerts</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Shield className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Risk Data Available</h3>
            <p className="text-muted-foreground mb-4">
              {projectId ? 'Create portfolios with positions to monitor risk.' : 'Select a project to view risk metrics.'}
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
            <Shield className="w-5 h-5" />
            Risk Monitoring
          </CardTitle>
          <CardDescription>Portfolio risk metrics and alerts</CardDescription>
        </div>
        {projectId && (
          <Button variant="outline" size="sm" asChild>
            <Link href={`/projects/${projectId}/portfolio`}>
              Manage Risk
            </Link>
          </Button>
        )}
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Key Risk Metrics */}
        <div className="grid grid-cols-2 gap-4">
          <div className="p-3 border rounded-lg">
            <div className="flex items-center gap-2 mb-1">
              <Target className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Total Exposure</span>
            </div>
            <div className="font-semibold">${riskMetrics.totalExposure.toLocaleString()}</div>
          </div>
          
          <div className="p-3 border rounded-lg">
            <div className="flex items-center gap-2 mb-1">
              <TrendingDown className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Margin Usage</span>
            </div>
            <div className="font-semibold">{riskMetrics.marginUtilization.toFixed(1)}%</div>
          </div>
        </div>

        {/* Concentration Risk */}
        {riskMetrics.largestPosition && (
          <div className="p-3 border rounded-lg">
            <div className="flex items-center justify-between mb-1">
              <span className="text-sm text-muted-foreground">Largest Position</span>
              <Badge variant="outline" className="text-xs">
                {riskMetrics.largestPosition.percentage.toFixed(1)}%
              </Badge>
            </div>
            <div className="font-medium text-sm">{riskMetrics.largestPosition.symbol}</div>
          </div>
        )}

        {/* Risk Alerts */}
        {riskMetrics.riskAlerts.length > 0 ? (
          <div className="space-y-2">
            <h4 className="text-sm font-medium">Risk Alerts</h4>
            {riskMetrics.riskAlerts.slice(0, 3).map((alert, index) => (
              <div
                key={index}
                className="flex items-center justify-between p-2 border rounded-lg"
              >
                <div className="flex items-center gap-2">
                  <Badge className={`text-xs border ${getSeverityColor(alert.severity)}`}>
                    {getSeverityIcon(alert.severity)}
                    {alert.severity.toUpperCase()}
                  </Badge>
                  <span className="text-sm">{alert.message}</span>
                </div>
              </div>
            ))}
            {riskMetrics.riskAlerts.length > 3 && (
              <div className="text-center">
                <Button variant="ghost" size="sm" asChild>
                  <Link href={`/projects/${projectId}/risk`}>
                    View {riskMetrics.riskAlerts.length - 3} more alerts
                  </Link>
                </Button>
              </div>
            )}
          </div>
        ) : (
          <div className="text-center py-4">
            <CheckCircle className="w-8 h-8 text-green-600 mx-auto mb-2" />
            <p className="text-sm text-muted-foreground">No risk alerts</p>
          </div>
        )}
      </CardContent>
    </Card>
  );
}