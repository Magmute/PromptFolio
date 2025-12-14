'use client';

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { DataSourceHeader } from './data-source-header';
import { ConfigDocsTab } from './config-docs-tab';
import { Tabs, TabsList, TabsTrigger, TabsContent } from '@/components/ui/tabs';
import { Skeleton } from '@/components/ui/skeleton';
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import type { DataSourcePublic } from '@/lib/api-types';

interface DataSourceDetailClientProps {
  dataSourceId: string;
  projectId: string;
}

export function DataSourceDetailClient({ dataSourceId, projectId }: DataSourceDetailClientProps) {
  const [activeTab, setActiveTab] = useState('config-docs');

  const { data: dataSource, isLoading, error } = useQuery({
    queryKey: ['dataSource', projectId, dataSourceId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSourceId}`);
      if (!response.ok) {
        throw new Error('Failed to fetch data source');
      }
      return response.json() as Promise<DataSourcePublic>;
    },
  });

  if (isLoading) {
    return <DataSourceDetailSkeleton />;
  }

  if (error || !dataSource) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-6">
        <div className="text-center py-12">
          <h2 className="text-2xl font-bold mb-2">Data Source Not Found</h2>
          <p className="text-muted-foreground mb-4">
            {error instanceof Error ? error.message : 'The requested data source could not be found.'}
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto space-y-8 px-4 py-6">
      <DataSourceHeader dataSource={dataSource} projectId={projectId} />
      
      <div className="mt-8">
        <ConfigDocsTab dataSource={dataSource} projectId={projectId} />
      </div>
    </div>
  );
}

// Loading skeleton component following card style specifications
export function DataSourceDetailSkeleton() {
  return (
    <div className="max-w-7xl mx-auto space-y-8 px-4 py-6">
      {/* Header Skeleton */}
      <div className="space-y-6">
        <div className="flex items-center">
          <Skeleton className="h-9 w-24" />
        </div>
        
        {/* Metrics Cards Skeleton */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
          {[1, 2, 3, 4].map((i) => (
            <Card key={i} className="hover:shadow-md transition-shadow">
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <Skeleton className="h-4 w-20 mb-2" />
                    <Skeleton className="h-6 w-16" />
                  </div>
                  <Skeleton className="h-8 w-8 rounded-full" />
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
      
      {/* Content Skeleton */}
      <div className="mt-8 space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {[1, 2, 3].map((i) => (
            <Card key={i} className="hover:shadow-md transition-shadow">
              <CardHeader className="pb-3">
                <div className="flex items-center gap-3">
                  <Skeleton className="h-6 w-6 rounded-full" />
                  <Skeleton className="h-5 w-28" />
                </div>
                <Skeleton className="h-4 w-40 mt-2" />
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  <div className="flex justify-between items-center">
                    <Skeleton className="h-4 w-16" />
                    <Skeleton className="h-6 w-12" />
                  </div>
                  <div className="flex justify-between items-center">
                    <Skeleton className="h-4 w-20" />
                    <Skeleton className="h-6 w-16" />
                  </div>
                  <div className="flex justify-between items-center">
                    <Skeleton className="h-4 w-18" />
                    <Skeleton className="h-6 w-14" />
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </div>
  );
}