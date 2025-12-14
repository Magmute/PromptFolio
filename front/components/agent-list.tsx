"use client"

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Skeleton } from "@/components/ui/skeleton"
import { formatDistanceToNow } from 'date-fns'
import { Bot, Clock } from 'lucide-react'
import type { AgentPublic } from '@/lib/api-types'

interface AgentListProps {
  agents: AgentPublic[]
  loading: boolean
  projectId: string
  onAgentUpdate?: () => void
}

export function AgentList({ agents, loading }: AgentListProps) {
  const router = useRouter()

  if (loading) {
    return (
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {[1, 2, 3, 4, 5, 6].map((i) => (
          <Card key={i} className="h-36">
            <CardHeader className="pb-2">
              <div className="flex items-center gap-2">
                <Skeleton className="h-8 w-8 rounded-full" />
                <Skeleton className="h-5 w-3/4" />
              </div>
            </CardHeader>
            <CardContent className="space-y-2">
              <Skeleton className="h-10 w-full" />
              <div className="flex items-center gap-1">
                <Skeleton className="h-3 w-3" />
                <Skeleton className="h-3 w-12" />
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    )
  }


  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
      {agents.map((agent) => (
        <Card
          key={agent.id}
          className="group hover:shadow-lg transition-all cursor-pointer hover:border-primary/20"
          onClick={() => router.push(`/projects/${agent.project_id}/agents/${agent.id}`)}
        >
          <CardHeader className="pb-3">
            <div className="flex items-start gap-3">
              <div className="bg-primary/10 p-2 rounded-full group-hover:bg-primary/20 transition-colors shrink-0">
                <Bot className="h-5 w-5 text-primary" />
              </div>
              <div className="flex-1 min-w-0">
                <CardTitle className="text-lg font-semibold line-clamp-1">
                  {agent.name}
                </CardTitle>
                {agent.description && (
                  <p className="text-sm text-muted-foreground line-clamp-2 mt-2">
                    {agent.description}
                  </p>
                )}
              </div>
            </div>
          </CardHeader>
          <CardContent className="pt-0">
            <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11">
              <Clock className="h-3 w-3" />
              <span>
                {formatDistanceToNow(new Date(agent.updated_at || agent.created_at), { addSuffix: true })}
              </span>
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  )
}
