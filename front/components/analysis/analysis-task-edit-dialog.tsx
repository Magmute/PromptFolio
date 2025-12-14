"use client"

import { useState, useEffect } from 'react'
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Textarea } from "@/components/ui/textarea"
import { Checkbox } from "@/components/ui/checkbox"
import { 
  Select, 
  SelectContent, 
  SelectItem, 
  SelectTrigger, 
  SelectValue 
} from "@/components/ui/select"
import { toast } from "sonner"
import type { 
  AnalysisTaskPublic, 
  AgentPublic, 
  PortfolioPublic, 
  ProviderConfigPublic, 
  DataSourcePublic 
} from '@/lib/api-types'

interface AnalysisTaskEditDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  task: AnalysisTaskPublic
  agents: AgentPublic[]
  portfolios: PortfolioPublic[]
  providers: ProviderConfigPublic[]
  dataSources: DataSourcePublic[]
  onTaskUpdated: () => void
  projectId: string
}

export function AnalysisTaskEditDialog({ 
  open, 
  onOpenChange, 
  task,
  agents,
  portfolios,
  providers,
  dataSources,
  onTaskUpdated,
  projectId
}: AnalysisTaskEditDialogProps) {
  const [name, setName] = useState('')
  const [selectedAgentIds, setSelectedAgentIds] = useState<string[]>([])
  const [selectedPortfolioId, setSelectedPortfolioId] = useState('')
  const [selectedProviderId, setSelectedProviderId] = useState('')
  const [selectedModelName, setSelectedModelName] = useState('')
  const [selectedDataSourceIds, setSelectedDataSourceIds] = useState<string[]>([])
  const [tickers, setTickers] = useState('')
  const [cronExpression, setCronExpression] = useState('')
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (task && open) {
      // Generate a name based on selected agents
      const agentNames = agents
        .filter(agent => task.agent_ids?.includes(agent.id))
        .map(agent => agent.name)
      
      setName(`Analysis: ${agentNames.slice(0, 2).join(', ')}${agentNames.length > 2 ? ` +${agentNames.length - 2}` : ''}`)
      setSelectedAgentIds(task.agent_ids || [])
      setSelectedPortfolioId(task.portfolio_id || '')
      setSelectedProviderId(task.provider_id || '')
      setSelectedModelName(task.model_name || '')
      setSelectedDataSourceIds(dataSources.map(ds => ds.id))
      setTickers(task.tickers?.join(', ') || '')
      setCronExpression(task.cron || '0 9 * * 1-5')
    }
  }, [task, open, agents, dataSources])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!projectId || !task.id) return

    setLoading(true)
    try {
      // Parse tickers
      const tickersList = tickers
        .split(',')
        .map(ticker => ticker.trim())
        .filter(ticker => ticker.length > 0)

      const taskData = {
        task_type: 'cron',
        cron: cronExpression,
        tickers: tickersList,
        portfolio_id: selectedPortfolioId,
        provider_id: selectedProviderId,
        model_name: selectedModelName,
        agent_ids: selectedAgentIds,
        status: task.status
      }

      const response = await fetch(`/api/v1/projects/${projectId}/analysis-tasks/${task.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(taskData),
      })

      if (response.ok) {
        toast.success('Analysis task updated successfully')
        onTaskUpdated()
        onOpenChange(false)
      } else {
        const error = await response.text()
        toast.error(`Failed to update analysis task: ${error}`)
      }
    } catch (error) {
      console.error('Failed to update analysis task:', error)
      toast.error('Failed to update analysis task')
    } finally {
      setLoading(false)
    }
  }

  const toggleAgent = (agentId: string) => {
    setSelectedAgentIds(prev => 
      prev.includes(agentId) 
        ? prev.filter(id => id !== agentId)
        : [...prev, agentId]
    )
  }

  const toggleDataSource = (dataSourceId: string) => {
    setSelectedDataSourceIds(prev => 
      prev.includes(dataSourceId) 
        ? prev.filter(id => id !== dataSourceId)
        : [...prev, dataSourceId]
    )
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="max-w-7xl w-[95vw] max-h-[95vh] overflow-y-auto">
        <DialogHeader>
          <DialogTitle>Edit Analysis Task</DialogTitle>
          <DialogDescription>
            Modify your automated investment analysis configuration
          </DialogDescription>
        </DialogHeader>

        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Agent Selection */}
          <div className="space-y-3">
            <Label>Agents ({selectedAgentIds.length} selected)</Label>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {agents.map(agent => (
                <div 
                  key={agent.id}
                  className={`p-4 border rounded-lg cursor-pointer transition-colors ${
                    selectedAgentIds.includes(agent.id)
                      ? 'border-primary bg-primary/5'
                      : 'border-gray-200 hover:border-gray-300'
                  }`}
                  onClick={() => toggleAgent(agent.id)}
                >
                  <div className="flex items-start gap-3">
                    <div className={`w-5 h-5 rounded border-2 flex items-center justify-center mt-0.5 transition-colors ${
                      selectedAgentIds.includes(agent.id)
                        ? 'border-primary bg-primary'
                        : 'border-gray-300'
                    }`}>
                      {selectedAgentIds.includes(agent.id) && (
                        <div className="w-2 h-2 bg-white rounded-full"></div>
                      )}
                    </div>
                    <div className="flex-1">
                      <div className="font-medium">{agent.name}</div>
                      <div className="text-sm text-muted-foreground line-clamp-2">
                        {agent.description}
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Portfolio Selection */}
          <div className="space-y-3">
            <Label htmlFor="portfolio">Portfolio</Label>
            <Select value={selectedPortfolioId} onValueChange={setSelectedPortfolioId}>
              <SelectTrigger id="portfolio">
                <SelectValue placeholder="Select portfolio" />
              </SelectTrigger>
              <SelectContent>
                {portfolios.map(portfolio => (
                  <SelectItem key={portfolio.id} value={portfolio.id}>
                    {portfolio.name}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>

          {/* Provider Selection */}
          <div className="space-y-3">
            <Label htmlFor="provider">Provider</Label>
            <Select value={selectedProviderId} onValueChange={setSelectedProviderId}>
              <SelectTrigger id="provider">
                <SelectValue placeholder="Select provider" />
              </SelectTrigger>
              <SelectContent>
                {providers.map(provider => (
                  <SelectItem key={provider.id} value={provider.id}>
                    {provider.name}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>

          {/* Model Selection */}
          <div className="space-y-3">
            <Label htmlFor="modelName">Model Name</Label>
            <Input
              id="modelName"
              value={selectedModelName}
              onChange={(e) => setSelectedModelName(e.target.value)}
              placeholder="gpt-4, gpt-3.5-turbo, claude-3, etc."
            />
          </div>

          {/* Data Source Selection */}
          <div className="space-y-3">
            <Label>Data Sources ({selectedDataSourceIds.length} selected)</Label>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {dataSources.map(dataSource => (
                <div 
                  key={dataSource.id}
                  className={`p-4 border rounded-lg cursor-pointer transition-colors ${
                    selectedDataSourceIds.includes(dataSource.id)
                      ? 'border-primary bg-primary/5'
                      : 'border-gray-200 hover:border-gray-300'
                  }`}
                  onClick={() => toggleDataSource(dataSource.id)}
                >
                  <div className="flex items-start gap-3">
                    <Checkbox
                      checked={selectedDataSourceIds.includes(dataSource.id)}
                      onCheckedChange={() => toggleDataSource(dataSource.id)}
                      className="mt-0.5"
                    />
                    <div className="flex-1">
                      <div className="font-medium">{dataSource.name}</div>
                      <div className="text-sm text-muted-foreground line-clamp-2">
                        {dataSource.description || 'No description'}
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Tickers Configuration */}
          <div className="space-y-3">
            <Label htmlFor="tickers">Stock Tickers (comma-separated)</Label>
            <Textarea
              id="tickers"
              value={tickers}
              onChange={(e) => setTickers(e.target.value)}
              placeholder="AAPL, GOOGL, MSFT, TSLA"
              rows={3}
            />
          </div>

          {/* Cron Schedule */}
          <div className="space-y-3">
            <Label htmlFor="cronExpression">Cron Expression</Label>
            <Input
              id="cronExpression"
              value={cronExpression}
              onChange={(e) => setCronExpression(e.target.value)}
              placeholder="0 9 * * 1-5"
              className="font-mono"
            />
            <div className="text-xs text-muted-foreground">
              <div className="space-y-1">
                <div>Format: minute hour day month day-of-week</div>
                <div>Examples:</div>
                <div>• <code className="bg-gray-100 px-1 rounded">0 9 * * 1-5</code> - 9 AM on weekdays</div>
                <div>• <code className="bg-gray-100 px-1 rounded">0 18 * * *</code> - 6 PM daily</div>
                <div>• <code className="bg-gray-100 px-1 rounded">0 9 * * 1</code> - 9 AM on Mondays</div>
              </div>
            </div>
          </div>

          {/* Action Buttons */}
          <DialogFooter className="gap-2 pt-4">
            <Button type="button" variant="outline" onClick={() => onOpenChange(false)}>
              Cancel
            </Button>
            <Button type="submit" disabled={loading}>
              {loading ? 'Updating...' : 'Update Analysis Task'}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  )
}