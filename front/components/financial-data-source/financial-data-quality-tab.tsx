import { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Progress } from '@/components/ui/progress';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { useQuery } from '@tanstack/react-query';
import { 
  TrendingUp, 
  AlertTriangle, 
  CheckCircle, 
  Clock, 
  Database, 
  PieChart,
  BarChart3,
  Activity,
  RefreshCw
} from 'lucide-react';

interface DataQualityMetrics {
  data_source_id: string;
  timestamp: string;
  completeness_score: number;
  accuracy_score: number;
  timeliness_score: number;
  consistency_score: number;
  overall_score: number;
  missing_fields: Array<{
    field: string;
    missing_count: number;
    missing_rate: number;
  }>;
  data_delays: Array<{
    product_type: string;
    average_delay_seconds: number;
    max_delay_seconds: number;
  }>;
  validation_errors: Array<{
    error_type: string;
    count: number;
    examples: string[];
  }>;
}

interface DataQualityTrend {
  timestamp: string;
  completeness_score: number;
  accuracy_score: number;
  timeliness_score: number;
  overall_score: number;
  record_count: number;
}

interface DataQualityTabProps {
  dataSourceId: string;
  projectId: string;
}

export function FinancialDataQualityTab({ dataSourceId, projectId }: DataQualityTabProps) {
  const [timeRange, setTimeRange] = useState('7d');
  const [selectedProduct, setSelectedProduct] = useState('all');

  const { data: qualityMetrics } = useQuery({
    queryKey: ['financial-ds-quality', projectId, dataSourceId],
    queryFn: async () => {
      // 模拟数据质量指标
      return {
        data_source_id: dataSourceId,
        timestamp: new Date().toISOString(),
        completeness_score: 95.2,
        accuracy_score: 98.7,
        timeliness_score: 92.1,
        consistency_score: 99.3,
        overall_score: 96.3,
        missing_fields: [
          { field: 'volume', missing_count: 15, missing_rate: 0.8 },
          { field: 'pe_ratio', missing_count: 23, missing_rate: 1.2 },
          { field: 'dividend_yield', missing_count: 45, missing_rate: 2.3 }
        ],
        data_delays: [
          { product_type: 'stock', average_delay_seconds: 15, max_delay_seconds: 45 },
          { product_type: 'fund', average_delay_seconds: 25, max_delay_seconds: 60 },
          { product_type: 'futures', average_delay_seconds: 35, max_delay_seconds: 90 }
        ],
        validation_errors: [
          { error_type: '数据格式错误', count: 12, examples: ['无效的价格格式', '日期格式异常'] },
          { error_type: '数值范围异常', count: 8, examples: ['价格为负数', '成交量过大'] },
          { error_type: '缺失关键字段', count: 5, examples: ['缺少股票代码', '缺少交易时间'] }
        ]
      } as DataQualityMetrics;
    },
    refetchInterval: 60000, // 1分钟轮询
  });

  const { data: qualityTrend } = useQuery({
    queryKey: ['financial-ds-quality-trend', projectId, dataSourceId, timeRange],
    queryFn: async () => {
      // 模拟质量趋势数据
      const now = new Date();
      return Array.from({ length: 7 }, (_, i) => ({
        timestamp: new Date(now.getTime() - (6 - i) * 24 * 60 * 60 * 1000).toISOString(),
        completeness_score: 94 + Math.random() * 4,
        accuracy_score: 97 + Math.random() * 3,
        timeliness_score: 90 + Math.random() * 6,
        overall_score: 94 + Math.random() * 4,
        record_count: 1800 + Math.floor(Math.random() * 400)
      })) as DataQualityTrend[];
    },
  });

  const getScoreColor = (score: number) => {
    if (score >= 95) return 'text-green-600 bg-green-100';
    if (score >= 85) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  const getScoreIcon = (score: number) => {
    if (score >= 95) return <CheckCircle className="w-5 h-5" />;
    if (score >= 85) return <AlertTriangle className="w-5 h-5" />;
    return <AlertTriangle className="w-5 h-5" />;
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('zh-CN', {
      month: 'short',
      day: 'numeric'
    });
  };

  const QualityScoreCard = ({ title, score, description }: { title: string; score: number; description: string }) => (
    <Card>
      <CardContent className="p-6">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h3 className="text-lg font-semibold">{title}</h3>
            <p className="text-sm text-muted-foreground">{description}</p>
          </div>
          <Badge className={`${getScoreColor(score)} px-3 py-1`}>
            {getScoreIcon(score)}
            <span className="ml-1">{score.toFixed(1)}%</span>
          </Badge>
        </div>
        <Progress value={score} className="h-2" />
      </CardContent>
    </Card>
  );

  const DataDelayChart = () => {
    if (!qualityMetrics?.data_delays) return null;

    const maxDelay = Math.max(...qualityMetrics.data_delays.map(d => d.max_delay_seconds));

    return (
      <Card>
        <CardHeader>
          <CardTitle>数据延迟监控</CardTitle>
          <CardDescription>各类金融数据的实时性表现</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {qualityMetrics.data_delays.map((delay, index) => {
              const percentage = (delay.average_delay_seconds / maxDelay) * 100;
              return (
                <div key={index} className="space-y-2">
                  <div className="flex justify-between items-center">
                    <span className="text-sm font-medium">
                      {delay.product_type === 'stock' && '股票数据'}
                      {delay.product_type === 'fund' && '基金数据'}
                      {delay.product_type === 'futures' && '期货数据'}
                    </span>
                    <span className="text-sm text-muted-foreground">
                      {delay.average_delay_seconds}s (最大: {delay.max_delay_seconds}s)
                    </span>
                  </div>
                  <div className="relative">
                    <Progress value={percentage} className="h-2" />
                    <div className="absolute inset-0 flex items-center justify-end pr-2">
                      <Clock className="w-3 h-3 text-muted-foreground" />
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </CardContent>
      </Card>
    );
  };

  const MissingFieldsTable = () => {
    if (!qualityMetrics?.missing_fields?.length) return null;

    return (
      <Card>
        <CardHeader>
          <CardTitle>缺失字段统计</CardTitle>
          <CardDescription>数据完整性分析和缺失字段详情</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b">
                  <th className="text-left py-2">字段名称</th>
                  <th className="text-left py-2">缺失数量</th>
                  <th className="text-left py-2">缺失率</th>
                  <th className="text-left py-2">状态</th>
                </tr>
              </thead>
              <tbody>
                {qualityMetrics.missing_fields.map((field, index) => (
                  <tr key={index} className="border-b">
                    <td className="py-2 font-medium">{field.field}</td>
                    <td className="py-2">{field.missing_count.toLocaleString()}</td>
                    <td className="py-2">{field.missing_rate.toFixed(2)}%</td>
                    <td className="py-2">
                      <Badge 
                        variant={field.missing_rate < 1 ? "secondary" : "destructive"}
                        className="text-xs"
                      >
                        {field.missing_rate < 1 ? '良好' : 
                         field.missing_rate < 5 ? '注意' : '严重'}
                      </Badge>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>
    );
  };

  const ValidationErrorsCard = () => {
    if (!qualityMetrics?.validation_errors?.length) return null;

    return (
      <Card>
        <CardHeader>
          <CardTitle>验证错误分析</CardTitle>
          <CardDescription>数据验证过程中发现的错误类型和分布</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {qualityMetrics.validation_errors.map((error, index) => (
              <Card key={index} variant="outline">
                <CardContent className="p-4">
                  <div className="flex items-center justify-between mb-2">
                    <span className="font-medium text-sm">{error.error_type}</span>
                    <Badge variant="destructive">{error.count}</Badge>
                  </div>
                  <div className="text-xs text-muted-foreground">
                    {error.examples.slice(0, 2).join('、')}
                    {error.examples.length > 2 && '...'}
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  };

  const QualityTrendChart = () => {
    if (!qualityTrend) return null;

    return (
      <Card>
        <CardHeader>
          <CardTitle>质量趋势</CardTitle>
          <CardDescription>过去7天的数据质量变化趋势</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="flex items-center space-x-2 mb-4">
              <Button
                variant={timeRange === '7d' ? 'default' : 'outline'}
                size="sm"
                onClick={() => setTimeRange('7d')}
              >
                7天
              </Button>
              <Button
                variant={timeRange === '30d' ? 'default' : 'outline'}
                size="sm"
                onClick={() => setTimeRange('30d')}
              >
                30天
              </Button>
            </div>
            
            <div className="grid grid-cols-4 gap-4 text-center">
              {qualityTrend.map((day, index) => (
                <div key={index} className="space-y-2">
                  <div className="text-sm text-muted-foreground">{formatDate(day.timestamp)}</div>
                  <div className="text-2xl font-bold"
                    style={{ color: day.overall_score >= 95 ? '#16a34a' : 
                             day.overall_score >= 85 ? '#ca8a04' : '#dc2626' }}
                  >
                    {day.overall_score.toFixed(0)}
                  </div>
                  <div className="text-xs text-muted-foreground">{day.record_count}条记录</div>
                </div>
              ))}
            </div>
          </div>
        </CardContent>
      </Card>
    );
  };

  return (
    <div className="space-y-6">
      {/* 质量总览 */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <QualityScoreCard 
          title="数据完整性" 
          score={qualityMetrics?.completeness_score || 0} 
          description="数据字段的完整程度"
        />
        <QualityScoreCard 
          title="数据准确性" 
          score={qualityMetrics?.accuracy_score || 0} 
          description="数据值的准确程度"
        />
        <QualityScoreCard 
          title="数据及时性" 
          score={qualityMetrics?.timeliness_score || 0} 
          description="数据更新的及时程度"
        />
        <QualityScoreCard 
          title="数据一致性" 
          score={qualityMetrics?.consistency_score || 0} 
          description="数据格式的一致性"
        />
      </div>

      {/* 综合质量评分 */}
      <Card>
        <CardHeader className="flex flex-row items-center justify-between">
          <div>
            <CardTitle className="text-2xl">综合质量评分</CardTitle>
            <CardDescription>基于完整性、准确性、及时性和一致性的综合评估</CardDescription>
          </div>
          <div className="text-right">
            <div className={`text-4xl font-bold ${getScoreColor(qualityMetrics?.overall_score || 0).split(' ')[0]}`}>
              {qualityMetrics?.overall_score || 0}%
            </div>
            <div className="text-sm text-muted-foreground">
              更新时间: {qualityMetrics ? formatDate(qualityMetrics.timestamp) : '-'}
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <div className="flex items-center space-x-4">
            <Activity className="w-5 h-5 text-blue-500" />
            <Progress value={qualityMetrics?.overall_score || 0} className="flex-1 h-3" />
            <Button 
              variant="outline" 
              size="sm"
              onClick={() => console.log('Refresh quality metrics')}
              className="flex items-center space-x-2"
            >
              <RefreshCw className="w-4 h-4" />
              <span>刷新</span>
            </Button>
          </div>
        </CardContent>
      </Card>

      <Tabs defaultValue="overview" className="space-y-6">
        <TabsList>
          <TabsTrigger value="overview">概览</TabsTrigger>
          <TabsTrigger value="details">详细信息</TabsTrigger>
          <TabsTrigger value="trends">趋势分析</TabsTrigger>
        </TabsList>

        <TabsContent value="overview" className="space-y-6">
          <DataDelayChart />
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <MissingFieldsTable />
            <ValidationErrorsCard />
          </div>
        </TabsContent>

        <TabsContent value="details" className="space-y-6">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <MissingFieldsTable />
            <ValidationErrorsCard />
          </div>
        </TabsContent>

        <TabsContent value="trends" className="space-y-6">
          <QualityTrendChart />
        </TabsContent>
      </Tabs>
    </div>
  );
}