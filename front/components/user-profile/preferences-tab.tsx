import { useState } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Palette, Eye, Layout, Zap, Volume2, Moon } from 'lucide-react';

interface UserPreferences {
  theme: 'light' | 'dark' | 'auto';
  compactMode: boolean;
  showTooltips: boolean;
  autoSave: boolean;
  sidebarCollapsed: boolean;
  animations: boolean;
  soundEnabled: boolean;
  reducedMotion: boolean;
}

const mockPreferences: UserPreferences = {
  theme: 'auto',
  compactMode: false,
  showTooltips: true,
  autoSave: true,
  sidebarCollapsed: false,
  animations: true,
  soundEnabled: false,
  reducedMotion: false,
};

export default function PreferencesTab() {
  const queryClient = useQueryClient();

  const { data: preferences } = useQuery({
    queryKey: ['user-preferences'],
    queryFn: async () => {
      const response = await fetch('/api/v1/users/me/preferences');
      if (!response.ok) throw new Error('获取偏好设置失败');
      return response.json();
    },
    staleTime: 5 * 60 * 1000,
  });

  const updatePreferencesMutation = useMutation({
    mutationFn: async (newPreferences: Partial<UserPreferences>) => {
      const response = await fetch('/api/v1/users/me/preferences', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newPreferences),
      });
      
      if (!response.ok) throw new Error('更新偏好设置失败');
      return response.json();
    },
    onSuccess: (data) => {
      queryClient.invalidateQueries({ queryKey: ['user-preferences'] });
      
      // 应用主题变化
      if (data.theme) {
        document.documentElement.classList.remove('light', 'dark');
        if (data.theme === 'auto') {
          const systemTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
          document.documentElement.classList.add(systemTheme);
        } else {
          document.documentElement.classList.add(data.theme);
        }
      }
    },
  });

  const handlePreferenceChange = <K extends keyof UserPreferences>(
    key: K,
    value: UserPreferences[K]
  ) => {
    if (preferences) {
      updatePreferencesMutation.mutate({ [key]: value });
    }
  };

  const togglePreference = (key: keyof UserPreferences) => {
    if (preferences) {
      handlePreferenceChange(key, !preferences[key]);
    }
  };

  const PreferenceCard = ({ title, icon: Icon, children }: {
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

  const ThemeSelector = () => (
    <div>
      <label className="block text-sm font-medium text-gray-700 mb-3">
        主题偏好
      </label>
      <div className="grid grid-cols-3 gap-3">
        {[
          { value: 'light', label: '浅色', icon: '☀️' },
          { value: 'dark', label: '深色', icon: '🌙' },
          { value: 'auto', label: '跟随系统', icon: '🔄' },
        ].map((theme) => (
          <label
            key={theme.value}
            className={`relative flex flex-col items-center p-4 rounded-lg border-2 cursor-pointer transition-all ${
              preferences.theme === theme.value
                ? 'border-blue-500 bg-blue-50'
                : 'border-gray-200 hover:border-gray-300'
            }`}
          >
            <input
              type="radio"
              name="theme"
              value={theme.value}
              checked={preferences.theme === theme.value}
              onChange={(e) => handlePreferenceChange('theme', e.target.value as UserPreferences['theme'])}
              className="sr-only"
            />
            <div className="text-2xl mb-2">{theme.icon}</div>
            <span className="text-sm font-medium">{theme.label}</span>
          </label>
        ))}
      </div>
    </div>
  );

  const ToggleSetting = ({ label, description, value, onChange, icon: Icon }: {
    label: string;
    description: string;
    value: boolean;
    onChange: (value: boolean) => void;
    icon?: React.ElementType;
  }) => (
    <div className="flex items-start justify-between py-3">
      <div className="flex items-start">
        {Icon && <Icon className="w-4 h-4 text-gray-400 mr-2 mt-0.5" />}
        <div>
          <p className="text-sm font-medium text-gray-900">{label}</p>
          <p className="text-sm text-gray-500 mt-0.5">{description}</p>
        </div>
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

if (!preferences) {
    return (
      <div className="space-y-6">
        <div className="flex items-center mb-6">
          <Palette className="w-5 h-5 text-gray-500 mr-2" />
          <h2 className="text-xl font-semibold text-gray-900">偏好配置</h2>
        </div>
        <div className="bg-white rounded-lg border border-gray-200 p-6">
          <p className="text-center text-muted-foreground">加载偏好配置中...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center mb-6">
        <Palette className="w-5 h-5 text-gray-500 mr-2" />
        <h2 className="text-xl font-semibold text-gray-900">偏好配置</h2>
      </div>

      <PreferenceCard title="界面主题" icon={Moon}>
        <ThemeSelector />
      </PreferenceCard>

      <PreferenceCard title="界面布局" icon={Layout}>
        <div className="space-y-2">
          <ToggleSetting
            label="紧凑模式"
            description="减少界面元素间距，显示更多内容"
            value={preferences.compactMode}
            onChange={(value) => handlePreferenceChange('compactMode', value)}
            icon={Zap}
          />
          <div className="border-t border-gray-200"></div>
          <ToggleSetting
            label="侧边栏自动折叠"
            description="在小屏幕设备上自动折叠侧边栏"
            value={preferences.sidebarCollapsed}
            onChange={(value) => handlePreferenceChange('sidebarCollapsed', value)}
          />
        </div>
      </PreferenceCard>

      <PreferenceCard title="交互体验" icon={Eye}>
        <div className="space-y-2">
          <ToggleSetting
            label="显示工具提示"
            description="鼠标悬停时显示功能说明"
            value={preferences.showTooltips}
            onChange={(value) => handlePreferenceChange('showTooltips', value)}
          />
          <div className="border-t border-gray-200"></div>
          <ToggleSetting
            label="自动保存"
            description="自动保存表单和编辑内容"
            value={preferences.autoSave}
            onChange={(value) => handlePreferenceChange('autoSave', value)}
          />
          <div className="border-t border-gray-200"></div>
          <ToggleSetting
            label="动画效果"
            description="启用页面过渡和交互动画"
            value={preferences.animations}
            onChange={(value) => handlePreferenceChange('animations', value)}
          />
          <div className="border-t border-gray-200"></div>
          <ToggleSetting
            label="减少动画"
            description="禁用复杂动画，提高性能"
            value={preferences.reducedMotion}
            onChange={(value) => handlePreferenceChange('reducedMotion', value)}
          />
          <div className="border-t border-gray-200"></div>
          <ToggleSetting
            label="声音反馈"
            description="启用操作音效"
            value={preferences.soundEnabled}
            onChange={(value) => handlePreferenceChange('soundEnabled', value)}
            icon={Volume2}
          />
        </div>
      </PreferenceCard>

      {updatePreferencesMutation.isPending && (
        <div className="fixed bottom-4 right-4 bg-blue-600 text-white px-4 py-2 rounded-lg shadow-lg">
          正在保存偏好...
        </div>
      )}
    </div>
  );
}