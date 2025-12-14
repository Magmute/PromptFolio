"use client";

import { useState, useEffect, useCallback } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Button } from '@/components/ui/button';
import { FolderOpen, Plus } from 'lucide-react';
import Link from 'next/link';

interface DashboardProjectSelectorProps {
  selectedProjectId: string | null;
  onProjectChange: (projectId: string | null) => void;
}

interface Project {
  id: string;
  name: string;
  description?: string;
}

export function DashboardProjectSelector({ selectedProjectId, onProjectChange }: DashboardProjectSelectorProps) {
  const { data: projects, isLoading } = useQuery({
    queryKey: ['projects'],
    queryFn: async () => {
      const response = await fetch('/api/v1/projects');
      if (!response.ok) throw new Error('Failed to fetch projects');
      return response.json();
    }
  });

  // Auto-select first project if none selected - memoized to prevent infinite loops
  const handleAutoSelect = useCallback(() => {
    if (!selectedProjectId && projects && projects.length > 0) {
      onProjectChange(projects[0].id);
    }
  }, [projects, selectedProjectId, onProjectChange]);

  useEffect(() => {
    handleAutoSelect();
  }, [handleAutoSelect]);

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Project</CardTitle>
          <CardDescription>Select a project to view dashboard</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="h-10 bg-muted animate-pulse rounded"></div>
        </CardContent>
      </Card>
    );
  }

  if (!projects || projects.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <FolderOpen className="w-5 h-5" />
            Project
          </CardTitle>
          <CardDescription>No projects found</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="text-center py-4">
            <FolderOpen className="w-8 h-8 text-muted-foreground mx-auto mb-2" />
            <p className="text-sm text-muted-foreground mb-4">
              Create your first project to get started
            </p>
            <Button asChild>
              <Link href="/projects">
                <Plus className="w-4 h-4 mr-2" />
                Create Project
              </Link>
            </Button>
          </div>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <FolderOpen className="w-5 h-5" />
          Active Project
        </CardTitle>
        <CardDescription>Select a project to view its dashboard</CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <Select
          value={selectedProjectId || ""}
          onValueChange={(value) => onProjectChange(value || null)}
        >
          <SelectTrigger>
            <SelectValue placeholder="Select a project..." />
          </SelectTrigger>
          <SelectContent>
            {projects.map((project: Project) => (
              <SelectItem key={project.id} value={project.id}>
                <div className="flex flex-col">
                  <span className="font-medium">{project.name}</span>
                  {project.description && (
                    <span className="text-xs text-muted-foreground line-clamp-1">
                      {project.description}
                    </span>
                  )}
                </div>
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
        
        {selectedProjectId && (
          <div className="flex gap-2">
            <Button variant="outline" size="sm" asChild className="flex-1">
              <Link href={`/projects/${selectedProjectId}`}>
                Manage Project
              </Link>
            </Button>
            <Button variant="outline" size="sm" asChild>
              <Link href="/projects">
                <Plus className="w-4 h-4" />
              </Link>
            </Button>
          </div>
        )}
      </CardContent>
    </Card>
  );
}