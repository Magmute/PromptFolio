"use client"

import { useState } from 'react'
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Textarea } from "@/components/ui/textarea"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import type { DataSourcePublic } from '@/lib/api-types'

interface DataSourceCreateDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  projectId: string
  onDataSourceCreated: (dataSource: DataSourcePublic) => void
}

export function DataSourceCreateDialog({ open, onOpenChange, projectId, onDataSourceCreated }: DataSourceCreateDialogProps) {
  const [name, setName] = useState('')
  const [type, setType] = useState('api')
  const [description, setDescription] = useState('')
  const [url, setUrl] = useState('')
  const [apiKey, setApiKey] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!name.trim()) return

    setLoading(true)
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          type,
          description,
          project_id: projectId,
          config: {
            url,
            api_key: apiKey,
          },
          swagger_json: {},
          extra_headers: {},
          is_active: true,
        }),
      })
      
      if (response.ok) {
        const newDataSource = await response.json()
        onDataSourceCreated(newDataSource)
        setName('')
        setType('api')
        setDescription('')
        setUrl('')
        setApiKey('')
      } else {
        const errorData = await response.json()
        console.error('Failed to create data source:', errorData)
      }
    } catch (error) {
      console.error('Failed to create data source:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Create New Data Source</DialogTitle>
          <DialogDescription>
            Add a new data source for your project
          </DialogDescription>
        </DialogHeader>
        <form onSubmit={handleSubmit}>
          <div className="space-y-4">
            <div>
              <Label htmlFor="name">Data Source Name</Label>
              <Input
                id="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Yahoo Finance API"
                required
              />
            </div>
            
            <div>
              <Label htmlFor="type">Type</Label>
              <Select value={type} onValueChange={setType}>
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="api">API</SelectItem>
                  <SelectItem value="database">Database</SelectItem>
                  <SelectItem value="file">File</SelectItem>
                  <SelectItem value="webhook">Webhook</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div>
              <Label htmlFor="description">Description</Label>
              <Textarea
                id="description"
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                placeholder="Real-time market data from Yahoo Finance"
              />
            </div>

            <div>
              <Label htmlFor="url">URL/Endpoint (optional)</Label>
              <Input
                id="url"
                type="url"
                value={url}
                onChange={(e) => setUrl(e.target.value)}
                placeholder="https://api.example.com/data"
              />
            </div>

            <div>
              <Label htmlFor="apiKey">API Key (optional)</Label>
              <Input
                id="apiKey"
                type="password"
                value={apiKey}
                onChange={(e) => setApiKey(e.target.value)}
                placeholder="your-api-key-here"
              />
            </div>
          </div>
          <DialogFooter className="mt-6">
            <Button type="submit" disabled={loading}>
              {loading ? 'Creating...' : 'Create Data Source'}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  )
}