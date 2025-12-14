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

interface ProviderCreateDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  onProviderCreated: (provider: ProviderConfigPublic) => void
}

export function ProviderCreateDialog({ open, onOpenChange, onProviderCreated }: ProviderCreateDialogProps) {
  const [name, setName] = useState('')
  const [providerName, setProviderName] = useState('')
  const [baseUrl, setBaseUrl] = useState('')
  const [apiKey, setApiKey] = useState('')
  const [defaultModel, setDefaultModel] = useState('')
  const [defaultModels, setDefaultModels] = useState<string[]>([])
  const [loading, setLoading] = useState(false)

  // Update fields when provider type changes
  useEffect(() => {
    if (providerName) {
      const template = getProviderTemplate(providerName)
      if (template) {
        setBaseUrl(template.baseUrl)
        setDefaultModels(template.defaultModels)
        // Set first default model as initial value if available
        if (template.defaultModels.length > 0 && !defaultModel) {
          setDefaultModel(template.defaultModels[0])
        }
      } else {
        setBaseUrl('')
        setDefaultModels([])
      }
    } else {
      setBaseUrl('')
      setDefaultModels([])
    }
  }, [providerName, defaultModel])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!name.trim() || !providerName.trim()) return

    setLoading(true)
    try {
      const response = await fetch('/api/v1/provider-configs/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          provider_name: providerName,
          base_url: baseUrl,
          api_key: apiKey,
          default_model: defaultModel,
          status: 'active'
        }),
      })
      
      if (response.ok) {
        const newProvider = await response.json()
        onProviderCreated(newProvider)
        setName('')
        setProviderName('')
        setBaseUrl('')
        setApiKey('')
        setDefaultModel('')
        setDefaultModels([])
      }
    } catch (error) {
      console.error('Failed to create provider:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Create Provider Configuration</DialogTitle>
          <DialogDescription>
            Configure a new AI provider for your trading strategies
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
                    readOnly={providerName !== 'custom'}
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
          </div>
          <DialogFooter className="mt-6">
            <Button type="submit" disabled={loading || !name.trim() || !providerName.trim()}>
              {loading ? 'Creating...' : 'Create Provider'}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  )
}