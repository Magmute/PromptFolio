'use client';

import { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { Label } from '@/components/ui/label';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { Checkbox } from '@/components/ui/checkbox';
import { 
  Select, 
  SelectContent, 
  SelectItem, 
  SelectTrigger, 
  SelectValue 
} from '@/components/ui/select';
import { 
  Table, 
  TableBody, 
  TableCell, 
  TableHead, 
  TableHeader, 
  TableFooter,
  TableRow 
} from '@/components/ui/table';
import { Play, Plus, X } from 'lucide-react';
import { useQuery } from '@tanstack/react-query';
import type {
  AgentDetail,
  PortfolioPublic,
  DataSourcePublic,
  WatchStockPublic
} from '@/lib/api-types';

interface ExecuteDialogProps {
  agent: AgentDetail;
  projectId: string;
  children: React.ReactNode;
}

interface TickerSelection {
  symbol: string;
  selected: boolean;
}

interface PortfolioPosition {
  ticker: string;
  quantity: number;
  average_cost: number;
  current_price?: number;
  market_value?: number;
  unrealized_pnl?: number;
}

export default function ExecuteDialog({ agent, projectId, children }: ExecuteDialogProps) {
  const [open, setOpen] = useState(false);
  const [portfolioId, setPortfolioId] = useState<string>('');
  const [dataSourceIds, setDataSourceIds] = useState<string[]>([]);
  const [tickers, setTickers] = useState<TickerSelection[]>([]);
  const [customTicker, setCustomTicker] = useState<string>('');
  // Removed prompt, provider, and model states since we're using Claude Code

  // Fetch portfolios
  const { data: portfolios } = useQuery({
    queryKey: ['portfolios', projectId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios`);
      if (!response.ok) throw new Error('Failed to fetch portfolios');
      return response.json();
    },
  });

  
  // Fetch data sources
  const { data: dataSources } = useQuery({
    queryKey: ['dataSources', projectId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources`);
      if (!response.ok) throw new Error('Failed to fetch data sources');
      return response.json();
    },
  });

  // Fetch watchlist
  const { data: watchlist } = useQuery({
    queryKey: ['watchlist', projectId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/stocks`);
      if (!response.ok) throw new Error('Failed to fetch watchlist');
      return response.json();
    },
  });

  // Initialize with default selections
  useEffect(() => {
    if (open && portfolios?.[0]) {
      setPortfolioId(portfolios[0].id);
    }
    if (open && dataSources) {
      setDataSourceIds(dataSources.map((ds: DataSourcePublic) => ds.id));
    }
  }, [open, portfolios, dataSources]);

  // Update tickers when portfolio or watchlist changes
  useEffect(() => {
    if (!open) return;
    
    const newTickers: TickerSelection[] = [];
    
    // Add portfolio positions
    if (portfolios && portfolioId) {
      const selectedPortfolio = portfolios.find((p: PortfolioPublic) => p.id === portfolioId);
      if (selectedPortfolio?.positions) {
        selectedPortfolio.positions.forEach((position: PortfolioPosition) => {
          if (!newTickers.some(t => t.symbol === position.ticker)) {
            newTickers.push({ symbol: position.ticker, selected: true });
          }
        });
      }
    }
    
    // Add watchlist items
    if (watchlist) {
      watchlist.forEach((item: WatchStockPublic) => {
        if (!newTickers.some(t => t.symbol === item.symbol)) {
          newTickers.push({ symbol: item.symbol, selected: true });
        }
      });
    }
    
    setTickers(newTickers);
  }, [open, portfolioId, portfolios, watchlist]);

  const handleExecute = async () => {
    try {
      const selectedTickers = tickers.filter(t => t.selected).map(t => t.symbol);

      const executionData = {
        agent_ids: [agent.id],
        portfolio_id: portfolioId,
        // Removed provider_id and model_name as we use Claude Code
        tickers: selectedTickers,
        data_source_ids: dataSourceIds,
      };

      const response = await fetch(`/api/v1/projects/${projectId}/analysis-task-executions`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(executionData),
      });

      if (!response.ok) {
        throw new Error('Failed to create execution');
      }

      const result = await response.json();
      console.log('Execution created:', result);
      
      // Close dialog and show success message
      setOpen(false);
      
      // TODO: Show success notification
    } catch (error) {
      console.error('Error creating execution:', error);
      // TODO: Show error notification
    }
  };

  const addCustomTicker = () => {
    if (customTicker && !tickers.some(t => t.symbol === customTicker)) {
      setTickers([...tickers, { symbol: customTicker.toUpperCase(), selected: true }]);
      setCustomTicker('');
    }
  };

  const toggleTicker = (symbol: string) => {
    setTickers(tickers.map(t => 
      t.symbol === symbol ? { ...t, selected: !t.selected } : t
    ));
  };

  const removeTicker = (symbol: string) => {
    setTickers(tickers.filter(t => t.symbol !== symbol));
  };

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger asChild>
        {children}
      </DialogTrigger>
      <DialogContent className="max-w-4xl max-h-[90vh] overflow-y-auto">
        <DialogHeader>
          <DialogTitle>Execute Agent</DialogTitle>
        </DialogHeader>
        
        <div className="space-y-6 py-4">
          {/* Configuration Section */}
          <div className="space-y-4">
            <h3 className="text-lg font-medium">Configuration</h3>
            
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="portfolio">Portfolio</Label>
                <Select value={portfolioId} onValueChange={setPortfolioId}>
                  <SelectTrigger id="portfolio">
                    <SelectValue placeholder="Select portfolio" />
                  </SelectTrigger>
                  <SelectContent>
                    {portfolios?.map((portfolio: PortfolioPublic) => (
                      <SelectItem key={portfolio.id} value={portfolio.id}>
                        {portfolio.name}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>

              {/* Removed provider and model fields as we use Claude Code */}
            </div>
          </div>
          
          {/* Data Sources Section */}
          <div className="space-y-4">
            <h3 className="text-lg font-medium">Data Sources</h3>
            <div className="flex flex-wrap gap-2">
              {dataSources?.map((dataSource: DataSourcePublic) => (
                <div key={dataSource.id} className="flex items-center space-x-2">
                  <Checkbox
                    id={`ds-${dataSource.id}`}
                    checked={dataSourceIds.includes(dataSource.id)}
                    onCheckedChange={(checked) => {
                      if (checked) {
                        setDataSourceIds([...dataSourceIds, dataSource.id]);
                      } else {
                        setDataSourceIds(dataSourceIds.filter(id => id !== dataSource.id));
                      }
                    }}
                  />
                  <Label htmlFor={`ds-${dataSource.id}`}>{dataSource.name}</Label>
                </div>
              ))}
            </div>
          </div>
          
          {/* Tickers Section */}
          <div className="space-y-4">
            <h3 className="text-lg font-medium">Tickers</h3>
            
            <div className="flex gap-2">
              <Input
                value={customTicker}
                onChange={(e) => setCustomTicker(e.target.value.toUpperCase())}
                placeholder="Add custom ticker (e.g. AAPL)"
                className="flex-1"
              />
              <Button onClick={addCustomTicker} variant="outline" size="sm">
                <Plus className="h-4 w-4 mr-2" />
                Add
              </Button>
            </div>
            
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead className="w-12">Select</TableHead>
                  <TableHead>Ticker</TableHead>
                  <TableHead className="w-12">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {tickers.map((ticker) => (
                  <TableRow key={ticker.symbol}>
                    <TableCell>
                      <Checkbox
                        checked={ticker.selected}
                        onCheckedChange={() => toggleTicker(ticker.symbol)}
                      />
                    </TableCell>
                    <TableCell className="font-medium">{ticker.symbol}</TableCell>
                    <TableCell>
                      <Button
                        variant="ghost"
                        size="sm"
                        onClick={() => removeTicker(ticker.symbol)}
                      >
                        <X className="h-4 w-4" />
                      </Button>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
              {tickers.length === 0 && (
                <TableFooter>
                  <TableRow>
                    <TableCell colSpan={3} className="text-center text-muted-foreground">
                      No tickers selected
                    </TableCell>
                  </TableRow>
                </TableFooter>
              )}
            </Table>
          </div>
          
          {/* Action Buttons */}
          <div className="flex justify-end space-x-2">
            <Button variant="outline" onClick={() => setOpen(false)}>
              Cancel
            </Button>
            <Button
              onClick={handleExecute}
              disabled={!portfolioId}
            >
              <Play className="h-4 w-4 mr-2" />
              Execute
            </Button>
          </div>
        </div>
      </DialogContent>
    </Dialog>
  );
}