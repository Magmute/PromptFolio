"use client"

import { useState, useEffect } from 'react'
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Textarea } from "@/components/ui/textarea"
import type { PortfolioPublic } from '@/lib/api-types'

interface PortfolioUpdateDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  portfolio: PortfolioPublic
  onPortfolioUpdated: () => void
}

export function PortfolioUpdateDialog({ open, onOpenChange, portfolio, onPortfolioUpdated }: PortfolioUpdateDialogProps) {
  const [name, setName] = useState(portfolio.name)
  const [cash, setCash] = useState(portfolio.cash.toString())
  const [marginRequirement, setMarginRequirement] = useState(portfolio.margin_requirement.toString())
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (portfolio) {
      setName(portfolio.name)
      setCash(portfolio.cash.toString())
      setMarginRequirement(portfolio.margin_requirement.toString())
    }
  }, [portfolio])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!name.trim()) return

    setLoading(true)
    try {
      const response = await fetch(`/api/v1/projects/${portfolio.project_id}/portfolios/${portfolio.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          cash: parseFloat(cash) || 0,
          margin_requirement: parseFloat(marginRequirement) || 0.5,
          positions: portfolio.positions,
          realized_gains: portfolio.realized_gains
        }),
      })
      
      if (response.ok) {
        onPortfolioUpdated()
        onOpenChange(false)
      }
    } catch (error) {
      console.error('Failed to update portfolio:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Edit Portfolio</DialogTitle>
          <DialogDescription>
            Update your portfolio details
          </DialogDescription>
        </DialogHeader>
        <form onSubmit={handleSubmit}>
          <div className="space-y-4">
            <div>
              <Label htmlFor="name">Portfolio Name</Label>
              <Input
                id="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                required
              />
            </div>
            
            <div>
              <Label htmlFor="cash">Cash ($)</Label>
              <Input
                id="cash"
                type="number"
                value={cash}
                onChange={(e) => setCash(e.target.value)}
                min="0"
                step="0.01"
              />
            </div>

            <div>
              <Label htmlFor="margin">Margin Requirement (%)</Label>
              <Input
                id="margin"
                type="number"
                value={marginRequirement}
                onChange={(e) => setMarginRequirement(e.target.value)}
                min="0"
                max="1"
                step="0.1"
              />
            </div>
          </div>
          <DialogFooter className="mt-6">
            <Button type="submit" disabled={loading}>
              {loading ? 'Updating...' : 'Save Changes'}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  )
}