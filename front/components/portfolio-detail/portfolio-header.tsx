import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ArrowLeft, TrendingUp, TrendingDown } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { useRouter } from 'next/navigation';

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

interface PortfolioHeaderProps {
  portfolio: Portfolio;
  projectId: string;
}

export function PortfolioHeader({ portfolio, projectId }: PortfolioHeaderProps) {
  const router = useRouter();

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

  return (
    <div className="space-y-6">
      {/* 返回按钮和标题 */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => router.push(`/projects/${projectId}/portfolio`)}
            className="flex items-center space-x-2"
          >
            <ArrowLeft className="w-4 h-4" />
            <span>返回列表</span>
          </Button>
          <div>
            <h1 className="text-3xl font-bold">{portfolio.name}</h1>
            <p className="text-muted-foreground">{portfolio.description}</p>
          </div>
        </div>
        <Badge variant={portfolio.status === 'active' ? 'default' : 'secondary'}>
          {portfolio.status === 'active' ? '活跃' : '暂停'}
        </Badge>
      </div>

      {/* 关键指标卡片 */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">总资产价值</div>
            <div className="text-2xl font-bold">
              {formatCurrency(portfolio.total_value)}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">总盈亏</div>
            <div className={`text-2xl font-bold flex items-center space-x-1 ${
              Number(portfolio.total_pnl) >= 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {Number(portfolio.total_pnl) >= 0 ? (
                <TrendingUp className="w-5 h-5" />
              ) : (
                <TrendingDown className="w-5 h-5" />
              )}
              <span>{formatCurrency(Number(portfolio.total_pnl))}</span>
            </div>
            <div className={`text-sm ${
              Number(portfolio.total_pnl) >= 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {formatPercent(Number(portfolio.total_pnl_percent))}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">创建时间</div>
            <div className="text-lg font-semibold">
              {new Date(portfolio.created_at || '').toLocaleDateString('zh-CN')}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="text-sm font-medium text-muted-foreground mb-2">更新时间</div>
            <div className="text-lg font-semibold">
              {new Date(portfolio.updated_at || '').toLocaleDateString('zh-CN')}
            </div>
            <div className="text-sm text-muted-foreground">
              {new Date(portfolio.updated_at || '').toLocaleTimeString('zh-CN', {
                hour: '2-digit',
                minute: '2-digit'
              })}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}