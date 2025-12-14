import { formatDistanceToNow } from 'date-fns';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Edit, Save, X, Trash2, Play } from 'lucide-react';
import BackButton from './back-button';
import { AgentDetail } from '@/lib/api-types';
import { useState } from 'react';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useRouter } from 'next/navigation';
import ExecuteDialog from './execute-dialog';

interface AgentHeaderProps {
  agent: AgentDetail;
  projectId: string;
}

export default function AgentHeader({ agent, projectId }: AgentHeaderProps) {
  const queryClient = useQueryClient();
  const router = useRouter();
  const [isEditing, setIsEditing] = useState(false);
  const [name, setName] = useState(agent.name);
  const [description, setDescription] = useState(agent.description || '');

  const updateAgentMutation = useMutation({
    mutationFn: async (data: { name: string; description: string }) => {
      const response = await fetch(`/api/v1/projects/${projectId}/agents/${agent.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        throw new Error('Failed to update agent');
      }

      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['agent', projectId, agent.id] });
      setIsEditing(false);
    },
  });

  const deleteAgentMutation = useMutation({
    mutationFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/agents/${agent.id}`, {
        method: 'DELETE',
      });

      if (!response.ok) {
        throw new Error('Failed to delete agent');
      }

      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['agents', projectId] });
      router.push(`/agents?project=${projectId}`);
    },
  });

  const handleSave = () => {
    updateAgentMutation.mutate({ name, description });
  };

  const handleCancel = () => {
    setName(agent.name);
    setDescription(agent.description || '');
    setIsEditing(false);
  };

  const handleDelete = () => {
    if (window.confirm('Are you sure you want to delete this agent? This action cannot be undone.')) {
      deleteAgentMutation.mutate();
    }
  };

  return (
    <div className="space-y-4">
      <BackButton projectId={projectId} />
      <Card>
        <CardHeader>
          <div className="flex items-start justify-between">
            <div className="flex-1 space-y-4">
              {isEditing ? (
                <div className="space-y-2">
                  <Input
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    className="text-2xl font-bold"
                    placeholder="Agent name"
                  />
                  <Textarea
                    value={description}
                    onChange={(e) => setDescription(e.target.value)}
                    placeholder="Brief description of what this agent does"
                    rows={3}
                    className="resize-none"
                  />
                </div>
              ) : (
                <div>
                  <CardTitle className="text-2xl font-bold">{agent.name}</CardTitle>
                  <CardDescription className="mt-2">
                    {agent.description}
                  </CardDescription>
                </div>
              )}
            </div>
            <div className="flex items-center gap-2">
              {isEditing ? (
                <div className="flex gap-1">
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={handleSave}
                    disabled={updateAgentMutation.isPending}
                    className="h-8 px-2"
                  >
                    {updateAgentMutation.isPending ? (
                      <div className="animate-spin h-4 w-4 border-2 border-current border-t-transparent rounded-full" />
                    ) : (
                      <Save className="h-4 w-4" />
                    )}
                  </Button>
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={handleCancel}
                    disabled={updateAgentMutation.isPending}
                    className="h-8 px-2"
                  >
                    <X className="h-4 w-4" />
                  </Button>
                </div>
              ) : (
                <div className="flex gap-1">
                  <ExecuteDialog agent={agent} projectId={projectId}>
                    <Button
                      variant="default"
                      size="sm"
                      className="h-8 px-2"
                    >
                      <Play className="h-4 w-4 mr-1" />
                      <span className="hidden sm:inline">Execute</span>
                    </Button>
                  </ExecuteDialog>
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={() => setIsEditing(true)}
                    className="h-8 px-2"
                  >
                    <Edit className="h-4 w-4" />
                  </Button>
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={handleDelete}
                    disabled={deleteAgentMutation.isPending}
                    className="h-8 px-2 text-destructive hover:text-destructive"
                  >
                    <Trash2 className="h-4 w-4" />
                  </Button>
                </div>
              )}
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
            <div>
              <span className="text-muted-foreground">Created:</span>
              <p className="font-medium">
                {formatDistanceToNow(new Date(agent.created_at || ''), { addSuffix: true })}
              </p>
            </div>
            <div>
              <span className="text-muted-foreground">Updated:</span>
              <p className="font-medium">
                {formatDistanceToNow(new Date(agent.updated_at || ''), { addSuffix: true })}
              </p>
            </div>
            <div>
              <span className="text-muted-foreground">Project ID:</span>
              <p className="font-medium text-xs truncate">{agent.project_id || 'N/A'}</p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
