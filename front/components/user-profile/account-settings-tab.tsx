import { useState } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Settings, Globe, Bell, Mail } from 'lucide-react';

interface AccountSettings {
  timezone: string;
  language: string;
  emailNotifications: boolean;
  pushNotifications: boolean;
  marketingEmails: boolean;
}

const timezones = [
  { value: 'UTC', label: '协调世界时 (UTC)' },
  { value: 'Asia/Shanghai', label: '中国标准时间 (UTC+8)' },
  { value: 'America/New_York', label: '美国东部时间 (UTC-5)' },
  { value: 'Europe/London', label: '英国时间 (UTC+0)' },
  { value: 'Asia/Tokyo', label: '日本标准时间 (UTC+9)' },
];

const languages = [
  { value: 'zh-CN', label: '简体中文' },
  { value: 'en-US', label: 'English (US)' },
  { value: 'ja-JP', label: '日本語' },
  { value: 'ko-KR', label: '한국어' },
];

const mockSettings: AccountSettings = {
  timezone: 'Asia/Shanghai',
  language: 'zh-CN',
  emailNotifications: true,
  pushNotifications: true,
  marketingEmails: false,
};

export default function AccountSettingsTab() {
  const queryClient = useQueryClient();

  const { data: settings } = useQuery({
    queryKey: ['user-settings'],
    queryFn: async () => {
      const response = await fetch('/api/v1/users/me/settings');
      if (!response.ok) throw new Error('获取设置失败');
      return response.json();
    },
    staleTime: 5 * 60 * 1000,
  });

  const updateSettingsMutation = useMutation({
    mutationFn: async (newSettings: Partial<AccountSettings>) => {
      const response = await fetch('/api/v1/users/me/settings', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newSettings),
      });
      
      if (!response.ok) throw new Error('更新设置失败');
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['user-settings'] });
    },
  });

  const handleSettingChange = <K extends keyof AccountSettings>(
    key: K,
    value: AccountSettings[K]
  ) => {
    if (settings) {
      updateSettingsMutation.mutate({ [key]: value });
    }
  };

  const SettingCard = ({ title, icon: Icon, children }: {
    title: string;
    icon: React.ElementType;
    children: React.ReactNode;
  }) => (
    <div className="bg-white rounded-lg border border-gray-200 p-6">
      <div className="flex items-center mb-4">
        <Icon className="w-5 h-5 text-gray-500 mr-2" />
        <h3 className="text-lg font-semibold text-gray-900">{title}</h3>
      </div>
      {children}
    </div>
  );

  const ToggleSetting = ({ label, description, value, onChange }: {
    label: string;
    description: string;
    value: boolean;
    onChange: (value: boolean) => void;
  }) => (
    <div className="flex items-start justify-between py-3">
      <div className="flex-1">
        <p className="text-sm font-medium text-gray-900">{label}</p>
        <p className="text-sm text-gray-500 mt-1">{description}</p>
      </div>
      <label className="relative inline-flex items-center cursor-pointer ml-4">
        <input
          type="checkbox"
          checked={value}
          onChange={(e) => onChange(e.target.checked)}
          className="sr-only peer"
        />
        <div className="w-11 h-6 bg-gray-200 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-blue-600"></div>
      </label>
    </div>
  );

if (!settings) {
    return (
      <div className="space-y-6">
        <div className="flex items-center mb-6">
          <Settings className="w-5 h-5 text-gray-500 mr-2" />
          <h2 className="text-xl font-semibold text-gray-900">账户设置</h2>
        </div>
        <div className="bg-white rounded-lg border border-gray-200 p-6">
          <p className="text-center text-muted-foreground">加载账户设置中...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center mb-6">
        <Settings className="w-5 h-5 text-gray-500 mr-2" />
        <h2 className="text-xl font-semibold text-gray-900">账户设置</h2>
      </div>

      <SettingCard title="时区设置" icon={Globe}>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            选择时区
          </label>
          <select
            value={settings.timezone}
            onChange={(e) => handleSettingChange('timezone', e.target.value)}
            disabled={updateSettingsMutation.isPending}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          >
            {timezones.map((tz) => (
              <option key={tz.value} value={tz.value}>
                {tz.label}
              </option>
            ))}
          </select>
          <p className="mt-2 text-sm text-gray-500">
            当前时间: {new Date().toLocaleString('zh-CN', { timeZone: settings.timezone })}
          </p>
        </div>
      </SettingCard>

      <SettingCard title="语言偏好" icon={Globe}>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            界面语言
          </label>
          <select
            value={settings.language}
            onChange={(e) => handleSettingChange('language', e.target.value)}
            disabled={updateSettingsMutation.isPending}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          >
            {languages.map((lang) => (
              <option key={lang.value} value={lang.value}>
                {lang.label}
              </option>
            ))}
          </select>
        </div>
      </SettingCard>

      <SettingCard title="通知设置" icon={Bell}>
        <div className="space-y-2">
          <ToggleSetting
            label="邮件通知"
            description="接收重要更新和提醒的邮件通知"
            value={settings.emailNotifications}
            onChange={(value) => handleSettingChange('emailNotifications', value)}
          />
          <div className="border-t border-gray-200"></div>
          <ToggleSetting
            label="推送通知"
            description="接收桌面推送通知"
            value={settings.pushNotifications}
            onChange={(value) => handleSettingChange('pushNotifications', value)}
          />
          <div className="border-t border-gray-200"></div>
          <ToggleSetting
            label="营销邮件"
            description="接收产品更新和功能推荐的营销邮件"
            value={settings.marketingEmails}
            onChange={(value) => handleSettingChange('marketingEmails', value)}
          />
        </div>
      </SettingCard>

      {updateSettingsMutation.isPending && (
        <div className="fixed bottom-4 right-4 bg-blue-600 text-white px-4 py-2 rounded-lg shadow-lg">
          正在保存设置...
        </div>
      )}
    </div>
  );
}