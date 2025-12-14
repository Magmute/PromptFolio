"use client"

import { useState, useEffect } from 'react'
import { useParams, useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus } from "lucide-react"
import { AgentList } from "@/components/agent-list"
import { AgentCreateDialog } from "@/components/agent-create-dialog"
import type { AgentPublic } from '@/lib/api-types'

export default function ProjectAgentPage() {
  const params = useParams()
  const router = useRouter()
  const projectId = params.projectId as string

  const [agents, setAgents] = useState<AgentPublic[]>([])
  const [loading, setLoading] = useState(true)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)

  useEffect(() => {
    if (projectId) {
      fetchAgents()
    }
  }, [projectId])

  const fetchAgents = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/agents/`)
      const data = await response.json()
      setAgents(data)
    } catch (error) {
      console.error('Failed to fetch agents:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleAgentCreated = (newAgent: AgentPublic) => {
    console.log('Agent created:', newAgent)
    console.log('Navigating to:', `/projects/${projectId}/agents/${newAgent.id}`)
    setAgents(prev => [...prev, newAgent])
    setCreateDialogOpen(false)

    // Force navigation after ensuring dialog is closed
    setTimeout(() => {
      window.location.assign(`/projects/${projectId}/agents/${newAgent.id}`)
    }, 200)
  }

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">AI Trading Agents</h1>
        <Button onClick={() => setCreateDialogOpen(true)}>
          <Plus className="w-4 h-4 mr-2" />
          New Agent
        </Button>
      </div>

      <AgentList
        agents={agents}
        loading={loading}
        projectId={projectId}
        onAgentUpdate={fetchAgents}
      />

      <AgentCreateDialog
        open={createDialogOpen}
        onOpenChange={setCreateDialogOpen}
        projectId={projectId}
        onAgentCreated={handleAgentCreated}
      />
    </div>
  )
}
