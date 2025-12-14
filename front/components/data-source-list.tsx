"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Skeleton } from "@/components/ui/skeleton"
import { Database, Clock } from "lucide-react"
import { formatDistanceToNow } from 'date-fns'
import Link from 'next/link'
import type { DataSourcePublic } from '@/lib/api-types'

interface DataSourceListProps {
  dataSources: DataSourcePublic[]
  loading: boolean
  projectId: string
  onDataSourceUpdate: () => void
}

export function DataSourceList({ dataSources, loading, projectId, onDataSourceUpdate }: DataSourceListProps) {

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
      {dataSources?.map((dataSource) => (
        <Link 
          key={dataSource.id}
          href={`/projects/${projectId}/data-sources/${dataSource.id}`}
        >
          <Card className="group hover:shadow-lg transition-all cursor-pointer hover:border-primary/20">
            <CardHeader className="pb-3">
              <div className="flex items-start gap-3">
                <div className="bg-primary/10 p-2 rounded-full group-hover:bg-primary/20 transition-colors shrink-0">
                  <Database className="h-5 w-5 text-primary" />
                </div>
                <div className="flex-1 min-w-0">
                  <CardTitle className="text-lg font-semibold line-clamp-1">
                    {dataSource.name}
                  </CardTitle>
                  {dataSource.description && (
                    <p className="text-sm text-muted-foreground line-clamp-2 mt-2">
                      {dataSource.description}
                    </p>
                  )}
                </div>
              </div>
            </CardHeader>
            <CardContent className="pt-0">
              <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11">
                <Clock className="h-3 w-3" />
                <span>{formatDateSafely(dataSource.updated_at || dataSource.created_at)}</span>
              </div>
              <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11 mt-1">
                <Database className="h-3 w-3" />
                <span>Type: {dataSource.type || 'API'}</span>
              </div>
              <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11 mt-1">
                <span className={`h-2 w-2 rounded-full ${dataSource.is_active ? 'bg-green-500' : 'bg-red-500'}`}></span>
                <span>{dataSource.is_active ? 'Active' : 'Inactive'}</span>
              </div>
            </CardContent>
          </Card>
        </Link>
      ))}
    </div>
  )
}