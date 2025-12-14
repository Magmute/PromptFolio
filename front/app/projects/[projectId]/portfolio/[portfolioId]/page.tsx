import { notFound } from 'next/navigation';
import { Suspense } from 'react';
import PortfolioDetailClient from '@/components/portfolio-detail/portfolio-detail-client';

interface PortfolioDetailPageProps {
  params: {
    projectId: string;
    portfolioId: string;
  };
}

export default async function PortfolioDetailPage({ params }: PortfolioDetailPageProps) {
  const { projectId, portfolioId } = params;

  if (!projectId || !portfolioId) {
    notFound();
  }

  return (
    <div className="container mx-auto py-6 px-4">
      <Suspense fallback={<PortfolioDetailSkeleton />}>
        <PortfolioDetailClient projectId={projectId} portfolioId={portfolioId} />
      </Suspense>
    </div>
  );
}

function PortfolioDetailSkeleton() {
  return (
    <div className="space-y-6">
      <div className="bg-card rounded-lg p-6 border">
        <div className="h-8 w-48 bg-muted animate-pulse rounded mb-2"></div>
        <div className="h-4 w-full bg-muted animate-pulse rounded mb-4"></div>
        <div className="h-4 w-32 bg-muted animate-pulse rounded"></div>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="h-24 bg-muted animate-pulse rounded"></div>
        <div className="h-24 bg-muted animate-pulse rounded"></div>
        <div className="h-24 bg-muted animate-pulse rounded"></div>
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