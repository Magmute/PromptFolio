'use client';

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { UserProfileHeader } from './user-profile-header';
import PersonalInfoTab from './personal-info-tab';
import AccountSettingsTab from './account-settings-tab';
import PreferencesTab from './preferences-tab';
import SecurityTab from './security-tab';
import { Card } from '@/components/ui/card';
import { toast } from 'sonner';

interface UserProfile {
  id: string;
  email: string;
  username: string;
  displayName: string;
  avatar?: string;
  bio?: string;
  phone?: string;
  location?: string;
  website?: string;
  github?: string;
  linkedin?: string;
  settings: {
    timezone: string;
    language: string;
    dateFormat: string;
    timeFormat: '12h' | '24h';
  };
  notifications: {
    email: {
      marketing: boolean;
      productUpdates: boolean;
      weeklyDigest: boolean;
      comments: boolean;
    };
    push: {
      enabled: boolean;
      newProjects: boolean;
      systemAlerts: boolean;
    };
  };
  preferences: {
    theme: 'light' | 'dark' | 'system';
    compactMode: boolean;
    showHints: boolean;
    defaultProjectView: 'grid' | 'list';
    itemsPerPage: number;
  };
  security: {
    lastPasswordChange: string;
    twoFactorEnabled: boolean;
    recoveryEmail?: string;
    backupCodesGenerated: boolean;
  };
  stats: {
    joinDate: string;
    lastLogin: string;
    totalProjects: number;
    totalStrategies: number;
    totalDataSources: number;
  };
  recentActivities: Array<{
    id: string;
    type: string;
    description: string;
    timestamp: string;
    metadata?: Record<string, any>;
  }>;
}

// 模拟数据
const mockUserProfile: UserProfile = {
  id: 'user_123',
  email: 'user@example.com',
  username: 'quant_trader_2024',
  displayName: '量化交易员',
  avatar: 'https://images.unsplash.com/photo-1633332755192-727a05c4013d?w=400&h=400&fit=crop&crop=face',
  bio: '专注于量化交易和金融数据分析，热爱金融科技和创新。擅长策略开发和风险管理。',
  phone: '+86 138-0000-0000',
  location: '上海市浦东新区',
  website: 'https://github.com/quant-trader',
  github: 'https://github.com/quant-trader',
  linkedin: 'https://linkedin.com/in/quant-trader',
  settings: {
    timezone: 'Asia/Shanghai',
    language: 'zh-CN',
    dateFormat: 'YYYY-MM-DD',
    timeFormat: '24h',
  },
  notifications: {
    email: {
      marketing: false,
      productUpdates: true,
      weeklyDigest: true,
      comments: true,
    },
    push: {
      enabled: true,
      newProjects: true,
      systemAlerts: true,
    },
  },
  preferences: {
    theme: 'system',
    compactMode: false,
    showHints: true,
    defaultProjectView: 'grid',
    itemsPerPage: 20,
  },
  security: {
    lastPasswordChange: '2024-01-15T08:30:00Z',
    twoFactorEnabled: true,
    recoveryEmail: 'backup@example.com',
    backupCodesGenerated: true,
  },
  stats: {
    joinDate: '2023-06-15T10:00:00Z',
    lastLogin: '2024-01-19T14:30:00Z',
    totalProjects: 12,
    totalStrategies: 35,
    totalDataSources: 8,
  },
  recentActivities: [
    {
      id: 'activity_1',
      type: 'project_created',
      description: '创建了新的量化项目 "A股多因子策略"',
      timestamp: '2024-01-19T10:30:00Z',
      metadata: { projectName: 'A股多因子策略' },
    },
    {
      id: 'activity_2',
      type: 'strategy_updated',
      description: '更新了策略 "MACD均线交叉" 的参数配置',
      timestamp: '2024-01-18T16:45:00Z',
      metadata: { strategyName: 'MACD均线交叉' },
    },
    {
      id: 'activity_3',
      type: 'data_source_added',
      description: '添加了新的数据源 "Tushare Pro"',
      timestamp: '2024-01-17T09:20:00Z',
      metadata: { dataSourceName: 'Tushare Pro' },
    },
  ],
};

export function UserProfileDetailClient() {
  const [activeTab, setActiveTab] = useState('personal');

  const { data: profile, isLoading, refetch } = useQuery({
    queryKey: ['user-profile'],
    queryFn: async () => {
      // 这里应该是实际的API调用
      // const response = await fetch('/api/v1/users/me/profile');
      // return response.json();
      
      // 暂时返回模拟数据
      return mockUserProfile;
    },
    staleTime: 5 * 60 * 1000, // 5分钟缓存
  });

  if (isLoading) {
    return (
      <div className="space-y-6">
        <Card className="h-32 animate-pulse bg-muted/50" />
        <Card className="h-96 animate-pulse bg-muted/50" />
      </div>
    );
  }

  if (!profile) {
    return (
      <Card className="p-6">
        <p className="text-center text-muted-foreground">未能加载用户资料</p>
      </Card>
    );
  }

  return (
    <div className="space-y-6">
      <UserProfileHeader profile={profile} onRefresh={() => refetch()} />
      
      <Tabs value={activeTab} onValueChange={setActiveTab} className="w-full">
        <TabsList className="grid w-full grid-cols-4 lg:grid-cols-4">
          <TabsTrigger value="personal" className="text-sm">
            个人信息
          </TabsTrigger>
          <TabsTrigger value="settings" className="text-sm">
            账户设置
          </TabsTrigger>
          <TabsTrigger value="preferences" className="text-sm">
            偏好配置
          </TabsTrigger>
          <TabsTrigger value="security" className="text-sm">
            安全中心
          </TabsTrigger>
        </TabsList>

        <TabsContent value="personal" className="mt-6">
          <PersonalInfoTab />
        </TabsContent>

        <TabsContent value="settings" className="mt-6">
          <AccountSettingsTab />
        </TabsContent>

        <TabsContent value="preferences" className="mt-6">
          <PreferencesTab />
        </TabsContent>

        <TabsContent value="security" className="mt-6">
          <SecurityTab />
        </TabsContent>
      </Tabs>
    </div>
  );
}