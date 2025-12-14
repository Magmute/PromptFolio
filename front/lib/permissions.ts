import type { ProjectWithMemberPublic, UserPublic } from '@/lib/api-types'

/**
 * Check if user has project permission
 * @param project - Project information
 * @param userId - User ID
 * @param requiredRole - Required role level, defaults to 'admin'
 * @returns Whether user has permission
 */
export const hasProjectPermission = (
  project: ProjectWithMemberPublic,
  userId: string | undefined,
  requiredRole: 'admin' | 'member' = 'admin'
): boolean => {
  if (!userId) return false
  
  const member = project.members.find(m => m.user.id === userId)
  if (!member) return false
  
  // Admin has all permissions
  if (member.role === 'admin') return true
  
  // Member can only view, cannot edit/delete
  return requiredRole === 'member' && member.role === 'member'
}

/**
 * Check if user can edit project
 * @param project - Project information
 * @param userId - User ID
 * @returns Whether user can edit
 */
export const canEditProject = (
  project: ProjectWithMemberPublic,
  userId: string | undefined
): boolean => {
  return hasProjectPermission(project, userId, 'admin')
}

/**
 * Check if user can delete project
 * @param project - Project information
 * @param userId - User ID
 * @returns Whether user can delete
 */
export const canDeleteProject = (
  project: ProjectWithMemberPublic,
  userId: string | undefined
): boolean => {
  return hasProjectPermission(project, userId, 'admin')
}

/**
 * Check if user is a project member
 * @param project - Project information
 * @param userId - User ID
 * @returns Whether user is a member
 */
export const isProjectMember = (
  project: ProjectWithMemberPublic,
  userId: string | undefined
): boolean => {
  if (!userId) return false
  return project.members.some(m => m.user.id === userId)
}

/**
 * Get user's role in project
 * @param project - Project information
 * @param userId - User ID
 * @returns User role or undefined
 */
export const getUserProjectRole = (
  project: ProjectWithMemberPublic,
  userId: string | undefined
): 'admin' | 'member' | undefined => {
  if (!userId) return undefined
  const member = project.members.find(m => m.user.id === userId)
  return member?.role
}