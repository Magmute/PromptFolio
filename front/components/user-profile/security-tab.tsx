import { useState } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Shield, Lock, Smartphone, History, AlertTriangle, CheckCircle } from 'lucide-react';

interface SecuritySettings {
  twoFactorEnabled: boolean;
  twoFactorMethod: 'authenticator' | 'sms' | 'email';
  passwordLastChanged: string;
  deviceCount: number;
  lastLogin: string;
  lastLoginLocation: string;
  suspiciousActivity: boolean;
  backupCodesGenerated: boolean;
}

interface LoginHistory {
  id: string;
  timestamp: string;
  location: string;
  device: string;
  ip: string;
  success: boolean;
}

const mockSecuritySettings: SecuritySettings = {
  twoFactorEnabled: true,
  twoFactorMethod: 'authenticator',
  passwordLastChanged: '2024-01-15',
  deviceCount: 3,
  lastLogin: '2024-01-20T10:30:00Z',
  lastLoginLocation: '上海市',
  suspiciousActivity: false,
  backupCodesGenerated: true,
};

const mockLoginHistory: LoginHistory[] = [
  {
    id: '1',
    timestamp: '2024-01-20T10:30:00Z',
    location: '上海市',
    device: 'Chrome - Windows 11',
    ip: '203.156.123.45',
    success: true,
  },
  {
    id: '2',
    timestamp: '2024-01-19T15:45:00Z',
    location: '北京市',
    device: 'Safari - iPhone 14',
    ip: '101.89.234.56',
    success: true,
  },
  {
    id: '3',
    timestamp: '2024-01-18T22:15:00Z',
    location: '深圳市',
    device: 'Firefox - macOS',
    ip: '116.25.67.89',
    success: false,
  },
];

export default function SecurityTab() {
  const [showBackupCodes, setShowBackupCodes] = useState(false);
  const [backupCodes] = useState([
    'ABC1-DEF2-GHI3',
    'JKL4-MNO5-PQR6',
    'STU7-VWX8-YZ90',
    '1234-5678-9012',
    '3456-7890-1234',
    '5678-9012-3456',
    '7890-1234-5678',
    '9012-3456-7890',
  ]);
  const queryClient = useQueryClient();

  const { data: securitySettings } = useQuery({
    queryKey: ['user-security'],
    queryFn: async () => {
      const response = await fetch('/api/v1/users/me/security');
      if (!response.ok) throw new Error('获取安全设置失败');
      return response.json();
    },
    staleTime: 5 * 60 * 1000,
  });

  const updateSecurityMutation = useMutation({
    mutationFn: async (updates: Partial<SecuritySettings>) => {
      const response = await fetch('/api/v1/users/me/security', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(updates),
      });
      
      if (!response.ok) throw new Error('更新安全设置失败');
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['user-security'] });
    },
  });

  const toggleTwoFactor = () => {
    if (securitySettings) {
      updateSecurityMutation.mutate({
        twoFactorEnabled: !securitySettings.twoFactorEnabled,
      });
    }
  };

  const generateBackupCodes = () => {
    if (securitySettings) {
      updateSecurityMutation.mutate({ backupCodesGenerated: true });
      setShowBackupCodes(true);
    }
  };

  const SecurityCard = ({ title, icon: Icon, children, alert }: {
    title: string;
    icon: React.ElementType;
    children: React.ReactNode;
    alert?: boolean;
  }) => (
    <div className={`bg-white rounded-lg border ${alert ? 'border-red-200 bg-red-50' : 'border-gray-200'} p-6`}>
      <div className="flex items-center mb-4">
        <Icon className={`w-5 h-5 ${alert ? 'text-red-500' : 'text-gray-500'} mr-2`} />
        <h3 className={`text-lg font-semibold ${alert ? 'text-red-900' : 'text-gray-900'}`}>{title}</h3>
      </div>
      {children}
    </div>
  );

  const SecurityStatus = ({ status, message }: { status: 'secure' | 'warning' | 'danger'; message: string }) => {
    const colors = {
      secure: 'text-green-600 bg-green-50 border-green-200',
      warning: 'text-yellow-600 bg-yellow-50 border-yellow-200',
      danger: 'text-red-600 bg-red-50 border-red-200',
    };

    const icons = {
      secure: CheckCircle,
      warning: AlertTriangle,
      danger: AlertTriangle,
    };

    const Icon = icons[status];

    return (
      <div className={`flex items-center p-3 rounded-lg border ${colors[status]}`}>
        <Icon className="w-4 h-4 mr-2" />
        <span className="text-sm font-medium">{message}</span>
      </div>
    );
  };

  const formatDateTime = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleString('zh-CN', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  const getDaysSince = (dateString: string) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffTime = Math.abs(now.getTime() - date.getTime());
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    return diffDays;
  };

