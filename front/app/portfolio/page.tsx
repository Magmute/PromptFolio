"use client"

import Link from 'next/link'

import { useState, useEffect } from 'react'
import { useSearchParams, useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus } from "lucide-react"
import { PortfolioList } from "@/components/portfolio-list"
import { PortfolioCreateDialog } from "@/components/portfolio-create-dialog"
import type { PortfolioPublic, ProjectWithMemberPublic } from '@/lib/api-types'

export default function PortfolioPage() {
  const searchParams = useSearchParams()
  const router = useRouter()
  const projectId = searchParams.get('project')
  
  const [portfolios, setPortfolios] = useState<PortfolioPublic[]>([])
  const [loading, setLoading] = useState(true)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)
  const [projects, setProjects] = useState<ProjectWithMemberPublic[]>([])

  useEffect(() => {
    fetchProjects()
  }, [])

  useEffect(() => {
    if (projectId) {
      fetchPortfolios()
    } else if (projects.length > 0) {
      // Default to first project when none selected
      router.push(`/portfolio?project=${projects[0].id}`)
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

  const fetchPortfolios = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios`)
      const data = await response.json()
      // Ensure data is an array, handle different response formats
      const portfolios = Array.isArray(data) ? data : (data?.items || data?.data || [])
      setPortfolios(portfolios)
    } catch (error) {
      console.error('Failed to fetch portfolios:', error)
      setPortfolios([]) // Set empty array on error
    } finally {
      setLoading(false)
    }
  }

  const handlePortfolioCreated = (newPortfolio: PortfolioPublic) => {
    setPortfolios([...portfolios, newPortfolio])
    setCreateDialogOpen(false)
  }

  if (!projectId) {
    return (
      <div className="p-6">
        <div className="max-w-2xl mx-auto">
          <Card>
            <CardHeader>
              <CardTitle>No Project Selected</CardTitle>
              <CardDescription>
                Please select a project to view its portfolio management features
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/projects/portfolio" className="text-primary hover:underline">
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