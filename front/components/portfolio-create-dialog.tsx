"use client"

import { useState } from 'react'
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Textarea } from "@/components/ui/textarea"
import type { PortfolioPublic } from '@/lib/api-types'

interface PortfolioCreateDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  projectId: string
  onPortfolioCreated: (portfolio: PortfolioPublic) => void
}

export function PortfolioCreateDialog({ open, onOpenChange, projectId, onPortfolioCreated }: PortfolioCreateDialogProps) {
  const [name, setName] = useState('')
  const [cash, setCash] = useState('10000')
  const [marginRequirement, setMarginRequirement] = useState('0.5')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!name.trim()) return

    setLoading(true)
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          cash: parseFloat(cash) || 10000,
          margin_requirement: parseFloat(marginRequirement) || 0.5,
          positions: [],
          realized_gains: {}
        }),
      })
      
      if (response.ok) {
        const newPortfolio = await response.json()
        onPortfolioCreated(newPortfolio)
        setName('')
        setCash('10000')
        setMarginRequirement('0.5')
      }
    } catch (error) {
      console.error('Failed to create portfolio:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Create New Portfolio</DialogTitle>
          <DialogDescription>
            Create a new portfolio for your trading strategies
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
                placeholder="My Trading Portfolio"
                required
              />
            </div>
            
            <div>
              <Label htmlFor="cash">Initial Cash ($)</Label>
              <Input
                id="cash"
                type="number"
                value={cash}
                onChange={(e) => setCash(e.target.value)}
                placeholder="10000"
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
                placeholder="0.5"
                min="0"
                max="1"
                step="0.1"
              />
            </div>
          </div>
          <DialogFooter className="mt-6">
            <Button type="submit" disabled={loading}>
              {loading ? 'Creating...' : 'Create Portfolio'}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  )
}