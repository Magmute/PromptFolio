"use client";

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Card, CardContent } from '@/components/ui/card';
import { ArrowLeft } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { useRouter } from 'next/navigation';
import { ConfigTab } from './config-tab';

interface RealizedGain {
  ticker: string;
  long: number;
  short: number;
}

interface PortfolioPosition {
  ticker: string;
  long: number;
  short: number;
  long_cost_basis: number;
  short_cost_basis: number;
  short_margin_used: number;
}

interface Portfolio {
  id: string;
  name: string;
  description?: string;
  cash: number;
  margin_requirement: number;
  margin_used: number;
  positions: PortfolioPosition[];
  realized_gains: RealizedGain[];
  status?: string;
  created_at?: string;
  updated_at?: string;
  project_id?: string;
}

interface PortfolioDetailClientProps {
  projectId: string;
  portfolioId: string;
}

export default function PortfolioDetailClient({ projectId, portfolioId }: PortfolioDetailClientProps) {
  const router = useRouter();

  const { data: portfolio, isLoading, error } = useQuery({
    queryKey: ['portfolio', projectId, portfolioId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios/${portfolioId}`);
      if (!response.ok) throw new Error('Failed to fetch portfolio');
      return response.json();
    },
  });

  if (isLoading) {
    return (
      <div className="space-y-6">
        <div className="bg-card rounded-lg p-6 border">
          <div className="h-8 w-48 bg-muted animate-pulse rounded mb-2"></div>
          <div className="h-4 w-full bg-muted animate-pulse rounded mb-4"></div>
          <div className="h-4 w-32 bg-muted animate-pulse rounded"></div>
        </div>
      </div>
    );
  }

  if (error || !portfolio) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold mb-2">Portfolio Not Found</h2>
        <p className="text-muted-foreground mb-4">
          The portfolio you are looking for does not exist or you do not have access.
        </p>
        <Button onClick={() => router.back()}>
          <ArrowLeft className="w-4 h-4 mr-2" />
          Back
        </Button>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Simplified header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => router.push(`/projects/${projectId}/portfolio`)}
            className="flex items-center space-x-2"
          >
            <ArrowLeft className="w-4 h-4" />
            <span>Back to List</span>
          </Button>
          <div>
            <h1 className="text-3xl font-bold">{portfolio.name}</h1>
            <p className="text-muted-foreground">Portfolio Configuration Management</p>
          </div>
        </div>
      </div>

      {/* Configuration content */}
      <Card>
        <CardContent className="p-6">
          <ConfigTab portfolio={portfolio} projectId={projectId} />
        </CardContent>
      </Card>
    </div>
  );
}