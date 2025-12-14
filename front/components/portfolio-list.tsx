"use client"

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Skeleton } from "@/components/ui/skeleton"
import { formatDistanceToNow } from 'date-fns'
import { Wallet, Clock, TrendingUp } from "lucide-react"
import { PortfolioUpdateDialog } from "@/components/portfolio-update-dialog"
import type { PortfolioPublic } from '@/lib/api-types'

interface PortfolioListProps {
  portfolios: PortfolioPublic[]
  loading: boolean
  projectId: string
  onPortfolioUpdate: () => void
}

export function PortfolioList({ portfolios, loading, projectId, onPortfolioUpdate }: PortfolioListProps) {
  const [updateDialogOpen, setUpdateDialogOpen] = useState(false)
  const [selectedPortfolio, setSelectedPortfolio] = useState<PortfolioPublic | null>(null)
  const router = useRouter()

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
              <Skeleton className="h-4 w-full" />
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

  const handleDelete = async (portfolioId: string) => {
    if (!confirm('Are you sure you want to delete this portfolio?')) return

    try {
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios/${portfolioId}`, {
        method: 'DELETE',
      })
      if (response.ok) {
        onPortfolioUpdate()
      }
    } catch (error) {
      console.error('Failed to delete portfolio:', error)
    }
  }

  return (
    <>
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {portfolios.map((portfolio) => (
          <Card 
            key={portfolio.id} 
            className="group hover:shadow-lg transition-all cursor-pointer hover:border-primary/20" 
            onClick={() => router.push(`/projects/${projectId}/portfolio/${portfolio.id}`)}
          >
            <CardHeader className="pb-3">
              <div className="flex items-start gap-3">
                <div className="bg-primary/10 p-2 rounded-full group-hover:bg-primary/20 transition-colors shrink-0">
                  <Wallet className="h-5 w-5 text-primary" />
                </div>
                <div className="flex-1 min-w-0">
                  <CardTitle className="text-lg font-semibold line-clamp-1">
                    {portfolio.name}
                  </CardTitle>
                  {portfolio.cash !== undefined && (
                    <div className="text-sm text-muted-foreground mt-1">
                      Cash: ${portfolio.cash.toLocaleString()}
                    </div>
                  )}
                </div>
              </div>
            </CardHeader>
            <CardContent className="pt-0">
              <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11">
                <Clock className="h-3 w-3" />
                <span>{formatDateSafely((portfolio as any).updated_at || (portfolio as any).created_at || '')}</span>
              </div>
              {portfolio.positions && (
                <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11 mt-1">
                  <TrendingUp className="h-3 w-3" />
                  <span>
                    Positions: {portfolio.positions.length}
                  </span>
                </div>
              )}
            </CardContent>
          </Card>
        ))}
      </div>

      {selectedPortfolio && (
        <PortfolioUpdateDialog
          open={updateDialogOpen}
          onOpenChange={setUpdateDialogOpen}
          portfolio={selectedPortfolio}
          onPortfolioUpdated={onPortfolioUpdate}
        />
      )}
    </>
  )
}