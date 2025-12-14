import { Suspense } from 'react';
import { notFound } from 'next/navigation';
import { FinancialDataSourceDetailClient } from '@/components/financial-data-source/financial-ds-detail-client';
import { FinancialDataSourceHeader } from '@/components/financial-data-source/financial-ds-header';

interface FinancialDataSource {
  id: string;
  name: string;
  description: string;
  type: 'financial_api';
  provider: 'tushare' | 'akshare' | 'eastmoney' | 'sina' | 'yahoo' | 'alpha_vantage' | 'custom';
  base_url: string;
  api_key?: string;
  api_key_expires_at?: string;
  supported_products: Array<'stock' | 'fund' | 'futures' | 'options' | 'forex' | 'crypto'>;
  rate_limits: {
    requests_per_minute: number;
    requests_per_day: number;
    concurrent_requests: number;
  };
  timeout: number;
  retry_config: {
    max_retries: number;
    retry_delay: number;
    backoff_multiplier: number;
  };
  headers?: Record<string, string>;
  query_params?: Record<string, string>;
  response_format: 'json' | 'csv' | 'xml';
  field_mapping?: Record<string, string>;
  status: 'active' | 'inactive' | 'expired' | 'error';
  last_health_check: string;
  created_at: string;
  updated_at: string;
  daily_usage?: {
    calls_today: number;
    calls_this_month: number;
    average_response_time: number;
    success_rate: number;
  };
}

// Mock financial data source data
const mockFinancialDataSources: FinancialDataSource[] = [
  {
    id: 'tushare-pro',
    name: 'Tushare Pro',
    description: 'Professional financial data API providing stocks, funds, futures and other financial data services',
    type: 'financial_api',
    provider: 'tushare',
    base_url: 'https://api.tushare.pro',
    api_key: 'demo_key_12345678',
    api_key_expires_at: '2024-12-31',
    supported_products: ['stock', 'fund', 'futures'],
    rate_limits: {
      requests_per_minute: 500,
      requests_per_day: 50000,
      concurrent_requests: 10
    },
    timeout: 30000,
    retry_config: {
      max_retries: 3,
      retry_delay: 1000,
      backoff_multiplier: 2
    },
    headers: {
      'Content-Type': 'application/json'
    },
    response_format: 'json',
    status: 'active',
    last_health_check: '2024-01-15T14:30:00Z',
    created_at: '2024-01-01T00:00:00Z',
    updated_at: '2024-01-15T14:30:00Z',
    daily_usage: {
      calls_today: 1250,
      calls_this_month: 28500,
      average_response_time: 245,
      success_rate: 99.2
    }
  },
  {
    id: 'akshare',
    name: 'AkShare',
    description: 'Python-based financial data interface library providing rich financial data',
    type: 'financial_api',
    provider: 'akshare',
    base_url: 'https://api.akshare.xyz',
    supported_products: ['stock', 'fund', 'futures', 'crypto'],
    rate_limits: {
      requests_per_minute: 200,
      requests_per_day: 20000,
      concurrent_requests: 5
    },
    timeout: 15000,
    retry_config: {
      max_retries: 2,
      retry_delay: 500,
      backoff_multiplier: 1.5
    },
    response_format: 'json',
    status: 'inactive',
    last_health_check: '2024-01-15T14:00:00Z',
    created_at: '2024-01-05T00:00:00Z',
    updated_at: '2024-01-15T14:00:00Z'
  }
];

async function getFinancialDataSource(projectId: string, dataSourceId: string): Promise<FinancialDataSource | null> {
  // Should fetch real data from API
  const dataSource = mockFinancialDataSources.find(ds => ds.id === dataSourceId);
  return dataSource || null;
}

export default async function FinancialDataSourceDetailPage({
  params,
}: {
  params: { projectId: string; dataSourceId: string };
}) {
  const { projectId, dataSourceId } = params;
  
  const dataSource = await getFinancialDataSource(projectId, dataSourceId);
  
  if (!dataSource) {
    notFound();
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Suspense fallback={
        <div className="container mx-auto py-6 max-w-7xl">
          <div className="animate-pulse">
            <div className="h-8 bg-gray-200 rounded w-1/3 mb-4"></div>
            <div className="h-4 bg-gray-200 rounded w-1/2 mb-8"></div>
            <div className="grid grid-cols-4 gap-4 mb-8">
              {[1,2,3,4].map(i => (
                <div key={i} className="h-20 bg-gray-200 rounded"></div>
              ))}
            </div>
            <div className="h-96 bg-gray-200 rounded"></div>
          </div>
        </div>
      }>
        <FinancialDataSourceDetailClient 
          dataSource={dataSource} 
          projectId={projectId} 
        />
      </Suspense>
    </div>
  );
}