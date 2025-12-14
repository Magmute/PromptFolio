import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ArrowLeft, Globe, Wifi, WifiOff, AlertCircle, TestTube, Database } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { useRouter } from 'next/navigation';
import type { DataSourcePublic } from '@/lib/api-types';

interface DataSourceHeaderProps {
  dataSource: DataSourcePublic;
  projectId: string;
}

export function DataSourceHeader({ dataSource, projectId }: DataSourceHeaderProps) {
  const router = useRouter();

  const getTypeIcon = (type: string) => {
    const icons = {
      api: '🌐',
      rest: '🔄',
      graphql: '📊',
      websocket: '⚡',
      webhook: '🪝'
    };
    return icons[type as keyof typeof icons] || '🌐';
  };

  const getStatusIcon = (isActive: boolean) => {
    return isActive 
      ? <Wifi className="w-4 h-4 text-muted-foreground" />
      : <WifiOff className="w-4 h-4 text-muted-foreground" />;
  };

  const getStatusColor = (isActive: boolean) => {
    return isActive ? 'bg-muted text-muted-foreground' : 'bg-muted text-muted-foreground';
  };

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

  // Extract data from config object
  const baseUrl = dataSource.config?.url as string || 'Not configured';
  const totalCalls = dataSource.config?.total_calls as number || 0;
  const endpointCount = dataSource.config?.endpoint_count as number || 
    Object.keys(dataSource.swagger_json?.paths || {}).length;
  const lastSync = dataSource.updated_at;

  return (
    <div className="space-y-8">
      {/* Back Button Only */}
      <div className="flex items-center">
        <Button
          variant="ghost"
          size="sm"
          onClick={() => router.push(`/projects/${projectId}/data-sources`)}
          className="flex items-center space-x-2 hover:bg-muted/50 text-muted-foreground hover:text-foreground transition-colors"
        >
          <ArrowLeft className="w-4 h-4" />
          <span>Back to APIs</span>
        </Button>
      </div>

      {/* API Metrics Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <Card className="hover:shadow-lg transition-all duration-200 border-border/50 hover:border-primary/20">
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-2">API Type</div>
                <div className="text-2xl font-bold capitalize text-foreground">{dataSource.type}</div>
              </div>
              <div className="bg-muted/50 p-3 rounded-xl border">
                <Globe className="h-5 w-5 text-muted-foreground" />
              </div>
            </div>
          </CardContent>
        </Card>

        <Card className="hover:shadow-lg transition-all duration-200 border-border/50 hover:border-primary/20">
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-2">Endpoints</div>
                <div className="text-2xl font-bold text-foreground">{endpointCount}</div>
              </div>
              <div className="bg-muted/50 p-3 rounded-xl border">
                <Wifi className="h-5 w-5 text-muted-foreground" />
              </div>
            </div>
          </CardContent>
        </Card>

        <Card className="hover:shadow-lg transition-all duration-200 border-border/50 hover:border-primary/20">
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-2">Total API Calls</div>
                <div className="text-2xl font-bold text-foreground">{totalCalls.toLocaleString()}</div>
              </div>
              <div className="bg-muted/50 p-3 rounded-xl border">
                <TestTube className="h-5 w-5 text-muted-foreground" />
              </div>
            </div>
          </CardContent>
        </Card>

        <Card className="hover:shadow-lg transition-all duration-200 border-border/50 hover:border-primary/20">
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground mb-2">Last Updated</div>
                <div className="text-sm font-semibold text-foreground">{formatDate(lastSync)}</div>
              </div>
              <div className="bg-muted/50 p-3 rounded-xl border">
                <AlertCircle className="h-5 w-5 text-muted-foreground" />
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}