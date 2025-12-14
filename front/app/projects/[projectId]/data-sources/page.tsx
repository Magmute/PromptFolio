"use client"

import { useState, useEffect } from 'react'
import { useParams } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus } from "lucide-react"
import { DataSourceList } from "@/components/data-source-list"
import { DataSourceCreateDialog } from "@/components/data-source-create-dialog"
import type { DataSourcePublic } from '@/lib/api-types'

export default function ProjectDataSourcesPage() {
  const params = useParams()
  const projectId = params.projectId as string
  
  const [dataSources, setDataSources] = useState<DataSourcePublic[]>([])
  const [loading, setLoading] = useState(true)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)

  useEffect(() => {
    if (projectId) {
      fetchDataSources()
    }
  }, [projectId])

  const fetchDataSources = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/`)
      const data = await response.json()
      setDataSources(data)
    } catch (error) {
      console.error('Failed to fetch data sources:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleDataSourceCreated = (newDataSource: DataSourcePublic) => {
    setDataSources([...dataSources, newDataSource])
    setCreateDialogOpen(false)
  }

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Data Sources</h1>
        <Button onClick={() => setCreateDialogOpen(true)}>
          <Plus className="w-4 h-4 mr-2" />
          New Data Source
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