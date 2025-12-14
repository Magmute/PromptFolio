"use client"

import { useState } from 'react'
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Copy } from "lucide-react"
import { toast } from "sonner"
import type { ProjectWithMemberPublic } from '@/lib/api-types'

interface ProjectInviteDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  project: ProjectWithMemberPublic
}

export function ProjectInviteDialog({ open, onOpenChange, project }: ProjectInviteDialogProps) {
  const [role, setRole] = useState<'member' | 'admin'>('member')
  const [inviteLink, setInviteLink] = useState('')
  const [loading, setLoading] = useState(false)

  const handleCreateInvite = async () => {
    setLoading(true)
    try {
      const response = await fetch(`/api/v1/projects/${project.id}/invite`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ role }),
      })

      if (response.ok) {
        const data = await response.json()
        setInviteLink(data.invite_link)
      }
    } catch (error) {
      console.error('Failed to create invite:', error)
    } finally {
      setLoading(false)
    }
  }

  const copyToClipboard = () => {
    navigator.clipboard.writeText(inviteLink)
    toast.success('Invite link copied to clipboard')
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Invite Members to {project.name}</DialogTitle>
          <DialogDescription>
            Generate an invite link for team members to join your project
          </DialogDescription>
        </DialogHeader>
        <div className="space-y-4">
          <div>
            <Label>Role</Label>
            <Select value={role} onValueChange={(value: 'member' | 'admin') => setRole(value)}>
              <SelectTrigger>
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="member">Member</SelectItem>
                <SelectItem value="admin">Admin</SelectItem>
              </SelectContent>
            </Select>
          </div>

          {inviteLink ? (
            <div className="space-y-2">
              <Label>Invite Link</Label>
              <div className="flex gap-2">
                <Input value={inviteLink} readOnly className="flex-1" />
                <Button onClick={copyToClipboard} size="icon">
                  <Copy className="w-4 h-4" />
                </Button>
              </div>
              <p className="text-sm text-muted-foreground">
                Share this link with team members to invite them to your project
              </p>
            </div>
          ) : (
            <div className="text-center py-8">
              <Button onClick={handleCreateInvite} disabled={loading}>
                {loading ? 'Generating...' : 'Generate Invite Link'}
              </Button>
            </div>
          )}
        </div>
      </DialogContent>
    </Dialog>
  )
}
