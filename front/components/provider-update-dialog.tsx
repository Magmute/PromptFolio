"use client"

import { useState, useEffect } from 'react'
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { 
  PROVIDER_TEMPLATES, 
  getProviderTemplate, 
  getDefaultModels, 
  getBaseUrl, 
  requiresApiKey,
  getProviderDisplayName
} from '@/lib/provider-service'
import type { ProviderConfigPublic } from '@/lib/api-types'

interface ProviderUpdateDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  provider: ProviderConfigPublic | null
  onProviderUpdated: (provider: ProviderConfigPublic) => void
}

export function ProviderUpdateDialog({ 
  open, 
  onOpenChange, 
  provider, 
  onProviderUpdated 
}: ProviderUpdateDialogProps) {
  const [name, setName] = useState('')
  const [providerName, setProviderName] = useState('')
  const [baseUrl, setBaseUrl] = useState('')
  const [apiKey, setApiKey] = useState('')
  const [defaultModel, setDefaultModel] = useState('')
  const [defaultModels, setDefaultModels] = useState<string[]>([])
  const [status, setStatus] = useState('active')
  const [loading, setLoading] = useState(false)

  // Initialize form with provider data
  useEffect(() => {
    if (provider) {
      setName(provider.name)
      setProviderName(provider.name || '')
      setBaseUrl(provider.base_url || '')
      setApiKey(provider.api_key || '')
      setDefaultModel(provider.default_model || '')
      setStatus(provider.status)
      
      // Set default models based on provider type
      if (provider.name) {
        const template = getProviderTemplate(provider.name)
        if (template) {
          setDefaultModels(template.defaultModels)
        }
      }
    }
  }, [provider])

  // Update fields when provider type changes
  useEffect(() => {
    if (providerName) {
      const template = getProviderTemplate(providerName)
      if (template) {
        // Only update base URL if it's the default one or empty
        if (!baseUrl || baseUrl === getBaseUrl(providerName)) {
          setBaseUrl(template.baseUrl)
        }
        setDefaultModels(template.defaultModels)
      } else {
        setDefaultModels([])
      }
    } else {
      setDefaultModels([])
    }
  }, [providerName, baseUrl])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!provider || !name.trim() || !providerName.trim()) return

    setLoading(true)
    try {
      const response = await fetch(`/api/v1/provider-configs/${provider.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          provider_name: providerName,
          base_url: baseUrl,
          api_key: apiKey,
          default_model: defaultModel,
          status
        }),
      })
      
      if (response.ok) {
        const updatedProvider = await response.json()
        onProviderUpdated(updatedProvider)
        onOpenChange(false)
      }
    } catch (error) {
      console.error('Failed to update provider:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Update Provider Configuration</DialogTitle>
          <DialogDescription>
            Update your AI provider configuration
          </DialogDescription>
        </DialogHeader>
        <form onSubmit={handleSubmit}>
          <div className="space-y-4">
            <div>
              <Label htmlFor="name">Configuration Name</Label>
              <Input
                id="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="My OpenAI Config"
                required
              />
            </div>
            
            <div>
              <Label htmlFor="provider">Provider</Label>
              <Select value={providerName} onValueChange={setProviderName}>
                <SelectTrigger>
                  <SelectValue placeholder="Select provider..." />
                </SelectTrigger>
                <SelectContent>
                  {PROVIDER_TEMPLATES.map((template) => (
                    <SelectItem key={template.id} value={template.name}>
                      {template.displayName}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            {providerName && (
              <>
                <div>
                  <Label htmlFor="baseUrl">Base URL</Label>
                  <Input
                    id="baseUrl"
                    value={baseUrl}
                    onChange={(e) => setBaseUrl(e.target.value)}
                    placeholder="https://api.provider.com"
                    readOnly={providerName !== 'custom' && getProviderTemplate(providerName)?.baseUrl !== ''}
                  />
                  <p className="text-xs text-muted-foreground mt-1">
                    {providerName === 'custom' 
                      ? "Enter your custom provider's base URL" 
                      : "Pre-filled based on provider type"}
                  </p>
                </div>

                <div>
                  <Label htmlFor="defaultModel">Default Model</Label>
                  {defaultModels.length > 0 ? (
                    <Select value={defaultModel} onValueChange={setDefaultModel}>
                      <SelectTrigger>
                        <SelectValue placeholder="Select model..." />
                      </SelectTrigger>
                      <SelectContent>
                        {defaultModels.map((model) => (
                          <SelectItem key={model} value={model}>
                            {model}
                          </SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  ) : (
                    <Input
                      id="defaultModel"
                      value={defaultModel}
                      onChange={(e) => setDefaultModel(e.target.value)}
                      placeholder="Enter model name"
                    />
                  )}
                  <p className="text-xs text-muted-foreground mt-1">
                    {defaultModels.length > 0
                      ? "Select from provider's supported models"
                      : "Enter the model name to use"}
                  </p>
                </div>

                {requiresApiKey(providerName) && (
                  <div>
                    <Label htmlFor="apiKey">API Key</Label>
                    <Input
                      id="apiKey"
                      type="password"
                      value={apiKey}
                      onChange={(e) => setApiKey(e.target.value)}
                      placeholder="sk-..."
                    />
                    <p className="text-xs text-muted-foreground mt-1">
                      API key for {getProviderDisplayName(providerName)}
                    </p>
                  </div>
                )}
              </>
            )}

            <div>
              <Label htmlFor="status">Status</Label>
              <Select value={status} onValueChange={setStatus}>
                <SelectTrigger>
                  <SelectValue placeholder="Select status..." />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="active">Active</SelectItem>
                  <SelectItem value="inactive">Inactive</SelectItem>
                  <SelectItem value="error">Error</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>
          <DialogFooter className="mt-6">
            <Button type="submit" disabled={loading}>
              {loading ? 'Updating...' : 'Update Provider'}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  )
}