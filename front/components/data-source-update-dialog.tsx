"use client"

import { useState, useEffect } from 'react'
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Textarea } from "@/components/ui/textarea"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import type { DataSourcePublic } from '@/lib/api-types'

interface DataSourceUpdateDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  dataSource: DataSourcePublic
  projectId: string
  onDataSourceUpdated: () => void
}

export function DataSourceUpdateDialog({ open, onOpenChange, dataSource, projectId, onDataSourceUpdated }: DataSourceUpdateDialogProps) {
  const [name, setName] = useState(dataSource.name)
  const [type, setType] = useState(dataSource.type)
  const [description, setDescription] = useState(dataSource.description)
  const [url, setUrl] = useState(dataSource.config?.url || '')
  const [apiKey, setApiKey] = useState(dataSource.config?.api_key || '')
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (dataSource) {
      setName(dataSource.name)
      setType(dataSource.type)
      setDescription(dataSource.description)
      setUrl(dataSource.config?.url || '')
      setApiKey(dataSource.config?.api_key || '')
    }
  }, [dataSource])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!name.trim() || !url.trim()) return

    setLoading(true)
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSource.id}`, {
        method: 'PUT',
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
          is_active: dataSource.is_active,
        }),
      })
      
      if (response.ok) {
        onDataSourceUpdated()
        onOpenChange(false)
      }
    } catch (error) {
      console.error('Failed to update data source:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Edit Data Source</DialogTitle>
          <DialogDescription>
            Update your data source details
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
              />
            </div>

            <div>
              <Label htmlFor="url">URL/Endpoint</Label>
              <Input
                id="url"
                type="url"
                value={url}
                onChange={(e) => setUrl(e.target.value)}
                required
              />
            </div>

            <div>
              <Label htmlFor="apiKey">API Key</Label>
              <Input
                id="apiKey"
                type="password"
                value={apiKey}
                onChange={(e) => setApiKey(e.target.value)}
                placeholder="Leave empty to keep current"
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