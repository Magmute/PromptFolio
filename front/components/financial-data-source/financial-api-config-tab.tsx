import { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Switch } from '@/components/ui/switch';
import { Textarea } from '@/components/ui/textarea';
import { Badge } from '@/components/ui/badge';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { 
  Settings, 
  Key, 
  Shield, 
  Clock, 
  RefreshCw, 
  AlertTriangle,
  Eye,
  EyeOff,
  Save,
  TestTube2
} from 'lucide-react';
import { useMutation, useQueryClient } from '@tanstack/react-query';

const apiConfigSchema = z.object({
  provider: z.enum(['tushare', 'akshare', 'eastmoney', 'sina', 'yahoo', 'alpha_vantage', 'custom']),
  base_url: z.string().url('Please enter a valid URL'),
  api_key: z.string().min(1, 'API key cannot be empty'),
  timeout: z.number().min(1000).max(60000),
  rate_limits: z.object({
    requests_per_minute: z.number().min(1).max(1000),
    requests_per_day: z.number().min(1).max(1000000),
    concurrent_requests: z.number().min(1).max(100),
  }),
  retry_config: z.object({
    max_retries: z.number().min(0).max(10),
    retry_delay: z.number().min(100).max(30000),
    backoff_multiplier: z.number().min(1).max(5),
  }),
  headers: z.string().optional(),
  query_params: z.string().optional(),
  response_format: z.enum(['json', 'csv', 'xml']),
});

type ApiConfigForm = z.infer<typeof apiConfigSchema>;

interface FinancialApiConfigTabProps {
  dataSource: any;
  projectId: string;
}

