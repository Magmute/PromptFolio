"use client";

import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { TrendingUp, TrendingDown, Eye, Plus, MoreHorizontal, Globe, BarChart3 } from 'lucide-react';
import Link from 'next/link';

interface WatchStock {
  id: string;
  symbol: string;
  name?: string;
  price: number;
  change: number;
  changePercent?: number;
  volume?: number;
}

interface MarketIndex {
  symbol: string;
  name: string;
  price: number;
  change: number;
  changePercent: number;
}

interface MarketData {
  indices: MarketIndex[];
  watchList: WatchStock[];
  marketSummary: {
    totalVolume: number;
    advancers: number;
    decliners: number;
    unchanged: number;
    newHighs: number;
    newLows: number;
  };
}

interface DashboardMarketOverviewProps {
  projectId?: string;
}

export function DashboardMarketOverview({ projectId }: DashboardMarketOverviewProps) {
  const { data: marketData, isLoading } = useQuery({
    queryKey: ['dashboard-market-data', projectId],
    queryFn: async () => {
      // Fetch watchlist for the project
      const watchListPromise = projectId 
        ? fetch(`/api/v1/projects/${projectId}/watch-list`).then(res => res.ok ? res.json() : [])
        : Promise.resolve([]);
      
      const watchListResponse = await watchListPromise;
      const watchList: WatchStock[] = Array.isArray(watchListResponse) 
        ? watchListResponse.slice(0, 8).map(stock => ({
            ...stock,
            changePercent: stock.price ? ((stock.change || 0) / stock.price * 100) : 0
          }))
        : [];
      
      // Mock market indices data (in real app, this would come from financial APIs)
      const indices: MarketIndex[] = [
        {
          symbol: 'SPY',
          name: 'S&P 500',
          price: 4185.47,
          change: 12.34,
          changePercent: 0.30
        },
        {
          symbol: 'QQQ',
          name: 'NASDAQ',
          price: 361.52,
          change: -2.18,
          changePercent: -0.60
        },
        {
          symbol: 'IWM',
          name: 'Russell 2000',
          price: 186.90,
          change: 1.45,
          changePercent: 0.78
        },
        {
          symbol: 'DIA',
          name: 'Dow Jones',
          price: 338.71,
          change: 0.87,
          changePercent: 0.26
        }
      ];
      
      // Mock market summary
      const marketSummary = {
        totalVolume: 3250000000,
        advancers: 1845,
        decliners: 1236,
        unchanged: 419,
        newHighs: 127,
        newLows: 89
      };
      
      const data: MarketData = {
        indices,
        watchList,
        marketSummary
      };
      
      return data;
    },
    enabled: true,
    refetchInterval: 30000 // Refresh every 30 seconds for real-time feel
  });

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Market Overview</CardTitle>
          <CardDescription>Real-time market data and indices</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="p-3 border rounded-lg animate-pulse">
                <div className="h-4 bg-muted rounded w-16 mb-2"></div>
                <div className="h-5 bg-muted rounded w-12 mb-1"></div>
                <div className="h-3 bg-muted rounded w-10"></div>
              </div>
            ))}
          </div>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="p-3 border rounded-lg animate-pulse">
                <div className="h-4 bg-muted rounded w-12 mb-2"></div>
                <div className="h-5 bg-muted rounded w-16"></div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!marketData) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Globe className="w-5 h-5" />
            Market Overview
          </CardTitle>
          <CardDescription>Real-time market data and indices</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Globe className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">Market Data Unavailable</h3>
            <p className="text-muted-foreground mb-4">
              Unable to load market data at this time.
            </p>
            <Button onClick={() => window.location.reload()}>
              Retry
            </Button>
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
            <Globe className="w-5 h-5" />
            Market Overview
          </CardTitle>
          <CardDescription>Real-time market data and indices</CardDescription>
        </div>
        {projectId && (
          <Button variant="outline" size="sm" asChild>
            <Link href={`/projects/${projectId}/watchlist`}>
              Manage Watchlist
            </Link>
          </Button>
        )}
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Market Indices */}
        <div>
          <h4 className="text-sm font-medium mb-3">Market Indices</h4>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {marketData.indices.map((index) => {
              const isPositive = index.change >= 0;
              
              return (
                <div
                  key={index.symbol}
                  className="p-3 border rounded-lg hover:bg-muted/50 transition-colors"
                >
                  <div className="flex items-center justify-between mb-2">
                    <h5 className="font-medium text-sm">{index.symbol}</h5>
                    {isPositive ? (
                      <TrendingUp className="w-4 h-4 text-green-600" />
                    ) : (
                      <TrendingDown className="w-4 h-4 text-red-600" />
                    )}
                  </div>
                  <div className="space-y-1">
                    <div className="font-semibold">
                      ${index.price.toFixed(2)}
                    </div>
                    <div className={`text-xs flex items-center gap-1 ${
                      isPositive ? 'text-green-600' : 'text-red-600'
                    }`}>
                      <span>{isPositive ? '+' : ''}${index.change.toFixed(2)}</span>
                      <span>({isPositive ? '+' : ''}{index.changePercent.toFixed(2)}%)</span>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
        
        {/* Market Summary */}
        <div>
          <h4 className="text-sm font-medium mb-3">Market Summary</h4>
          <div className="grid grid-cols-2 md:grid-cols-6 gap-4">
            <div className="p-3 border rounded-lg text-center">
              <div className="text-xs text-muted-foreground mb-1">Volume</div>
              <div className="font-semibold text-sm">
                {(marketData.marketSummary.totalVolume / 1000000000).toFixed(1)}B
              </div>
            </div>
            <div className="p-3 border rounded-lg text-center">
              <div className="text-xs text-muted-foreground mb-1">Advancers</div>
              <div className="font-semibold text-sm text-green-600">
                {marketData.marketSummary.advancers.toLocaleString()}
              </div>
            </div>
            <div className="p-3 border rounded-lg text-center">
              <div className="text-xs text-muted-foreground mb-1">Decliners</div>
              <div className="font-semibold text-sm text-red-600">
                {marketData.marketSummary.decliners.toLocaleString()}
              </div>
            </div>
            <div className="p-3 border rounded-lg text-center">
              <div className="text-xs text-muted-foreground mb-1">Unchanged</div>
              <div className="font-semibold text-sm">
                {marketData.marketSummary.unchanged.toLocaleString()}
              </div>
            </div>
            <div className="p-3 border rounded-lg text-center">
              <div className="text-xs text-muted-foreground mb-1">New Highs</div>
              <div className="font-semibold text-sm text-green-600">
                {marketData.marketSummary.newHighs}
              </div>
            </div>
            <div className="p-3 border rounded-lg text-center">
              <div className="text-xs text-muted-foreground mb-1">New Lows</div>
              <div className="font-semibold text-sm text-red-600">
                {marketData.marketSummary.newLows}
              </div>
            </div>
          </div>
        </div>
        
        {/* Watchlist */}
        {marketData.watchList.length > 0 && (
          <div>
            <h4 className="text-sm font-medium mb-3">Your Watchlist</h4>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              {marketData.watchList.map((stock: WatchStock) => {
                const isPositive = (stock.change || 0) >= 0;
                const changePercent = stock.changePercent || 0;
                
                return (
                  <div
                    key={stock.id}
                    className="p-3 border rounded-lg hover:bg-muted/50 transition-colors"
                  >
                    <div className="flex items-center justify-between mb-2">
                      <h4 className="font-medium text-sm">{stock.symbol}</h4>
                      {isPositive ? (
                        <TrendingUp className="w-4 h-4 text-green-600" />
                      ) : (
                        <TrendingDown className="w-4 h-4 text-red-600" />
                      )}
                    </div>
                    <div className="space-y-1">
                      <div className="font-semibold">
                        ${(stock.price || 0).toFixed(2)}
                      </div>
                      <div className={`text-xs flex items-center gap-1 ${
                        isPositive ? 'text-green-600' : 'text-red-600'
                      }`}>
                        <span>{isPositive ? '+' : ''}${(stock.change || 0).toFixed(2)}</span>
                        <span>({isPositive ? '+' : ''}{changePercent.toFixed(2)}%)</span>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
            
            {marketData.watchList.length >= 8 && (
              <div className="text-center pt-4">
                <Button variant="ghost" size="sm" asChild>
                  <Link href={`/projects/${projectId}/watchlist`}>
                    <MoreHorizontal className="w-4 h-4 mr-2" />
                    View More Stocks
                  </Link>
                </Button>
              </div>
            )}
          </div>
        )}
        
        {/* Empty Watchlist State */}
        {marketData.watchList.length === 0 && projectId && (
          <div className="text-center py-4 border-2 border-dashed border-muted rounded-lg">
            <Eye className="w-8 h-8 text-muted-foreground mx-auto mb-2" />
            <p className="text-sm text-muted-foreground mb-3">
              No stocks in your watchlist
            </p>
            <Button variant="outline" size="sm" asChild>
              <Link href={`/projects/${projectId}/watchlist`}>
                <Plus className="w-4 h-4 mr-2" />
                Add Stocks
              </Link>
            </Button>
          </div>
        )}
      </CardContent>
    </Card>
  );
}