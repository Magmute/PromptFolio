import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ProviderConfigPublic } from '@/lib/api-types';
import { Shield, CheckCircle, AlertTriangle, Clock } from 'lucide-react';

interface OverviewTabProps {
  provider: ProviderConfigPublic;
}

export default function OverviewTab({ provider }: OverviewTabProps) {
  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'active':
        return <CheckCircle className="w-5 h-5 text-green-600" />;
      case 'inactive':
        return <AlertTriangle className="w-5 h-5 text-yellow-600" />;
      case 'error':
        return <AlertTriangle className="w-5 h-5 text-red-600" />;
      default:
        return <Clock className="w-5 h-5 text-gray-600" />;
    }
  };

  const getStatusDescription = (status: string) => {
    switch (status) {
      case 'active':
        return 'Provider is configured and ready to use';
      case 'inactive':
        return 'Provider is configured but not currently active';
      case 'error':
        return 'Provider configuration has errors';
      default:
        return 'Provider status unknown';
    }
  };

  return (
    <div className="space-y-6">
      {/* Status Section */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            {getStatusIcon(provider.status)}
            Status
          </CardTitle>
          <CardDescription>
            Current provider configuration status
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="flex items-center justify-between">
            <div>
              <Badge 
                variant={provider.status === 'active' ? 'default' : 'secondary'}
                className="mb-2"
              >
                {provider.status.toUpperCase()}
              </Badge>
              <p className="text-sm text-muted-foreground">
                {getStatusDescription(provider.status)}
              </p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Provider Information */}
      <Card>
        <CardHeader>
          <CardTitle>Provider Information</CardTitle>
          <CardDescription>
            Basic information about this provider configuration
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <span className="text-sm font-medium text-muted-foreground">Configuration Name</span>
              <p className="text-sm mt-1">{provider.name}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Base URL</span>
              <p className="text-sm font-mono mt-1">{provider.base_url}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Provider ID</span>
              <p className="text-sm font-mono text-xs mt-1">{provider.id}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Default Model</span>
              <p className="text-sm mt-1">{provider.default_model}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">API Key Status</span>
              <p className="text-sm mt-1">
                {provider.api_key ? (
                  <Badge variant="outline" className="text-green-600">
                    <Shield className="w-3 h-3 mr-1" />
                    Configured
                  </Badge>
                ) : (
                  <Badge variant="outline" className="text-gray-600">
                    Not Configured
                  </Badge>
                )}
              </p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Metadata Section */}
      <Card>
        <CardHeader>
          <CardTitle>Metadata</CardTitle>
          <CardDescription>
            Additional information about this provider configuration
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <span className="text-sm font-medium text-muted-foreground">Created</span>
              <p className="text-sm mt-1">{new Date(provider.created_at || '').toLocaleString()}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Last Updated</span>
              <p className="text-sm mt-1">{new Date(provider.updated_at || '').toLocaleString()}</p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}