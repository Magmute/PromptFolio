'use client';

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { AlertCircle } from 'lucide-react';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Skeleton } from '@/components/ui/skeleton';
import ProviderHeader from './provider-header';
import TabNavigation from './tab-navigation';
import OverviewTab from './overview-tab';
import ConfigurationTab from './configuration-tab';
import type { ProviderConfigPublic } from '@/lib/api-types';

interface ProviderDetailClientProps {
  providerId: string;
}

export default function ProviderDetailClient({ providerId }: ProviderDetailClientProps) {
  const [activeTab, setActiveTab] = useState<'overview' | 'configuration'>('overview');
  
  const { data: provider, error, isLoading } = useQuery({
    queryKey: ['provider', providerId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/provider-configs/${providerId}`);
      if (!response.ok) {
        if (response.status === 404) {
          throw new Error('Provider not found');
        }
        throw new Error('Failed to fetch provider details');
      }
      return response.json() as Promise<ProviderConfigPublic>;
    },
  });

  if (isLoading) {
    return <ProviderDetailSkeleton />;
  }

  if (error) {
    return (
      <Alert variant="destructive">
        <AlertCircle className="h-4 w-4" />
        <AlertDescription>
          {error.message === 'Provider not found' 
            ? 'Provider not found. It may have been deleted or you don\'t have access.'
            : 'Failed to load provider details. Please try again.'}
        </AlertDescription>
      </Alert>
    );
  }

  if (!provider) {
    return (
      <Alert variant="destructive">
        <AlertCircle className="h-4 w-4" />
        <AlertDescription>Provider configuration not found</AlertDescription>
      </Alert>
    );
  }

  return (
    <div className="max-w-6xl mx-auto space-y-6">
      <ProviderHeader provider={provider} />
      
      <TabNavigation activeTab={activeTab} onTabChange={setActiveTab} />
      
      <div className="mt-6">
        {activeTab === 'overview' ? (
          <OverviewTab provider={provider} />
        ) : (
          <ConfigurationTab provider={provider} />
        )}
      </div>
    </div>
  );
}

function ProviderDetailSkeleton() {
  return (
    <div className="space-y-6">
      <div className="bg-card rounded-lg p-6 border">
        <Skeleton className="h-8 w-48 mb-2" />
        <Skeleton className="h-4 w-full mb-4" />
        <Skeleton className="h-4 w-32" />
      </div>
      
      <div className="bg-card rounded-lg p-6 border">
        <Skeleton className="h-6 w-24 mb-4" />
        <div className="space-y-3">
          <Skeleton className="h-4 w-full" />
          <Skeleton className="h-4 w-3/4" />
          <Skeleton className="h-4 w-1/2" />
        </div>
      </div>
    </div>
  );
}