import { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { useQuery } from '@tanstack/react-query';
import { 
  TrendingUp, 
  TrendingDown, 
  Clock, 
  Filter, 
  Download, 
  RefreshCw,
  AlertCircle,
  CheckCircle,
  ExternalLink
} from 'lucide-react';
import { format } from 'date-fns';
import { enUS } from 'date-fns/locale';

interface ApiCallRecord {
  id: string;
  data_source_id: string;
  endpoint: string;
  method: 'GET' | 'POST';
  request_params: Record<string, any>;
  status_code: number;
  response_time: number;
  response_size: number;
  success: boolean;
  error_message?: string;
  retry_count: number;
  timestamp: string;
  data_quality_score?: number;
  records_count?: number;
}

interface ApiCallStats {
  total_calls: number;
  successful_calls: number;
  failed_calls: number;
  average_response_time: number;
  total_data_size: number;
  success_rate: number;
  calls_by_hour: Array<{
    hour: string;
    calls: number;
  }>;
  error_types: Array<{
    error_type: string;
    count: number;
    percentage: number;
  }>;
}

interface FinancialApiHistoryTabProps {
  dataSourceId: string;
  projectId: string;
}

export function FinancialApiHistoryTab({ dataSourceId, projectId }: FinancialApiHistoryTabProps) {
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(20);
  const [statusFilter, setStatusFilter] = useState('all');
  const [timeRange, setTimeRange] = useState('24h');
  const [searchEndpoint, setSearchEndpoint] = useState('');

  const { data: apiHistory } = useQuery({
    queryKey: ['financial-ds-api-history', projectId, dataSourceId, page, pageSize, statusFilter, timeRange],
    queryFn: async () => {
      // Simulate API call history data
      const now = new Date();
      return Array.from({ length: 50 }, (_, i) => ({
        id: `call_${i + 1}`,
        data_source_id: dataSourceId,
        endpoint: i % 3 === 0 ? '/api/stock/list' : i % 3 === 1 ? '/api/fund/info' : '/api/futures/quote',
        method: i % 2 === 0 ? 'GET' : 'POST' as 'GET' | 'POST',
        request_params: { symbol: `60000${i % 1000}`, date: '2024-01-15' },
        status_code: Math.random() > 0.1 ? 200 : [400, 401, 429, 500][Math.floor(Math.random() * 4)],
        response_time: Math.floor(Math.random() * 2000) + 100,
        response_size: Math.floor(Math.random() * 10000) + 1000,
        success: Math.random() > 0.1,
        error_message: Math.random() > 0.1 ? undefined : 'API rate limiting or data format error',
        retry_count: Math.floor(Math.random() * 3),
        timestamp: new Date(now.getTime() - i * 5 * 60 * 1000).toISOString(),
        data_quality_score: Math.floor(Math.random() * 10) + 90,
        records_count: Math.floor(Math.random() * 100) + 10
      })) as ApiCallRecord[];
    },
  });

  const { data: apiStats } = useQuery({
    queryKey: ['financial-ds-api-stats', projectId, dataSourceId, timeRange],
    queryFn: async () => {
      return {
        total_calls: 2847,
        successful_calls: 2692,
        failed_calls: 155,
        average_response_time: 245,
        total_data_size: 156.7 * 1024 * 1024, // 156.7MB
        success_rate: 94.5,
        calls_by_hour: [
          { hour: '00:00', calls: 45 },
          { hour: '04:00', calls: 23 },
          { hour: '08:00', calls: 189 },
          { hour: '12:00', calls: 267 },
          { hour: '16:00', calls: 312 },
          { hour: '20:00', calls: 234 }
        ],
        error_types: [
          { error_type: 'API Rate Limiting', count: 89, percentage: 57.4 },
          { error_type: 'Network Timeout', count: 34, percentage: 21.9 },
          { error_type: 'Authentication Failed', count: 15, percentage: 9.7 },
          { error_type: 'Data Format Error', count: 17, percentage: 11.0 }
        ]
      } as ApiCallStats;
    },
  });

  const filteredHistory = apiHistory?.filter(record => {
    const matchesStatus = statusFilter === 'all' || 
      (statusFilter === 'success' && record.success) || 
      (statusFilter === 'failed' && !record.success);
    
    const matchesEndpoint = !searchEndpoint || 
      record.endpoint.toLowerCase().includes(searchEndpoint.toLowerCase());
    
    return matchesStatus && matchesEndpoint;
  }) || [];

  const paginatedHistory = filteredHistory.slice(
    (page - 1) * pageSize,
    page * pageSize
  );

  const getStatusBadge = (success: boolean, statusCode: number) => {
    if (success && statusCode === 200) {
      return <Badge variant="default" className="bg-green-500">Success</Badge>;
    } else if (success) {
      return <Badge variant="secondary">{statusCode}</Badge>;
    } else {
      return <Badge variant="destructive">{statusCode}</Badge>;
    }
  };

  const formatSize = (bytes: number) => {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    if (bytes < 1024 * 1024 * 1024) return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
    return `${(bytes / (1024 * 1024 * 1024)).toFixed(1)} GB`;
  };

  const formatDuration = (ms: number) => {
    if (ms < 1000) return `${ms}ms`;
    return `${(ms / 1000).toFixed(1)}s`;
  };

  const handleExport = () => {
    if (!apiHistory) return;
    
    const csvContent = [
      ['Time', 'Endpoint', 'Method', 'Status Code', 'Response Time', 'Data Size', 'Success', 'Retry Count', 'Data Quality'],
      ...apiHistory.map(record => [
        format(new Date(record.timestamp), 'yyyy-MM-dd HH:mm:ss', { locale: enUS }),
        record.endpoint,
        record.method,
        record.status_code.toString(),
        formatDuration(record.response_time),
        formatSize(record.response_size),
        record.success ? 'Yes' : 'No',
        record.retry_count.toString(),
        record.data_quality_score?.toString() || '-'
      ])
    ].map(row => row.join(',')).join('\n');

    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = `api-history-${dataSourceId}-${new Date().toISOString().split('T')[0]}.csv`;
    link.click();
  };

  const StatsCard = ({ title, value, unit, trend, icon: Icon }: any) => (
    <Card>
      <CardContent className="p-6">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-sm font-medium text-muted-foreground">{title}</p>
            <p className="text-2xl font-bold mt-1">{value}{unit}</p>
          </div>
          <div className="flex items-center space-x-2">
            {trend && (
              trend > 0 ? <TrendingUp className="w-4 h-4 text-green-500" /> : <TrendingDown className="w-4 h-4 text-red-500" />
            )}
            <Icon className="w-5 h-5 text-blue-500" />
          </div>
        </div>
      </CardContent>
    </Card>
  );

  return (
    <div className="space-y-6">
      {/* Statistics Overview */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatsCard 
          title="Total Calls"
          value={apiStats?.total_calls || 0}
          unit="calls" 
          icon={Clock} 
        />
        <StatsCard 
          title="Success Rate" 
          value={apiStats?.success_rate || 0} 
          unit="%" 
          icon={CheckCircle} 
        />
        <StatsCard 
          title="Average Response Time" 
          value={apiStats?.average_response_time || 0} 
          unit="ms" 
          icon={Clock} 
        />
        <StatsCard 
          title="Total Data Volume" 
          value={formatSize(apiStats?.total_data_size || 0)} 
          unit="" 
          icon={TrendingUp} 
        />
      </div>

      {/* Error Type Distribution */}
      {apiStats?.error_types?.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Error Type Distribution</CardTitle>
            <CardDescription>Analysis of main reasons for call failures</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              {apiStats.error_types.map((error, index) => (
                <Card key={index} variant="outline">
                  <CardContent className="p-4 text-center">
                    <div className="text-2xl font-bold text-red-600">{error.count}</div>
                    <div className="text-sm text-muted-foreground">{error.error_type}</div>
                    <div className="text-xs text-muted-foreground">{error.percentage.toFixed(1)}%</div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </CardContent>
        </Card>
      )}

      {/* 调用时间分布 */}
      {apiStats?.calls_by_hour?.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>调用时间分布</CardTitle>
            <CardDescription>按小时统计的API调用频率</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-6 gap-2">
              {apiStats.calls_by_hour.map((hour, index) => (
                <div key={index} className="text-center">
                  <div className="text-xs text-muted-foreground">{hour.hour}</div>
                  <div className="text-sm font-medium">{hour.calls}</div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}

      {/* 筛选器和导出 */}
      <Card>
        <CardHeader className="flex flex-row items-center justify-between">
          <div>
            <CardTitle>调用记录</CardTitle>
            <CardDescription>详细的API调用日志记录</CardDescription>
          </div>
          <div className="flex items-center space-x-4">
            <Select value={statusFilter} onValueChange={setStatusFilter}>
              <SelectTrigger className="w-32">
                <SelectValue placeholder="状态筛选" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">全部</SelectItem>
                <SelectItem value="success">成功</SelectItem>
                <SelectItem value="failed">失败</SelectItem>
              </SelectContent>
            </Select>
            
            <Select value={timeRange} onValueChange={setTimeRange}>
              <SelectTrigger className="w-32">
                <SelectValue placeholder="时间范围" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="1h">1小时</SelectItem>
                <SelectItem value="6h">6小时</SelectItem>
                <SelectItem value="24h">24小时</SelectItem>
                <SelectItem value="7d">7天</SelectItem>
                <SelectItem value="30d">30天</SelectItem>
              </SelectContent>
            </Select>
            
            <Button variant="outline" onClick={handleExport} className="flex items-center space-x-2">
              <Download className="w-4 h-4" />
              <span>导出CSV</span>
            </Button>
          </div>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <Input
              placeholder="按端点搜索..."
              value={searchEndpoint}
              onChange={(e) => setSearchEndpoint(e.target.value)}
              className="max-w-sm"
            />

            <div className="overflow-x-auto">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>时间</TableHead>
                    <TableHead>端点</TableHead>
                    <TableHead>方法</TableHead>
                    <TableHead>状态码</TableHead>
                    <TableHead>响应时间</TableHead>
                    <TableHead>数据大小</TableHead>
                    <TableHead>数据质量</TableHead>
                    <TableHead>重试次数</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {paginatedHistory.map((record) => (
                    <TableRow key={record.id}>
                      <TableCell>
                        {format(new Date(record.timestamp), 'MM-dd HH:mm:ss', { locale: zhCN })}
                      </TableCell>
                      <TableCell className="font-mono text-sm">{record.endpoint}</TableCell>
                      <TableCell>
                        <Badge variant={record.method === 'GET' ? 'default' : 'secondary'}>
                          {record.method}
                        </Badge>
                      </TableCell>
                      <TableCell>{getStatusBadge(record.success, record.status_code)}</TableCell>
                      <TableCell>{formatDuration(record.response_time)}</TableCell>
                      <TableCell>{formatSize(record.response_size)}</TableCell>
                      <TableCell>
                        {record.data_quality_score && (
                          <Badge variant="outline">{record.data_quality_score}%</Badge>
                        )}
                      </TableCell>
                      <TableCell>{record.retry_count}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </div>

            {/* 分页 */}
            <div className="flex items-center justify-between">
              <div className="text-sm text-muted-foreground">
                显示第 {(page - 1) * pageSize + 1} 到 {Math.min(page * pageSize, filteredHistory.length)} 条，
                共 {filteredHistory.length} 条记录
              </div>
              <div className="flex items-center space-x-2">
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => setPage(Math.max(1, page - 1))}
                  disabled={page === 1}
                >
                  上一页
                </Button>
                
                <span className="text-sm">第 {page} 页</span>
                
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => setPage(Math.min(Math.ceil(filteredHistory.length / pageSize), page + 1))}
                  disabled={page >= Math.ceil(filteredHistory.length / pageSize)}
                >
                  下一页
                </Button>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}