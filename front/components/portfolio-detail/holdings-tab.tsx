import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { useQuery } from '@tanstack/react-query';
import { TrendingUp, TrendingDown } from 'lucide-react';

interface Holding {
  id: string;
  symbol: string;
  name: string;
  quantity: number;
  current_price: number;
  total_value: number;
  pnl: number;
  pnl_percent: number;
  weight: number;
  asset_class: string;
}

interface HoldingsTabProps {
  portfolioId: string;
  projectId: string;
}

export function HoldingsTab({ portfolioId, projectId }: HoldingsTabProps) {
  const { data: holdings, isLoading } = useQuery({
    queryKey: ['holdings', projectId, portfolioId],
    queryFn: async () => {
      // 模拟数据
      return [
        {
          id: '1',
          symbol: 'AAPL',
          name: '苹果公司',
          quantity: 100,
          current_price: 150.25,
          total_value: 15025,
          pnl: 525,
          pnl_percent: 3.62,
          weight: 30.05,
          asset_class: '股票'
        },
        {
          id: '2',
          symbol: 'MSFT',
          name: '微软公司',
          quantity: 50,
          current_price: 240.50,
          total_value: 12025,
          pnl: -475,
          pnl_percent: -3.80,
          weight: 24.05,
          asset_class: '股票'
        },
        {
          id: '3',
          symbol: 'GOOGL',
          name: '谷歌公司',
          quantity: 40,
          current_price: 250.75,
          total_value: 10030,
          pnl: 1030,
          pnl_percent: 11.45,
          weight: 20.06,
          asset_class: '股票'
        },
        {
          id: '4',
          symbol: 'TSLA',
          name: '特斯拉',
          quantity: 30,
          current_price: 266.67,
          total_value: 8000,
          pnl: -1000,
          pnl_percent: -11.11,
          weight: 16.00,
          asset_class: '股票'
        },
        {
          id: '5',
          symbol: 'AMZN',
          name: '亚马逊',
          quantity: 25,
          current_price: 200.00,
          total_value: 5000,
          pnl: 500,
          pnl_percent: 11.11,
          weight: 10.00,
          asset_class: '股票'
        },
      ] as Holding[];
    },
  });

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('zh-CN', {
      style: 'currency',
      currency: 'CNY',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(value);
  };

  const formatPercent = (value: number) => {
    const num = Number(value) || 0;
    return `${num >= 0 ? '+' : ''}${num.toFixed(2)}%`;
  };

  if (isLoading) {
    return (
      <div className="space-y-4">
        {[...Array(5)].map((_, i) => (
          <Card key={i}>
            <CardContent className="p-4">
              <div className="flex items-center space-x-4">
                <div className="h-12 w-12 bg-muted animate-pulse rounded" />
                <div className="flex-1 space-y-2">
                  <div className="h-4 bg-muted animate-pulse rounded w-1/4" />
                  <div className="h-3 bg-muted animate-pulse rounded w-1/6" />
                </div>
                <div className="space-y-2">
                  <div className="h-4 bg-muted animate-pulse rounded w-20" />
                  <div className="h-3 bg-muted animate-pulse rounded w-16" />
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    );
  }

  const totalValue = holdings?.reduce((sum, h) => sum + h.total_value, 0) || 0;

  return (
    <div className="space-y-6">
      {/* 持仓总结 */}
      <Card>
        <CardHeader>
          <CardTitle>持仓总结</CardTitle>
          <CardDescription>当前持仓资产概览</CardDescription>
        </CardHeader>
        <CardContent className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div>
            <div className="text-sm font-medium text-muted-foreground">总资产</div>
            <div className="text-2xl font-bold">{formatCurrency(totalValue)}</div>
          </div>
          <div>
            <div className="text-sm font-medium text-muted-foreground">持仓数量</div>
            <div className="text-2xl font-bold">{holdings?.length || 0}</div>
          </div>
          <div>
            <div className="text-sm font-medium text-muted-foreground">平均权重</div>
            <div className="text-2xl font-bold">{holdings?.length ? (100 / holdings.length).toFixed(1) : 0}%</div>
          </div>
          <div>
            <div className="text-sm font-medium text-muted-foreground">资产类别</div>
            <div className="text-2xl font-bold">股票</div>
          </div>
        </CardContent>
      </Card>

      {/* 持仓列表 */}
      <div className="space-y-4">
        {holdings?.map((holding) => (
          <Card key={holding.id}>
            <CardContent className="p-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-4">
                  <div className="w-12 h-12 bg-primary/10 rounded-lg flex items-center justify-center">
                    <span className="text-lg font-bold text-primary">
                      {holding.symbol.slice(0, 2)}
                    </span>
                  </div>
                  <div>
                    <div className="font-medium text-lg">{holding.name}</div>
                    <div className="text-sm text-muted-foreground">{holding.symbol}</div>
                  </div>
                </div>

                <div className="text-right space-y-1">
                  <div className="font-medium">{formatCurrency(holding.total_value)}</div>
                  <div className="text-sm text-muted-foreground">{holding.quantity} 股</div>
                </div>

                <div className="text-right space-y-1">
                  <div className="text-lg font-medium">{formatCurrency(holding.current_price)}</div>
                  <div className="text-sm text-muted-foreground">每股价格</div>
                </div>

                <div className="text-right space-y-1">
                  <div className={`flex items-center justify-end space-x-1 ${
                    holding.pnl >= 0 ? 'text-green-600' : 'text-red-600'
                  }`}>
                    {holding.pnl >= 0 ? (
                      <TrendingUp className="w-4 h-4" />
                    ) : (
                      <TrendingDown className="w-4 h-4" />
                    )}
                    <span className="font-medium">{formatCurrency(holding.pnl)}</span>
                  </div>
                  <div className={`text-sm ${
                    holding.pnl >= 0 ? 'text-green-600' : 'text-red-600'
                  }`}>
                    {formatPercent(holding.pnl_percent)}
                  </div>
                </div>

                <div className="text-right space-y-1">
                  <div className="font-medium">{holding.weight.toFixed(2)}%</div>
                  <div className="text-sm text-muted-foreground">权重</div>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}