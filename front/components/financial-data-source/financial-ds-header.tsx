import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ArrowLeft, TrendingUp, Clock, Zap, Shield, AlertTriangle } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { useRouter } from 'next/navigation';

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

interface FinancialDataSourceHeaderProps {
  dataSource: FinancialDataSource;
  projectId: string;
}

export function FinancialDataSourceHeader({ dataSource, projectId }: FinancialDataSourceHeaderProps) {
  const router = useRouter();

  const getProviderIcon = (provider: string) => {
    const icons = {
      tushare: '🐼',
      akshare: '📊',
      eastmoney: '🏦',
      sina: '📈',
      yahoo: '🌐',
      alpha_vantage: '🔍',
      custom: '⚙️'
    };
    return icons[provider as keyof typeof icons] || '📊';
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'active':
        return <TrendingUp className="w-4 h-4 text-green-500" />;
      case 'inactive':
        return <Zap className="w-4 h-4 text-gray-500" />;
      case 'expired':
        return <Shield className="w-4 h-4 text-orange-500" />;
      case 'error':
        return <AlertTriangle className="w-4 h-4 text-red-500" />;
      default:
        return <TrendingUp className="w-4 h-4 text-gray-500" />;
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'active': return 'bg-green-100 text-green-800';
      case 'inactive': return 'bg-gray-100 text-gray-800';
      case 'expired': return 'bg-orange-100 text-orange-800';
      case 'error': return 'bg-red-100 text-red-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const getProviderName = (provider: string) => {
    const names = {
      tushare: 'Tushare Pro',
      akshare: 'AkShare',
      eastmoney: 'East Money',
      sina: 'Sina Finance',
      yahoo: 'Yahoo Finance',
      alpha_vantage: 'Alpha Vantage',
      custom: 'Custom API'
    };
    return names[provider as keyof typeof names] || provider;
  };

  const getProductIcon = (product: string) => {
    const icons = {
      stock: '📈',
      fund: '💰',
      futures: '📊',
      options: '⚖️',
      forex: '💱',
      crypto: '₿'
    };
    return icons[product as keyof typeof icons] || '📊';
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const checkApiKeyExpiration = () => {
    if (!dataSource.api_key_expires_at) return false;
    const expiresAt = new Date(dataSource.api_key_expires_at);
    const today = new Date();
    const daysUntilExpiry = Math.ceil((expiresAt.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
    return daysUntilExpiry <= 7;
  };

  const getApiKeyStatus = () => {
    if (!dataSource.api_key) return 'Not Configured';
    if (checkApiKeyExpiration()) return 'Expiring Soon';
    return 'Valid';
  };

  return (
    <div className="space-y-6 mb-8">
      {/* 返回按钮和标题 */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => router.push(`/projects/${projectId}/financial-data-sources`)}
            className="flex items-center space-x-2"
          >
            <ArrowLeft className="w-4 h-4" />
            <span>Back to List</span>
          </Button>
          <div>
            <div className="flex items-center space-x-3">
              <span className="text-3xl">{getProviderIcon(dataSource.provider)}</span>
              <h1 className="text-3xl font-bold">{dataSource.name}</h1>
            </div>
            <p className="text-muted-foreground mt-1">{dataSource.description}</p>
            <div className="flex items-center space-x-4 mt-2">
              <span className="text-sm text-muted-foreground">Provider: {getProviderName(dataSource.provider)}</span>
              <span className="text-sm text-muted-foreground">Base URL: {dataSource.base_url}</span>
            </div>
          </div>
        </div>
        <div className="flex items-center space-x-4">
          <div className="flex items-center space-x-2">
            {getStatusIcon(dataSource.status)}
            <Badge className={getStatusColor(dataSource.status)}>
              {dataSource.status === 'active' && 'Running Normal'}
              {dataSource.status === 'inactive' && 'Disabled'}
              {dataSource.status === 'expired' && 'Key Expired'}
              {dataSource.status === 'error' && 'Connection Error'}
            </Badge>
          </div>
          <Badge variant="outline">
            API Key: {getApiKeyStatus()}
          </Badge>
        </div>
      </div>

      {/* 支持的产品类型 */}
      <div className="flex items-center space-x-2">
        <span className="text-sm text-muted-foreground">Supported Products:</span>
        {dataSource.supported_products.map(product => (
          <Badge key={product} variant="secondary" className="flex items-center space-x-1">
            <span>{getProductIcon(product)}</span>
            <span className="capitalize">{product === 'crypto' ? 'Cryptocurrency' : 
              product === 'forex' ? 'Forex' : 
              product === 'futures' ? 'Futures' : 
              product === 'options' ? 'Options' : 
              product === 'fund' ? 'Fund' : 'Stock'}</span>
          </Badge>
        ))}
      </div>

      {/* 关键指标卡片 */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-1">Today's Calls</div>
                <div className="text-2xl font-bold">{dataSource.daily_usage?.calls_today || 0}</div>
                <div className="text-xs text-muted-foreground">times</div>
              </div>
              <TrendingUp className="w-5 h-5 text-blue-500" />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-1">Monthly Calls</div>
                <div className="text-2xl font-bold">{dataSource.daily_usage?.calls_this_month || 0}</div>
                <div className="text-xs text-muted-foreground">times</div>
              </div>
              <Clock className="w-5 h-5 text-green-500" />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-1">Avg Response</div>
                <div className="text-2xl font-bold">{dataSource.daily_usage?.average_response_time || 0}ms</div>
                <div className="text-xs text-muted-foreground">response time</div>
              </div>
              <Zap className="w-5 h-5 text-purple-500" />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-1">Success Rate</div>
                <div className="text-2xl font-bold text-green-600">{dataSource.daily_usage?.success_rate || 0}%</div>
                <div className="text-xs text-muted-foreground">success rate</div>
              </div>
              <Shield className="w-5 h-5 text-green-500" />
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}