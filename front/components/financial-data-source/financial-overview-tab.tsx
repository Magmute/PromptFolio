import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Progress } from '@/components/ui/progress';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { useQuery } from '@tanstack/react-query';
import { 
  TrendingUp, 
  Clock, 
  AlertTriangle, 
  Shield, 
  Zap, 
  RefreshCw, 
  Settings,
  Activity,
  Database,
  CheckCircle,
  XCircle
} from 'lucide-react';

interface FinancialDataSource {
  id: string;
  name: string;
  description: string;
  type: 'financial_api';
  provider: 'tushare' | 'akshare' | 'eastmoney' | 'sina' | 'yahoo' | 'alpha_vantage' | 'custom';
  base_url: string;
  api_key?: string;
  api_key_expires_at?: string;
  supported_products: Array<'stock' | 'fund' | 'futures' | 'options' | 'forex' | 'crypto'>;
  rate_limits: {
    requests_per_minute: number;
    requests_per_day: number;
    concurrent_requests: number;
  };
  status: 'active' | 'inactive' | 'expired' | 'error';
  last_health_check: string;
  created_at: string;
  updated_at: string;
  daily_usage?: {
    calls_today: number;
    calls_this_month: number;
    average_response_time: number;
    success_rate: number;
  };
}

interface DataSourceHealth {
  status: 'healthy' | 'degraded' | 'unhealthy' | 'unknown';
  response_time: number;
  last_check: string;
  error_rate: number;
  availability: number;
}

interface RateLimitStatus {
  used_today: number;
  limit_per_day: number;
  used_this_minute: number;
  limit_per_minute: number;
  reset_time: string;
}

interface DataLatency {
  stock_data: number;
  fund_data: number;
  futures_data: number;
  average_delay: number;
}

interface OverviewTabProps {
  dataSource: FinancialDataSource;
  projectId: string;
}

