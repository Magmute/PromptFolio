"use client"

import { useState, useEffect, useCallback } from 'react'
import { useSearchParams, useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Skeleton } from "@/components/ui/skeleton"
import { ArrowLeft, Calendar, Clock, Bot, Wallet, Database, Target, Check } from "lucide-react"
import { toast } from "sonner"
import type { AnalysisTaskCreate, AgentPublic, PortfolioPublic, DataSourcePublic, WatchStockPublic } from '@/lib/api-types'

export default function CreateAnalysisTaskPage() {
  const searchParams = useSearchParams()
  const router = useRouter()
  const projectId = searchParams.get('project')

  const [loading, setLoading] = useState(false)
  const [dataLoading, setDataLoading] = useState(true)

  // Data state
  const [agents, setAgents] = useState<AgentPublic[]>([])
  const [portfolios, setPortfolios] = useState<PortfolioPublic[]>([])
  const [dataSources, setDataSources] = useState<DataSourcePublic[]>([])
  const [watchList, setWatchList] = useState<WatchStockPublic[]>([])

  // Form state - only cron type supported
  const [cronExpression, setCronExpression] = useState('0 9 * * 1-5') // Default: 9 AM on weekdays

  // Selection state
  const [selectedAgentIds, setSelectedAgentIds] = useState<string[]>([])
  const [selectedPortfolioId, setSelectedPortfolioId] = useState<string>('')
  const [selectedDataSourceIds, setSelectedDataSourceIds] = useState<string[]>([])
  const [tickers, setTickers] = useState('')

  const fetchData = useCallback(async () => {
    if (!projectId) return

    setDataLoading(true)
    try {
      const [agentsRes, portfoliosRes, dataSourcesRes, watchListRes] = await Promise.all([
        fetch(`/api/v1/projects/${projectId}/agents`),
        fetch(`/api/v1/projects/${projectId}/portfolios`),
        fetch(`/api/v1/projects/${projectId}/data-sources`),
        fetch(`/api/v1/projects/${projectId}/watch-list`)
      ])

      if (agentsRes.ok) {
        const agentsData = await agentsRes.json()
        setAgents(Array.isArray(agentsData) ? agentsData : [])
      }

      if (portfoliosRes.ok) {
        const portfoliosData = await portfoliosRes.json()
        const portfolioArray = Array.isArray(portfoliosData) ? portfoliosData : []
        setPortfolios(portfolioArray)
        // Set first portfolio as default selection
        if (portfolioArray.length > 0 && !selectedPortfolioId) {
          setSelectedPortfolioId(portfolioArray[0].id)
        }
      }

      if (dataSourcesRes.ok) {
        const dataSourcesData = await dataSourcesRes.json()
        const dsArray = Array.isArray(dataSourcesData) ? dataSourcesData : []
        setDataSources(dsArray)
        // Default to all data sources selected
        setSelectedDataSourceIds(dsArray.map(ds => ds.id))
      }

      if (watchListRes.ok) {
        const watchListData = await watchListRes.json()
        setWatchList(Array.isArray(watchListData) ? watchListData : [])
      }
    } catch (error) {
      console.error('Failed to fetch data:', error)
      toast.error('Failed to load data')
    } finally {
      setDataLoading(false)
    }
  }, [projectId])

  useEffect(() => {
    if (projectId) {
      fetchData()
    }
  }, [projectId]) // Remove fetchData from dependencies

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
    e.stopPropagation()

    if (loading) return // Prevent multiple submissions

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

      const taskData: AnalysisTaskCreate = {
        task_type: 'cron',
        cron: cronExpression,
        tickers: tickersList,
        portfolio_id: selectedPortfolioId,
        provider_id: '', // Will be set by backend or configured separately
        model_name: 'gpt-4', // Default model
        prompt: promptText,
        agent_ids: selectedAgentIds,
        project_id: projectId!,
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
        router.push(`/analysis?project=${projectId}`)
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

  const handleCancel = () => {
    router.push(`/analysis?project=${projectId}`)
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

  if (!projectId) {
    return (
      <div className="p-6">
        <Card>
          <CardHeader>
            <CardTitle>No Project Selected</CardTitle>
            <CardDescription>
              Please select a project to create analysis tasks
            </CardDescription>
          </CardHeader>
        </Card>
      </div>
    )
  }

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <Button
            variant="ghost"
            size="sm"
            onClick={handleCancel}
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back to Analysis
          </Button>
          <div>
            <h1 className="text-3xl font-bold tracking-tight">Create Analysis Task</h1>
            <p className="text-muted-foreground mt-2">
              Configure your automated investment analysis
            </p>
          </div>
        </div>
      </div>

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
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
                    {agents.map(agent => (
                      <div
                        key={agent.id}
                        className={`p-3 border rounded-lg cursor-pointer transition-colors ${selectedAgentIds.includes(agent.id)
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
                        className={`flex items-start gap-3 p-3 border rounded-lg transition-colors cursor-pointer ${selectedPortfolioId === portfolio.id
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
                          onChange={(e) => {
                            e.stopPropagation()
                            setSelectedPortfolioId(portfolio.id)
                          }}
                          className="mt-1 w-4 h-4 text-primary border-gray-300 focus:ring-primary"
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
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
                    {dataSources.map(dataSource => (
                      <div
                        key={dataSource.id}
                        className={`p-3 border rounded-lg cursor-pointer transition-colors ${selectedDataSourceIds.includes(dataSource.id)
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
                    onChange={(e) => {
                      e.stopPropagation()
                      handleCronChange(e.target.value)
                    }}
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
          <Button type="button" variant="outline" onClick={handleCancel}>
            Cancel
          </Button>
          <Button type="submit" disabled={loading || dataLoading}>
            {loading ? 'Creating...' : 'Create Analysis Task'}
          </Button>
        </div>
      </form>
    </div>
  )
}
