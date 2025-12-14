import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';

interface Portfolio {
  id: string;
  name: string;
  description: string;
  total_value: number;
  total_pnl: number;
  total_pnl_percent: number;
  status: 'active' | 'paused';
  created_at: string;
  updated_at: string;
}

interface OverviewTabProps {
  portfolio: Portfolio;
  projectId: string;
}

// 模拟持仓数据
const mockHoldings = [
  { symbol: 'AAPL', name: '苹果', value: 15000, weight: 30 },
  { symbol: 'MSFT', name: '微软', value: 12000, weight: 24 },
  { symbol: 'GOOGL', name: '谷歌', value: 10000, weight: 20 },
  { symbol: 'TSLA', name: '特斯拉', value: 8000, weight: 16 },
  { symbol: 'AMZN', name: '亚马逊', value: 5000, weight: 10 },
];

export function OverviewTab({ portfolio, projectId }: OverviewTabProps) {
  return (
    <div className="space-y-6">
      {/* 资产分布 */}
      <Card>
        <CardHeader>
          <CardTitle>资产分布</CardTitle>
          <CardDescription>当前持仓的资产类别分布</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {mockHoldings.map((holding) => (
              <div key={holding.symbol} className="flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <div className="w-3 h-3 rounded-full bg-primary"></div>
                  <div>
                    <p className="font-medium">{holding.name}</p>
                    <p className="text-sm text-muted-foreground">{holding.symbol}</p>
                  </div>
                </div>
                <div className="text-right">
                  <p className="font-medium">¥{holding.value.toLocaleString()}</p>
                  <p className="text-sm text-muted-foreground">{holding.weight}%</p>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* 最近活动 */}
      <Card>
        <CardHeader>
          <CardTitle>最近活动</CardTitle>
          <CardDescription>最近的交易和更新</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            <div className="flex items-center justify-between p-3 border rounded-lg">
              <div>
                <p className="font-medium">买入 AAPL</p>
                <p className="text-sm text-muted-foreground">2024-01-15 14:30</p>
              </div>
              <Badge variant="outline">+100 股</Badge>
            </div>
            <div className="flex items-center justify-between p-3 border rounded-lg">
              <div>
                <p className="font-medium">卖出 TSLA</p>
                <p className="text-sm text-muted-foreground">2024-01-14 10:15</p>
              </div>
              <Badge variant="outline" className="bg-red-50 text-red-700">-50 股</Badge>
            </div>
            <div className="flex items-center justify-between p-3 border rounded-lg">
              <div>
                <p className="font-medium">配置更新</p>
                <p className="text-sm text-muted-foreground">2024-01-13 09:00</p>
              </div>
              <Badge variant="outline" className="bg-blue-50 text-blue-700">已更新</Badge>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* 风险指标 */}
      <Card>
        <CardHeader>
          <CardTitle>风险指标</CardTitle>
          <CardDescription>投资组合风险状况</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <div className="flex justify-between mb-2">
                <span className="text-sm font-medium">波动率</span>
                <span className="text-sm text-muted-foreground">12.5%</span>
              </div>
              <Progress value={25} className="h-2" />
            </div>
            <div>
              <div className="flex justify-between mb-2">
                <span className="text-sm font-medium">夏普比率</span>
                <span className="text-sm text-muted-foreground">1.25</span>
              </div>
              <Progress value={62} className="h-2" />
            </div>
            <div>
              <div className="flex justify-between mb-2">
                <span className="text-sm font-medium">最大回撤</span>
                <span className="text-sm text-muted-foreground">-8.2%</span>
              </div>
              <Progress value={41} className="h-2" />
            </div>
            <div>
              <div className="flex justify-between mb-2">
                <span className="text-sm font-medium">Beta系数</span>
                <span className="text-sm text-muted-foreground">0.95</span>
              </div>
              <Progress value={48} className="h-2" />
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}