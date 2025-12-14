"use client"

import React, { useState, useEffect } from 'react'
import { useParams, useSearchParams, useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Skeleton } from "@/components/ui/skeleton"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { 
  ArrowLeft, 
  Play, 
  Pause, 
  Calendar, 
  Clock, 
  TrendingUp, 
  Bot,
  Wallet,
  Target,
  FileText,
  Edit
} from "lucide-react"
import { toast } from "sonner"
import { AnalysisTaskEditDialog } from "@/components/analysis/analysis-task-edit-dialog"
import type { AnalysisTaskPublic, AnalysisTaskExecutionPublic, TickerSignal, AgentPublic, PortfolioPublic, DataSourcePublic, ProviderConfigPublic } from '@/lib/api-types'

export default function AnalysisTaskDetailPage() {
  const params = useParams()
  const searchParams = useSearchParams()
  const router = useRouter()
  const taskId = params.taskId as string
  const projectId = searchParams.get('project')
  
  const [task, setTask] = useState<AnalysisTaskPublic | null>(null)
  const [latestExecution, setLatestExecution] = useState<AnalysisTaskExecutionPublic | null>(null)
  const [agents, setAgents] = useState<AgentPublic[]>([])  
  const [portfolios, setPortfolios] = useState<PortfolioPublic[]>([])
  const [dataSources, setDataSources] = useState<DataSourcePublic[]>([])
  const [providers, setProviders] = useState<ProviderConfigPublic[]>([])
  const [loading, setLoading] = useState(true)
  const [editDialogOpen, setEditDialogOpen] = useState(false)

  const fetchTaskDetail = React.useCallback(async () => {
    if (!taskId || !projectId) return;
    
    try {
      const [taskResponse, executionsResponse] = await Promise.all([
        fetch(`/api/v1/projects/${projectId}/analysis-tasks/${taskId}`),
        fetch(`/api/v1/projects/${projectId}/analysis-task-executions?task_id=${taskId}`)
      ])
      
      if (taskResponse.ok) {
        const taskData = await taskResponse.json()
        setTask(taskData)
      } else {
        toast.error('Failed to load analysis task')
      }
      
      if (executionsResponse.ok) {
        const executionsData = await executionsResponse.json()
        if (Array.isArray(executionsData) && executionsData.length > 0) {
          // Get the most recent execution
          const sortedExecutions = executionsData.sort((a, b) => 
            new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()
          )
          setLatestExecution(sortedExecutions[0])
        }
      }
    } catch (error) {
      console.error('Failed to fetch task detail:', error)
      toast.error('Failed to load analysis task')
    } finally {
      setLoading(false)
    }
  }, [taskId, projectId])

  const fetchRelatedData = React.useCallback(async () => {
    if (!projectId) return;
    
    try {
      const [agentsRes, portfoliosRes, dataSourcesRes, providersRes] = await Promise.all([
        fetch(`/api/v1/projects/${projectId}/agents`),
        fetch(`/api/v1/projects/${projectId}/portfolios`),
        fetch(`/api/v1/projects/${projectId}/data-sources`),
        fetch(`/api/v1/provider-configs`)
      ])

      if (agentsRes.ok) {
        const agentsData = await agentsRes.json()
        setAgents(Array.isArray(agentsData) ? agentsData : [])
      }

      if (portfoliosRes.ok) {
        const portfoliosData = await portfoliosRes.json()
        setPortfolios(Array.isArray(portfoliosData) ? portfoliosData : [])
      }

      if (dataSourcesRes.ok) {
        const dataSourcesData = await dataSourcesRes.json()
        setDataSources(Array.isArray(dataSourcesData) ? dataSourcesData : [])
      }

      if (providersRes.ok) {
        const providersData = await providersRes.json()
        setProviders(Array.isArray(providersData) ? providersData : [])
      }
    } catch (error) {
      console.error('Failed to fetch related data:', error)
    }
  }, [projectId])

  useEffect(() => {
    if (taskId && projectId) {
      fetchTaskDetail()
      fetchRelatedData()
    }
  }, [taskId, projectId, fetchTaskDetail, fetchRelatedData])

  const handleRunTask = async () => {
    if (!task) return
    
    try {
      // Use the new execution trigger endpoint
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-tasks/${taskId}/execute`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({}), // Use task defaults
      })
      if (response.ok) {
        toast.success('Analysis task execution started')
        fetchTaskDetail()
      } else {
        toast.error('Failed to start analysis task execution')
      }
    } catch (error) {
      console.error('Failed to run task:', error)
      toast.error('Failed to start analysis task execution')
    }
  }

  const handleCancelTask = async () => {
    if (!task) return
    
    try {
      // Update task to suspended status instead of deleting
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-tasks/${taskId}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ status: 'suspended' })
      })
      if (response.ok) {
        toast.success('Analysis task suspended')
        fetchTaskDetail()
      } else {
        toast.error('Failed to suspend analysis task')
      }
    } catch (error) {
      console.error('Failed to suspend task:', error)
      toast.error('Failed to suspend analysis task')
    }
  }

  const handleTaskUpdated = () => {
    fetchTaskDetail()
    fetchRelatedData()
  }

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'active': return <Play className="w-4 h-4 text-green-600" />
      case 'suspended': return <Pause className="w-4 h-4 text-gray-600" />
      default: return <Clock className="w-4 h-4 text-yellow-600" />
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'active': return 'bg-green-100 text-green-800 border-green-200'
      case 'suspended': return 'bg-gray-100 text-gray-800 border-gray-200'
      default: return 'bg-yellow-100 text-yellow-800 border-yellow-200'
    }
  }

  const formatDate = (dateString?: string) => {
    if (!dateString) return 'N/A'
    return new Date(dateString).toLocaleString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  if (loading) {
    return (
      <div className="p-6 space-y-6">
        <div className="flex items-center gap-4">
          <Skeleton className="w-24 h-9" />
          <Skeleton className="w-64 h-8" />
        </div>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {[1, 2, 3, 4].map((i) => (
            <Card key={i}>
              <CardContent className="p-6">
                <Skeleton className="w-full h-16" />
              </CardContent>
            </Card>
          ))}
        </div>
        <Card>
          <CardHeader>
            <Skeleton className="w-full h-6" />
          </CardHeader>
          <CardContent>
            <Skeleton className="w-full h-32" />
          </CardContent>
        </Card>
      </div>
    )
  }

  if (!task) {
    return (
      <div className="p-6">
        <Card>
          <CardHeader>
            <CardTitle>Task Not Found</CardTitle>
            <CardDescription>
              The analysis task you&apos;re looking for doesn&apos;t exist or has been deleted.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <Button onClick={() => router.push(`/analysis?project=${projectId}`)}>
              <ArrowLeft className="w-4 h-4 mr-2" />
              Back to Analysis Tasks
            </Button>
          </CardContent>
        </Card>
      </div>
    )
  }

  const selectedAgents = agents.filter(agent => task.agent_ids?.includes(agent.id))
  const selectedPortfolio = portfolios.find(portfolio => portfolio.id === task.portfolio_id)

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => router.push(`/analysis?project=${projectId}`)}
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back to Analysis
          </Button>
        <div className="flex items-center gap-3">
          {getStatusIcon(task.status)}
          <h1 className="text-3xl font-bold tracking-tight">
            Analysis: {task.tickers?.slice(0, 3).join(', ')}{task.tickers && task.tickers.length > 3 ? ` +${task.tickers.length - 3}` : ''}
          </h1>
        </div>
        </div>
        <div className="flex items-center gap-3">
          <Badge className={`${getStatusColor(task.status)} border`}>
            {task.status}
          </Badge>
          <Button variant="outline" onClick={() => setEditDialogOpen(true)}>
            <Edit className="w-4 h-4 mr-2" />
            Edit
          </Button>
          {task.status === 'active' && (
            <Button onClick={handleRunTask}>
              <Play className="w-4 h-4 mr-2" />
              Execute Now
            </Button>
          )}
          {task.status === 'active' && (
            <Button variant="outline" onClick={handleCancelTask}>
              <Pause className="w-4 h-4 mr-2" />
              Suspend Task
            </Button>
          )}
        </div>
      </div>

      {/* Status Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Type</div>
                <div className="text-2xl font-bold">Cron Task</div>
              </div>
              <div className="bg-blue-50 p-3 rounded-xl">
                <Calendar className="h-5 w-5 text-blue-600" />
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Schedule</div>
                <div className="text-lg font-mono">{task.cron || 'Not set'}</div>
              </div>
              <div className="bg-green-50 p-3 rounded-xl">
                <Clock className="h-5 w-5 text-green-600" />
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Created</div>
                <div className="text-sm font-semibold">{formatDate(task.created_at)}</div>
              </div>
              <div className="bg-purple-50 p-3 rounded-xl">
                <Clock className="h-5 w-5 text-purple-600" />
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm font-medium text-muted-foreground">Model</div>
                <div className="text-lg font-semibold">{task.model_name || 'N/A'}</div>
              </div>
              <div className="bg-orange-50 p-3 rounded-xl">
                <Target className="h-5 w-5 text-orange-600" />
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Main Content */}
      <Tabs defaultValue="overview" className="space-y-4">
        <TabsList>
          <TabsTrigger value="overview">Overview</TabsTrigger>
          <TabsTrigger value="results">Results</TabsTrigger>
          <TabsTrigger value="configuration">Configuration</TabsTrigger>
          <TabsTrigger value="logs">Execution Logs</TabsTrigger>
        </TabsList>

        <TabsContent value="overview" className="space-y-4">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Selected Agents */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Bot className="w-5 h-5" />
                  AI Agents ({selectedAgents.length})
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-3">
                {selectedAgents.map((agent) => (
                  <div key={agent.id} className="flex items-center gap-3 p-3 bg-muted/50 rounded-lg">
                    <div className="w-2 h-2 bg-blue-500 rounded-full" />
                    <div className="flex-1">
                      <div className="font-medium">{agent.name}</div>
                      <div className="text-sm text-muted-foreground line-clamp-1">
                        {agent.description}
                      </div>
                    </div>
                  </div>
                ))}
                {selectedAgents.length === 0 && (
                  <div className="text-center text-muted-foreground py-4">
                    No agents selected
                  </div>
                )}
              </CardContent>
            </Card>

            {/* Selected Portfolio */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Wallet className="w-5 h-5" />
                  Portfolio
                </CardTitle>
              </CardHeader>
              <CardContent>
                {selectedPortfolio ? (
                  <div className="flex items-center gap-3 p-3 bg-muted/50 rounded-lg">
                    <div className="w-2 h-2 bg-green-500 rounded-full" />
                    <div className="flex-1">
                      <div className="font-medium">{selectedPortfolio.name}</div>
                      <div className="text-sm text-muted-foreground">
                        Cash: ${selectedPortfolio.cash?.toLocaleString() || '0'}
                      </div>
                      <div className="text-sm text-muted-foreground">
                        Positions: {selectedPortfolio.positions?.length || 0}
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="text-center text-muted-foreground py-4">
                    No portfolio selected
                  </div>
                )}
              </CardContent>
            </Card>
          </div>

          {/* Tickers and Schedule */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Target Tickers */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Target className="w-5 h-5" />
                  Target Tickers
                </CardTitle>
              </CardHeader>
              <CardContent>
                {task.tickers && task.tickers.length > 0 ? (
                  <div className="flex flex-wrap gap-2">
                    {task.tickers.map((ticker) => (
                      <Badge key={ticker} variant="outline">
                        {ticker}
                      </Badge>
                    ))}
                  </div>
                ) : (
                  <div className="text-muted-foreground">No specific tickers specified</div>
                )}
              </CardContent>
            </Card>

            {/* Schedule Information */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Calendar className="w-5 h-5" />
                  Cron Schedule
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-2">
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Expression:</span>
                    <span className="font-mono text-sm">{task.cron || 'Not set'}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Status:</span>
                    <span className="capitalize">{task.status}</span>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </TabsContent>

        <TabsContent value="results" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <TrendingUp className="w-5 h-5" />
                Trading Signals
              </CardTitle>
            </CardHeader>
            <CardContent>
              {latestExecution?.signals && latestExecution.signals.length > 0 ? (
                <div className="space-y-4">
                  {latestExecution.signals.map((signal: TickerSignal, index: number) => (
                    <Card key={index} className={`border-l-4 ${
                      signal.signal === 'buy' || signal.signal === 'strong_buy' 
                        ? 'border-l-green-500' 
                        : signal.signal === 'sell' || signal.signal === 'strong_sell'
                        ? 'border-l-red-500'
                        : 'border-l-gray-500'
                    }`}>
                      <CardContent className="p-4">
                        <div className="flex items-center justify-between mb-3">
                          <div className="flex items-center gap-3">
                            <Badge variant="outline" className="font-mono">
                              {signal.ticker}
                            </Badge>
                            <Badge className={`${
                              signal.signal === 'buy' ? 'bg-green-100 text-green-800'
                              : signal.signal === 'strong_buy' ? 'bg-green-200 text-green-900'
                              : signal.signal === 'sell' ? 'bg-red-100 text-red-800'
                              : signal.signal === 'strong_sell' ? 'bg-red-200 text-red-900'
                              : 'bg-gray-100 text-gray-800'
                            }`}>
                              {signal.signal.replace('_', ' ').toUpperCase()}
                            </Badge>
                            <div className="text-sm font-medium">
                              Confidence: {(signal.confidence * 100).toFixed(1)}%
                            </div>
                          </div>
                        </div>
                        
                        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-3">
                          {signal.current_price && (
                            <div className="text-sm">
                              <span className="text-muted-foreground">Current:</span>
                              <span className="ml-1 font-medium">${signal.current_price.toFixed(2)}</span>
                            </div>
                          )}
                          {signal.target_price && (
                            <div className="text-sm">
                              <span className="text-muted-foreground">Target:</span>
                              <span className="ml-1 font-medium">${signal.target_price.toFixed(2)}</span>
                            </div>
                          )}
                          {signal.quantity && (
                            <div className="text-sm">
                              <span className="text-muted-foreground">Quantity:</span>
                              <span className="ml-1 font-medium">{signal.quantity}</span>
                            </div>
                          )}
                          {signal.current_price && signal.target_price && (
                            <div className="text-sm">
                              <span className="text-muted-foreground">Upside:</span>
                              <span className={`ml-1 font-medium ${
                                signal.target_price > signal.current_price ? 'text-green-600' : 'text-red-600'
                              }`}>
                                {(((signal.target_price - signal.current_price) / signal.current_price) * 100).toFixed(1)}%
                              </span>
                            </div>
                          )}
                        </div>
                        
                        {signal.reasoning && (
                          <div className="text-sm text-muted-foreground">
                            <strong>Reasoning:</strong> {signal.reasoning}
                          </div>
                        )}
                      </CardContent>
                    </Card>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8 text-muted-foreground">
                  No trading signals available yet
                </div>
              )}
              
              {/* Additional analysis data */}
              {latestExecution?.decision && Object.keys(latestExecution.decision).length > 0 && (
                <div className="mt-6">
                  <h3 className="text-lg font-semibold mb-4">Additional Analysis</h3>
                  <Card>
                    <CardContent className="p-4">
                      <pre className="text-sm bg-muted p-3 rounded overflow-auto">
                        {JSON.stringify(latestExecution.decision, null, 2)}
                      </pre>
                    </CardContent>
                  </Card>
                </div>
              )}
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="configuration" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle>Task Configuration</CardTitle>
            </CardHeader>
            <CardContent>
              <pre className="text-sm bg-muted p-4 rounded overflow-auto">
                {JSON.stringify({
                  id: task.id,
                  task_type: task.task_type,
                  cron: task.cron,
                  tickers: task.tickers,
                  portfolio_id: task.portfolio_id,
                  provider_id: task.provider_id,
                  model_name: task.model_name,
                  prompt: task.prompt,
                  status: task.status,
                  agent_ids: task.agent_ids
                }, null, 2)}
              </pre>
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="logs" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <FileText className="w-5 h-5" />
                Execution Logs
              </CardTitle>
            </CardHeader>
            <CardContent>
              {latestExecution?.status === 'failed' && latestExecution.context?.error_message ? (
                <div className="space-y-4">
                  <div className="p-4 bg-red-50 border border-red-200 rounded-lg">
                    <div className="text-sm font-medium text-red-800 mb-2">Error Message</div>
                    <div className="text-sm text-red-700">{latestExecution.context.error_message}</div>
                  </div>
                </div>
              ) : (
                <div className="text-center py-8 text-muted-foreground">
                  {!latestExecution ? 
                    'No executions yet. Execute the task to see logs.' :
                    latestExecution.status === 'pending' ?
                    'Execution is pending...' :
                    latestExecution.status === 'running' ?
                    'Execution is currently running...' :
                    latestExecution.status === 'completed' ?
                    'Execution completed successfully' :
                    'No execution logs available'
                  }
                </div>
              )}
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>

      {/* Edit Dialog */}
      {task && (
        <AnalysisTaskEditDialog
          open={editDialogOpen}
          onOpenChange={setEditDialogOpen}
          task={task}
          agents={agents}
          portfolios={portfolios}
          providers={providers}
          dataSources={dataSources}
          onTaskUpdated={handleTaskUpdated}
          projectId={projectId || ''}
        />
      )}
    </div>
  )
}