import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Progress } from '@/components/ui/progress';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { useQuery } from '@tanstack/react-query';
import { Calendar, Clock, CheckCircle, XCircle, AlertTriangle, RotateCw, Database, Filter, Download } from 'lucide-react';
import { useState } from 'react';

interface SyncRecord {
  id: string;
  data_source_id: string;
  status: 'success' | 'failed' | 'running' | 'cancelled';
  started_at: string;
  completed_at?: string;
  duration_seconds?: number;
  records_processed: number;
  records_inserted: number;
  records_updated: number;
  records_failed: number;
  error_message?: string;
  sync_type: 'full' | 'incremental';
  trigger_type: 'manual' | 'scheduled' | 'webhook';
}

interface SyncStatistics {
  total_syncs: number;
  successful_syncs: number;
  failed_syncs: number;
  average_duration: number;
  total_records_processed: number;
  last_30_days_syncs: number;
  success_rate: number;
}

interface RecentActivity {
  time: string;
  syncs: number;
  records: number;
  avg_duration: number;
}

interface HistoryTabProps {
  dataSourceId: string;
  projectId: string;
}

export function HistoryTab({ dataSourceId, projectId }: HistoryTabProps) {
  const [filterStatus, setFilterStatus] = useState<string>('all');
  const [filterType, setFilterType] = useState<string>('all');

  const { data: syncHistory, isLoading: historyLoading } = useQuery({
    queryKey: ['data-source-sync-history', projectId, dataSourceId, filterStatus, filterType],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSourceId}/sync-history?status=${filterStatus}&type=${filterType}`);
      if (!response.ok) {
        throw new Error('Failed to fetch sync history');
      }
      const data = await response.json();
      return data.sort((a: SyncRecord, b: SyncRecord) => 
        new Date(b.started_at).getTime() - new Date(a.started_at).getTime()
      );
    },
  });

  const { data: statistics } = useQuery({
    queryKey: ['data-source-sync-stats', projectId, dataSourceId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSourceId}/sync-statistics`);
      if (!response.ok) {
        throw new Error('Failed to fetch sync statistics');
      }
      return response.json() as Promise<SyncStatistics>;
    },
  });

  const { data: recentActivity } = useQuery({
    queryKey: ['data-source-recent-activity', projectId, dataSourceId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSourceId}/recent-activity`);
      if (!response.ok) {
        throw new Error('Failed to fetch recent activity');
      }
      return response.json();
    },
  });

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

  const formatDuration = (seconds?: number) => {
    if (!seconds) return '-';
    if (seconds < 60) return `${seconds}s`;
    const minutes = Math.floor(seconds / 60);
    const remainingSeconds = seconds % 60;
    return `${minutes}m ${remainingSeconds}s`;
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'success':
        return <CheckCircle className="w-5 h-5" />;
      case 'failed':
        return <XCircle className="w-5 h-5" />;
      case 'running':
        return <RotateCw className="w-5 h-5 animate-spin" />;
      case 'cancelled':
        return <AlertTriangle className="w-5 h-5" />;
      default:
        return <Database className="w-5 h-5" />;
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'success':
        return 'bg-muted text-foreground';
      case 'failed':
        return 'bg-muted text-foreground';
      case 'running':
        return 'bg-muted text-foreground';
      case 'cancelled':
        return 'bg-muted text-foreground';
      default:
        return 'bg-muted text-foreground';
    }
  };

  const handleExportHistory = () => {
    if (!syncHistory) return;
    
    const csvContent = [
      ['Sync ID', 'Status', 'Start Time', 'End Time', 'Duration', 'Processed Records', 'Inserted Records', 'Updated Records', 'Failed Records', 'Sync Type', 'Trigger Type'],
      ...syncHistory.map((record: SyncRecord) => [
        record.id,
        record.status,
        formatDate(record.started_at),
        record.completed_at ? formatDate(record.completed_at) : '-',
        formatDuration(record.duration_seconds),
        record.records_processed,
        record.records_inserted,
        record.records_updated,
        record.records_failed,
        record.sync_type,
        record.trigger_type
      ])
    ].map(row => row.join(',')).join('\n');

    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);
    link.setAttribute('href', url);
    link.setAttribute('download', `datasource_${dataSourceId}_sync_history.csv`);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  if (historyLoading) {
    return (
      <div className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {[1, 2, 3, 4].map((i) => (
            <Card key={i} className="animate-pulse">
              <CardContent className="p-6">
                <div className="h-4 bg-muted rounded w-1/2 mb-2"></div>
                <div className="h-8 bg-muted rounded w-3/4"></div>
              </CardContent>
            </Card>
          ))}
        </div>
        <Card className="animate-pulse">
          <CardContent className="p-6">
            <div className="space-y-4">
              {[1, 2, 3].map((i) => (
                <div key={i} className="flex items-center space-x-4">
                  <div className="h-10 w-10 bg-muted rounded-full"></div>
                  <div className="flex-1 space-y-2">
                    <div className="h-4 bg-muted rounded w-3/4"></div>
                    <div className="h-3 bg-muted rounded w-1/2"></div>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Statistics Overview */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Total Syncs</div>
                <div className="text-2xl font-bold">{statistics?.total_syncs || 0}</div>
              </div>
              <Database className="w-5 h-5 text-muted-foreground" />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Success Rate</div>
                <div className="text-2xl font-bold">{statistics?.success_rate || 0}%</div>
              </div>
              <CheckCircle className="w-5 h-5" />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Average Duration</div>
                <div className="text-2xl font-bold">{formatDuration(statistics?.average_duration)}</div>
              </div>
              <Clock className="w-5 h-5 text-muted-foreground" />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Total Records</div>
                <div className="text-2xl font-bold">{(statistics?.total_records_processed || 0).toLocaleString()}</div>
              </div>
              <RotateCw className="w-5 h-5 text-muted-foreground" />
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Recent Activity */}
      <Card>
        <CardHeader>
          <CardTitle>Recent Activity</CardTitle>
          <CardDescription>Overview of recent data synchronization activity</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            {recentActivity?.map((activity: RecentActivity, index: number) => (
              <div key={index} className="text-center p-4 border rounded-lg">
                <div className="text-lg font-semibold mb-1">{activity.time}</div>
                <div className="text-2xl font-bold mb-1">{activity.syncs}</div>
                <div className="text-sm text-muted-foreground">Sync Count</div>
                <div className="text-sm text-muted-foreground mt-2">
                  {activity.records.toLocaleString()} records
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Filter and Export */}
      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <div>
              <CardTitle>API Call History</CardTitle>
              <CardDescription>View and manage API call history records</CardDescription>
            </div>
            <div className="flex items-center space-x-2">
              <Button
                variant="outline"
                size="sm"
                onClick={handleExportHistory}
                className="flex items-center space-x-1"
              >
                <Download className="w-4 h-4" />
                <span>Export</span>
              </Button>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <div className="mb-4 flex flex-wrap gap-2">
            <div className="flex items-center space-x-2">
              <Filter className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm text-muted-foreground">Filter:</span>
            </div>
            <select
              value={filterStatus}
              onChange={(e) => setFilterStatus(e.target.value)}
              className="border rounded px-2 py-1 text-sm"
            >
              <option value="all">All Status</option>
              <option value="success">Success</option>
              <option value="failed">Failed</option>
              <option value="running">Running</option>
              <option value="cancelled">Cancelled</option>
            </select>
            <select
              value={filterType}
              onChange={(e) => setFilterType(e.target.value)}
              className="border rounded px-2 py-1 text-sm"
            >
              <option value="all">All Types</option>
              <option value="full">Full Sync</option>
              <option value="incremental">Incremental</option>
            </select>
          </div>

          {/* API Call Records List */}
          <div className="space-y-4">
            {syncHistory?.map((record: SyncRecord) => (
              <Card key={record.id} className="border">
                <CardContent className="p-4">
                  <div className="flex items-start justify-between">
                    <div className="flex items-start space-x-3">
                      {getStatusIcon(record.status)}
                      <div className="flex-1">
                        <div className="flex items-center space-x-2 mb-1">
                          <Badge className={getStatusColor(record.status)}>
                            {record.status === 'success' && 'Success'}
                            {record.status === 'failed' && 'Failed'}
                            {record.status === 'running' && 'Running'}
                            {record.status === 'cancelled' && 'Cancelled'}
                          </Badge>
                          <Badge variant="outline">{record.sync_type === 'full' ? 'Full Sync' : 'Incremental'}</Badge>
                          <Badge variant="outline">{record.trigger_type === 'manual' ? 'Manual' : record.trigger_type === 'scheduled' ? 'Scheduled' : 'Webhook'}</Badge>
                        </div>
                        <div className="text-sm text-muted-foreground">
                          Started: {formatDate(record.started_at)}
                          {record.completed_at && ` · Completed: ${formatDate(record.completed_at)}`}
                          {record.duration_seconds && ` · Duration: ${formatDuration(record.duration_seconds)}`}
                        </div>
                        <div className="text-sm text-muted-foreground">
                          Processed: {record.records_processed.toLocaleString()} records
                          (Inserted: {record.records_inserted.toLocaleString()},
                          Updated: {record.records_updated.toLocaleString()},
                          Failed: {record.records_failed.toLocaleString()})
                        </div>
                        {record.error_message && (
                          <Alert variant="destructive" className="mt-2">
                            <AlertDescription className="text-sm">
                              {record.error_message}
                            </AlertDescription>
                          </Alert>
                        )}
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-sm font-mono text-xs">{record.id}</div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>

          {syncHistory?.length === 0 && (
            <div className="text-center py-8 text-muted-foreground">
              <RotateCw className="w-12 h-12 mx-auto mb-4 opacity-50" />
              <p>No sync history found</p>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}