if (!securitySettings) {
    return (
      <div className="space-y-6">
        <div className="flex items-center mb-6">
          <Shield className="w-5 h-5 text-gray-500 mr-2" />
          <h2 className="text-xl font-semibold text-gray-900">安全中心</h2>
        </div>
        <div className="bg-white rounded-lg border border-gray-200 p-6">
          <p className="text-center text-muted-foreground">加载安全设置中...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center mb-6">
        <Shield className="w-5 h-5 text-gray-500 mr-2" />
        <h2 className="text-xl font-semibold text-gray-900">安全中心</h2>
      </div>

      <SecurityCard title="安全状态" icon={Shield}>
        <div className="space-y-4">
          <SecurityStatus
            status={securitySettings.suspiciousActivity ? 'warning' : 'secure'}
            message={securitySettings.suspiciousActivity 
              ? '检测到可疑活动，请检查登录记录'
              : '账户安全状态良好'
            }
          />
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-4">
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <p className="text-sm text-gray-500">已连接设备</p>
              <p className="text-xl font-semibold text-gray-900">{securitySettings.deviceCount}</p>
            </div>
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <p className="text-sm text-gray-500">密码上次修改</p>
              <p className="text-xl font-semibold text-gray-900">{getDaysSince(securitySettings.passwordLastChanged)}天前</p>
            </div>
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <p className="text-sm text-gray-500">双重认证</p>
              <span className={`text-xl font-semibold ${
                securitySettings.twoFactorEnabled ? 'text-green-600' : 'text-red-600'
              }`}>
                {securitySettings.twoFactorEnabled ? '已启用' : '未启用'}
              </span>
            </div>
          </div>
        </div>
      </SecurityCard>

      <SecurityCard title="双重认证 (2FA)" icon={Lock}>
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-900">启用双重认证</p>
              <p className="text-sm text-gray-500">
                为您的账户添加额外的安全保护层
              </p>
            </div>
            <label className="relative inline-flex items-center cursor-pointer">
              <input
                type="checkbox"
                checked={securitySettings.twoFactorEnabled}
                onChange={toggleTwoFactor}
                disabled={updateSecurityMutation.isPending}
                className="sr-only peer"
              />
              <div className={`w-11 h-6 ${securitySettings.twoFactorEnabled ? 'bg-blue-600' : 'bg-gray-200'} peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-5 after:w-5 after:transition-all`}></div>
            </label>
          </div>

          {securitySettings.twoFactorEnabled && (
            <div className="mt-4 p-4 bg-blue-50 rounded-lg">
              <p className="text-sm text-blue-800 mb-2">当前方法: {securitySettings.twoFactorMethod === 'authenticator' ? '身份验证器应用' : '短信验证'}</p>
              
              <div className="flex items-center justify-between mt-3">
                <span className="text-sm text-blue-700">备份验证码: {securitySettings.backupCodesGenerated ? '已生成' : '未生成'}</span>
                <button
                  onClick={() => setShowBackupCodes(!showBackupCodes)}
                  className="text-sm text-blue-600 hover:text-blue-800 font-medium"
                >
                  {showBackupCodes ? '隐藏' : '查看'}
                </button>
              </div>

              {showBackupCodes && (
                <div className="mt-4 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
                  <p className="text-sm text-yellow-800 mb-3">请妥善保存以下备份验证码，每个验证码只能使用一次：</p>
                  <div className="grid grid-cols-2 gap-2 text-xs font-mono">
                    {backupCodes.map((code, index) => (
                      <div key={index} className="bg-white p-2 rounded border border-yellow-300">
                        {code}
                      </div>
                    ))}
                  </div>
                  <button
                    onClick={generateBackupCodes}
                    disabled={updateSecurityMutation.isPending}
                    className="mt-3 text-sm bg-yellow-600 text-white px-3 py-1 rounded hover:bg-yellow-700"
                  >
                    重新生成
                  </button>
                </div>
              )}
            </div>
          )}
        </div>
      </SecurityCard>

      <SecurityCard title="登录历史" icon={History}>
        <div className="space-y-3">
          <div className="text-sm text-gray-600 mb-3">
            <p>上次登录: {formatDateTime(securitySettings.lastLogin)} 来自 {securitySettings.lastLoginLocation}</p>
          </div>
          
          <div className="space-y-2">
            {mockLoginHistory.map((login) => (
              <div key={login.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center space-x-3">
                  <div className={`w-2 h-2 rounded-full ${login.success ? 'bg-green-500' : 'bg-red-500'}`} />
                  <div>
                    <p className="text-sm font-medium text-gray-900">{formatDateTime(login.timestamp)}</p>
                    <p className="text-xs text-gray-500">{login.device} • {login.location}</p>
                  </div>
                </div>
                <div className="text-right">
                  <p className="text-xs text-gray-500">{login.ip}</p>
                  <span className={`text-xs font-medium ${login.success ? 'text-green-600' : 'text-red-600'}`}>
                    {login.success ? '成功' : '失败'}
                  </span>
                </div>
              </div>
            ))}
          </div>
          
          <div className="mt-4 text-center">
            <button className="text-sm text-blue-600 hover:text-blue-800 font-medium">
              查看更多登录记录
            </button>
          </div>
        </div>
      </SecurityCard>

      <SecurityCard title="已连接设备" icon={Smartphone}>
        <div className="space-y-3">
          <div className="flex items-center justify-between p-3 bg-green-50 border border-green-200 rounded-lg">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center">
                <span className="text-green-600 text-sm">💻</span>
              </div>
              <div>
                <p className="text-sm font-medium text-gray-900">Chrome - Windows 11</p>
                <p className="text-xs text-gray-500">当前设备 • 上海市</p>
              </div>
            </div>
            <span className="text-xs text-green-600 font-medium">在线</span>
          </div>
          
          <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gray-100 rounded-full flex items-center justify-center">
                <span className="text-gray-600 text-sm">📱</span>
              </div>
              <div>
                <p className="text-sm font-medium text-gray-900">iPhone 14 - iOS 17</p>
                <p className="text-xs text-gray-500">北京市 • 2天前</p>
              </div>
            </div>
            <button className="text-sm text-red-600 hover:text-red-800 font-medium">
              登出
            </button>
          </div>
          
          <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gray-100 rounded-full flex items-center justify-center">
                <span className="text-gray-600 text-sm">🖥️</span>
              </div>
              <div>
                <p className="text-sm font-medium text-gray-900">Safari - macOS 14</p>
                <p className="text-xs text-gray-500">深圳市 • 5天前</p>
              </div>
            </div>
            <button className="text-sm text-red-600 hover:text-red-800 font-medium">
              登出
            </button>
          </div>
        </div>
      </SecurityCard>

      <SecurityCard title="快速操作" icon={Lock}>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <button className="p-4 text-left border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
            onClick={() => alert('修改密码功能待实现')}
          >
            <p className="font-medium text-gray-900">修改密码</p>
            <p className="text-sm text-gray-500">立即更新您的账户密码</p>
          </button>
          
          <button className="p-4 text-left border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
            onClick={() => alert('安全日志功能待实现')}
          >
            <p className="font-medium text-gray-900">查看安全日志</p>
            <p className="text-sm text-gray-500">查看所有安全相关活动</p>
          </button>
          
          <button className="p-4 text-left border border-red-200 text-red-600 rounded-lg hover:bg-red-50 transition-colors"
            onClick={() => alert('登出所有设备功能待实现')}
          >
            <p className="font-medium">登出所有设备</p>
            <p className="text-sm">从所有已登录设备登出</p>
          </button>
        </div>
      </SecurityCard>

      {updateSecurityMutation.isPending && (
        <div className="fixed bottom-4 right-4 bg-blue-600 text-white px-4 py-2 rounded-lg shadow-lg">
          正在保存安全设置...
        </div>
      )}
    </div>
  );
}