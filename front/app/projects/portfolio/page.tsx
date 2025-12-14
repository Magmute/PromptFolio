"use client"

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import type { ProjectWithMemberPublic } from '@/lib/api-types'

export default function ProjectPortfolioRedirectPage() {
  const router = useRouter()
  const [projects, setProjects] = useState<ProjectWithMemberPublic[]>([])
  const [selectedProject, setSelectedProject] = useState<string>('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchProjects()
  }, [])

  const fetchProjects = async () => {
    try {
      const response = await fetch('/api/v1/projects/')
      const data = await response.json()
      setProjects(data)
    } catch (error) {
      console.error('Failed to fetch projects:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleProjectSelect = (projectId: string) => {
    setSelectedProject(projectId)
    router.push(`/portfolio?project=${projectId}`)
  }

  if (loading) {
    return (
      <div className="p-6">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary"></div>
        </div>
      </div>
    )
  }

  return (
    <div className="p-6">
      <div className="max-w-2xl mx-auto">
        <Card>
          <CardHeader>
            <CardTitle>Select Project for Portfolio</CardTitle>
            <CardDescription>
              Choose a project to view its portfolio management features
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <Select value={selectedProject} onValueChange={handleProjectSelect}>
              <SelectTrigger>
                <SelectValue placeholder="Select a project..." />
              </SelectTrigger>
              <SelectContent>
                {projects.map((project) => (
                  <SelectItem key={project.id} value={project.id}>
                    {project.name}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
            
            <div className="text-sm text-muted-foreground">
              {projects.length === 0 ? (
                <p>No projects available. Please create a project first.</p>
              ) : (
                <p>Select a project to access its portfolio management features.</p>
              )}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}