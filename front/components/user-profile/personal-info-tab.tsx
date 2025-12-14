'use client';

import { useState } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Textarea } from '@/components/ui/textarea';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { toast } from 'sonner';
import { 
  User, 
  Mail, 
  Phone, 
  MapPin, 
  Globe, 
  Github, 
  Linkedin, 
  Save,
  Edit3,
  X
} from 'lucide-react';

const personalInfoSchema = z.object({
  displayName: z.string().min(2, '姓名至少需要2个字符').max(50, '姓名不能超过50个字符'),
  bio: z.string().max(500, '个人简介不能超过500个字符').optional(),
  phone: z.string().optional(),
  location: z.string().optional(),
  website: z.string().url('请输入有效的网址').optional().or(z.literal('')),
  github: z.string().url('请输入有效的GitHub地址').optional().or(z.literal('')),
  linkedin: z.string().url('请输入有效的LinkedIn地址').optional().or(z.literal('')),
});

type PersonalInfoForm = z.infer<typeof personalInfoSchema>;

export default function PersonalInfoTab() {
  const [isEditing, setIsEditing] = useState(false);
  const queryClient = useQueryClient();

  const { data: profile } = useQuery({
    queryKey: ['user-profile'],
    queryFn: async () => {
      const response = await fetch('/api/v1/users/me/profile');
      if (!response.ok) throw new Error('获取用户信息失败');
      return response.json();
    },
    staleTime: 5 * 60 * 1000,
  });

  const {
    register,
    handleSubmit,
    formState: { errors, isDirty },
    reset,
    watch,
  } = useForm<PersonalInfoForm>({
    resolver: zodResolver(personalInfoSchema),
    defaultValues: {
      displayName: profile?.displayName || '',
      bio: profile?.bio || '',
      phone: profile?.phone || '',
      location: profile?.location || '',
      website: profile?.website || '',
      github: profile?.github || '',
      linkedin: profile?.linkedin || '',
    },
  });

  const updateProfile = useMutation({
    mutationFn: async (data: PersonalInfoForm) => {
      const response = await fetch('/api/v1/users/me/profile', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      
      if (!response.ok) throw new Error('更新失败');
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['user-profile']);
      toast.success('个人信息更新成功');
      setIsEditing(false);
    },
    onError: () => {
      toast.error('个人信息更新失败');
    },
  });

  const onSubmit = (data: PersonalInfoForm) => {
    updateProfile.mutate(data);
  };

  const handleCancel = () => {
    reset();
    setIsEditing(false);
  };

  const InputField = ({ 
    name, 
    label, 
    type = 'text', 
    placeholder, 
    icon: Icon 
  }: {
    name: keyof PersonalInfoForm;
    label: string;
    type?: string;
    placeholder?: string;
    icon?: React.ElementType;
  }) => (
    <div>
      <Label htmlFor={name}>{label}</Label>
      <div className="relative">
        {Icon && (
          <Icon className="absolute left-3 top-3 h-4 w-4 text-muted-foreground" />
        )}
        <Input
          id={name}
          type={type}
          {...register(name)}
          placeholder={placeholder}
          disabled={!isEditing || updateProfile.isPending}
          className={Icon ? 'pl-10' : ''}
        />
      </div>
      {errors[name] && (
        <p className="text-sm text-red-500 mt-1">{errors[name]?.message}</p>
      )}
    </div>
  );

  if (!profile) {
    return (
      <Card className="p-6">
        <p className="text-center text-muted-foreground">加载个人信息中...</p>
      </Card>
    );
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <div>
              <CardTitle>个人信息</CardTitle>
              <CardDescription>管理您的基本个人资料和联系信息</CardDescription>
            </div>
            <div className="flex space-x-2">
              {!isEditing ? (
                <Button
                  size="sm"
                  variant="outline"
                  onClick={() => setIsEditing(true)}
                  className="flex items-center space-x-2"
                >
                  <Edit3 className="w-4 h-4" />
                  <span>编辑</span>
                </Button>
              ) : (
                <>
                  <Button
                    size="sm"
                    variant="outline"
                    onClick={handleCancel}
                    disabled={updateProfile.isPending}
                    className="flex items-center space-x-2"
                  >
                    <X className="w-4 h-4" />
                    <span>取消</span>
                  </Button>
                  <Button
                    size="sm"
                    onClick={handleSubmit(onSubmit)}
                    disabled={!isDirty || updateProfile.isPending}
                    className="flex items-center space-x-2"
                  >
                    <Save className="w-4 h-4" />
                    <span>{updateProfile.isPending ? '保存中...' : '保存'}</span>
                  </Button>
                </>
              )}
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
            <div className="flex items-center space-x-6">
              <Avatar className="w-20 h-20">
                <AvatarImage src={profile.avatar} alt={profile.displayName} />
                <AvatarFallback className="text-2xl bg-gradient-to-br from-blue-500 to-purple-600 text-white">
                  {profile.displayName?.charAt(0).toUpperCase()}
                </AvatarFallback>
              </Avatar>
              <div>
                <h3 className="text-lg font-semibold">{profile.displayName}</h3>
                <p className="text-sm text-muted-foreground">@{profile.username}</p>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <InputField
                name="displayName"
                label="显示名称"
                placeholder="请输入显示名称"
                icon={User}
              />
              
              <InputField
                name="phone"
                label="手机号码"
                type="tel"
                placeholder="请输入手机号码"
                icon={Phone}
              />
            </div>

            <div>
              <Label htmlFor="bio">个人简介</Label>
              <Textarea
                id="bio"
                {...register('bio')}
                placeholder="介绍一下自己..."
                rows={4}
                disabled={!isEditing || updateProfile.isPending}
              />
              {errors.bio && (
                <p className="text-sm text-red-500 mt-1">{errors.bio.message}</p>
              )}
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <InputField
                name="location"
                label="所在地区"
                placeholder="例如：上海市浦东新区"
                icon={MapPin}
              />
              
              <InputField
                name="website"
                label="个人网站"
                placeholder="https://example.com"
                icon={Globe}
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <InputField
                name="github"
                label="GitHub"
                placeholder="https://github.com/username"
                icon={Github}
              />
              
              <InputField
                name="linkedin"
                label="LinkedIn"
                placeholder="https://linkedin.com/in/username"
                icon={Linkedin}
              />
            </div>

            {isEditing && (
              <div className="flex justify-end space-x-3 pt-4 border-t">
                <Button
                  type="button"
                  variant="outline"
                  onClick={handleCancel}
                  disabled={updateProfile.isPending}
                >
                  取消
                </Button>
                <Button
                  type="submit"
                  disabled={!isDirty || updateProfile.isPending}
                >
                  {updateProfile.isPending ? '保存中...' : '保存更改'}
                </Button>
              </div>
            )}
          </form>
        </CardContent>
      </Card>

      {/* 账户创建信息 */}
      <Card>
        <CardHeader>
          <CardTitle>账户信息</CardTitle>
          <CardDescription>您的账户创建和登录信息</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="flex justify-between items-center py-2 border-b">
              <span className="text-sm text-muted-foreground">邮箱地址</span>
              <span className="text-sm font-medium">{profile.email}</span>
            </div>
            <div className="flex justify-between items-center py-2 border-b">
              <span className="text-sm text-muted-foreground">用户名</span>
              <span className="text-sm font-medium">@{profile.username}</span>
            </div>
            <div className="flex justify-between items-center py-2 border-b">
              <span className="text-sm text-muted-foreground">加入时间</span>
              <span className="text-sm font-medium">
                {new Date(profile.stats.joinDate).toLocaleDateString('zh-CN')}
              </span>
            </div>
            <div className="flex justify-between items-center py-2">
              <span className="text-sm text-muted-foreground">最后登录</span>
              <span className="text-sm font-medium">
                {new Date(profile.stats.lastLogin).toLocaleString('zh-CN')}
              </span>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}