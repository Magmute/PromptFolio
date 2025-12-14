'use client';

import { useState } from 'react';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { 
  Camera, 
  RefreshCw, 
  Shield, 
  Calendar, 
  Activity,
  Upload
} from 'lucide-react';
import { toast } from 'sonner';

interface UserProfile {
  id: string;
  email: string;
  username: string;
  displayName: string;
  avatar?: string;
  bio?: string;
  stats: {
    joinDate: string;
    lastLogin: string;
    totalProjects: number;
    totalStrategies: number;
    totalDataSources: number;
  };
  security: {
    twoFactorEnabled: boolean;
  };
}

interface UserProfileHeaderProps {
  profile: UserProfile;
  onRefresh: () => void;
}

export function UserProfileHeader({ profile, onRefresh }: UserProfileHeaderProps) {
  const [isUploading, setIsUploading] = useState(false);
  const queryClient = useQueryClient();

  const uploadAvatar = useMutation({
    mutationFn: async (file: File) => {
      const formData = new FormData();
      formData.append('avatar', file);
      
      const response = await fetch('/api/v1/upload/avatar', {
        method: 'POST',
        body: formData,
      });
      
      if (!response.ok) throw new Error('Upload failed');
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['user-profile']);
      toast.success('Avatar updated successfully');
    },
    onError: () => {
      toast.error('Avatar upload failed');
    },
  });

  const handleAvatarUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    // 验证文件类型和大小
    if (!file.type.startsWith('image/')) {
      toast.error('Please select an image file');
      return;
    }

    if (file.size > 2 * 1024 * 1024) { // 2MB限制
      toast.error('Image size cannot exceed 2MB');
      return;
    }

    setIsUploading(true);
    try {
      await uploadAvatar.mutateAsync(file);
    } finally {
      setIsUploading(false);
    }
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    });
  };

  const calculateProfileCompletion = () => {
    let completed = 0;
    let total = 8; // 需要填写的字段总数

    if (profile.displayName) completed++;
    if (profile.bio) completed++;
    if (profile.stats.totalProjects > 0) completed++;
    if (profile.security.twoFactorEnabled) completed++;
    if (profile.avatar) completed++;

    return Math.round((completed / total) * 100);
  };

  const completion = calculateProfileCompletion();

  return (
    <Card className="overflow-hidden">
      <div className="relative">
        {/* 背景封面 */}
        <div className="h-32 bg-gradient-to-r from-blue-500 to-purple-600" />
        
        {/* 头像和基本信息 */}
        <div className="px-6 pb-6">
          <div className="flex items-end -mt-12">
            <div className="relative">
              <Avatar className="w-24 h-24 border-4 border-white shadow-lg">
                <AvatarImage src={profile.avatar} alt={profile.displayName} />
                <AvatarFallback className="text-2xl bg-gradient-to-br from-blue-500 to-purple-600 text-white">
                  {profile.displayName.charAt(0).toUpperCase()}
                </AvatarFallback>
              </Avatar>
              
              {/* 头像上传按钮 */}
              <div className="absolute bottom-0 right-0">
                <input
                  type="file"
                  accept="image/*"
                  onChange={handleAvatarUpload}
                  className="hidden"
                  id="avatar-upload"
                  disabled={isUploading}
                />
                <label htmlFor="avatar-upload">
                  <Button
                    size="sm"
                    variant="secondary"
                    className="rounded-full w-8 h-8 p-0 cursor-pointer"
                    disabled={isUploading}
                  >
                    {isUploading ? (
                      <RefreshCw className="w-4 h-4 animate-spin" />
                    ) : (
                      <Camera className="w-4 h-4" />
                    )}
                  </Button>
                </label>
              </div>
            </div>

            <div className="ml-4 flex-1">
              <div className="flex items-center space-x-3">
                <h1 className="text-2xl font-bold text-gray-900">{profile.displayName}</h1>
                <Badge variant="secondary" className="text-xs">
                  @{profile.username}
                </Badge>
                {profile.security.twoFactorEnabled && (
                  <Badge variant="outline" className="text-xs">
                    <Shield className="w-3 h-3 mr-1" />
                    Verified
                  </Badge>
                )}
              </div>
              <p className="text-sm text-muted-foreground">{profile.email}</p>
            </div>

            <Button
              variant="ghost"
              size="sm"
              onClick={onRefresh}
              className="flex items-center space-x-2"
            >
              <RefreshCw className="w-4 h-4" />
              <span>Refresh</span>
            </Button>
          </div>

          {/* 统计卡片 */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6">
            <div className="text-center">
              <div className="text-2xl font-bold text-blue-600">{profile.stats.totalProjects}</div>
              <div className="text-sm text-muted-foreground">Projects</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-green-600">{profile.stats.totalStrategies}</div>
              <div className="text-sm text-muted-foreground">Strategies</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-purple-600">{profile.stats.totalDataSources}</div>
              <div className="text-sm text-muted-foreground">Data Sources</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-orange-600">
                {Math.floor((Date.now() - new Date(profile.stats.joinDate).getTime()) / (1000 * 60 * 60 * 24))}
              </div>
              <div className="text-sm text-muted-foreground">Days</div>
            </div>
          </div>

          {/* 资料完成度 */}
          <div className="mt-6">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm font-medium text-gray-700">Profile Completion</span>
              <span className="text-sm text-gray-500">{completion}%</span>
            </div>
            <Progress value={completion} className="h-2" />
          </div>

          {/* 基本信息摘要 */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-6 text-sm">
            <div className="flex items-center space-x-2">
              <Calendar className="w-4 h-4 text-muted-foreground" />
              <span className="text-muted-foreground">Join Date:</span>
              <span>{formatDate(profile.stats.joinDate)}</span>
            </div>
            
            <div className="flex items-center space-x-2">
              <Activity className="w-4 h-4 text-muted-foreground" />
              <span className="text-muted-foreground">Last Login:</span>
              <span>{new Date(profile.stats.lastLogin).toLocaleDateString('en-US')}</span>
            </div>
          </div>
        </div>
      </div>
    </Card>
  );
}