export function FinancialApiConfigTab({ dataSource, projectId }: FinancialApiConfigTabProps) {
  const [showApiKey, setShowApiKey] = useState(false);
  const [testStatus, setTestStatus] = useState<'idle' | 'testing' | 'success' | 'error'>('idle');
  const queryClient = useQueryClient();

  const {
    register,
    handleSubmit,
    formState: { errors, isDirty },
    reset,
    watch,
    setValue,
  } = useForm<ApiConfigForm>({
    resolver: zodResolver(apiConfigSchema),
    defaultValues: {
      provider: dataSource.provider,
      base_url: dataSource.base_url,
      api_key: dataSource.api_key || '',
      timeout: dataSource.timeout || 30000,
      rate_limits: dataSource.rate_limits,
      retry_config: dataSource.retry_config,
      response_format: dataSource.response_format || 'json',
      headers: dataSource.headers ? JSON.stringify(dataSource.headers, null, 2) : '',
      query_params: dataSource.query_params ? JSON.stringify(dataSource.query_params, null, 2) : '',
    },
  });

  const updateConfig = useMutation({
    mutationFn: async (data: ApiConfigForm) => {
      const response = await fetch(`/api/v1/projects/${projectId}/financial-data-sources/${dataSource.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...data,
          headers: data.headers ? JSON.parse(data.headers) : {},
          query_params: data.query_params ? JSON.parse(data.query_params) : {},
        }),
      });
      if (!response.ok) throw new Error('Update failed');
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['financial-data-sources', projectId]);
      queryClient.invalidateQueries(['financial-ds-health', projectId, dataSource.id]);
    },
  });

  const testConnection = useMutation({
    mutationFn: async (data: ApiConfigForm) => {
      const response = await fetch(`/api/v1/projects/${projectId}/financial-data-sources/${dataSource.id}/test-connection`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      if (!response.ok) throw new Error('Connection test failed');
      return response.json();
    },
  });

  const onSubmit = (data: ApiConfigForm) => {
    updateConfig.mutate(data);
  };

  const handleTestConnection = async () => {
    setTestStatus('testing');
    try {
      const data = watch();
      await testConnection.mutateAsync(data);
      setTestStatus('success');
      setTimeout(() => setTestStatus('idle'), 3000);
    } catch (error) {
      setTestStatus('error');
      setTimeout(() => setTestStatus('idle'), 3000);
    }
  };

  const getProviderPreset = (provider: string) => {
    const presets = {
      tushare: {
        base_url: 'https://api.tushare.pro',
        rate_limits: { requests_per_minute: 500, requests_per_day: 50000, concurrent_requests: 10 },
        headers: { 'Content-Type': 'application/json' },
      },
      akshare: {
        base_url: 'https://api.akshare.xyz',
        rate_limits: { requests_per_minute: 200, requests_per_day: 20000, concurrent_requests: 5 },
      },
      eastmoney: {
        base_url: 'https://push2.eastmoney.com/api',
        rate_limits: { requests_per_minute: 300, requests_per_day: 30000, concurrent_requests: 8 },
      },
      alpha_vantage: {
        base_url: 'https://www.alphavantage.co/query',
        rate_limits: { requests_per_minute: 5, requests_per_day: 500, concurrent_requests: 1 },
      },
    };
    return presets[provider as keyof typeof presets];
  };

  const handleProviderChange = (provider: string) => {
    const preset = getProviderPreset(provider);
    if (preset) {
      setValue('base_url', preset.base_url);
      setValue('rate_limits', preset.rate_limits);
      if (preset.headers) {
        setValue('headers', JSON.stringify(preset.headers, null, 2));
      }
    }
  };

  const checkKeyExpiration = () => {
    if (!dataSource.api_key_expires_at) return null;
    const expiresAt = new Date(dataSource.api_key_expires_at);
    const today = new Date();
    const daysUntilExpiry = Math.ceil((expiresAt.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
    
    if (daysUntilExpiry <= 0) return { type: 'error', message: 'API key has expired, please update immediately' };
    if (daysUntilExpiry <= 7) return { type: 'warning', message: `API key will expire in ${daysUntilExpiry} days` };
    return null;
  };

  const keyExpiration = checkKeyExpiration();

  return (
    <div className="space-y-6">
      {keyExpiration && (
        <Alert variant={keyExpiration.type === 'error' ? 'destructive' : 'default'}>
          <AlertTriangle className="w-4 h-4" />
          <AlertDescription>{keyExpiration.message}</AlertDescription>
        </Alert>
      )}

      <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
        {/* Basic Configuration */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center space-x-2">
              <Settings className="w-5 h-5" />
              <span>Basic Configuration</span>
            </CardTitle>
            <CardDescription>Configure basic information and connection parameters for the data source</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <Label htmlFor="provider">Data Provider</Label>
                <Select 
                  value={watch('provider')} 
                  onValueChange={(value) => {
                    setValue('provider', value as any);
                    handleProviderChange(value);
                  }}
                >
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="tushare">Tushare Pro</SelectItem>
                    <SelectItem value="akshare">AkShare</SelectItem>
                    <SelectItem value="eastmoney">East Money</SelectItem>
                    <SelectItem value="sina">Sina Finance</SelectItem>
                    <SelectItem value="yahoo">Yahoo Finance</SelectItem>
                    <SelectItem value="alpha_vantage">Alpha Vantage</SelectItem>
                    <SelectItem value="custom">Custom API</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              
              <div>
                <Label htmlFor="base_url">Base URL</Label>
                <Input 
                  {...register('base_url')} 
                  placeholder="https://api.example.com"
                />
                {errors.base_url && (
                  <p className="text-sm text-red-500 mt-1">{errors.base_url.message}</p>
                )}
              </div>
            </div>

            <div>
              <Label htmlFor="api_key">API Key</Label>
              <div className="relative">
                <Input 
                  {...register('api_key')} 
                  type={showApiKey ? 'text' : 'password'}
                  placeholder="Enter your API key"
                />
                <button
                  type="button"
                  onClick={() => setShowApiKey(!showApiKey)}
                  className="absolute right-2 top-1/2 -translate-y-1/2 text-gray-500 hover:text-gray-700"
                >
                  {showApiKey ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                </button>
              </div>
              {errors.api_key && (
                <p className="text-sm text-red-500 mt-1">{errors.api_key.message}</p>
              )}
            </div>

            <div>
              <Label htmlFor="response_format">Response Format</Label>
              <Select 
                value={watch('response_format')} 
                onValueChange={(value) => setValue('response_format', value as any)}
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="json">JSON</SelectItem>
                  <SelectItem value="csv">CSV</SelectItem>
                  <SelectItem value="xml">XML</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </CardContent>
        </Card>

        {/* Rate Limit Configuration */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center space-x-2">
              <Shield className="w-5 h-5" />
              <span>Rate Limit Configuration</span>
            </CardTitle>
            <CardDescription>Set API call frequency limits to avoid triggering provider rate limiting</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <Label htmlFor="rate_limits.requests_per_minute">Requests Per Minute</Label>
                <Input 
                  type="number"
                  {...register('rate_limits.requests_per_minute', { valueAsNumber: true })}
                />
                {errors.rate_limits?.requests_per_minute && (
                  <p className="text-sm text-red-500 mt-1">
                    {errors.rate_limits.requests_per_minute.message}
                  </p>
                )}
              </div>
              
              <div>
                <Label htmlFor="rate_limits.requests_per_day">Daily Limit</Label>
                <Input 
                  type="number"
                  {...register('rate_limits.requests_per_day', { valueAsNumber: true })}
                />
                {errors.rate_limits?.requests_per_day && (
                  <p className="text-sm text-red-500 mt-1">
                    {errors.rate_limits.requests_per_day.message}
                  </p>
                )}
              </div>
              
              <div>
                <Label htmlFor="rate_limits.concurrent_requests">Concurrent Limit</Label>
                <Input 
                  type="number"
                  {...register('rate_limits.concurrent_requests', { valueAsNumber: true })}
                />
                {errors.rate_limits?.concurrent_requests && (
                  <p className="text-sm text-red-500 mt-1">
                    {errors.rate_limits.concurrent_requests.message}
                  </p>
                )}
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Retry Configuration */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center space-x-2">
              <RefreshCw className="w-5 h-5" />
              <span>Retry Configuration</span>
            </CardTitle>
            <CardDescription>Set automatic retry strategy for network exceptions</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <Label htmlFor="retry_config.max_retries">Max Retries</Label>
                <Input 
                  type="number"
                  {...register('retry_config.max_retries', { valueAsNumber: true })}
                />
                {errors.retry_config?.max_retries && (
                  <p className="text-sm text-red-500 mt-1">
                    {errors.retry_config.max_retries.message}
                  </p>
                )}
              </div>
              
              <div>
                <Label htmlFor="retry_config.retry_delay">Retry Delay (ms)</Label>
                <Input 
                  type="number"
                  {...register('retry_config.retry_delay', { valueAsNumber: true })}
                />
                {errors.retry_config?.retry_delay && (
                  <p className="text-sm text-red-500 mt-1">
                    {errors.retry_config.retry_delay.message}
                  </p>
                )}
              </div>
              
              <div>
                <Label htmlFor="retry_config.backoff_multiplier">Backoff Multiplier</Label>
                <Input 
                  type="number"
                  step="0.1"
                  {...register('retry_config.backoff_multiplier', { valueAsNumber: true })}
                />
                {errors.retry_config?.backoff_multiplier && (
                  <p className="text-sm text-red-500 mt-1">
                    {errors.retry_config.backoff_multiplier.message}
                  </p>
                )}
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Timeout Configuration */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center space-x-2">
              <Clock className="w-5 h-5" />
              <span>Timeout Configuration</span>
            </CardTitle>
            <CardDescription>Set timeout duration for API requests</CardDescription>
          </CardHeader>
          <CardContent>
            <div>
              <Label htmlFor="timeout">Timeout (ms)</Label>
              <Input 
                type="number"
                {...register('timeout', { valueAsNumber: true })}
              />
              {errors.timeout && (
                <p className="text-sm text-red-500 mt-1">{errors.timeout.message}</p>
              )}
            </div>
          </CardContent>
        </Card>

        {/* Advanced Configuration */}
        <Card>
          <CardHeader>
            <CardTitle>Advanced Configuration</CardTitle>
            <CardDescription>Custom HTTP headers and query parameters</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div>
              <Label htmlFor="headers">Custom HTTP Headers (JSON format)</Label>
              <Textarea 
                {...register('headers')} 
                placeholder='{"User-Agent": "MyApp/1.0"}'
                rows={3}
              />
              <p className="text-sm text-muted-foreground mt-1">
                Enter custom HTTP headers in JSON format
              </p>
            </div>
            
            <div>
              <Label htmlFor="query_params">Query Parameters (JSON format)</Label>
              <Textarea 
                {...register('query_params')} 
                placeholder='{"format": "json", "version": "v1"}'
                rows={3}
              />
              <p className="text-sm text-muted-foreground mt-1">
                Enter default query parameters in JSON format
              </p>
            </div>
          </CardContent>
        </Card>

        {/* Action Buttons */}
        <div className="flex space-x-4">
          <Button 
            type="submit" 
            disabled={updateConfig.isPending || !isDirty}
            className="flex items-center space-x-2"
          >
            <Save className="w-4 h-4" />
            <span>{updateConfig.isPending ? 'Saving...' : 'Save Configuration'}</span>
          </Button>
          
          <Button 
            type="button"
            variant="outline"
            onClick={handleTestConnection}
            disabled={testConnection.isPending}
            className="flex items-center space-x-2"
          >
            <TestTube2 className="w-4 h-4" />
            <span>
              {testStatus === 'testing' ? 'Testing...' :
               testStatus === 'success' ? 'Connection Successful' :
               testStatus === 'error' ? 'Connection Failed' : 'Test Connection'}
            </span>
          </Button>
        </div>
      </form>
    </div>
  );
}