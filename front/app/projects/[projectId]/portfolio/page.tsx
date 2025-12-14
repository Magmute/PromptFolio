"use client"

import { useState, useEffect } from 'react'
import { useParams } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus } from "lucide-react"
import { PortfolioList } from "@/components/portfolio-list"
import { PortfolioCreateDialog } from "@/components/portfolio-create-dialog"
import type { PortfolioPublic } from '@/lib/api-types'

export default function ProjectPortfolioPage() {
  const params = useParams()
  const projectId = params.projectId as string
  
  const [portfolios, setPortfolios] = useState<PortfolioPublic[]>([])
  const [loading, setLoading] = useState(true)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)

  useEffect(() => {
    if (projectId) {
      fetchPortfolios()
    }
  }, [projectId])

  const fetchPortfolios = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios`)
      const data = await response.json()
      setPortfolios(data)
    } catch (error) {
      console.error('Failed to fetch portfolios:', error)
    } finally {
      setLoading(false)
    }
  }

  const handlePortfolioCreated = (newPortfolio: PortfolioPublic) => {
    setPortfolios([...portfolios, newPortfolio])
    setCreateDialogOpen(false)
  }

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Portfolio Management</h1>
        <Button onClick={() => setCreateDialogOpen(true)}>
          <Plus className="w-4 h-4 mr-2" />
          New Portfolio
        </Button>
      </div>

      <PortfolioList
        portfolios={portfolios}
        loading={loading}
        projectId={projectId}
        onPortfolioUpdate={fetchPortfolios}
      />

      <PortfolioCreateDialog
        open={createDialogOpen}
        onOpenChange={setCreateDialogOpen}
        projectId={projectId}
        onPortfolioCreated={handlePortfolioCreated}
      />
    </div>
  )
}