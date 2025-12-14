import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Button } from '@/components/ui/button';
import { Edit, Save, X } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { AgentDetail } from '@/lib/api-types';
import { useState } from 'react';
import { Textarea } from '@/components/ui/textarea';
import { useMutation, useQueryClient } from '@tanstack/react-query';

interface OverviewTabProps {
  agent: AgentDetail;
  projectId: string;
}

export default function OverviewTab({ agent, projectId }: OverviewTabProps) {
  const queryClient = useQueryClient();
  const [isEditingPrompt, setIsEditingPrompt] = useState(!agent.prompt);
  const [prompt, setPrompt] = useState(agent.prompt || '');

  const updateAgentMutation = useMutation({
    mutationFn: async (data: { prompt: string }) => {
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
      setIsEditingPrompt(false);
    },
  });

  const handleSavePrompt = () => {
    updateAgentMutation.mutate({ prompt });
  };

  const handleCancelPrompt = () => {
    setPrompt(agent.prompt || '');
    setIsEditingPrompt(false);
  };

  return (
    <div className="space-y-6">
      {/* Prompt Section */}
      <Card>
        <CardHeader className="flex flex-row items-start justify-between">
          <div>
            <CardTitle>Prompt Template</CardTitle>
            <CardDescription>
              The prompt template used by this agent
            </CardDescription>
          </div>
          {isEditingPrompt ? (
            <div className="flex gap-1">
              <Button
                variant="ghost"
                size="sm"
                onClick={handleSavePrompt}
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
                onClick={handleCancelPrompt}
                disabled={updateAgentMutation.isPending}
                className="h-8 px-2"
              >
                <X className="h-4 w-4" />
              </Button>
            </div>
          ) : (
            <Button
              variant="ghost"
              size="sm"
              onClick={() => setIsEditingPrompt(true)}
              className="h-8 px-2"
            >
              <Edit className="h-4 w-4" />
            </Button>
          )}
        </CardHeader>
        <CardContent>
          {isEditingPrompt ? (
            <div className="space-y-2">
              <Textarea
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                placeholder="Enter the prompt template for this agent"
                rows={10}
                className="font-mono text-sm resize-none"
              />
            </div>
          ) : (
            <ScrollArea className="h-96 w-full rounded-md border p-4">
              <div className="prose-custom">
                <ReactMarkdown remarkPlugins={[remarkGfm]}>
                  {agent.prompt || '**Welcome to your new AI trading agent!**\n\nAdd your prompt here to define how this agent should behave. You can include:\n\n- Trading strategy instructions\n- Risk management rules\n- Market analysis approaches\n- Communication preferences\n\nClick the edit button to start building your agent.'}
                </ReactMarkdown>
              </div>
            </ScrollArea>
          )}
        </CardContent>
      </Card>

      {/* Configuration Section */}
      {agent.config && Object.keys(agent.config).length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Configuration</CardTitle>
            <CardDescription>
              Agent-specific configuration parameters
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {Object.entries(agent.config).map(([key, value]) => (
                <div key={key} className="flex justify-between items-center py-2 border-b last:border-b-0">
                  <span className="text-sm font-medium text-muted-foreground">{key}</span>
                  <Badge variant="outline" className="text-xs">
                    {typeof value === 'object' ? JSON.stringify(value) : String(value)}
                  </Badge>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}

      {/* Metadata Section */}
      <Card>
        <CardHeader>
          <CardTitle>Metadata</CardTitle>
          <CardDescription>
            Additional information about this agent
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <span className="text-sm font-medium text-muted-foreground">Agent ID</span>
              <p className="text-sm font-mono text-xs mt-1">{agent.id}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Type</span>
              <p className="text-sm mt-1">{agent.type || 'Custom'}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Created</span>
              <p className="text-sm mt-1">{new Date(agent.created_at || '').toLocaleString()}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-muted-foreground">Last Updated</span>
              <p className="text-sm mt-1">{new Date(agent.updated_at || '').toLocaleString()}</p>
            </div>
          </div>
        </CardContent>
      </Card>

    </div>
  );
}