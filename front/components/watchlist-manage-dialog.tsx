"use client";

import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Badge } from '@/components/ui/badge';
import { Trash2, Plus, Eye, TrendingUp, TrendingDown } from 'lucide-react';
import { StockAddDialog } from '@/components/stock-add-dialog';
import { DeleteConfirmDialog } from '@/components/delete-confirm-dialog';

interface WatchStock {
  id: string;
  symbol: string;
  name?: string;
  price: number;
  change: number;
}

interface WatchlistManageDialogProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  projectId: string;
}

export function WatchlistManageDialog({
  open,
  onOpenChange,
  projectId
}: WatchlistManageDialogProps) {
  const [addStockDialogOpen, setAddStockDialogOpen] = useState(false);
  const [deleteConfirmOpen, setDeleteConfirmOpen] = useState(false);
  const [stockToDelete, setStockToDelete] = useState<WatchStock | null>(null);

  const queryClient = useQueryClient();

  const { data: watchList, isLoading } = useQuery({
    queryKey: ['watchlist-manage', projectId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/stocks`);
      if (!response.ok) return [];
      const data = await response.json();
      return Array.isArray(data) ? data : [];
    },
    enabled: !!projectId && open
  });

  const deleteStockMutation = useMutation({
    mutationFn: async (stockId: string) => {
      const response = await fetch(`/api/v1/projects/${projectId}/stocks/${stockId}`, {
        method: 'DELETE',
      });
      if (!response.ok) {
        throw new Error('Failed to delete stock');
      }
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['watchlist-manage', projectId] });
      queryClient.invalidateQueries({ queryKey: ['dashboard-watchlist', projectId] });
    }
  });

  const handleDeleteStock = (stock: WatchStock) => {
    setStockToDelete(stock);
    setDeleteConfirmOpen(true);
  };

  const confirmDelete = async () => {
    if (stockToDelete) {
      await deleteStockMutation.mutateAsync(stockToDelete.id);
    }
  };

  const handleStockAdded = () => {
    queryClient.invalidateQueries({ queryKey: ['watchlist-manage', projectId] });
    queryClient.invalidateQueries({ queryKey: ['dashboard-watchlist', projectId] });
  };

  return (
    <>
      <Dialog open={open} onOpenChange={onOpenChange}>
        <DialogContent className="max-w-md max-h-[80vh]">
          <DialogHeader>
            <DialogTitle className="flex items-center gap-2">
              <Eye className="w-5 h-5" />
              Manage Watchlist
            </DialogTitle>
            <DialogDescription>
              Add or remove stocks from your watchlist
            </DialogDescription>
          </DialogHeader>

          <div className="space-y-4">
            {/* Add Stock Button */}
            <Button
              onClick={() => setAddStockDialogOpen(true)}
              className="w-full"
              variant="outline"
            >
              <Plus className="w-4 h-4 mr-2" />
              Add Stock
            </Button>

            {/* Stock List */}
            {isLoading ? (
              <div className="space-y-2">
                {[...Array(3)].map((_, i) => (
                  <div key={i} className="flex items-center justify-between p-3 border rounded-lg animate-pulse">
                    <div className="space-y-1">
                      <div className="h-4 bg-muted rounded w-16"></div>
                      <div className="h-3 bg-muted rounded w-20"></div>
                    </div>
                    <div className="h-8 w-8 bg-muted rounded"></div>
                  </div>
                ))}
              </div>
            ) : watchList && watchList.length > 0 ? (
              <ScrollArea className="h-[400px] pr-4">
                <div className="space-y-2">
                  {watchList.map((stock: WatchStock) => {
                    const isPositive = (stock.change || 0) >= 0;
                    const changePercent = stock.price ? ((stock.change || 0) / stock.price * 100) : 0;

                    return (
                      <div
                        key={stock.id}
                        className="flex items-center justify-between p-3 border rounded-lg hover:bg-muted/50 transition-colors"
                      >
                        <div className="flex-1 min-w-0">
                          <div className="flex items-center gap-2 mb-1">
                            <h4 className="font-medium truncate">{stock.symbol}</h4>
                            {isPositive ? (
                              <TrendingUp className="w-4 h-4 text-green-500 flex-shrink-0" />
                            ) : (
                              <TrendingDown className="w-4 h-4 text-red-500 flex-shrink-0" />
                            )}
                          </div>
                          <div className="text-sm text-muted-foreground truncate">
                            {stock.name || stock.symbol}
                          </div>
                          <div className="flex items-center gap-2 mt-1">
                            <span className="font-medium text-sm">
                              ${(stock.price || 0).toFixed(2)}
                            </span>
                            <Badge
                              variant={isPositive ? "default" : "destructive"}
                              className="text-xs"
                            >
                              {isPositive ? '+' : ''}{changePercent.toFixed(2)}%
                            </Badge>
                          </div>
                        </div>

                        <Button
                          onClick={() => handleDeleteStock(stock)}
                          variant="ghost"
                          size="sm"
                          className="text-red-500 hover:text-red-700 hover:bg-red-50"
                        >
                          <Trash2 className="w-4 h-4" />
                        </Button>
                      </div>
                    );
                  })}
                </div>
              </ScrollArea>
            ) : (
              <div className="text-center py-8 text-muted-foreground">
                <Eye className="w-12 h-12 mx-auto mb-4 opacity-50" />
                <p>No stocks in watchlist</p>
                <p className="text-sm">Click "Add Stock" to get started</p>
              </div>
            )}
          </div>

          <DialogFooter>
            <Button variant="outline" onClick={() => onOpenChange(false)}>
              Close
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      {/* Add Stock Dialog */}
      <StockAddDialog
        open={addStockDialogOpen}
        onOpenChange={setAddStockDialogOpen}
        projectId={projectId}
        onStockAdded={handleStockAdded}
      />

      {/* Delete Confirmation Dialog */}
      <DeleteConfirmDialog
        open={deleteConfirmOpen}
        onOpenChange={setDeleteConfirmOpen}
        title="Delete Stock"
        description="Remove this stock from your watchlist"
        itemName={stockToDelete?.symbol}
        onConfirm={confirmDelete}
        isLoading={deleteStockMutation.isPending}
      />
    </>
  );
}