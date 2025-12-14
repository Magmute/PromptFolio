"use client"

import { useState, useEffect } from 'react'
import { Button } from "@/components/ui/button"
import { Separator } from "@/components/ui/separator"
import { SidebarTrigger } from "@/components/ui/sidebar"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Moon, Sun } from "lucide-react"
import { useTheme } from "next-themes"
import { useSearchParams, usePathname, useRouter } from 'next/navigation'
import type { ProjectWithMemberPublic } from '@/lib/api-types'

export function SiteHeader() {
  const { theme, setTheme } = useTheme()
  const pathname = usePathname()
  const searchParams = useSearchParams()
  const router = useRouter()

  const [projects, setProjects] = useState<ProjectWithMemberPublic[]>([])
  const [selectedProject, setSelectedProject] = useState<string | null>(null)
  const [currentPage, setCurrentPage] = useState('')

  useEffect(() => {
    const projectId = searchParams.get('project')
    if (projectId) {
      setSelectedProject(projectId)
    }

    // Extract page name from pathname
    const page = pathname.split('/')[1] || 'dashboard'
    setCurrentPage(page.charAt(0).toUpperCase() + page.slice(1))

    fetchProjects()
  }, [pathname, searchParams])

  const fetchProjects = async () => {
    try {
      const response = await fetch('/api/v1/projects/')
      const data = await response.json()
      setProjects(data)
    } catch (error) {
      console.error('Failed to fetch projects:', error)
    }
  }

  const handleProjectChange = (projectId: string) => {
    setSelectedProject(projectId)
    // Navigate to the same page with new project in query parameter
    const currentPage = pathname.split('/')[1]
    if (currentPage && currentPage !== 'projects') {
      router.push(`/${currentPage}?project=${projectId}`)
    } else if (currentPage === 'projects') {
      // If on projects page, stay on projects page
      router.push(`/projects?project=${projectId}`)
    } else {
      // Default to portfolio
      router.push(`/portfolio?project=${projectId}`)
    }
  }

  // Show project selector only on project-specific pages
  const showProjectSelector = pathname.includes('/portfolio') || pathname.includes('/data-sources') || pathname.includes('/agents')

  return (
    <header className="flex h-(--header-height) shrink-0 items-center gap-2 border-b transition-[width,height] ease-linear group-has-data-[collapsible=icon]/sidebar-wrapper:h-(--header-height)">
      <div className="flex w-full items-center gap-1 px-4 lg:gap-2 lg:px-6">
        <SidebarTrigger className="-ml-1" />
        <Separator
          orientation="vertical"
          className="mx-2 data-[orientation=vertical]:h-4"
        />
        <h1 className="text-base font-medium">{currentPage}</h1>

        {showProjectSelector && projects.length > 0 && (
          <>
            <Separator
              orientation="vertical"
              className="mx-2 data-[orientation=vertical]:h-4"
            />
            <Select value={selectedProject || undefined} onValueChange={handleProjectChange}>
              <SelectTrigger className="w-[200px]">
                <SelectValue placeholder="Select project..." />
              </SelectTrigger>
              <SelectContent>
                {projects.map((project) => (
                  <SelectItem key={project.id} value={project.id}>
                    {project.name}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </>
        )}

        <div className="ml-auto flex items-center gap-2">
          <Button variant="ghost" size="icon" onClick={() => setTheme(theme === "dark" ? "light" : "dark")}>
            <Sun className="h-[1.2rem] w-[1.2rem] scale-100 rotate-0 transition-all dark:scale-0 dark:-rotate-90" />
            <Moon className="absolute h-[1.2rem] w-[1.2rem] scale-0 rotate-90 transition-all dark:scale-100 dark:rotate-0" />
          </Button>
        </div>
      </div>
    </header>
  )
}
