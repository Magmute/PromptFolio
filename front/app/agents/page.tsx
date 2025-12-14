"use client"

import Link from 'next/link'

import { useState, useEffect } from 'react'
import { useSearchParams, useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus } from "lucide-react"
import { AgentList } from "@/components/agent-list"
import { AgentCreateDialog } from "@/components/agent-create-dialog"
import type { AgentPublic, ProjectWithMemberPublic } from '@/lib/api-types'

export default function AgentPage() {
  const searchParams = useSearchParams()
  const router = useRouter()
  const projectId = searchParams.get('project')

  const [agents, setAgents] = useState<AgentPublic[]>([])
  const [loading, setLoading] = useState(true)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)
  const [projects, setProjects] = useState<ProjectWithMemberPublic[]>([])

  useEffect(() => {
    fetchProjects()
  }, [])

  useEffect(() => {
    if (projectId) {
      fetchAgents()
    } else if (projects.length > 0) {
      // Default to first project when none selected
      router.push(`/agents?project=${projects[0].id}`)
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

  const fetchAgents = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/agents/`)
      const data = await response.json()
      // Ensure data is an array, handle different response formats
      const agents = Array.isArray(data) ? data : (data?.items || data?.data || [])
      setAgents(agents)
    } catch (error) {
      console.error('Failed to fetch agents:', error)
      setAgents([]) // Set empty array on error
    } finally {
      setLoading(false)
    }
  }

  const handleAgentCreated = (newAgent: AgentPublic) => {
    setAgents([...agents, newAgent])
    setCreateDialogOpen(false)
  }

  const handleAgentUpdated = () => {
    fetchAgents()
  }

  if (!projectId) {
    return (
      <div className="p-6">
        <div className="max-w-2xl mx-auto">
          <Card>
            <CardHeader>
              <CardTitle>No Project Selected</CardTitle>
              <CardDescription>
                Please select a project to view its AI trading agents
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/projects/agents" className="text-primary hover:underline">
                Go to project selection →
              </Link>
            </CardContent>
          </Card>
        </div>
      </div>
    )
  }

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">AI Trading Agents</h1>
        <Button onClick={() => setCreateDialogOpen(true)}>
          <Plus className="w-4 h-4 mr-2" />
          Create Agent
        </Button>
      </div>

      <AgentList
        agents={agents}
        loading={loading}
        projectId={projectId}
        onAgentUpdate={handleAgentUpdated}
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
