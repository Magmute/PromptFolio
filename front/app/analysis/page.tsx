"use client"

import { useState, useEffect } from 'react'
import { useSearchParams, useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus, Play, Pause, Calendar, Clock, TrendingUp, AlertTriangle, CheckCircle } from "lucide-react"
import { Badge } from "@/components/ui/badge"
import { Skeleton } from "@/components/ui/skeleton"
import { toast } from "sonner"
import { AnalysisTaskCreateDialog } from "@/components/analysis/analysis-task-create-dialog"
import type { AnalysisTaskPublic, ProjectWithMemberPublic } from '@/lib/api-types'

export default function AnalysisPage() {
  const searchParams = useSearchParams()
  const router = useRouter()
  const projectId = searchParams.get('project')
  
  const [tasks, setTasks] = useState<AnalysisTaskPublic[]>([])
  const [loading, setLoading] = useState(true)
  const [projects, setProjects] = useState<ProjectWithMemberPublic[]>([])
  const [createDialogOpen, setCreateDialogOpen] = useState(false)

  useEffect(() => {
    fetchProjects()
  }, [])

  useEffect(() => {
    if (projectId) {
      fetchAnalysisTasks()
    } else if (projects.length > 0) {
      router.push(`/analysis?project=${projects[0].id}`)
    }
  }, [projectId, projects, router])

  const fetchProjects = async () => {
    try {
      const response = await fetch('/api/v1/projects/')
      const data = await response.json()
      setProjects(data)
    } catch (error) {
      console.error('Failed to fetch projects:', error)
    }
  }

  const fetchAnalysisTasks = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-tasks`)
      if (response.ok) {
        const data = await response.json()
        setTasks(Array.isArray(data) ? data : [])
      } else {
        setTasks([])
      }
    } catch (error) {
      console.error('Failed to fetch analysis tasks:', error)
      setTasks([])
    } finally {
      setLoading(false)
    }
  }

  const handleTaskCreated = () => {
    fetchAnalysisTasks()
  }

  const handleCreateTask = () => {
    setCreateDialogOpen(true)
  }

  const handleRunTask = async (taskId: string) => {
    try {
      // Trigger execution using the new API endpoint
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-tasks/${taskId}/execute`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({}), // Use task defaults
      })
      if (response.ok) {
        toast.success('Analysis task execution started')
        fetchAnalysisTasks()
      } else {
        toast.error('Failed to start analysis task execution')
      }
    } catch (error) {
      console.error('Failed to run task:', error)
      toast.error('Failed to start analysis task execution')
    }
  }

  const handleCancelTask = async (taskId: string) => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/analysis-tasks/${taskId}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ status: 'suspended' })
      })
      if (response.ok) {
        toast.success('Analysis task suspended')
        fetchAnalysisTasks()
      } else {
        toast.error('Failed to suspend analysis task')
      }
    } catch (error) {
      console.error('Failed to suspend task:', error)
      toast.error('Failed to suspend analysis task')
    }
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
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  if (!projectId) {
    return (
      <div className="p-6">
        <div className="max-w-2xl mx-auto">
          <Card>
            <CardHeader>
              <CardTitle>No Project Selected</CardTitle>
              <CardDescription>
                Please select a project to view its analysis tasks
              </CardDescription>
            </CardHeader>
          </Card>
        </div>
      </div>
    )
  }

  return (
    <div className="p-6 space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Investment Analysis</h1>
          <p className="text-muted-foreground mt-2">
            Manage automated investment analysis tasks using AI agents
          </p>
        </div>
        <Button onClick={handleCreateTask}>
          <Plus className="w-4 h-4 mr-2" />
          Create Analysis Task
        </Button>
      </div>

      {loading ? (
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {[1, 2, 3, 4, 5, 6].map((i) => (
            <Card key={i}>
              <CardHeader className="pb-3">
                <div className="flex items-center gap-2">
                  <Skeleton className="h-5 w-5 rounded" />
                  <Skeleton className="h-5 w-32" />
                </div>
                <Skeleton className="h-4 w-full" />
              </CardHeader>
              <CardContent className="space-y-3">
                <div className="flex items-center gap-2">
                  <Skeleton className="h-4 w-4" />
                  <Skeleton className="h-4 w-24" />
                </div>
                <div className="flex justify-between">
                  <Skeleton className="h-8 w-16" />
                  <Skeleton className="h-8 w-20" />
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      ) : tasks.length === 0 ? (
        <Card className="p-8">
          <div className="text-center">
            <TrendingUp className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
            <h3 className="text-lg font-semibold mb-2">No Analysis Tasks</h3>
            <p className="text-muted-foreground mb-4">
              Create your first analysis task to start automated investment analysis
            </p>
            <Button onClick={handleCreateTask}>
              <Plus className="w-4 h-4 mr-2" />
              Create Analysis Task
            </Button>
          </div>
        </Card>
      ) : (
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {tasks.map((task) => (
            <Card key={task.id} className="hover:shadow-lg transition-shadow">
              <CardHeader className="pb-3">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-2">
                      {getStatusIcon(task.status)}
                      <CardTitle className="text-lg line-clamp-1">
                        {(() => {
                          const tickers = task.tickers || [];
                          return `Analysis: ${tickers.slice(0, 3).join(', ')}${tickers.length > 3 ? ` +${tickers.length - 3}` : ''}`;
                        })()}
                      </CardTitle>
                    </div>
                    <p className="text-sm text-muted-foreground line-clamp-2">
                      {task.model_name || 'Default Model'} • Cron: {task.cron || 'Not set'}
                    </p>
                  </div>
                </div>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="flex items-center justify-between">
                  <Badge className={`${getStatusColor(task.status)} border`}>
                    {task.status}
                  </Badge>
                  <div className="flex items-center gap-1 text-xs text-muted-foreground">
                    <Calendar className="w-3 h-3" />
                    <span>{task.cron || 'No schedule'}</span>
                  </div>
                </div>

                <div className="text-xs space-y-1">
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Agents:</span>
                    <span>{task.agent_ids?.length || 0}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Portfolio:</span>
                    <span>{task.portfolio_id ? 'Selected' : 'None'}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Tickers:</span>
                    <span>{task.tickers?.length || 0}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Model:</span>
                    <span>{task.model_name || 'N/A'}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Schedule:</span>
                    <span className="font-mono text-xs">{task.cron || 'Not set'}</span>
                  </div>
                </div>

                <div className="text-xs text-muted-foreground">
                  <div className="flex justify-between">
                    <span>Created:</span>
                    <span>{formatDate(task.created_at)}</span>
                  </div>
                  {task.updated_at && (
                    <div className="flex justify-between">
                      <span>Updated:</span>
                      <span>{formatDate(task.updated_at)}</span>
                    </div>
                  )}
                </div>

                <div className="flex gap-2 pt-2">
                  {task.status === 'active' && (
                    <Button 
                      size="sm" 
                      onClick={() => handleRunTask(task.id)}
                      className="flex-1"
                    >
                      <Play className="w-3 h-3 mr-1" />
                      Execute
                    </Button>
                  )}
                  {task.status === 'active' && (
                    <Button 
                      size="sm" 
                      variant="outline"
                      onClick={() => handleCancelTask(task.id)}
                      className="flex-1"
                    >
                      <Pause className="w-3 h-3 mr-1" />
                      Suspend
                    </Button>
                  )}
                  <Button 
                    size="sm" 
                    variant="outline"
                    onClick={() => router.push(`/analysis/${task.id}?project=${projectId}`)}
                  >
                    View Details
                  </Button>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      {/* Create Analysis Task Dialog */}
      {projectId && (
        <AnalysisTaskCreateDialog
          open={createDialogOpen}
          onOpenChange={setCreateDialogOpen}
          projectId={projectId}
          onTaskCreated={handleTaskCreated}
        />
      )}
    </div>
  )
}