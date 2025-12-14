'use client';

import { useState } from 'react';
import { FinancialDataSourceHeader } from './financial-ds-header';
import { FinancialOverviewTab } from './financial-overview-tab';
import { FinancialApiConfigTab } from './financial-api-config-tab';
import { FinancialDataQualityTab } from './financial-data-quality-tab';
import { FinancialApiHistoryTab } from './financial-api-history-tab';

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

interface FinancialDataSourceDetailClientProps {
  dataSource: FinancialDataSource;
  projectId: string;
}

export function FinancialDataSourceDetailClient({ 
  dataSource, 
  projectId 
}: FinancialDataSourceDetailClientProps) {
  const [activeTab, setActiveTab] = useState<'overview' | 'config' | 'quality' | 'history'>('overview');

  const tabs = [
    { id: 'overview', label: '概览', icon: '📊', description: '数据源状态和基本统计' },
    { id: 'config', label: 'API配置', icon: '⚙️', description: '配置API连接参数' },
    { id: 'quality', label: '数据质量', icon: '✅', description: '监控数据质量和完整性' },
    { id: 'history', label: '调用历史', icon: '📈', description: '查看API调用记录和分析' },
  ];

  return (
    <div className="container mx-auto py-6 max-w-7xl">
      <FinancialDataSourceHeader dataSource={dataSource} projectId={projectId} />

      {/* 标签页导航 */}
      <div className="border-b mb-6">
        <nav className="-mb-px flex space-x-8">
          {tabs.map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id as any)}
              className={`py-2 px-1 border-b-2 font-medium text-sm transition-colors flex items-center ${
                activeTab === tab.id
                  ? 'border-primary text-primary'
                  : 'border-transparent text-muted-foreground hover:text-foreground'
              }`}
            >
              <span className="mr-2">{tab.icon}</span>
              <div>
                <div>{tab.label}</div>
                <div className="text-xs text-muted-foreground">{tab.description}</div>
              </div>
            </button>
          ))}
        </nav>
      </div>

      {/* 标签页内容 */}
      <div className="mt-6">
        {activeTab === 'overview' && (
          <FinancialOverviewTab dataSource={dataSource} projectId={projectId} />
        )}
        {activeTab === 'config' && (
          <FinancialApiConfigTab dataSource={dataSource} projectId={projectId} />
        )}
        {activeTab === 'quality' && (
          <FinancialDataQualityTab dataSourceId={dataSource.id} projectId={projectId} />
        )}
        {activeTab === 'history' && (
          <FinancialApiHistoryTab dataSourceId={dataSource.id} projectId={projectId} />
        )}
      </div>
    </div>
  );
}