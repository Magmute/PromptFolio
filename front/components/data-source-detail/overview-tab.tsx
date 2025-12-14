import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Globe, Clock, CheckCircle, AlertCircle, RefreshCw, Settings, Activity, Zap } from 'lucide-react';
import { useQuery } from '@tanstack/react-query';
import type { DataSourcePublic } from '@/lib/api-types';

interface OverviewTabProps {
  dataSource: DataSourcePublic;
  projectId: string;
}

export function OverviewTab({ dataSource, projectId }: OverviewTabProps) {
  const { data: apiStatistics } = useQuery({
    queryKey: ['api-stats', projectId, dataSource.id],
    queryFn: async () => {
      // Mock API statistics data
      return {
        endpoint_count: 12,
        total_calls: 45230,
        daily_calls: 1200,
        success_rate: 99.2,
        average_response_time: 285,
        last_week_calls: 8400,
        failed_calls: 36,
        rate_limit_remaining: 4750,
        rate_limit_total: 5000
      };
    },
  });

  const formatDate = (dateString?: string) => {
    if (!dateString) return 'Never';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getApiStatusColor = (isActive: boolean) => {
    return isActive ? 'bg-muted text-muted-foreground' : 'bg-muted text-muted-foreground';
  };

  const getApiTypeDisplayName = (type: string) => {
    const typeMap: Record<string, string> = {
      api: 'REST API',
      rest: 'REST API',
      graphql: 'GraphQL API',
      websocket: 'WebSocket API',
      webhook: 'Webhook API'
    };
    return typeMap[type] || type.toUpperCase();
  };

  // Extract configuration data
  const baseUrl = dataSource.config?.url as string || 'Not configured';
  const authType = dataSource.config?.auth_type as string || 'none';
  const totalCalls = dataSource.config?.total_calls as number || 0;
  const endpointCount = Object.keys(dataSource.swagger_json?.paths || {}).length;

  return (
    <div className="space-y-6">
      {/* API Information Card */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Globe className="w-5 h-5" />
            API Information
          </CardTitle>
          <CardDescription>Basic information about this financial data API</CardDescription>
        </CardHeader>
        <CardContent className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="space-y-4">
            <div>
              <div className="text-sm font-medium text-muted-foreground">API Name</div>
              <div className="text-lg font-semibold">{dataSource.name}</div>
            </div>
            <div>
              <div className="text-sm font-medium text-muted-foreground">API Type</div>
              <div className="text-lg font-semibold">{getApiTypeDisplayName(dataSource.type)}</div>
            </div>
            <div>
              <div className="text-sm font-medium text-muted-foreground">Base URL</div>
              <div className="text-sm font-mono bg-muted p-2 rounded">
                {baseUrl}
              </div>
            </div>
          </div>
          <div className="space-y-4">
            <div>
              <div className="text-sm font-medium text-muted-foreground">Status</div>
              <div className="text-lg font-semibold">
                <Badge className={getApiStatusColor(dataSource.is_active)}>
                  {dataSource.is_active ? 'Active' : 'Inactive'}
                </Badge>
              </div>
            </div>
            <div>
              <div className="text-sm font-medium text-muted-foreground">Authentication</div>
              <div className="text-lg font-semibold capitalize">{authType}</div>
            </div>
            <div>
              <div className="text-sm font-medium text-muted-foreground">Last Updated</div>
              <div className="text-lg font-semibold">{formatDate(dataSource.updated_at)}</div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* API Performance Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-lg flex items-center gap-2">
              <Activity className="w-5 h-5" />
              API Usage
            </CardTitle>
            <CardDescription>Current API endpoint usage statistics</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <div className="flex justify-between items-center">
                <span className="text-sm text-muted-foreground">Endpoints</span>
                <span className="text-2xl font-bold">{endpointCount}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-muted-foreground">Total Calls</span>
                <span className="text-2xl font-bold">{totalCalls.toLocaleString()}</span>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-lg flex items-center gap-2">
              <Zap className="w-5 h-5" />
              Performance
            </CardTitle>
            <CardDescription>API response and reliability metrics</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <div className="flex justify-between items-center">
                <span className="text-sm text-muted-foreground">Success Rate</span>
                <span className="text-2xl font-bold">{apiStatistics?.success_rate || 0}%</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-muted-foreground">Avg Response</span>
                <span className="text-2xl font-bold">{apiStatistics?.average_response_time || 0}ms</span>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-lg flex items-center gap-2">
              <Clock className="w-5 h-5" />
              Rate Limits
            </CardTitle>
            <CardDescription>Current API rate limit status</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <div className="flex justify-between items-center">
                <span className="text-sm text-muted-foreground">Remaining</span>
                <span className="text-2xl font-bold">{apiStatistics?.rate_limit_remaining || 0}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-muted-foreground">Limit</span>
                <span className="text-2xl font-bold">{apiStatistics?.rate_limit_total || 0}</span>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Quick Actions Card */}
      <Card>
        <CardHeader>
          <CardTitle>Quick Actions</CardTitle>
          <CardDescription>Common API management tasks</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('Test API connection')}
            >
              <RefreshCw className="w-4 h-4" />
              <span>Test API</span>
            </Button>
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('Fetch data')}
            >
              <Globe className="w-4 h-4" />
              <span>Fetch Data</span>
            </Button>
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('View logs')}
            >
              <Clock className="w-4 h-4" />
              <span>View Logs</span>
            </Button>
            <Button 
              variant="outline" 
              className="flex items-center justify-center space-x-2"
              onClick={() => console.log('Edit config')}
            >
              <Settings className="w-4 h-4" />
              <span>Edit Config</span>
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* API Configuration Preview */}
      <Card>
        <CardHeader>
          <CardTitle>API Configuration Preview</CardTitle>
          <CardDescription>Current API configuration settings</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Base URL</div>
                <div className="text-lg font-mono bg-muted p-2 rounded">
                  {baseUrl}
                </div>
              </div>
              <div>
                <div className="text-sm font-medium text-muted-foreground">Authentication Type</div>
                <div className="text-lg font-mono bg-muted p-2 rounded">
                  {authType}
                </div>
              </div>
              <div>
                <div className="text-sm font-medium text-muted-foreground">Extra Headers Count</div>
                <div className="text-lg font-mono bg-muted p-2 rounded">
                  {Object.keys(dataSource.extra_headers || {}).length}
                </div>
              </div>
              <div>
                <div className="text-sm font-medium text-muted-foreground">Swagger Specification</div>
                <div className="text-lg font-mono bg-muted p-2 rounded">
                  {Object.keys(dataSource.swagger_json || {}).length > 0 ? 'Configured' : 'Not configured'}
                </div>
              </div>
            </div>
            <div className="flex items-center space-x-2 text-sm text-muted-foreground">
              <CheckCircle className="w-4 h-4 text-muted-foreground" />
              <span>Configuration is securely stored, sensitive information is masked</span>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}