"use client"

import { useState, useEffect, useCallback } from 'react'
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Skeleton } from "@/components/ui/skeleton"
import { Bot, Wallet, Database, Target, Clock, Check, Settings, Cpu } from "lucide-react"
import { toast } from "sonner"
import type { AnalysisTaskCreate, AnalysisTaskExecutionCreate, AgentPublic, PortfolioPublic, DataSourcePublic, WatchStockPublic, ProviderConfigPublic } from '@/lib/api-types'
import { 
  getProviderTemplate, 
  getDefaultModels 
} from '@/lib/provider-service'

interface AnalysisTaskCreateDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  projectId: string
  onTaskCreated?: () => void
}

export function AnalysisTaskCreateDialog({
  open,
  onOpenChange,
  projectId,
  onTaskCreated
}: AnalysisTaskCreateDialogProps) {
  const [loading, setLoading] = useState(false)
  const [dataLoading, setDataLoading] = useState(true)
  
  // Data state
  const [agents, setAgents] = useState<AgentPublic[]>([])
  const [portfolios, setPortfolios] = useState<PortfolioPublic[]>([])
  const [dataSources, setDataSources] = useState<DataSourcePublic[]>([])
  const [watchList, setWatchList] = useState<WatchStockPublic[]>([])
  const [providers, setProviders] = useState<ProviderConfigPublic[]>([])
  
  // Form state - only cron type supported
  const [cronExpression, setCronExpression] = useState('0 9 * * 1-5') // Default: 9 AM on weekdays
  
  // Selection state
  const [selectedAgentIds, setSelectedAgentIds] = useState<string[]>([])
  const [selectedPortfolioId, setSelectedPortfolioId] = useState<string>('')
  const [selectedDataSourceIds, setSelectedDataSourceIds] = useState<string[]>([])
  const [selectedProviderId, setSelectedProviderId] = useState<string>('')
  const [selectedModelName, setSelectedModelName] = useState<string>('')
  const [tickers, setTickers] = useState('')

  const fetchData = useCallback(async () => {
    if (!projectId) return
    
    setDataLoading(true)
    try {
      const [agentsRes, portfoliosRes, dataSourcesRes, watchListRes, providersRes] = await Promise.all([
        fetch(`/api/v1/projects/${projectId}/agents`),
        fetch(`/api/v1/projects/${projectId}/portfolios`),
        fetch(`/api/v1/projects/${projectId}/data-sources`),
        fetch(`/api/v1/projects/${projectId}/watch-list`),
        fetch(`/api/v1/provider-configs`)
      ])

      if (agentsRes.ok) {
        const agentsData = await agentsRes.json()
        setAgents(Array.isArray(agentsData) ? agentsData : [])
      }

      if (portfoliosRes.ok) {
        const portfoliosData = await portfoliosRes.json()
        const portfolioArray = Array.isArray(portfoliosData) ? portfoliosData : []
        setPortfolios(portfolioArray)
        // Set first portfolio as default selection only if none selected
        if (portfolioArray.length > 0 && !selectedPortfolioId) {
          setSelectedPortfolioId(portfolioArray[0].id)
        }
      }

      if (dataSourcesRes.ok) {
        const dataSourcesData = await dataSourcesRes.json()
        const dsArray = Array.isArray(dataSourcesData) ? dataSourcesData : []
        setDataSources(dsArray)
        // Default to all data sources selected only if none selected
        if (dsArray.length > 0 && selectedDataSourceIds.length === 0) {
          setSelectedDataSourceIds(dsArray.map(ds => ds.id))
        }
      }

      if (watchListRes.ok) {
        const watchListData = await watchListRes.json()
        setWatchList(Array.isArray(watchListData) ? watchListData : [])
      }

      if (providersRes.ok) {
        const providersData = await providersRes.json()
        const providerArray = Array.isArray(providersData) ? providersData : []
        setProviders(providerArray)
        // Set first provider as default selection only if none selected
        if (providerArray.length > 0 && !selectedProviderId) {
          setSelectedProviderId(providerArray[0].id)
          // Set default model from provider content
          const defaultModel = providerArray[0].default_model || 'gpt-4'
          setSelectedModelName(defaultModel)
        }
      }
    } catch (error) {
      console.error('Failed to fetch data:', error)
      toast.error('Failed to load data')
    } finally {
      setDataLoading(false)
    }
  }, [projectId])

  useEffect(() => {
    if (open && projectId) {
      fetchData()
    }
  }, [open, projectId])

  // Update tickers when portfolio selection changes
  useEffect(() => {
    if (!selectedPortfolioId) {
      setTickers('')
      return
    }
    
    const selectedPortfolio = portfolios.find(p => p.id === selectedPortfolioId)
    if (!selectedPortfolio) return
    
    const portfolioTickers = selectedPortfolio?.positions?.map((pos: { symbol?: string; ticker?: string }) => pos.symbol || pos.ticker).filter(Boolean) || []
    const watchListTickers = watchList.map(stock => stock.symbol)
    
    const allTickers = [...new Set([...watchListTickers, ...portfolioTickers])]
    setTickers(allTickers.join(', '))
  }, [selectedPortfolioId, portfolios, watchList])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    if (loading) return
    
    if (selectedAgentIds.length === 0) {
      toast.error('Please select at least one agent')
      return
    }

    if (!selectedPortfolioId) {
      toast.error('Please select a portfolio')
      return
    }

    if (selectedDataSourceIds.length === 0) {
      toast.error('Please select at least one data source')
      return
    }

    if (!selectedProviderId) {
      toast.error('Please select a provider')
      return
    }

    if (!selectedModelName.trim()) {
      toast.error('Please specify a model name')
      return
    }

    if (!cronExpression.trim()) {
      toast.error('Please specify a cron expression')
      return
    }

    // Basic cron expression validation (5 parts)
    const cronParts = cronExpression.trim().split(/\s+/)
    if (cronParts.length !== 5) {
      toast.error('Cron expression must have 5 parts: minute hour day month day-of-week')
      return
    }

    setLoading(true)

    try {
      // Parse tickers from input
      const tickersList = tickers
        .split(',')
        .map(t => t.trim().toUpperCase())
        .filter(t => t.length > 0)

      // Generate prompt from agent descriptions
      const selectedAgents = agents.filter(agent => selectedAgentIds.includes(agent.id))
      const promptText = selectedAgents.map(agent => 
        `Agent: ${agent.name}\nDescription: ${agent.description}\nPrompt: ${agent.prompt}`
      ).join('\n\n')

      // Get selected provider data
      const selectedProvider = providers.find(p => p.id === selectedProviderId)
      const providerName = selectedProvider?.name || 'openai'

      const taskData: AnalysisTaskCreate = {
        task_type: 'cron',
        cron: cronExpression,
        tickers: tickersList,
        portfolio_id: selectedPortfolioId,
        provider_id: selectedProviderId,
        model_name: selectedModelName,
        prompt: promptText,
        agent_ids: selectedAgentIds,
        project_id: projectId,
        status: 'active'
      }

      const response = await fetch(`/api/v1/projects/${projectId}/analysis-tasks`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(taskData),
      })

      if (response.ok) {
        toast.success('Analysis task created successfully')
        onTaskCreated?.()
        onOpenChange(false)
        // Reset form state
        setSelectedAgentIds([])
        setSelectedPortfolioId('')
        setSelectedDataSourceIds([])
        setSelectedProviderId('')
        setSelectedModelName('')
        setTickers('')
        setCronExpression('0 9 * * 1-5')
      } else {
        const error = await response.text()
        toast.error(`Failed to create analysis task: ${error}`)
      }
    } catch (error) {
      console.error('Failed to create analysis task:', error)
      toast.error('Failed to create analysis task')
    } finally {
      setLoading(false)
    }
  }

  const toggleAgent = useCallback((agentId: string) => {
    setSelectedAgentIds(prev => 
      prev.includes(agentId) 
        ? prev.filter(id => id !== agentId)
        : [...prev, agentId]
    )
  }, [])

  const handleCronChange = useCallback((newCron: string) => {
    setCronExpression(newCron)
  }, [])

  const toggleDataSource = useCallback((dataSourceId: string) => {
    setSelectedDataSourceIds(prev => 
      prev.includes(dataSourceId) 
        ? prev.filter(id => id !== dataSourceId)
        : [...prev, dataSourceId]
    )
  }, [])

  const [providerDefaultModels, setProviderDefaultModels] = useState<string[]>([])

  // Update default models when provider changes
  useEffect(() => {
    if (selectedProviderId && providers) {
      const selectedProvider = providers.find((p: ProviderConfigPublic) => p.id === selectedProviderId);
      if (selectedProvider) {
        // Set the provider name to get default models
        const template = getProviderTemplate(selectedProvider.name);
        if (template) {
          setProviderDefaultModels(template.defaultModels);
          // If no model is selected yet, set the first default model
          if (!selectedModelName) {
            setSelectedModelName(template.defaultModels[0] || selectedProvider.default_model || '');
          }
        } else {
          setProviderDefaultModels([]);
        }
      }
    } else {
      setProviderDefaultModels([]);
    }
  }, [selectedProviderId, providers, selectedModelName]);

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="max-w-7xl w-[95vw] max-h-[95vh] overflow-y-auto">
        <DialogHeader>
          <DialogTitle>Create Analysis Task</DialogTitle>
          <DialogDescription>
            Configure your automated investment analysis
          </DialogDescription>
        </DialogHeader>

        <form onSubmit={handleSubmit} className="space-y-6">
          {dataLoading ? (
            <div className="space-y-6">
              {[1, 2, 3].map(i => (
                <Card key={i}>
                  <CardHeader>
                    <Skeleton className="h-6 w-32" />
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-2 gap-4">
                      {[1, 2].map(j => (
                        <Skeleton key={j} className="h-16 w-full" />
                      ))}
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          ) : (
            <>
              {/* Agent Selection */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Bot className="w-5 h-5" />
                    Select Agents ({selectedAgentIds.length} selected)
                  </CardTitle>
                  <CardDescription>
                    Choose one or more AI agents to analyze your portfolio
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  {agents.length === 0 ? (
                    <div className="text-center py-8 text-muted-foreground">
                      No agents available. Please create agents first.
                    </div>
                  ) : (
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
                                <Check className="w-3 h-3 text-white" />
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
                  )}
                </CardContent>
              </Card>

              {/* Portfolio Selection */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Wallet className="w-5 h-5" />
                    Select Portfolio
                  </CardTitle>
                  <CardDescription>
                    Choose the portfolio to analyze
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  {portfolios.length === 0 ? (
                    <div className="text-center py-8 text-muted-foreground">
                      No portfolios available. Please create a portfolio first.
                    </div>
                  ) : (
                    <div className="space-y-3">
                      {portfolios.map(portfolio => (
                        <div 
                          key={portfolio.id}
                          className={`flex items-start gap-3 p-4 border rounded-lg transition-colors cursor-pointer ${
                            selectedPortfolioId === portfolio.id 
                              ? 'border-primary bg-primary/5' 
                              : 'border-gray-200 hover:border-gray-300'
                          }`}
                          onClick={(e) => {
                            e.preventDefault()
                            if (e.target === e.currentTarget || !(e.target as HTMLElement).closest('input')) {
                              setSelectedPortfolioId(portfolio.id)
                            }
                          }}
                        >
                          <input
                            type="radio"
                            name="portfolio"
                            value={portfolio.id}
                            checked={selectedPortfolioId === portfolio.id}
                            onChange={() => setSelectedPortfolioId(portfolio.id)}
                            className="mt-1 w-4 h-4 border-gray-300 focus:ring-primary"
                          />
                          <div className="flex-1">
                            <div className="font-medium">{portfolio.name}</div>
                            <div className="text-sm text-muted-foreground">
                              Cash: ${portfolio.cash?.toLocaleString() || '0'}
                            </div>
                            <div className="text-sm text-muted-foreground">
                              Positions: {portfolio.positions?.length || 0}
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  )}
                </CardContent>
              </Card>

              {/* Provider Selection */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Settings className="w-5 h-5" />
                    Select Provider
                  </CardTitle>
                  <CardDescription>
                    Choose the AI provider for analysis
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  {providers.length === 0 ? (
                    <div className="text-center py-8 text-muted-foreground">
                      No providers available. Please configure a provider first.
                    </div>
                  ) : (
                    <div className="space-y-3">
                      {providers.map(provider => (
                        <div 
                          key={provider.id}
                          className={`flex items-start gap-3 p-4 border rounded-lg transition-colors cursor-pointer ${
                            selectedProviderId === provider.id 
                              ? 'border-primary bg-primary/5' 
                              : 'border-gray-200 hover:border-gray-300'
                          }`}
                          onClick={(e) => {
                            e.preventDefault()
                            e.stopPropagation()
                            if (e.target === e.currentTarget || !(e.target as HTMLElement).closest('input')) {
                              setSelectedProviderId(provider.id)
                              // Auto-update model name from provider content
                              const defaultModel = provider.default_model || 'gpt-4'
                              setSelectedModelName(defaultModel)
                            }
                          }}
                        >
                          <input
                            type="radio"
                            name="provider"
                            value={provider.id}
                            checked={selectedProviderId === provider.id}
                            onChange={(e) => {
                              e.stopPropagation()
                              setSelectedProviderId(provider.id)
                              const defaultModel = provider.default_model || 'gpt-4'
                              setSelectedModelName(defaultModel)
                            }}
                            className="mt-1 w-4 h-4 border-gray-300 focus:ring-primary"
                          />
                          <div className="flex-1">
                            <div className="font-medium">{provider.name}</div>
                            <div className="text-sm text-muted-foreground">
                              Provider: {provider.name}
                            </div>
                            <div className="text-sm text-muted-foreground">
                              Status: {provider.status}
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  )}
                </CardContent>
              </Card>

              {/* Model Selection */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Cpu className="w-5 h-5" />
                    Select Model
                  </CardTitle>
                  <CardDescription>
                    Specify the AI model to use for analysis
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {providerDefaultModels.length > 0 ? (
                      <>
                        <Label htmlFor="modelName">Model Name</Label>
                        <select
                          id="modelName"
                          value={selectedModelName}
                          onChange={(e) => setSelectedModelName(e.target.value)}
                          className="w-full p-2 border rounded-md"
                        >
                          {providerDefaultModels.map((model) => (
                            <option key={model} value={model}>
                              {model}
                            </option>
                          ))}
                        </select>
                        <div className="text-xs text-muted-foreground">
                          Select from provider's supported models
                        </div>
                      </>
                    ) : (
                      <>
                        <Label htmlFor="modelName">Model Name</Label>
                        <Input
                          id="modelName"
                          value={selectedModelName}
                          onChange={(e) => setSelectedModelName(e.target.value)}
                          placeholder="gpt-4, gpt-3.5-turbo, claude-3, etc."
                        />
                      </>
                    )}
                    {selectedProviderId && (
                      <div className="text-xs text-muted-foreground">
                        Selected provider: {providers.find(p => p.id === selectedProviderId)?.name}
                      </div>
                    )}
                  </div>
                </CardContent>
              </Card>

              {/* Data Source Selection */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Database className="w-5 h-5" />
                    Select Data Sources ({selectedDataSourceIds.length} selected)
                  </CardTitle>
                  <CardDescription>
                    Choose data sources for analysis (all selected by default)
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  {dataSources.length === 0 ? (
                    <div className="text-center py-8 text-muted-foreground">
                      No data sources available. Please add data sources first.
                    </div>
                  ) : (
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
                            <div className={`w-5 h-5 rounded border-2 flex items-center justify-center mt-0.5 transition-colors ${
                              selectedDataSourceIds.includes(dataSource.id)
                                ? 'border-primary bg-primary'
                                : 'border-gray-300'
                            }`}>
                              {selectedDataSourceIds.includes(dataSource.id) && (
                                <Check className="w-3 h-3 text-white" />
                              )}
                            </div>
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
                  )}
                </CardContent>
              </Card>

              {/* Tickers Configuration */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Target className="w-5 h-5" />
                    Target Tickers
                  </CardTitle>
                  <CardDescription>
                    Tickers from watch list and portfolio positions (editable)
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    <Label htmlFor="tickers">Stock Tickers (comma-separated)</Label>
                    <Input
                      id="tickers"
                      value={tickers}
                      onChange={(e) => setTickers(e.target.value)}
                      placeholder="AAPL, GOOGL, MSFT, TSLA"
                    />
                    <div className="text-xs text-muted-foreground">
                      Automatically populated from watch list and selected portfolio
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* Cron Schedule */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Clock className="w-5 h-5" />
                    Cron Schedule
                  </CardTitle>
                  <CardDescription>
                    Configure when the analysis task should run using cron format
                  </CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div>
                    <Label htmlFor="cronExpression">Cron Expression</Label>
                    <Input
                      id="cronExpression"
                      value={cronExpression}
                      onChange={(e) => handleCronChange(e.target.value)}
                      placeholder="0 9 * * 1-5"
                      className="font-mono"
                    />
                    <div className="text-xs text-muted-foreground mt-2">
                      <div className="space-y-1">
                        <div>Format: minute hour day month day-of-week</div>
                        <div>Examples:</div>
                        <div>• <code className="bg-gray-100 px-1 rounded">0 9 * * 1-5</code> - 9 AM on weekdays</div>
                        <div>• <code className="bg-gray-100 px-1 rounded">0 18 * * *</code> - 6 PM daily</div>
                        <div>• <code className="bg-gray-100 px-1 rounded">0 9 * * 1</code> - 9 AM on Mondays</div>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </>
          )}

          {/* Action Buttons */}
          <div className="flex gap-3 pt-6">
            <Button type="button" variant="outline" onClick={() => onOpenChange(false)}>
              Cancel
            </Button>
            <Button type="submit" disabled={loading || dataLoading}>
              {loading ? 'Creating...' : 'Create Analysis Task'}
            </Button>
          </div>
        </form>
      </DialogContent>
    </Dialog>
  )
}