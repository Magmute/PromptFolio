"use client"

import { useState } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger } from "@/components/ui/dropdown-menu"
import { MoreVertical, Edit, Trash2, Users, Folder, Clock } from "lucide-react"
import { ProjectUpdateDialog } from "@/components/project-update-dialog"
import { ProjectInviteDialog } from "@/components/project-invite-dialog"
import { DeleteConfirmDialog } from "@/components/delete-confirm-dialog"
import { useCurrentUser } from "@/hooks/use-current-user"
import { canEditProject, canDeleteProject } from "@/lib/permissions"
import type { ProjectWithMemberPublic } from '@/lib/api-types'
import Link from 'next/link'
import { toast } from "sonner"
import { formatDistanceToNow } from 'date-fns'

interface ProjectListProps {
  projects: ProjectWithMemberPublic[]
  onProjectUpdate: () => void
}

export function ProjectList({ projects, onProjectUpdate }: ProjectListProps) {
  const { user } = useCurrentUser()
  const [updateDialogOpen, setUpdateDialogOpen] = useState(false)
  const [inviteDialogOpen, setInviteDialogOpen] = useState(false)
  const [deleteDialogOpen, setDeleteDialogOpen] = useState(false)
  const [selectedProject, setSelectedProject] = useState<ProjectWithMemberPublic | null>(null)
  const [isDeleting, setIsDeleting] = useState(false)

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

  const handleDeleteClick = (project: ProjectWithMemberPublic) => {
    setSelectedProject(project)
    setDeleteDialogOpen(true)
  }

  const handleDelete = async (projectId: string) => {
    setIsDeleting(true)
    try {
      const response = await fetch(`/api/v1/projects/${projectId}`, {
        method: 'DELETE',
      })

      if (response.ok) {
        toast.success('Project deleted successfully')
        onProjectUpdate()
      } else {
        const error = await response.json()
        toast.error(error.detail || 'Failed to delete project')
      }
    } catch (error) {
      console.error('Failed to delete project:', error)
      toast.error('Error occurred while deleting project')
    } finally {
      setIsDeleting(false)
      setDeleteDialogOpen(false)
      setSelectedProject(null)
    }
  }

  const handleProjectUpdated = () => {
    toast.success('Project updated successfully')
    onProjectUpdate()
  }

  return (
    <>
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {projects.map((project) => {
          const canEdit = canEditProject(project, user?.id)
          const canDelete = canDeleteProject(project, user?.id)

          return (
            <Card
              key={project.id}
              className="group hover:shadow-lg transition-all cursor-pointer hover:border-primary/20"
            >
              <CardHeader className="pb-3">
                <div className="flex items-start gap-3">
                  <div className="bg-primary/10 p-2 rounded-full group-hover:bg-primary/20 transition-colors shrink-0">
                    <Folder className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <CardTitle className="text-lg font-semibold line-clamp-1">
                      {project.name}
                    </CardTitle>
                    {project.description && (
                      <p className="text-sm text-muted-foreground line-clamp-2 mt-2">
                        {project.description}
                      </p>
                    )}
                  </div>
                  {(canEdit || canDelete) && (
                    <DropdownMenu>
                      <DropdownMenuTrigger asChild>
                        <Button
                          variant="ghost"
                          className="h-8 w-8 p-0 opacity-0 group-hover:opacity-100 transition-opacity"
                        >
                          <MoreVertical className="h-4 w-4" />
                        </Button>
                      </DropdownMenuTrigger>
                      <DropdownMenuContent align="end">
                        {canEdit && (
                          <>
                            <DropdownMenuItem onClick={() => {
                              setSelectedProject(project)
                              setUpdateDialogOpen(true)
                            }}>
                              <Edit className="w-4 h-4 mr-2" />
                              Edit
                            </DropdownMenuItem>
                            <DropdownMenuItem onClick={() => {
                              setSelectedProject(project)
                              setInviteDialogOpen(true)
                            }}>
                              <Users className="w-4 h-4 mr-2" />
                              Invite Members
                            </DropdownMenuItem>
                          </>
                        )}
                        {canDelete && (
                          <DropdownMenuItem onClick={() => handleDeleteClick(project)}>
                            <Trash2 className="w-4 h-4 mr-2" />
                            Delete
                          </DropdownMenuItem>
                        )}
                      </DropdownMenuContent>
                    </DropdownMenu>
                  )}
                </div>
              </CardHeader>
              <CardContent className="pt-0">
                <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11">
                  <Clock className="h-3 w-3" />
                  <span>{formatDateSafely(project.updated_at || project.created_at)}</span>
                </div>
                <div className="flex items-center gap-1.5 text-xs text-muted-foreground ml-11 mt-1">
                  <Users className="h-3 w-3" />
                  <span>Members: {project.members?.length || 0}</span>
                </div>
                <div className="flex gap-2 mt-3 ml-11">
                  <Link href={`/projects/${project.id}/portfolio`} passHref>
                    <Button variant="outline" size="sm">
                      Portfolio
                    </Button>
                  </Link>
                  <Link href={`/projects/${project.id}/data-sources`} passHref>
                    <Button variant="outline" size="sm">
                      Data Sources
                    </Button>
                  </Link>
                  <Link href={`/projects/${project.id}/agents`} passHref>
                    <Button variant="outline" size="sm">
                      Agent
                    </Button>
                  </Link>
                </div>
              </CardContent>
            </Card>
          )
        })}
      </div>

      {selectedProject && (
        <>
          <ProjectUpdateDialog
            open={updateDialogOpen}
            onOpenChange={setUpdateDialogOpen}
            project={selectedProject}
            onProjectUpdated={handleProjectUpdated}
          />
          <ProjectInviteDialog
            open={inviteDialogOpen}
            onOpenChange={setInviteDialogOpen}
            project={selectedProject}
          />
          <DeleteConfirmDialog
            open={deleteDialogOpen}
            onOpenChange={setDeleteDialogOpen}
            title="Confirm Project Deletion"
            description="This action will permanently delete this project and all its associated data"
            itemName={selectedProject.name}
            onConfirm={() => handleDelete(selectedProject.id)}
            isLoading={isDeleting}
          />
        </>
      )}
    </>
  )
}
