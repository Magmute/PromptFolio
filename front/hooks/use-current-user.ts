"use client"

import { useState, useEffect } from 'react'
import type { UserPublic } from '@/lib/api-types'

export function useCurrentUser() {
  const [user, setUser] = useState<UserPublic | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchCurrentUser()
  }, [])

  const fetchCurrentUser = async () => {
    try {
      const response = await fetch('/api/v1/user/profile')
      if (response.ok) {
        const userData = await response.json()
        setUser(userData)
      } else {
        // Fallback to mock data if API fails
        setUser({
          id: 'mock-user-id',
          name: 'Demo User',
          email: 'demo@example.com',
          avatar: '/avatars/shadcn.jpg',
        })
      }
    } catch (error) {
      console.error('Failed to fetch current user:', error)
      // Fallback to mock data
      setUser({
        id: 'mock-user-id',
        name: 'Demo User',
        email: 'demo@example.com',
        avatar: '/avatars/shadcn.jpg',
      })
    } finally {
      setLoading(false)
    }
  }

  return { user, loading, refetch: fetchCurrentUser }
}