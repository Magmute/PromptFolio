"use client";

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { TrendingUp, TrendingDown, Eye, Plus } from 'lucide-react';
import Link from 'next/link';
import { StockAddDialog } from '@/components/stock-add-dialog';
import { WatchlistManageDialog } from '@/components/watchlist-manage-dialog';

interface WatchStock {
  id: string;
  symbol: string;
  name?: string;
  price: number;
  change: number;
}

interface DashboardWatchlistProps {
  projectId?: string;
}

export function DashboardWatchlist({ projectId }: DashboardWatchlistProps) {
  const [addStockDialogOpen, setAddStockDialogOpen] = useState(false);
  const [manageDialogOpen, setManageDialogOpen] = useState(false);
  
  const { data: watchList, isLoading, refetch } = useQuery({
    queryKey: ['dashboard-watchlist', projectId],
    queryFn: async () => {
      if (!projectId) return [];
      const response = await fetch(`/api/v1/projects/${projectId}/stocks`);
      if (!response.ok) return [];
      const data = await response.json();
      return Array.isArray(data) ? data.slice(0, 6) : [];
    },
    enabled: !!projectId
  });

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Eye className="w-5 h-5" />
            Watchlist
          </CardTitle>
          <CardDescription>Market movements</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="flex items-center justify-between p-3 border rounded-lg animate-pulse">
                <div className="space-y-2">
                  <div className="h-4 bg-muted rounded w-16"></div>
                  <div className="h-3 bg-muted rounded w-20"></div>
                </div>
                <div className="h-5 bg-muted rounded w-12"></div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!watchList || watchList.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Eye className="w-5 h-5" />
            Watchlist
          </CardTitle>
          <CardDescription>Market movements</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-8">
            <Eye className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-medium mb-2">No Watchlist Items</h3>
            <p className="text-muted-foreground mb-4">
              {projectId ? 'Add stocks to monitor market movements.' : 'Select a project to view watchlist.'}
            </p>
            {projectId && (
              <Button
                onClick={() => setAddStockDialogOpen(true)}
                className="cursor-pointer"
              >
                <Plus className="w-4 h-4 mr-2" />
                Add Stocks
              </Button>
            )}
          </div>
        </CardContent>
      </Card>
    );
  }

  return (
    <>
      <Card>
      <CardHeader className="flex flex-row items-center justify-between">
        <div>
          <CardTitle className="flex items-center gap-2">
            <Eye className="w-5 h-5" />
            Watchlist
          </CardTitle>
          <CardDescription>Market movements</CardDescription>
        </div>
        {projectId && (
          <div className="flex gap-2">
            <Button variant="outline" size="sm" onClick={() => setAddStockDialogOpen(true)}>
              <Plus className="w-4 h-4 mr-1" />
              Add
            </Button>
            <Button variant="outline" size="sm" onClick={() => setManageDialogOpen(true)}>
              Manage
            </Button>
          </div>
        )}
      </CardHeader>
      <CardContent>
        <div className="space-y-3">
          {watchList.map((stock: WatchStock) => {
            const isPositive = (stock.change || 0) >= 0;
            const changePercent = stock.price ? ((stock.change || 0) / stock.price * 100) : 0;
            
            return (
              <div
                key={stock.id}
                className="flex items-center justify-between p-3 border rounded-lg hover:bg-muted/50 transition-colors"
              >
                <div className="flex-1">
                  <div className="flex items-center gap-2">
                    <h4 className="font-medium">{stock.symbol}</h4>
                    {isPositive ? (
                      <TrendingUp className="w-4 h-4 text-muted-foreground" />
                    ) : (
                      <TrendingDown className="w-4 h-4 text-muted-foreground" />
                    )}
                  </div>
                  <div className="text-sm text-muted-foreground">
                    {stock.name || stock.symbol}
                  </div>
                </div>
                <div className="text-right">
                  <div className="font-medium">
                    ${(stock.price || 0).toFixed(2)}
                  </div>
                  <div className="text-sm text-muted-foreground">
                    {isPositive ? '+' : ''}${(stock.change || 0).toFixed(2)} ({isPositive ? '+' : ''}{changePercent.toFixed(2)}%)
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </CardContent>
    </Card>
    
    {/* Add Stock Dialog */}
    {projectId && (
      <StockAddDialog
        open={addStockDialogOpen}
        onOpenChange={setAddStockDialogOpen}
        projectId={projectId}
        onStockAdded={() => {
          refetch(); // Refresh watchlist data
        }}
      />
    )}

    {/* Manage Dialog */}
    {projectId && (
      <WatchlistManageDialog
        open={manageDialogOpen}
        onOpenChange={setManageDialogOpen}
        projectId={projectId}
      />
    )}
    </>
  );
}