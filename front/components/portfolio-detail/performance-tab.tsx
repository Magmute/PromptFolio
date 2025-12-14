import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { TrendingUp, TrendingDown, Calendar } from 'lucide-react';

interface PerformanceData {
  date: string;
  value: number;
  pnl: number;
  pnl_percent: number;
  benchmark_value?: number;
}

interface PerformanceTabProps {
  portfolioId: string;
  projectId: string;
}

export function PerformanceTab({ portfolioId, projectId }: PerformanceTabProps) {
  const [timeRange, setTimeRange] = useState('1M');

  const { data: performanceData, isLoading } = useQuery({
    queryKey: ['performance', projectId, portfolioId, timeRange],
    queryFn: async () => {
      // 模拟性能数据
      const baseValue = 50000;
      const days = timeRange === '1D' ? 1 : timeRange === '1W' ? 7 : timeRange === '1M' ? 30 : timeRange === '3M' ? 90 : timeRange === '1Y' ? 365 : 730;
      
      const data: PerformanceData[] = [];
      for (let i = 0; i <= days; i++) {
        const date = new Date();
        date.setDate(date.getDate() - (days - i));
        
        const randomChange = (Math.random() - 0.5) * 0.02;
        const value = baseValue * (1 + (i / days) * 0.15 + randomChange * Math.sqrt(i));
        const pnl = value - baseValue;
        const pnl_percent = (pnl / baseValue) * 100;
        
        data.push({
          date: date.toISOString().split('T')[0],
          value: Math.round(value),
          pnl: Math.round(pnl),
          pnl_percent: parseFloat(pnl_percent.toFixed(2)),
          benchmark_value: Math.round(baseValue * (1 + (i / days) * 0.12))
        });
      }
      return data;
    },
  });

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('zh-CN', {
      style: 'currency',
      currency: 'CNY',
      minimumFractionDigits: 0,
      maximumFractionDigits: 0,
    }).format(value);
  };

  const formatPercent = (value: number) => {
    const num = Number(value) || 0;
    return `${num >= 0 ? '+' : ''}${num.toFixed(2)}%`;
  };

  // 计算关键指标
  const currentValue = performanceData?.[performanceData.length - 1]?.value || 0;
  const initialValue = performanceData?.[0]?.value || 0;
  const totalReturn = currentValue - initialValue;
  const totalReturnPercent = initialValue ? (totalReturn / initialValue) * 100 : 0;
  
  // 计算波动率（简化版）
  const returns = performanceData?.slice(1).map((d, i) => 
    (d.value - (performanceData[i]?.value || d.value)) / (performanceData[i]?.value || d.value)
  ) || [];
  const volatility = returns.length > 0 
    ? Math.sqrt(returns.reduce((sum, r) => sum + r * r, 0) / returns.length) * 100 * Math.sqrt(252)
    : 0;

  // 计算最大回撤
  let maxDrawdown = 0;
  let peak = initialValue;
  performanceData?.forEach(data => {
    if (data.value > peak) peak = data.value;
    const drawdown = (peak - data.value) / peak;
    if (drawdown > maxDrawdown) maxDrawdown = drawdown;
  });

  // 计算夏普比率（简化版，假设无风险利率为3%）
  const riskFreeRate = 3;
  const sharpeRatio = volatility > 0 ? (totalReturnPercent - riskFreeRate) / volatility : 0;

  const timeRanges = [
    { value: '1D', label: '1天' },
    { value: '1W', label: '1周' },
    { value: '1M', label: '1月' },
    { value: '3M', label: '3月' },
    { value: '1Y', label: '1年' },
    { value: 'ALL', label: '全部' },
  ];

  if (isLoading) {
    return (
      <div className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {[...Array(4)].map((_, i) => (
            <Card key={i}>
              <CardContent className="p-6">
                <div className="h-4 bg-muted animate-pulse rounded mb-2" />
                <div className="h-6 bg-muted animate-pulse rounded" />
              </CardContent>
            </Card>
          ))}
        </div>
        <Card>
          <CardContent className="p-6">
            <div className="h-64 bg-muted animate-pulse rounded" />
          </CardContent>
        </Card>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* 时间选择器 */}
      <div className="flex justify-end">
        <Select value={timeRange} onValueChange={setTimeRange}>
          <SelectTrigger className="w-32">
            <SelectValue />
          </SelectTrigger>
          <SelectContent>
            {timeRanges.map((range) => (
              <SelectItem key={range.value} value={range.value}>
                {range.label}
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>

      {/* 关键指标卡片 */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">总收益率</div>
            <div className={`text-2xl font-bold flex items-center space-x-1 ${
              totalReturnPercent >= 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {totalReturnPercent >= 0 ? (
                <TrendingUp className="w-5 h-5" />
              ) : (
                <TrendingDown className="w-5 h-5" />
              )}
              <span>{formatPercent(totalReturnPercent)}</span>
            </div>
            <div className="text-sm text-muted-foreground">
              {formatCurrency(totalReturn)}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">年化波动率</div>
            <div className="text-2xl font-bold">{formatPercent(volatility)}</div>
            <div className="text-sm text-muted-foreground">风险水平</div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">夏普比率</div>
            <div className="text-2xl font-bold">{sharpeRatio.toFixed(2)}</div>
            <div className="text-sm text-muted-foreground">风险调整后收益</div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">最大回撤</div>
            <div className="text-2xl font-bold text-red-600">{formatPercent(-maxDrawdown * 100)}</div>
            <div className="text-sm text-muted-foreground">历史最大回撤</div>
          </CardContent>
        </Card>
      </div>

      {/* 图表区域 */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* 累计收益图 */}
        <Card>
          <CardHeader>
            <CardTitle>累计收益曲线</CardTitle>
            <CardDescription>投资组合随时间的价值变化</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="h-64 bg-muted/10 rounded-lg flex items-center justify-center">
              <div className="text-center">
                <Calendar className="w-12 h-12 text-muted-foreground mx-auto mb-2" />
                <p className="text-sm text-muted-foreground">
                  累计收益图表将在此显示
                </p>
                <p className="text-xs text-muted-foreground">
                  从 {formatCurrency(initialValue)} 到 {formatCurrency(currentValue)}
                </p>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* 基准对比图 */}
        <Card>
          <CardHeader>
            <CardTitle>基准对比</CardTitle>
            <CardDescription>与沪深300指数对比</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="h-64 bg-muted/10 rounded-lg flex items-center justify-center">
              <div className="text-center">
                <TrendingUp className="w-12 h-12 text-muted-foreground mx-auto mb-2" />
                <p className="text-sm text-muted-foreground">
                  基准对比图表将在此显示
                </p>
                <div className="flex justify-center space-x-4 mt-2">
                  <Badge variant="outline" className="bg-green-50 text-green-700">
                    投资组合: {formatPercent(totalReturnPercent)}
                  </Badge>
                  <Badge variant="outline" className="bg-blue-50 text-blue-700">
                    沪深300: +12.45%
                  </Badge>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* 月度收益表 */}
      <Card>
        <CardHeader>
          <CardTitle>月度收益</CardTitle>
          <CardDescription>按月份统计的收益表现</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b">
                  <th className="text-left py-2">月份</th>
                  <th className="text-right py-2">收益</th>
                  <th className="text-right py-2">收益率</th>
                  <th className="text-right py-2">累计收益</th>
                </tr>
              </thead>
              <tbody>
                <tr className="border-b">
                  <td className="py-2">2024年1月</td>
                  <td className="text-right py-2 text-green-600">+¥2,500</td>
                  <td className="text-right py-2 text-green-600">+5.00%</td>
                  <td className="text-right py-2">+5.00%</td>
                </tr>
                <tr className="border-b">
                  <td className="py-2">2023年12月</td>
                  <td className="text-right py-2 text-red-600">-¥1,000</td>
                  <td className="text-right py-2 text-red-600">-2.00%</td>
                  <td className="text-right py-2">+2.94%</td>
                </tr>
                <tr className="border-b">
                  <td className="py-2">2023年11月</td>
                  <td className="text-right py-2 text-green-600">+¥1,500</td>
                  <td className="text-right py-2 text-green-600">+3.00%</td>
                  <td className="text-right py-2">+5.00%</td>
                </tr>
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}