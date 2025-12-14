import { Suspense } from 'react';
import { DataSourceDetailClient, DataSourceDetailSkeleton } from '@/components/data-source-detail/data-source-detail-client';
import { Metadata } from 'next';

interface DataSourceDetailPageProps {
  params: {
    projectId: string;
    dataSourceId: string;
  };
}

export async function generateMetadata({ params }: DataSourceDetailPageProps): Promise<Metadata> {
  // Use dynamic metadata with fallback
  return {
    title: 'Data Source Details - PromptFolio',
    description: 'Manage and configure your financial data sources',
  };
}

export default function DataSourceDetailPage({ params }: DataSourceDetailPageProps) {
  const { projectId, dataSourceId } = params;

  return (
    <div className="min-h-screen bg-background">
      <Suspense fallback={<DataSourceDetailSkeleton />}>
        <DataSourceDetailClient 
          dataSourceId={dataSourceId}
          projectId={projectId} 
        />
      </Suspense>
    </div>
  );
}