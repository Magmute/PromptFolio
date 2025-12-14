import { formatDistanceToNow } from 'date-fns';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Edit, Save, X, Trash2, Settings } from 'lucide-react';
import { ProviderConfigPublic } from '@/lib/api-types';
import { useState } from 'react';
import { Input } from '@/components/ui/input';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useRouter } from 'next/navigation';
import Link from 'next/link';

interface ProviderHeaderProps {
  provider: ProviderConfigPublic;
}

export default function ProviderHeader({ provider }: ProviderHeaderProps) {
  const queryClient = useQueryClient();
  const router = useRouter();
  const [isEditing, setIsEditing] = useState(false);
  const [name, setName] = useState(provider.name);

  const updateProviderMutation = useMutation({
    mutationFn: async (data: { name: string }) => {
      const response = await fetch(`/api/v1/provider-configs/${provider.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });
      
      if (!response.ok) {
        throw new Error('Failed to update provider');
      }
      
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['provider', provider.id] });
      setIsEditing(false);
    },
  });

  const deleteProviderMutation = useMutation({
    mutationFn: async () => {
      const response = await fetch(`/api/v1/provider-configs/${provider.id}`, {
        method: 'DELETE',
      });
      
      if (!response.ok) {
        throw new Error('Failed to delete provider');
      }
      
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['providers'] });
      router.push('/providers');
    },
  });

  const handleSave = () => {
    updateProviderMutation.mutate({ name });
  };

  const handleCancel = () => {
    setName(provider.name);
    setIsEditing(false);
  };

  const handleDelete = () => {
    if (window.confirm('Are you sure you want to delete this provider? This action cannot be undone.')) {
      deleteProviderMutation.mutate();
    }
  };

  const getStatusBadge = (status: string) => {
    const statusClass = status === 'active' ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800';
    return (
      <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${statusClass}`}>
        {status}
      </span>
    );
  };

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-2">
        <Link 
          href="/providers" 
          className="text-muted-foreground hover:text-foreground transition-colors"
        >
          ← Back to Providers
        </Link>
      </div>
      
      <Card>
        <CardHeader>
          <div className="flex items-start justify-between">
            <div className="flex items-start gap-4 flex-1">
              <div className="w-12 h-12 rounded-lg bg-blue-100 flex items-center justify-center">
                <Settings className="w-6 h-6 text-blue-600" />
              </div>
              
              <div className="flex-1 space-y-2">
                {isEditing ? (
                  <Input
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    className="text-2xl font-bold"
                    placeholder="Provider name"
                  />
                ) : (
                  <div>
                    <CardTitle className="text-2xl font-bold">{provider.name}</CardTitle>
                    <CardDescription className="mt-1">
                      {provider.name} Provider Configuration
                    </CardDescription>
                  </div>
                )}
                
                <div className="flex items-center gap-2">
                  {getStatusBadge(provider.status)}
                </div>
              </div>
            </div>
            
            <div className="flex items-center gap-2">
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
                <div className="flex gap-1">
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={() => setIsEditing(true)}
                    className="h-8 px-2"
                  >
                    <Edit className="h-4 w-4" />
                  </Button>
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={handleDelete}
                    disabled={deleteProviderMutation.isPending}
                    className="h-8 px-2 text-destructive hover:text-destructive"
                  >
                    <Trash2 className="h-4 w-4" />
                  </Button>
                </div>
              )}
            </div>
          </div>
        </CardHeader>
        
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
            <div>
              <span className="text-muted-foreground">Created:</span>
              <p className="font-medium">
                {formatDistanceToNow(new Date(provider.created_at || ''), { addSuffix: true })}
              </p>
            </div>
            <div>
              <span className="text-muted-foreground">Updated:</span>
              <p className="font-medium">
                {formatDistanceToNow(new Date(provider.updated_at || ''), { addSuffix: true })}
              </p>
            </div>
            <div>
              <span className="text-muted-foreground">Provider Type:</span>
              <p className="font-medium">{provider.name}</p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}