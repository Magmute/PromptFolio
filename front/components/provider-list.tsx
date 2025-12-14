"use client"

import { useState } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Skeleton } from "@/components/ui/skeleton"
import { Settings, Clock } from "lucide-react"
import Link from 'next/link'
import type { ProviderConfigPublic } from '@/lib/api-types'
import { ProviderUpdateDialog } from "@/components/provider-update-dialog"
import { formatDistanceToNow } from 'date-fns'

interface ProviderListProps {
  providers: ProviderConfigPublic[]
  loading: boolean
  onProviderUpdate: () => void
}

export function ProviderList({ providers, loading, onProviderUpdate }: ProviderListProps) {
  const [updateDialogOpen, setUpdateDialogOpen] = useState(false)
  const [selectedProvider, setSelectedProvider] = useState<ProviderConfigPublic | null>(null)

  const formatDateSafely = (dateString?: string) => {
    if (!dateString) return 'Unknown time'
    try {
      const date = new Date(dateString)
      if (isNaN(date.getTime())) return 'Unknown time'
      return formatDistanceToNow(date, { 
        addSuffix: true
      })
    } catch {
      return 'Unknown time'
    }
  }

  const handleEdit = (provider: ProviderConfigPublic) => {
    setSelectedProvider(provider)
    setUpdateDialogOpen(true)
  }

  const handleDelete = async (providerId: string) => {
    if (!confirm('Are you sure you want to delete this provider?')) return

    try {
      const response = await fetch(`/api/v1/provider-configs/${providerId}`, {
        method: 'DELETE',
      })
      
      if (response.ok) {
        onProviderUpdate()
      }
    } catch (error) {
      console.error('Failed to delete provider:', error)
    }
  }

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
    <>
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {providers.map((provider) => (
          <Link href={`/providers/${provider.id}`} key={provider.id}>
            <Card 
              className="group hover:shadow-lg transition-all cursor-pointer hover:border-primary/20"
            >
            <CardHeader className="pb-3">
              <div className="flex items-start gap-3">
                <div className="bg-primary/10 p-2 rounded-full group-hover:bg-primary/20 transition-colors shrink-0">
                  <Settings className="h-5 w-5 text-primary" />
                </div>
                <div className="flex-1 min-w-0">
                  <CardTitle className="text-lg font-semibold line-clamp-1">
                    {provider.name}
                  </CardTitle>
                  <CardDescription className="mt-1">
                    Provider: {provider.name}
                  </CardDescription>
                </div>
              </div>
            </CardHeader>
            <CardContent className="pt-0">
              <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11">
                <Clock className="h-3 w-3" />
                <span>{formatDateSafely(provider.updated_at || provider.created_at)}</span>
              </div>
              <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11 mt-1">
                <span className={`h-2 w-2 rounded-full ${
                  provider.status === 'active' ? 'bg-green-500' : 
                  provider.status === 'error' ? 'bg-red-500' : 'bg-gray-500'
                }`}></span>
                <span>Status: {provider.status}</span>
              </div>
            </CardContent>
            </Card>
          </Link>
        ))}
      </div>

    </>
  )
}