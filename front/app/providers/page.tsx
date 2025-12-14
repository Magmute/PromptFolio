"use client"

import { useState, useEffect } from 'react'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Plus } from "lucide-react"
import { ProviderList } from "@/components/provider-list"
import { ProviderCreateDialog } from "@/components/provider-create-dialog"
import type { ProviderConfigPublic } from '@/lib/api-types'

export default function ProvidersPage() {
  const [providers, setProviders] = useState<ProviderConfigPublic[]>([])
  const [loading, setLoading] = useState(true)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)

  useEffect(() => {
    fetchProviders()
  }, [])

  const fetchProviders = async () => {
    try {
      const response = await fetch('/api/v1/provider-configs/')
      const data = await response.json()
      setProviders(data)
    } catch (error) {
      console.error('Failed to fetch providers:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleProviderCreated = (newProvider: ProviderConfigPublic) => {
    setProviders([...providers, newProvider])
    setCreateDialogOpen(false)
  }

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Provider Configurations</h1>
        <Button onClick={() => setCreateDialogOpen(true)}>
          <Plus className="w-4 h-4 mr-2" />
          New Provider
        </Button>
      </div>

      <ProviderList
        providers={providers}
        loading={loading}
        onProviderUpdate={fetchProviders}
      />

      <ProviderCreateDialog
        open={createDialogOpen}
        onOpenChange={setCreateDialogOpen}
        onProviderCreated={handleProviderCreated}
      />
    </div>
  )
}