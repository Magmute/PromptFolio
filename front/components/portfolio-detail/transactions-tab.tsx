import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Input } from '@/components/ui/input';
import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { TrendingUp, TrendingDown, Calendar, Search } from 'lucide-react';

interface Transaction {
  id: string;
  date: string;
  type: 'buy' | 'sell';
  symbol: string;
  name: string;
  quantity: number;
  price: number;
  total_amount: number;
  fees: number;
  notes?: string;
}

interface TransactionsTabProps {
  portfolioId: string;
  projectId: string;
}

export function TransactionsTab({ portfolioId, projectId }: TransactionsTabProps) {
  const [transactionType, setTransactionType] = useState('all');
  const [symbolFilter, setSymbolFilter] = useState('');
  const [dateRange, setDateRange] = useState('all');

  const { data: transactions, isLoading } = useQuery({
    queryKey: ['transactions', projectId, portfolioId],
    queryFn: async () => {
      // 模拟交易数据
      return [
        {
          id: '1',
          date: '2024-01-15T14:30:00Z',
          type: 'buy',
          symbol: 'AAPL',
          name: '苹果公司',
          quantity: 100,
          price: 150.25,
          total_amount: 15025,
          fees: 15.03,
          notes: '长期持有策略'
        },
        {
          id: '2',
          date: '2024-01-14T10:15:00Z',
          type: 'sell',
          symbol: 'TSLA',
          name: '特斯拉',
          quantity: 50,
          price: 200.50,
          total_amount: 10025,
          fees: 10.03,
          notes: '获利了结'
        },
        {
          id: '3',
          date: '2024-01-12T11:20:00Z',
          type: 'buy',
          symbol: 'MSFT',
          name: '微软公司',
          quantity: 75,
          price: 240.33,
          total_amount: 18024.75,
          fees: 18.02,
          notes: '看好云服务增长'
        },
        {
          id: '4',
          date: '2024-01-10T15:45:00Z',
          type: 'buy',
          symbol: 'GOOGL',
          name: '谷歌公司',
          quantity: 40,
          price: 250.75,
          total_amount: 10030,
          fees: 10.03,
          notes: 'AI概念投资'
        },
        {
          id: '5',
          date: '2024-01-08T09:30:00Z',
          type: 'sell',
          symbol: 'AMZN',
          name: '亚马逊',
          quantity: 25,
          price: 180.00,
          total_amount: 4500,
          fees: 4.50,
          notes: '仓位调整'
        },
      ] as Transaction[];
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

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  // 过滤交易记录
  const filteredTransactions = transactions?.filter(transaction => {
    const matchesType = transactionType === 'all' || transaction.type === transactionType;
    const matchesSymbol = symbolFilter === '' || 
      transaction.symbol.toLowerCase().includes(symbolFilter.toLowerCase()) ||
      transaction.name.toLowerCase().includes(symbolFilter.toLowerCase());
    return matchesType && matchesSymbol;
  }) || [];

  if (isLoading) {
    return (
      <div className="space-y-4">
        {/* 过滤器骨架屏 */}
        <div className="flex flex-col sm:flex-row gap-4">
          <div className="h-10 bg-muted animate-pulse rounded w-full sm:w-32" />
          <div className="h-10 bg-muted animate-pulse rounded w-full sm:w-48" />
          <div className="h-10 bg-muted animate-pulse rounded w-full sm:w-32" />
        </div>
        
        {/* 交易列表骨架屏 */}
        {[...Array(5)].map((_, i) => (
          <Card key={i}>
            <CardContent className="p-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-4">
                  <div className="h-10 w-10 bg-muted animate-pulse rounded" />
                  <div>
                    <div className="h-4 bg-muted animate-pulse rounded w-24 mb-1" />
                    <div className="h-3 bg-muted animate-pulse rounded w-16" />
                  </div>
                </div>
                <div className="text-right">
                  <div className="h-4 bg-muted animate-pulse rounded w-20 mb-1" />
                  <div className="h-3 bg-muted animate-pulse rounded w-16" />
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    );
  }

  const transactionTypes = [
    { value: 'all', label: '全部交易' },
    { value: 'buy', label: '买入' },
    { value: 'sell', label: '卖出' },
  ];

  const dateRanges = [
    { value: 'all', label: '全部时间' },
    { value: '7d', label: '最近7天' },
    { value: '30d', label: '最近30天' },
    { value: '90d', label: '最近90天' },
  ];

  // 计算统计信息
  const totalBuy = filteredTransactions
    .filter(t => t.type === 'buy')
    .reduce((sum, t) => sum + t.total_amount, 0);
  
  const totalSell = filteredTransactions
    .filter(t => t.type === 'sell')
    .reduce((sum, t) => sum + t.total_amount, 0);

  const totalFees = filteredTransactions
    .reduce((sum, t) => sum + t.fees, 0);

  return (
    <div className="space-y-6">
      {/* 统计卡片 */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">总买入金额</div>
            <div className="text-2xl font-bold text-green-600">{formatCurrency(totalBuy)}</div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">总卖出金额</div>
            <div className="text-2xl font-bold text-red-600">{formatCurrency(totalSell)}</div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">总手续费</div>
            <div className="text-2xl font-bold text-orange-600">{formatCurrency(totalFees)}</div>
          </CardContent>
        </Card>
      </div>

      {/* 过滤器 */}
      <Card>
        <CardContent className="p-4">
          <div className="flex flex-col sm:flex-row gap-4">
            <div className="flex-1">
              <div className="relative">
                <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                <Input
                  placeholder="搜索股票代码或名称..."
                  value={symbolFilter}
                  onChange={(e) => setSymbolFilter(e.target.value)}
                  className="pl-10"
                />
              </div>
            </div>
            
            <Select value={transactionType} onValueChange={setTransactionType}>
              <SelectTrigger className="w-full sm:w-32">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                {transactionTypes.map((type) => (
                  <SelectItem key={type.value} value={type.value}>
                    {type.label}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>

            <Select value={dateRange} onValueChange={setDateRange}>
              <SelectTrigger className="w-full sm:w-32">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                {dateRanges.map((range) => (
                  <SelectItem key={range.value} value={range.value}>
                    {range.label}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>
        </CardContent>
      </Card>

      {/* 交易列表 */}
      <div className="space-y-4">
        {filteredTransactions.map((transaction) => (
          <Card key={transaction.id}>
            <CardContent className="p-4">
              <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between space-y-3 sm:space-y-0">
                {/* 左侧：股票信息 */}
                <div className="flex items-center space-x-4">
                  <div className="w-12 h-12 bg-primary/10 rounded-lg flex items-center justify-center">
                    <span className="text-lg font-bold text-primary">
                      {transaction.symbol.slice(0, 2)}
                    </span>
                  </div>
                  
                  <div>
                    <div className="font-medium text-lg">{transaction.name}</div>
                    <div className="text-sm text-muted-foreground flex items-center space-x-2">
                      <span>{transaction.symbol}</span>
                      <span>•</span>
                      <span>{formatDate(transaction.date)}</span>
                    </div>
                  </div>
                </div>

                {/* 中间：交易详情 */}
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 text-center">
                  <div>
                    <div className="text-sm text-muted-foreground">数量</div>
                    <div className="font-medium">
                      {transaction.type === 'buy' ? '+' : '-'}{transaction.quantity}股
                    </div>
                  </div>
                  
                  <div>
                    <div className="text-sm text-muted-foreground">价格</div>
                    <div className="font-medium">¥{transaction.price.toFixed(2)}</div>
                  </div>
                  
                  <div>
                    <div className="text-sm text-muted-foreground">总额</div>
                    <div className="font-medium">{formatCurrency(transaction.total_amount)}</div>
                  </div>
                  
                  <div>
                    <div className="text-sm text-muted-foreground">手续费</div>
                    <div className="font-medium text-muted-foreground">
                      {formatCurrency(transaction.fees)}
                    </div>
                  </div>
                </div>

                {/* 右侧：交易类型和备注 */}
                <div className="flex flex-col items-end space-y-1">
                  <Badge
                    variant={transaction.type === 'buy' ? 'default' : 'secondary'}
                    className={`${
                      transaction.type === 'buy' 
                        ? 'bg-green-100 text-green-800 hover:bg-green-100' 
                        : 'bg-red-100 text-red-800 hover:bg-red-100'
                    }`}
                  >
                    {transaction.type === 'buy' ? (
                      <>
                        <TrendingUp className="w-3 h-3 mr-1" />
                        买入
                      </>
                    ) : (
                      <>
                        <TrendingDown className="w-3 h-3 mr-1" />
                        卖出
                      </>
                    )}
                  </Badge>
                  
                  {transaction.notes && (
                    <div className="text-xs text-muted-foreground max-w-32 text-right">
                      {transaction.notes}
                    </div>
                  )}
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {filteredTransactions.length === 0 && (
        <div className="text-center py-12">
          <Search className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
          <h3 className="text-lg font-medium mb-2">没有找到交易记录</h3>
          <p className="text-muted-foreground">
            请调整筛选条件或等待新的交易记录
          </p>
        </div>
      )}
    </div>
  );
}