import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { Badge } from '@/components/ui/badge';
import { Edit, Save, X, Eye, EyeOff, Copy, Check } from 'lucide-react';
import { ProviderConfigPublic } from '@/lib/api-types';
import { useState } from 'react';
import { useMutation, useQueryClient } from '@tanstack/react-query';

interface ConfigurationTabProps {
  provider: ProviderConfigPublic;
}

export default function ConfigurationTab({ provider }: ConfigurationTabProps) {
  const queryClient = useQueryClient();
  const [isEditing, setIsEditing] = useState(false);
  const [showApiKey, setShowApiKey] = useState(false);
  const [copiedField, setCopiedField] = useState<string | null>(null);
  const [formData, setFormData] = useState({
    name: provider.name || '',
    base_url: provider.base_url || '',
    api_key: provider.api_key || '',
    default_model: provider.default_model || '',
  });

  const updateProviderMutation = useMutation({
    mutationFn: async (data: { 
      name?: string; 
      base_url?: string; 
      api_key?: string; 
      default_model?: string; 
    }) => {
      const response = await fetch(`/api/v1/provider-configs/${provider.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });
      
      if (!response.ok) {
        throw new Error('Failed to update provider configuration');
      }
      
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['provider', provider.id] });
      setIsEditing(false);
    },
  });

  const handleSave = () => {
    updateProviderMutation.mutate({
      name: formData.name,
      base_url: formData.base_url,
      api_key: formData.api_key,
      default_model: formData.default_model,
    });
  };

  const handleCancel = () => {
    setFormData({
      name: provider.name || '',
      base_url: provider.base_url || '',
      api_key: provider.api_key || '',
      default_model: provider.default_model || '',
    });
    setIsEditing(false);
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

  return (
    <div className="space-y-6">
      {/* Configuration Section */}
      <Card>
        <CardHeader className="flex flex-row items-start justify-between">
          <div>
            <CardTitle>Configuration</CardTitle>
            <CardDescription>
              Provider configuration settings
            </CardDescription>
          </div>
          {isEditing ? (
            <div className="flex gap-1">
              <Button
                variant="ghost"
                size="sm"
                onClick={handleSave}
                disabled={updateProviderMutation.isPending}
                className="h-8 px-2"
              >
                {updateProviderMutation.isPending ? (
                  <div className="animate-spin h-4 w-4 border-2 border-current border-t-transparent rounded-full" />
                ) : (
                  <Save className="h-4 w-4" />
                )}
              </Button>
              <Button
                variant="ghost"
                size="sm"
                onClick={handleCancel}
                disabled={updateProviderMutation.isPending}
                className="h-8 px-2"
              >
                <X className="h-4 w-4" />
              </Button>
            </div>
          ) : (
            <Button
              variant="ghost"
              size="sm"
              onClick={() => setIsEditing(true)}
              className="h-8 px-2"
            >
              <Edit className="h-4 w-4" />
            </Button>
          )}
        </CardHeader>
        <CardContent>
          {isEditing ? (
            <div className="space-y-4">
              <div className="space-y-2">
                <label className="text-sm font-medium">Name</label>
                <Input
                  value={formData.name}
                  onChange={(e) => setFormData(prev => ({ ...prev, name: e.target.value }))}
                  placeholder="Provider name"
                />
              </div>
              
              <div className="space-y-2">
                <label className="text-sm font-medium">Base URL</label>
                <Input
                  value={formData.base_url}
                  onChange={(e) => setFormData(prev => ({ ...prev, base_url: e.target.value }))}
                  placeholder="https://api.provider.com"
                />
              </div>
              
              <div className="space-y-2">
                <label className="text-sm font-medium">Default Model</label>
                <Input
                  value={formData.default_model}
                  onChange={(e) => setFormData(prev => ({ ...prev, default_model: e.target.value }))}
                  placeholder="gpt-4"
                />
              </div>
            </div>
          ) : (
            <div className="space-y-4">
              <div>
                <span className="text-sm font-medium text-muted-foreground">Name</span>
                <p className="text-sm mt-1">{provider.name}</p>
              </div>
              
              <div>
                <span className="text-sm font-medium text-muted-foreground">Base URL</span>
                <p className="text-sm font-mono mt-1">{provider.base_url || 'Not configured'}</p>
              </div>
              
              <div>
                <span className="text-sm font-medium text-muted-foreground">Default Model</span>
                <p className="text-sm mt-1">{provider.default_model || 'Not configured'}</p>
              </div>
            </div>
          )}
        </CardContent>
      </Card>

      {/* API Key Section */}
      <Card>
        <CardHeader className="flex flex-row items-start justify-between">
          <div>
            <CardTitle>API Key</CardTitle>
            <CardDescription>
              Authentication key for {provider.name} provider
            </CardDescription>
          </div>
          {isEditing ? (
            <div className="flex gap-1">
              <Button
                variant="ghost"
                size="sm"
                onClick={handleSave}
                disabled={updateProviderMutation.isPending}
                className="h-8 px-2"
              >
                {updateProviderMutation.isPending ? (
                  <div className="animate-spin h-4 w-4 border-2 border-current border-t-transparent rounded-full" />
                ) : (
                  <Save className="h-4 w-4" />
                )}
              </Button>
              <Button
                variant="ghost"
                size="sm"
                onClick={handleCancel}
                disabled={updateProviderMutation.isPending}
                className="h-8 px-2"
              >
                <X className="h-4 w-4" />
              </Button>
            </div>
          ) : (
            <Button
              variant="ghost"
              size="sm"
              onClick={() => setIsEditing(true)}
              className="h-8 px-2"
            >
              <Edit className="h-4 w-4" />
            </Button>
          )}
        </CardHeader>
        <CardContent>
          {isEditing ? (
            <div className="space-y-2">
              <Input
                type={showApiKey ? 'text' : 'password'}
                value={formData.api_key}
                onChange={(e) => setFormData(prev => ({ ...prev, api_key: e.target.value }))}
                placeholder="Enter API key"
                className="font-mono"
              />
              <div className="flex items-center gap-2">
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => setShowApiKey(!showApiKey)}
                >
                  {showApiKey ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                  {showApiKey ? 'Hide' : 'Show'}
                </Button>
              </div>
            </div>
          ) : (
            <div className="space-y-2">
              {provider.api_key ? (
                <div className="flex items-center gap-2">
                  <code className="bg-muted px-2 py-1 rounded text-sm font-mono">
                    {showApiKey ? provider.api_key : '••••••••••••••••'}
                  </code>
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => setShowApiKey(!showApiKey)}
                  >
                    {showApiKey ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                  </Button>
                  {showApiKey && (
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => copyToClipboard(provider.api_key!, 'api_key')}
                    >
                      {copiedField === 'api_key' ? <Check className="h-4 w-4" /> : <Copy className="h-4 w-4" />}
                    </Button>
                  )}
                </div>
              ) : (
                <Badge variant="outline" className="text-muted-foreground">
                  No API key configured
                </Badge>
              )}
            </div>
          )}
        </CardContent>
      </Card>

      {/* Provider Documentation */}
      <Card>
        <CardHeader>
          <CardTitle>Provider Documentation</CardTitle>
          <CardDescription>
            Learn more about configuring {provider.name}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-2">
            <p className="text-sm text-muted-foreground">
              For detailed configuration instructions and API documentation, please refer to the official {provider.name} documentation.
            </p>
            <div className="flex gap-2">
              <Button variant="outline" size="sm" asChild>
                <a href="#" target="_blank" rel="noopener noreferrer">
                  View Documentation
                </a>
              </Button>
              <Button variant="outline" size="sm" asChild>
                <a href="#" target="_blank" rel="noopener noreferrer">
                  API Reference
                </a>
              </Button>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}