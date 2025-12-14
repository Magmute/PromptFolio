"use client"

import Link from 'next/link'

import { useState, useEffect } from 'react'
import { useSearchParams, useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus } from "lucide-react"
import { DataSourceList } from "@/components/data-source-list"
import { DataSourceCreateDialog } from "@/components/data-source-create-dialog"
import type { DataSourcePublic, ProjectWithMemberPublic } from '@/lib/api-types'

export default function DataSourcesPage() {
  const searchParams = useSearchParams()
  const router = useRouter()
  const projectId = searchParams.get('project')
  
  const [dataSources, setDataSources] = useState<DataSourcePublic[]>([])
  const [loading, setLoading] = useState(true)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)
  const [projects, setProjects] = useState<ProjectWithMemberPublic[]>([])

  useEffect(() => {
    fetchProjects()
  }, [])

  useEffect(() => {
    if (projectId) {
      fetchDataSources()
    } else if (projects.length > 0) {
      // Default to first project when none selected
      router.push(`/data-sources?project=${projects[0].id}`)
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

  const fetchDataSources = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/`)
      const data = await response.json()
      // Ensure data is an array, handle different response formats
      const dataSources = Array.isArray(data) ? data : (data?.items || data?.data || [])
      setDataSources(dataSources)
    } catch (error) {
      console.error('Failed to fetch data sources:', error)
      setDataSources([]) // Set empty array on error
    } finally {
      setLoading(false)
    }
  }

  const handleDataSourceCreated = (newDataSource: DataSourcePublic) => {
    setDataSources([...dataSources, newDataSource])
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
                Please select a project to view its data source management features
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/projects/data-sources" className="text-primary hover:underline">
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
        <h1 className="text-3xl font-bold">Data Sources</h1>
        <Button onClick={() => setCreateDialogOpen(true)}>
          <Plus className="w-4 h-4 mr-2" />
          Add Data Source
        </Button>
      </div>

      <DataSourceList
        dataSources={dataSources}
        loading={loading}
        projectId={projectId}
        onDataSourceUpdate={fetchDataSources}
      />

      <DataSourceCreateDialog
        open={createDialogOpen}
        onOpenChange={setCreateDialogOpen}
        projectId={projectId}
        onDataSourceCreated={handleDataSourceCreated}
      />
    </div>
  )
}