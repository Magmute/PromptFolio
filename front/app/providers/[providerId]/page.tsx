import { notFound } from 'next/navigation';
import { Suspense } from 'react';
import ProviderDetailClient from '@/components/provider-detail/provider-detail-client';

interface ProviderDetailPageProps {
  params: {
    providerId: string;
  };
}

export default async function ProviderDetailPage({ params }: ProviderDetailPageProps) {
  const { providerId } = params;

  // Server-side validation
  if (!providerId) {
    notFound();
  }

  return (
    <div className="container mx-auto py-6 px-4">
      <Suspense fallback={<ProviderDetailSkeleton />}>
        <ProviderDetailClient providerId={providerId} />
      </Suspense>
    </div>
  );
}

function ProviderDetailSkeleton() {
  return (
    <div className="space-y-6">
      <div className="bg-card rounded-lg p-6 border">
        <div className="h-8 w-48 bg-muted animate-pulse rounded mb-2"></div>
        <div className="h-4 w-full bg-muted animate-pulse rounded mb-4"></div>
        <div className="h-4 w-32 bg-muted animate-pulse rounded"></div>
      </div>
      
      <div className="bg-card rounded-lg p-6 border">
        <div className="h-6 w-24 bg-muted animate-pulse rounded mb-4"></div>
        <div className="space-y-3">
          <div className="h-4 w-full bg-muted animate-pulse rounded"></div>
          <div className="h-4 w-3/4 bg-muted animate-pulse rounded"></div>
          <div className="h-4 w-1/2 bg-muted animate-pulse rounded"></div>
        </div>
      </div>
    </div>
  );
}