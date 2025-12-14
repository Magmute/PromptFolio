"use client";

import { useState, useCallback, useMemo } from 'react';
import { Button } from "@/components/ui/button";
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Search, Plus, Trash2 } from 'lucide-react';
import { toast } from 'sonner';
import type { WatchStockPublic } from '@/lib/api-types';

interface StockOption {
  symbol: string;
  name: string;
}

interface StockAddDialogProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  projectId: string;
  onStockAdded: () => void;
}

export function StockAddDialog({ open, onOpenChange, projectId, onStockAdded }: StockAddDialogProps) {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedStocks, setSelectedStocks] = useState<StockOption[]>([]);
  const [customSymbol, setCustomSymbol] = useState('');
  const [customName, setCustomName] = useState('');
  const [loading, setLoading] = useState(false);
  const [allStocks, setAllStocks] = useState<StockOption[]>([]);
  const [stocksLoaded, setStocksLoaded] = useState(false);

  // Load stock symbols from backend
  const loadStocks = useCallback(async () => {
    // Remove stocksLoaded check to allow retrying if needed

    try {
      console.log('Loading stock symbols...');
      const response = await fetch('/api/v1/symbols');
      if (response.ok) {
        const data = await response.json();
        console.log('Stock symbols loaded:', data?.length || 0, 'items');
        setAllStocks(data || []);
        setStocksLoaded(true);
      } else {
        console.error('Failed to load stock symbols, status:', response.status);
        setAllStocks([]);
        setStocksLoaded(true);
      }
    } catch (error) {
      console.error('Failed to load stock symbols:', error);
      // Fallback to empty array if API fails
      setAllStocks([]);
      setStocksLoaded(true);
    }
  }, []);

  // Filter stocks based on search query
  const filteredStocks = useMemo(() => {
    if (!searchQuery || searchQuery.length < 2) return [];

    const query = searchQuery.toLowerCase();
    return allStocks
      .filter(stock =>
        stock.symbol.toLowerCase().includes(query) ||
        stock.name.toLowerCase().includes(query)
      )
      .filter(stock =>
        !selectedStocks.some(selected => selected.symbol === stock.symbol)
      )
      .slice(0, 10); // Limit to 10 results for performance
  }, [searchQuery, allStocks, selectedStocks]);

  // Load stocks when dialog opens
  const handleOpenChange = useCallback((isOpen: boolean) => {
    onOpenChange(isOpen);
    if (isOpen) {
      loadStocks();
    } else {
      // Reset form when dialog closes
      setSearchQuery('');
      setSelectedStocks([]);
      setCustomSymbol('');
      setCustomName('');
    }
  }, [onOpenChange, loadStocks]);

  // Add stock from search results
  const handleAddStock = useCallback((stock: StockOption) => {
    setSelectedStocks(prev => {
      if (prev.some(s => s.symbol === stock.symbol)) {
        return prev; // Already added
      }
      return [...prev, stock];
    });
    setSearchQuery(''); // Clear search
  }, []);

  // Add custom stock
  const handleAddCustomStock = useCallback((e: React.FormEvent) => {
    e.preventDefault();
    e.stopPropagation();
    
    if (!customSymbol.trim()) {
      toast.error('Please enter a stock symbol');
      return;
    }

    const symbol = customSymbol.trim().toUpperCase();
    const name = customName.trim() || symbol;

    // Check if already added
    if (selectedStocks.some(s => s.symbol === symbol)) {
      toast.error('Stock already added');
      return;
    }

    setSelectedStocks(prev => [...prev, { symbol, name }]);
    setCustomSymbol('');
    setCustomName('');
    toast.success(`Added ${symbol} to selection`);
  }, [customSymbol, customName, selectedStocks]);

  // Remove selected stock
  const handleRemoveStock = useCallback((symbol: string) => {
    setSelectedStocks(prev => prev.filter(s => s.symbol !== symbol));
  }, []);

  // Submit all selected stocks
  const handleSubmit = useCallback(async (e: React.FormEvent) => {
    e.preventDefault();
    e.stopPropagation();

    if (selectedStocks.length === 0) {
      toast.error('Please select at least one stock');
      return;
    }

    setLoading(true);
    let successCount = 0;
    let errorCount = 0;

    try {
      // Add stocks one by one
      for (const stock of selectedStocks) {
        try {
          const response = await fetch(`/api/v1/projects/${projectId}/stocks`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              symbol: stock.symbol,
              name: stock.name,
            }),
          });

          if (response.ok) {
            successCount++;
          } else {
            errorCount++;
            console.error(`Failed to add ${stock.symbol}:`, await response.text());
          }
        } catch (error) {
          errorCount++;
          console.error(`Error adding ${stock.symbol}:`, error);
        }
      }

      // Show results
      if (successCount > 0) {
        toast.success(`Successfully added ${successCount} stock${successCount > 1 ? 's' : ''} to watchlist`);
        onStockAdded();
        
        if (errorCount === 0) {
          handleOpenChange(false);
        }
      }

      if (errorCount > 0) {
        toast.error(`Failed to add ${errorCount} stock${errorCount > 1 ? 's' : ''}`);
      }

    } catch (error) {
      console.error('Failed to add stocks:', error);
      toast.error('Failed to add stocks to watchlist');
    } finally {
      setLoading(false);
    }
  }, [selectedStocks, projectId, onStockAdded, handleOpenChange]);

  return (
    <Dialog open={open} onOpenChange={handleOpenChange}>
      <DialogContent className="max-w-2xl w-[95vw] max-h-[95vh] overflow-hidden">
        <DialogHeader>
          <DialogTitle className="flex items-center gap-2">
            <Plus className="w-5 h-5" />
            Add Stocks to Watchlist
          </DialogTitle>
          <DialogDescription>
            Search for stocks or add custom symbols to your watchlist
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-6 overflow-y-auto max-h-[60vh]">
          {/* Stock Search Section */}
          <div className="space-y-3">
            <Label htmlFor="search">Search Stocks</Label>
            <div className="relative">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
              <Input
                id="search"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search by symbol or name (e.g., AAPL, Apple)..."
                className="pl-10"
              />
            </div>
            
            {/* Search Results */}
            {filteredStocks.length > 0 && (
              <div className="border rounded-lg p-2 space-y-1 max-h-48 overflow-y-auto">
                {filteredStocks.map((stock) => (
                  <button
                    key={stock.symbol}
                    onClick={() => handleAddStock(stock)}
                    className="w-full text-left p-2 rounded hover:bg-muted transition-colors"
                  >
                    <div className="font-medium">{stock.symbol}</div>
                    <div className="text-sm text-muted-foreground truncate">{stock.name}</div>
                  </button>
                ))}
              </div>
            )}
          </div>

          {/* Custom Stock Addition */}
          <div className="border-t pt-4">
            <Label className="text-sm font-medium mb-3 block">Add Custom Stock</Label>
            <form onSubmit={handleAddCustomStock} className="space-y-3">
              <div className="grid grid-cols-3 gap-3">
                <div className="col-span-1">
                  <Label htmlFor="custom-symbol" className="text-xs">Symbol *</Label>
                  <Input
                    id="custom-symbol"
                    value={customSymbol}
                    onChange={(e) => setCustomSymbol(e.target.value.toUpperCase())}
                    placeholder="AAPL"
                    maxLength={10}
                  />
                </div>
                <div className="col-span-2">
                  <Label htmlFor="custom-name" className="text-xs">Name (Optional)</Label>
                  <Input
                    id="custom-name"
                    value={customName}
                    onChange={(e) => setCustomName(e.target.value)}
                    placeholder="Apple Inc."
                  />
                </div>
              </div>
              <Button 
                type="submit" 
                variant="outline" 
                size="sm" 
                className="w-full"
                disabled={!customSymbol.trim()}
              >
                <Plus className="w-4 h-4 mr-2" />
                Add Custom Stock
              </Button>
            </form>
          </div>

          {/* Selected Stocks */}
          {selectedStocks.length > 0 && (
            <div className="border-t pt-4">
              <Label className="text-sm font-medium mb-3 block">
                Selected Stocks ({selectedStocks.length})
              </Label>
              <div className="space-y-2">
                {selectedStocks.map((stock) => (
                  <div
                    key={stock.symbol}
                    className="flex items-center justify-between p-3 border rounded-lg"
                  >
                    <div>
                      <div className="font-medium">{stock.symbol}</div>
                      <div className="text-sm text-muted-foreground">{stock.name}</div>
                    </div>
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={() => handleRemoveStock(stock.symbol)}
                      className="text-muted-foreground hover:text-destructive"
                    >
                      <Trash2 className="w-4 h-4" />
                    </Button>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        <DialogFooter>
          <Button 
            variant="outline" 
            onClick={() => handleOpenChange(false)}
            disabled={loading}
          >
            Cancel
          </Button>
          <Button 
            onClick={handleSubmit}
            disabled={loading || selectedStocks.length === 0}
          >
            {loading ? 'Adding...' : `Add ${selectedStocks.length} Stock${selectedStocks.length !== 1 ? 's' : ''}`}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}