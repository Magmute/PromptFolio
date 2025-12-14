import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Button } from '@/components/ui/button';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Textarea } from '@/components/ui/textarea';
import { Badge } from '@/components/ui/badge';
import { useState } from 'react';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import type { DataSourcePublic } from '@/lib/api-types';
import { 
  Loader2, 
  Save, 
  TestTube, 
  Shield, 
  Eye, 
  EyeOff, 
  Plus, 
  Trash2, 
  Globe,
  Key,
  Upload,
  Download
} from 'lucide-react';

interface ConfigTabProps {
  dataSource: DataSourcePublic;
  projectId: string;
}

interface ApiConfig {
  base_url: string;
  auth_type: 'none' | 'api_key' | 'bearer' | 'basic' | 'oauth2';
  api_key?: string;
  api_key_header?: string;
  bearer_token?: string;
  basic_username?: string;
  basic_password?: string;
  oauth2_client_id?: string;
  oauth2_client_secret?: string;
  oauth2_token_url?: string;
  extra_headers: Record<string, string>;
  swagger_json: Record<string, unknown>;
  timeout?: number;
  retry_attempts?: number;
}

export function ConfigTab({ dataSource, projectId }: ConfigTabProps) {
  // Debug logging
  console.log('ConfigTab dataSource:', dataSource);
  console.log('dataSource.config:', dataSource.config);
  console.log('dataSource.extra_headers:', dataSource.extra_headers);
  console.log('dataSource.swagger_json:', dataSource.swagger_json);
  
  // Type-safe config extraction functions
  const extractStringValue = (key: string, fallback = ''): string => {
    if (dataSource.config && typeof dataSource.config === 'object') {
      const value = dataSource.config[key];
      return typeof value === 'string' ? value : fallback;
    }
    return fallback;
  };
  
  const extractNumberValue = (key: string, fallback: number): number => {
    if (dataSource.config && typeof dataSource.config === 'object') {
      const value = dataSource.config[key];
      return typeof value === 'number' ? value : fallback;
    }
    return fallback;
  };
  
  const [config, setConfig] = useState<ApiConfig>({
    base_url: extractStringValue('url') || extractStringValue('base_url'),
    auth_type: (extractStringValue('auth_type', 'none')) as 'none' | 'api_key' | 'bearer' | 'basic' | 'oauth2',
    api_key: extractStringValue('api_key'),
    api_key_header: extractStringValue('api_key_header', 'X-API-Key'),
    bearer_token: extractStringValue('bearer_token'),
    basic_username: extractStringValue('basic_username'),
    basic_password: extractStringValue('basic_password'),
    oauth2_client_id: extractStringValue('oauth2_client_id'),
    oauth2_client_secret: extractStringValue('oauth2_client_secret'),
    oauth2_token_url: extractStringValue('oauth2_token_url'),
    extra_headers: dataSource.extra_headers || {},
    swagger_json: dataSource.swagger_json || {},
    timeout: extractNumberValue('timeout', 30000),
    retry_attempts: extractNumberValue('retry_attempts', 3)
  });
  
  const [isEditing, setIsEditing] = useState(false);
  const [showSecrets, setShowSecrets] = useState(false);
  const [testResult, setTestResult] = useState<null | { success: boolean; message: string }>(null);
  const [newHeaderKey, setNewHeaderKey] = useState('');
  const [newHeaderValue, setNewHeaderValue] = useState('');
  
  const queryClient = useQueryClient();

  const testApiMutation = useMutation({
    mutationFn: async (config: ApiConfig) => {
      // Test API connection with backend
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSource.id}/test`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(config)
      });
      
      if (!response.ok) {
        throw new Error('API test failed');
      }
      
      return await response.json();
    },
    onSuccess: (result) => {
      setTestResult(result);
    },
    onError: (error) => {
      setTestResult({ success: false, message: error instanceof Error ? error.message : 'API connection test failed' });
    }
  });

  const saveConfigMutation = useMutation({
    mutationFn: async (newConfig: ApiConfig) => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSource.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          config: {
            url: newConfig.base_url,
            ...newConfig
          },
          extra_headers: newConfig.extra_headers,
          swagger_json: newConfig.swagger_json
        })
      });
      
      if (!response.ok) {
        throw new Error('Failed to save configuration');
      }
      
      return await response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['dataSource', projectId, dataSource.id] });
      setIsEditing(false);
      setTestResult(null);
    },
    onError: (error) => {
      setTestResult({ success: false, message: error instanceof Error ? error.message : 'Failed to save configuration' });
    }
  });

  const handleTestApi = () => {
    setTestResult(null);
    testApiMutation.mutate(config);
  };

  const handleSaveConfig = () => {
    saveConfigMutation.mutate(config);
  };

  const handleCancel = () => {
    setConfig({
      base_url: extractStringValue('url') || extractStringValue('base_url'),
      auth_type: (extractStringValue('auth_type', 'none')) as 'none' | 'api_key' | 'bearer' | 'basic' | 'oauth2',
      api_key: extractStringValue('api_key'),
      api_key_header: extractStringValue('api_key_header', 'X-API-Key'),
      bearer_token: extractStringValue('bearer_token'),
      basic_username: extractStringValue('basic_username'),
      basic_password: extractStringValue('basic_password'),
      oauth2_client_id: extractStringValue('oauth2_client_id'),
      oauth2_client_secret: extractStringValue('oauth2_client_secret'),
      oauth2_token_url: extractStringValue('oauth2_token_url'),
      extra_headers: dataSource.extra_headers || {},
      swagger_json: dataSource.swagger_json || {},
      timeout: extractNumberValue('timeout', 30000),
      retry_attempts: extractNumberValue('retry_attempts', 3)
    });
    setIsEditing(false);
    setTestResult(null);
  };

  const handleConfigChange = (key: string, value: string | number | Record<string, unknown>) => {
    setConfig(prev => ({ ...prev, [key]: value }));
    setTestResult(null);
  };

  const addHeader = () => {
    if (newHeaderKey && newHeaderValue) {
      setConfig(prev => ({
        ...prev,
        extra_headers: {
          ...prev.extra_headers,
          [newHeaderKey]: newHeaderValue
        }
      }));
      setNewHeaderKey('');
      setNewHeaderValue('');
    }
  };

  const removeHeader = (key: string) => {
    setConfig(prev => {
      const { [key]: removed, ...rest } = prev.extra_headers;
      return {
        ...prev,
        extra_headers: rest
      };
    });
  };

  const handleSwaggerUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        try {
          const swagger = JSON.parse(e.target?.result as string);
          handleConfigChange('swagger_json', swagger);
        } catch (error) {
          setTestResult({ success: false, message: 'Invalid JSON file' });
        }
      };
      reader.readAsText(file);
    }
  };

  const getAuthFields = () => {
    switch (config.auth_type) {
      case 'api_key':
        return (
          <>
            <div>
              <Label htmlFor="api_key_header">API Key Header Name</Label>
              <Input
                id="api_key_header"
                value={config.api_key_header || ''}
                onChange={(e) => handleConfigChange('api_key_header', e.target.value)}
                disabled={!isEditing}
                placeholder="X-API-Key"
              />
            </div>
            <div>
              <Label htmlFor="api_key">API Key</Label>
              <div className="relative">
                <Input
                  id="api_key"
                  type={showSecrets ? 'text' : 'password'}
                  value={config.api_key || ''}
                  onChange={(e) => handleConfigChange('api_key', e.target.value)}
                  disabled={!isEditing}
                  placeholder="••••••••••••••••"
                />
                <Button
                  type="button"
                  variant="ghost"
                  size="sm"
                  className="absolute right-2 top-1/2 -translate-y-1/2 h-6 px-2"
                  onClick={() => setShowSecrets(!showSecrets)}
                  disabled={!isEditing}
                >
                  {showSecrets ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                </Button>
              </div>
            </div>
          </>
        );
      case 'bearer':
        return (
          <div>
            <Label htmlFor="bearer_token">Bearer Token</Label>
            <div className="relative">
              <Input
                id="bearer_token"
                type={showSecrets ? 'text' : 'password'}
                value={config.bearer_token || ''}
                onChange={(e) => handleConfigChange('bearer_token', e.target.value)}
                disabled={!isEditing}
                placeholder="••••••••••••••••"
              />
              <Button
                type="button"
                variant="ghost"
                size="sm"
                className="absolute right-2 top-1/2 -translate-y-1/2 h-6 px-2"
                onClick={() => setShowSecrets(!showSecrets)}
                disabled={!isEditing}
              >
                {showSecrets ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
              </Button>
            </div>
          </div>
        );
      case 'basic':
        return (
          <>
            <div>
              <Label htmlFor="basic_username">Username</Label>
              <Input
                id="basic_username"
                value={config.basic_username || ''}
                onChange={(e) => handleConfigChange('basic_username', e.target.value)}
                disabled={!isEditing}
                placeholder="username"
              />
            </div>
            <div>
              <Label htmlFor="basic_password">Password</Label>
              <div className="relative">
                <Input
                  id="basic_password"
                  type={showSecrets ? 'text' : 'password'}
                  value={config.basic_password || ''}
                  onChange={(e) => handleConfigChange('basic_password', e.target.value)}
                  disabled={!isEditing}
                  placeholder="••••••••"
                />
                <Button
                  type="button"
                  variant="ghost"
                  size="sm"
                  className="absolute right-2 top-1/2 -translate-y-1/2 h-6 px-2"
                  onClick={() => setShowSecrets(!showSecrets)}
                  disabled={!isEditing}
                >
                  {showSecrets ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                </Button>
              </div>
            </div>
          </>
        );
      case 'oauth2':
        return (
          <>
            <div>
              <Label htmlFor="oauth2_client_id">Client ID</Label>
              <Input
                id="oauth2_client_id"
                value={config.oauth2_client_id || ''}
                onChange={(e) => handleConfigChange('oauth2_client_id', e.target.value)}
                disabled={!isEditing}
                placeholder="client_id"
              />
            </div>
            <div>
              <Label htmlFor="oauth2_client_secret">Client Secret</Label>
              <div className="relative">
                <Input
                  id="oauth2_client_secret"
                  type={showSecrets ? 'text' : 'password'}
                  value={config.oauth2_client_secret || ''}
                  onChange={(e) => handleConfigChange('oauth2_client_secret', e.target.value)}
                  disabled={!isEditing}
                  placeholder="••••••••••••••••"
                />
                <Button
                  type="button"
                  variant="ghost"
                  size="sm"
                  className="absolute right-2 top-1/2 -translate-y-1/2 h-6 px-2"
                  onClick={() => setShowSecrets(!showSecrets)}
                  disabled={!isEditing}
                >
                  {showSecrets ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                </Button>
              </div>
            </div>
            <div>
              <Label htmlFor="oauth2_token_url">Token URL</Label>
              <Input
                id="oauth2_token_url"
                value={config.oauth2_token_url || ''}
                onChange={(e) => handleConfigChange('oauth2_token_url', e.target.value)}
                disabled={!isEditing}
                placeholder="https://auth.example.com/oauth/token"
              />
            </div>
          </>
        );
      default:
        return null;
    }
  };


  return (
    <div className="space-y-6">
      {/* Debug info - remove in production */}
      {process.env.NODE_ENV === 'development' && (
        <Card>
          <CardHeader>
            <CardTitle>Debug Information</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-sm space-y-2">
              <div><strong>Config object:</strong> {JSON.stringify(dataSource.config, null, 2)}</div>
              <div><strong>Extra headers:</strong> {JSON.stringify(dataSource.extra_headers, null, 2)}</div>
              <div><strong>Has swagger_json:</strong> {!!dataSource.swagger_json}</div>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Action Buttons */}
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">API Configuration</h2>
        <div className="space-x-2">
          {isEditing ? (
            <>
              <Button 
                onClick={handleTestApi}
                disabled={testApiMutation.isPending}
                variant="outline"
              >
                {testApiMutation.isPending ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <TestTube className="w-4 h-4" />)}
                Test API
              </Button>
              <Button 
                onClick={handleSaveConfig}
                disabled={saveConfigMutation.isPending}
              >
                {saveConfigMutation.isPending ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <Save className="w-4 h-4" />)}
                Save Configuration
              </Button>
              <Button 
                onClick={handleCancel}
                variant="outline"
              >
                Cancel
              </Button>
            </>
          ) : (
            <Button onClick={() => setIsEditing(true)}>
              Edit Configuration
            </Button>
          )}
        </div>
      </div>

      {/* Security Notice */}
      <Alert>
        <div className="flex items-center">
          <Shield className="w-4 h-4 mr-2" />
          <AlertDescription>
            All sensitive information (passwords, API keys) is encrypted during storage. Please ensure your API configuration is correct to avoid data fetching failures.
          </AlertDescription>
        </div>
      </Alert>

      {/* Base Configuration */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Globe className="w-5 h-5" />
            Base Configuration
          </CardTitle>
          <CardDescription>Configure the base API endpoint and connection settings</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {!config.base_url && !isEditing && (
            <Alert>
              <AlertDescription>
                No base URL configured. Click &quot;Edit Configuration&quot; to set up the API endpoint.
              </AlertDescription>
            </Alert>
          )}
          <div>
            <Label htmlFor="base_url">Base URL</Label>
            <Input
              id="base_url"
              value={config.base_url}
              onChange={(e) => handleConfigChange('base_url', e.target.value)}
              disabled={!isEditing}
              placeholder="https://api.example.com/v1"
            />
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label htmlFor="timeout">Timeout (ms)</Label>
              <Input
                id="timeout"
                type="number"
                value={config.timeout || 30000}
                onChange={(e) => handleConfigChange('timeout', parseInt(e.target.value))}
                disabled={!isEditing}
                placeholder="30000"
              />
            </div>
            <div>
              <Label htmlFor="retry_attempts">Retry Attempts</Label>
              <Input
                id="retry_attempts"
                type="number"
                value={config.retry_attempts || 3}
                onChange={(e) => handleConfigChange('retry_attempts', parseInt(e.target.value))}
                disabled={!isEditing}
                placeholder="3"
              />
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Authentication */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Key className="w-5 h-5" />
            Authentication
          </CardTitle>
          <CardDescription>Configure API authentication method and credentials</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div>
            <Label htmlFor="auth_type">Authentication Type</Label>
            <Select
              value={config.auth_type}
              onValueChange={(value) => handleConfigChange('auth_type', value)}
              disabled={!isEditing}
            >
              <SelectTrigger>
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="none">None</SelectItem>
                <SelectItem value="api_key">API Key</SelectItem>
                <SelectItem value="bearer">Bearer Token</SelectItem>
                <SelectItem value="basic">Basic Auth</SelectItem>
                <SelectItem value="oauth2">OAuth 2.0</SelectItem>
              </SelectContent>
            </Select>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {getAuthFields()}
          </div>
        </CardContent>
      </Card>

      {/* Custom Headers */}
      <Card>
        <CardHeader>
          <CardTitle>Custom Headers</CardTitle>
          <CardDescription>Add custom HTTP headers for API requests</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {Object.entries(config.extra_headers).map(([key, value]) => (
            <div key={key} className="flex items-center gap-2">
              <Input value={key} disabled className="flex-1" />
              <Input value={value} disabled className="flex-1" />
              {isEditing && (
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={() => removeHeader(key)}
                >
                  <Trash2 className="w-4 h-4" />
                </Button>
              )}
            </div>
          ))}
          
          {isEditing && (
            <div className="flex items-center gap-2">
              <Input
                placeholder="Header name"
                value={newHeaderKey}
                onChange={(e) => setNewHeaderKey(e.target.value)}
                className="flex-1"
              />
              <Input
                placeholder="Header value"
                value={newHeaderValue}
                onChange={(e) => setNewHeaderValue(e.target.value)}
                className="flex-1"
              />
              <Button
                variant="outline"
                size="sm"
                onClick={addHeader}
                disabled={!newHeaderKey || !newHeaderValue}
              >
                <Plus className="w-4 h-4" />
              </Button>
            </div>
          )}
          
          {Object.keys(config.extra_headers).length === 0 && (
            <p className="text-sm text-muted-foreground text-center py-4">
              No custom headers configured
            </p>
          )}
        </CardContent>
      </Card>

      {/* Test Result */}
      {testResult && (
        <Alert variant={testResult.success ? "default" : "destructive"}>
          <AlertDescription>{testResult.message}</AlertDescription>
        </Alert>
      )}

      {/* Configuration Summary */}
      <Card>
        <CardHeader>
          <CardTitle>Current Configuration Summary</CardTitle>
          <CardDescription>Currently active configuration parameters</CardDescription>
        </CardHeader>
        <CardContent className="space-y-3">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="flex justify-between">
              <span className="text-sm text-muted-foreground">API Type</span>
              <span className="font-medium">{dataSource.type.toUpperCase()}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-sm text-muted-foreground">Base URL</span>
              <span className="font-medium">{config.base_url || 'Not configured'}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-sm text-muted-foreground">Authentication</span>
              <span className="font-medium">{config.auth_type || 'none'}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-sm text-muted-foreground">Custom Headers</span>
              <span className="font-medium">{Object.keys(config.extra_headers).length}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-sm text-muted-foreground">Swagger Spec</span>
              <span className="font-medium">{Object.keys(config.swagger_json).length > 0 ? 'Configured' : 'Not configured'}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-sm text-muted-foreground">Timeout</span>
              <span className="font-medium">{config.timeout || 30000}ms</span>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}