export function FinancialOverviewTab({ dataSource, projectId }: OverviewTabProps) {
  const { data: health } = useQuery({
    queryKey: ['financial-ds-health', projectId, dataSource.id],
    queryFn: async () => {
      // 模拟健康检查数据
      return {
        status: 'healthy',
        response_time: 245,
        last_check: '2024-01-15T14:30:00Z',
        error_rate: 0.8,
        availability: 99.2
      } as DataSourceHealth;
    },
    refetchInterval: 30000, // 30秒轮询
  });

  const { data: rateLimit } = useQuery({
    queryKey: ['financial-ds-rate-limit', projectId, dataSource.id],
    queryFn: async () => {
      return {
        used_today: dataSource.daily_usage?.calls_today || 0,
        limit_per_day: dataSource.rate_limits.requests_per_day,
        used_this_minute: 25,
        limit_per_minute: dataSource.rate_limits.requests_per_minute,
        reset_time: '2024-01-16T00:00:00Z'
      } as RateLimitStatus;
    },
  });

  const { data: latency } = useQuery({
    queryKey: ['financial-ds-latency', projectId, dataSource.id],
    queryFn: async () => {
      return {
        stock_data: 15,
        fund_data: 20,
        futures_data: 25,
        average_delay: 20
      } as DataLatency;
    },
  });

  const { data: recentErrors } = useQuery({
    queryKey: ['financial-ds-recent-errors', projectId, dataSource.id],
    queryFn: async () => {
      return [
        { time: '14:25', error: 'API限流', count: 3 },
        { time: '13:45', error: '连接超时', count: 1 },
        { time: '12:30', error: '数据格式错误', count: 2 }
      ];
    },
  });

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

  const getHealthColor = (status: string) => {
    switch (status) {
      case 'healthy': return 'text-green-600';
      case 'degraded': return 'text-yellow-600';
      case 'unhealthy': return 'text-red-600';
      default: return 'text-gray-600';
    }
  };

  const getHealthIcon = (status: string) => {
    switch (status) {
      case 'healthy': return <CheckCircle className="w-5 h-5 text-green-600" />;
      case 'degraded': return <AlertTriangle className="w-5 h-5 text-yellow-600" />;
      case 'unhealthy': return <XCircle className="w-5 h-5 text-red-600" />;
      default: return <Activity className="w-5 h-5 text-gray-600" />;
    }
  };

  const getProviderName = (provider: string) => {
    const names = {
      tushare: 'Tushare Pro',
      akshare: 'AkShare',
      eastmoney: '东方财富',
      sina: '新浪财经',
      yahoo: 'Yahoo Finance',
      alpha_vantage: 'Alpha Vantage',
      custom: '自定义API'
    };
    return names[provider as keyof typeof names] || provider;
  };

  const dailyUsagePercentage = rateLimit 
    ? (rateLimit.used_today / rateLimit.limit_per_day) * 100 
    : 0;

  const minuteUsagePercentage = rateLimit 
    ? (rateLimit.used_this_minute / rateLimit.limit_per_minute) * 100 
    : 0;

  return (
    <div className="space-y-6">
      {/* 警报信息 */}
      {dataSource.api_key_expires_at && new Date(dataSource.api_key_expires_at) < new Date() && (
        <Alert variant="destructive">
          <AlertDescription className="flex items-center space-x-2">
            <AlertTriangle className="w-4 h-4" />
            <span>API密钥已过期，请立即更新以确保数据获取正常</span>
          </AlertDescription>
        </Alert>
      )}

      {dailyUsagePercentage > 80 && (
        <Alert>
          <AlertDescription className="flex items-center space-x-2">
            <TrendingUp className="w-4 h-4" />
            <span>今日API调用量已超过80%，请注意用量限制</span>
          </AlertDescription>
        </Alert>
      )}

      {/* 数据源健康状态 */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Activity className="w-5 h-5" />
            <span>数据源健康状态</span>
          </CardTitle>
          <CardDescription>实时监控数据源的可用性和性能</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            <div className="flex items-center space-x-3">
              {getHealthIcon(health?.status || 'unknown')}
              <div>
                <div className={`font-semibold ${getHealthColor(health?.status || 'unknown')}`}>
                  {health?.status === 'healthy' && '健康'}
                  {health?.status === 'degraded' && '轻微异常'}
                  {health?.status === 'unhealthy' && '异常'}
                  {!health && '检查中...'}
                </div>
                <div className="text-sm text-muted-foreground">整体状态</div>
              </div>
            </div>

            <div>
              <div className="font-semibold">{health?.response_time || '-'}ms</div>
              <div className="text-sm text-muted-foreground">响应时间</div>
            </div>

            <div>
              <div className="font-semibold text-green-600">{health?.availability || 0}%</div>
              <div className="text-sm text-muted-foreground">可用性</div>
            </div>

            <div>
              <div className="font-semibold text-red-600">{health?.error_rate || 0}%</div>
              <div className="text-sm text-muted-foreground">错误率</div>
            </div>
          </div>
          <div className="text-sm text-muted-foreground mt-4">
            最后检查: {formatDate(health?.last_check || dataSource.last_health_check)}
          </div>
        </CardContent>
      </Card>

      {/* API用量监控 */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>每日用量</CardTitle>
            <CardDescription>今日API调用情况</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div>
                <div className="flex justify-between text-sm mb-1">
                  <span>已用: {rateLimit?.used_today || 0} / {rateLimit?.limit_per_day || 0}</span>
                  <span>{dailyUsagePercentage.toFixed(1)}%</span>
                </div>
                <Progress value={dailyUsagePercentage} className="h-2" />
              </div>
              <div className="text-sm text-muted-foreground">
                重置时间: {formatDate(rateLimit?.reset_time || '')}
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>每分钟用量</CardTitle>
            <CardDescription>当前分钟调用情况</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div>
                <div className="flex justify-between text-sm mb-1">
                  <span>已用: {rateLimit?.used_this_minute || 0} / {rateLimit?.limit_per_minute || 0}</span>
                  <span>{minuteUsagePercentage.toFixed(1)}%</span>
                </div>
                <Progress value={minuteUsagePercentage} className="h-2" />
              </div>
              <div className="text-sm text-muted-foreground">
                每分钟限制: {rateLimit?.limit_per_minute || 0} 次
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* 数据延迟监控 */}
      <Card>
        <CardHeader>
          <CardTitle>数据延迟监控</CardTitle>
          <CardDescription>各类金融数据的实时性</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {latency && Object.entries(latency).map(([key, value]) => {
              if (key === 'average_delay') return null;
              return (
                <div key={key} className="text-center p-4 border rounded-lg">
                  <div className="text-lg font-semibold mb-1">{value}秒</div>
                  <div className="text-sm text-muted-foreground">{key === 'stock_data' && '股票数据'}
                    {key === 'fund_data' && '基金数据'}
                    {key === 'futures_data' && '期货数据'}</div>
                </div>
              );
            })}
          </div>
          <div className="text-center mt-4">
            <div className="text-2xl font-bold text-blue-600">{latency?.average_delay || 0}秒</div>
            <div className="text-sm text-muted-foreground">平均延迟</div>
          </div>
        </CardContent>
      </Card>

      {/* 快速操作 */}
      <Card>
        <CardHeader>
          <CardTitle>快速操作</CardTitle>
          <CardDescription>常用管理功能的快捷入口</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('Test connection')}
            >
              <RefreshCw className="w-4 h-4" />
              <span>测试连接</span>
            </Button>
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('Health check')}
            >
              <Activity className="w-4 h-4" />
              <span>健康检查</span>
            </Button>
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('View logs')}
            >
              <Database className="w-4 h-4" />
              <span>查看日志</span>
            </Button>
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('Edit config')}
            >
              <Settings className="w-4 h-4" />
              <span>编辑配置</span>
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* 最近错误 */}
      {recentErrors && recentErrors.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>最近异常</CardTitle>
            <CardDescription>最近24小时内的异常记录</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-2">
              {recentErrors.map((error, index) => (
                <div key={index} className="flex items-center justify-between p-3 border rounded-lg"
                >
                  <div className="flex items-center space-x-2"
                  >
                    <AlertTriangle className="w-4 h-4 text-orange-500" />
                    <div>
                      <div className="font-medium">{error.error}</div>
                      <div className="text-sm text-muted-foreground">{error.time}</div>
                    </div>
                  </div>
                  <Badge variant="destructive">{error.count}次</Badge>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
}