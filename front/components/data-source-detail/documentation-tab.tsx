'use client';

import { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import type { DataSourcePublic } from '@/lib/api-types';
import {
  ChevronDown,
  ChevronRight,
  Globe,
  Lock,
  Code,
  Copy,
  CheckCircle,
  AlertCircle
} from 'lucide-react';

interface DocumentationTabProps {
  dataSource: DataSourcePublic;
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

export function DocumentationTab({ dataSource }: DocumentationTabProps) {
  const [expandedPaths, setExpandedPaths] = useState<Set<string>>(new Set());
  const [copiedField, setCopiedField] = useState<string | null>(null);

  const formatSchema = (schema: unknown): string => {
    try {
      return JSON.stringify(schema, null, 2);
    } catch {
      return 'Invalid schema format';
    }
  };

  const swagger = dataSource.swagger_json as {
    info?: { title?: string; version?: string; description?: string };
    host?: string;
    basePath?: string;
    schemes?: string[];
    paths?: Record<string, SwaggerPath>;
    definitions?: Record<string, unknown>;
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
    return 'bg-muted text-muted-foreground'; // Monochrome design
  };

  const getStatusCodeColor = (code: string) => {
    return 'text-muted-foreground'; // Monochrome design
  };

  // Extract base URL from config
  const baseUrl = (dataSource.config?.url as string) || 
    `${swagger.schemes?.[0] || 'https'}://${swagger.host}${swagger.basePath || ''}`;
  const authType = (dataSource.config?.auth_type as string) || 'none';

  if (!swagger || !swagger.paths) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <AlertCircle className="w-5 h-5 text-muted-foreground" />
            No API Documentation Available
          </CardTitle>
          <CardDescription>
            No swagger specification found for this data source. Please configure the API documentation.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <Button variant="outline">
            <Code className="w-4 h-4 mr-2" />
            Upload Swagger File
          </Button>
        </CardContent>
      </Card>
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
                    <code className="text-sm font-mono">{path}</code>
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
                        <div className="flex items-center gap-2">
                          <Badge className={getMethodColor(method)}>
                            {method.toUpperCase()}
                          </Badge>
                          <span className="font-medium">{details.summary || 'No summary provided'}</span>
                        </div>

                        {details.description && (
                          <p className="text-sm text-muted-foreground">{details.description}</p>
                        )}

                        {details.tags && details.tags.length > 0 && (
                          <div className="flex items-center gap-2">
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
                                    <div>
                                      <span className="font-mono text-sm">{param.name}</span>
                                      {param.required && <span className="text-red-500 ml-1">*</span>}
                                      <p className="text-xs text-muted-foreground">{param.description}</p>
                                    </div>
                                    <div className="text-right">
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
                                    <div className="flex items-center gap-2 mb-2">
                                      <span className={`font-mono text-sm ${getStatusCodeColor(code)}`}>
                                        {code}
                                      </span>
                                      <span className="text-sm">{response.description}</span>
                                    </div>
                                    {response.schema ? (
                                      <ScrollArea className="h-32 w-full rounded border p-2">
                                        <pre className="text-xs">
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
    </div>
  );
}