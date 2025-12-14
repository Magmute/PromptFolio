'use client';

import { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Textarea } from '@/components/ui/textarea';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import type { DataSourcePublic } from '@/lib/api-types';
import {
  ChevronDown,
  ChevronRight,
  Globe,
  Lock,
  Play,
  Code,
  Copy,
  CheckCircle,
  AlertCircle,
  Loader2,
  Save,
  Shield,
  Eye,
  EyeOff,
  Plus,
  Trash2,
  Key,
  Upload,
  Download
} from 'lucide-react';

interface ConfigDocsTabProps {
  dataSource: DataSourcePublic;
  projectId: string;
}

interface SwaggerPath {
  [method: string]: {
    summary?: string;
    description?: string;
    tags?: string[];
    parameters?: Array<{
      name: string;
      in: string;
      required?: boolean;
      type?: string;
      description?: string;
    }>;
    responses?: Record<string, {
      description: string;
      schema?: unknown;
    }>;
  };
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
}

export function ConfigDocsTab({ dataSource, projectId }: ConfigDocsTabProps) {
  // Configuration state
  const [expandedPaths, setExpandedPaths] = useState<Set<string>>(new Set());
  const [copiedField, setCopiedField] = useState<string | null>(null);
  const [isEditing, setIsEditing] = useState(false);
  const [showSecrets, setShowSecrets] = useState(false);
  const [testResult, setTestResult] = useState<null | { success: boolean; message: string }>(null);
  const [newHeaderKey, setNewHeaderKey] = useState('');
  const [newHeaderValue, setNewHeaderValue] = useState('');

  const queryClient = useQueryClient();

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
    swagger_json: dataSource.swagger_json || {}
  });

  // Swagger data extraction
  const swagger = dataSource.swagger_json as {
    info?: { title?: string; version?: string; description?: string };
    host?: string;
    basePath?: string;
    schemes?: string[];
    paths?: Record<string, SwaggerPath>;
    definitions?: Record<string, unknown>;
  };

  const formatSchema = (schema: unknown): string => {
    try {
      return JSON.stringify(schema, null, 2);
    } catch {
      return 'Invalid schema format';
    }
  };

  const togglePath = (path: string) => {
    const newExpanded = new Set(expandedPaths);
    if (newExpanded.has(path)) {
      newExpanded.delete(path);
    } else {
      newExpanded.add(path);
    }
    setExpandedPaths(newExpanded);
  };

  const copyToClipboard = async (text: string, field: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedField(field);
      setTimeout(() => setCopiedField(null), 2000);
    } catch (err) {
      console.error('Failed to copy to clipboard:', err);
    }
  };

  const getMethodColor = (method: string) => {
    return 'bg-muted text-muted-foreground';
  };

  const getStatusCodeColor = (code: string) => {
    return 'text-muted-foreground';
  };

  const handleConfigChange = (key: string, value: string | number | Record<string, unknown>) => {
    setConfig(prev => ({ ...prev, [key]: value }));
    setTestResult(null);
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
      swagger_json: dataSource.swagger_json || {}
    });
    setIsEditing(false);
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

  // Mutations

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

  if (!swagger || !swagger.paths) {
    return (
      <div className="space-y-6">
        <Card>
          <CardHeader>
            <CardTitle>No API Documentation Available</CardTitle>
            <CardDescription>
              No swagger specification found for this data source.
            </CardDescription>
          </CardHeader>
        </Card>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* API Overview */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Globe className="w-5 h-5" />
            API Overview
          </CardTitle>
          <CardDescription>
            {swagger.info?.description || 'Financial data API documentation'}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div>
              <span className="text-sm font-medium text-muted-foreground">API Title</span>
              <p className="text-sm font-semibold">{swagger.info?.title || dataSource.name}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Version</span>
              <p className="text-sm font-semibold">{swagger.info?.version || '1.0.0'}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Base URL</span>
              <div className="flex items-center gap-2">
                <p className="text-sm font-mono text-xs truncate">
                  {(dataSource.config?.url as string) || `${swagger.schemes?.[0] || 'https'}://${swagger.host}${swagger.basePath || ''}`}
                </p>
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={() => copyToClipboard(
                    (dataSource.config?.url as string) || `${swagger.schemes?.[0] || 'https'}://${swagger.host}${swagger.basePath || ''}`,
                    'base_url'
                  )}
                >
                  {copiedField === 'base_url' ? <CheckCircle className="w-4 h-4" /> : <Copy className="w-4 h-4" />}
                </Button>
              </div>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Authentication</span>
              <div className="flex items-center gap-1">
                {(dataSource.config?.auth_type as string) !== 'none' && <Lock className="w-3 h-3" />}
                <p className="text-sm font-semibold capitalize">{(dataSource.config?.auth_type as string) || 'none'}</p>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Action Buttons */}
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">API Configuration & Documentation</h2>
        <div className="space-x-2">
          {isEditing ? (
            <>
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

          {/* Swagger JSON Configuration */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Code className="w-5 h-5" />
            Swagger JSON Configuration
          </CardTitle>
          <CardDescription>Upload or edit the Swagger/OpenAPI specification for this data source</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4 overflow-x-hidden">
          {isEditing && (
            <div className="space-y-4">
              <div className="flex items-center gap-2">
                <Label htmlFor="swagger_upload">Upload Swagger JSON File</Label>
                <input
                  id="swagger_upload"
                  type="file"
                  accept=".json"
                  onChange={handleSwaggerUpload}
                  className="hidden"
                />
                <Button
                  type="button"
                  variant="outline"
                  size="sm"
                  onClick={() => document.getElementById('swagger_upload')?.click()}
                >
                  <Upload className="w-4 h-4 mr-2" />
                  Upload File
                </Button>
              </div>

              <div>
                <Label htmlFor="swagger_json">Swagger JSON (Edit directly)</Label>
                <Textarea
                  id="swagger_json"
                  value={JSON.stringify(config.swagger_json, null, 2)}
                  onChange={(e) => {
                    try {
                      const swaggerJson = JSON.parse(e.target.value);
                      handleConfigChange('swagger_json', swaggerJson);
                    } catch (error) {
                      // Don't update on invalid JSON
                    }
                  }}
                  disabled={!isEditing}
                  placeholder="Paste your Swagger JSON here..."
                  className="font-mono text-xs h-64 resize-none break-all max-w-full"
                />
              </div>
            </div>
          )}

          {!isEditing && (
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <span className="text-sm font-medium">Swagger Status</span>
                <Badge variant={Object.keys(config.swagger_json).length > 0 ? "default" : "secondary"}>
                  {Object.keys(config.swagger_json).length > 0 ? 'Configured' : 'Not configured'}
                </Badge>
              </div>

              {Object.keys(config.swagger_json).length > 0 && (
                <div>
                  <Label>Current Swagger JSON</Label>
                  <ScrollArea className="h-32 max-w-full rounded border p-3 overflow-x-auto">
                    <pre className="text-xs font-mono break-all whitespace-pre-wrap">
                      {JSON.stringify(config.swagger_json, null, 2)}
                    </pre>
                  </ScrollArea>
                </div>
              )}
            </div>
          )}
        </CardContent>
      </Card>

      {/* API Endpoints */}
      <Card>
        <CardHeader>
          <CardTitle>API Endpoints</CardTitle>
          <CardDescription>
            Available endpoints for fetching financial data
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-2">
            {Object.entries(swagger.paths).map(([path, methods]) => (
              <div key={path} className="border rounded-lg">
                <div
                  className="flex items-center justify-between p-4 cursor-pointer hover:bg-muted/50"
                  onClick={() => togglePath(path)}
                >
                  <div className="flex items-center gap-3">
                    {expandedPaths.has(path) ? (
                      <ChevronDown className="w-4 h-4" />
                    ) : (
                      <ChevronRight className="w-4 h-4" />
                    )}
                    <code className="text-sm font-mono break-all max-w-[300px]">{path}</code>
                  </div>
                  <div className="flex items-center gap-2">
                    {Object.keys(methods).map((method) => (
                      <Badge key={method} className={getMethodColor(method)}>
                        {method.toUpperCase()}
                      </Badge>
                    ))}
                  </div>
                </div>

                {expandedPaths.has(path) && (
                  <div className="border-t p-4 space-y-4">
                    {Object.entries(methods).map(([method, details]) => (
                      <div key={method} className="space-y-3">
                        <div className="flex items-center gap-2 flex-wrap">
                          <Badge className={getMethodColor(method)}>
                            {method.toUpperCase()}
                          </Badge>
                          <span className="font-medium break-all">{details.summary || 'No summary provided'}</span>
                        </div>

                        {details.description && (
                          <p className="text-sm text-muted-foreground break-all">{details.description}</p>
                        )}

                        {details.tags && details.tags.length > 0 && (
                          <div className="flex items-center gap-2 flex-wrap">
                            <span className="text-xs font-medium text-muted-foreground">Tags:</span>
                            {details.tags.map((tag) => (
                              <Badge key={tag} variant="outline" className="text-xs">
                                {tag}
                              </Badge>
                            ))}
                          </div>
                        )}

                        <Tabs defaultValue="parameters" className="w-full">
                          <TabsList className="grid w-full grid-cols-2">
                            <TabsTrigger value="parameters">Parameters</TabsTrigger>
                            <TabsTrigger value="responses">Responses</TabsTrigger>
                          </TabsList>

                          <TabsContent value="parameters" className="mt-4">
                            {details.parameters && details.parameters.length > 0 ? (
                              <div className="space-y-2">
                                {details.parameters.map((param, idx) => (
                                  <div key={idx} className="flex items-center justify-between p-2 bg-muted/30 rounded">
                                    <div className="flex-1 min-w-0">
                                      <span className="font-mono text-sm break-all">{param.name}</span>
                                      {param.required && <span className="text-red-500 ml-1">*</span>}
                                      <p className="text-xs text-muted-foreground break-all">{param.description}</p>
                                    </div>
                                    <div className="text-right flex-shrink-0">
                                      <Badge variant="outline" className="text-xs">
                                        {param.in}
                                      </Badge>
                                      <p className="text-xs text-muted-foreground">{param.type}</p>
                                    </div>
                                  </div>
                                ))}
                              </div>
                            ) : (
                              <p className="text-sm text-muted-foreground">No parameters required</p>
                            )}
                          </TabsContent>

                          <TabsContent value="responses" className="mt-4">
                            {details.responses ? (
                              <div className="space-y-2">
                                {Object.entries(details.responses).map(([code, response]) => (
                                  <div key={code} className="p-3 bg-muted/30 rounded">
                                    <div className="flex items-center gap-2 mb-2 flex-wrap">
                                      <span className={`font-mono text-sm ${getStatusCodeColor(code)}`}>
                                        {code}
                                      </span>
                                      <span className="text-sm break-all">{response.description}</span>
                                    </div>
                                    {response.schema ? (
                                      <ScrollArea className="h-32 w-full rounded border p-2">
                                        <pre className="text-xs break-all">
                                          {formatSchema(response.schema)}
                                        </pre>
                                      </ScrollArea>
                                    ) : null}
                                  </div>
                                ))}
                              </div>
                            ) : (
                              <p className="text-sm text-muted-foreground">No response documentation available</p>
                            )}
                          </TabsContent>

                          </Tabs>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Test Result */}
      {testResult && (
        <Alert variant={testResult.success ? "default" : "destructive"}>
          <AlertDescription>{testResult.message}</AlertDescription>
        </Alert>
      )}
    </div>
  );
}