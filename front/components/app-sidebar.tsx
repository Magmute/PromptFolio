"use client"

import * as React from "react"
import {
  IconCamera,
  IconChartBar,
  IconDashboard,
  IconDatabase,
  IconFileAi,
  IconFileDescription,
  IconFileWord,
  IconFolder,
  IconHelp,
  IconInnerShadowTop,
  IconListDetails,
  IconReport,
  IconSearch,
  IconSettings,
  IconUsers,
  IconAnalyze,
} from "@tabler/icons-react"
import Image from "next/image"
import { useSearchParams } from 'next/navigation'
import { useCurrentUser } from '@/hooks/use-current-user'

import { NavDocuments } from "@/components/nav-documents"
import { NavMain } from "@/components/nav-main"
import { NavSecondary } from "@/components/nav-secondary"
import { NavUser } from "@/components/nav-user"
import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
} from "@/components/ui/sidebar"

const data = {
  user: null, // Will be populated by useCurrentUser
  navMain: [
    {
      title: "Projects",
      url: "/projects",
      icon: IconFolder,
    },
    {
      title: "Portfolio",
      url: "/projects/portfolio",
      icon: IconChartBar,
    },
    {
      title: "Data Sources",
      url: "/projects/data-sources",
      icon: IconDatabase,
    },
    {
      title: "Agents",
      url: "/projects/agents",
      icon: IconFileAi,
    },
  ],
  navSecondary: [
    // {
    //   title: "Settings",
    //   url: "#",
    //   icon: IconSettings,
    // },
    {
      title: "Get Help",
      url: "#",
      icon: IconHelp,
    },
    // {
    //   title: "Search",
    //   url: "#",
    //   icon: IconSearch,
    // },
  ],
  settings: [
    {
      name: "Projects",
      url: "/projects",
      icon: IconFolder,
    },
    {
      name: "User Profile",
      url: "/profile",
      icon: IconUsers,
    },
  ],
}

export function AppSidebar({ ...props }: React.ComponentProps<typeof Sidebar>) {
  const searchParams = useSearchParams()
  const projectId = searchParams.get('project')
  const { user } = useCurrentUser()

  // Use real user data if available, fallback to mock data
  const currentUser = user ? {
    name: user.name || "User",
    email: user.email || "user@example.com",
    avatar: user.avatar || "/avatars/shadcn.jpg",
  } : {
    name: "User",
    email: "user@example.com",
    avatar: "/avatars/shadcn.jpg",
  }

  const navMain = [
    {
      title: "Dashboard",
      url: "/dashboard",
      icon: IconDashboard,
    },
    {
      title: "Agents",
      url: projectId ? `/agents?project=${projectId}` : "/agents",
      icon: IconFileAi,
    },
    // {
    //   title: "Analysis",
    //   url: projectId ? `/analysis?project=${projectId}` : "/analysis",
    //   icon: IconAnalyze,
    // },
    {
      title: "Portfolio",
      url: projectId ? `/portfolio?project=${projectId}` : "/portfolio",
      icon: IconChartBar,
    },
    {
      title: "Data Sources",
      url: projectId ? `/data-sources?project=${projectId}` : "/data-sources",
      icon: IconDatabase,
    },
  ]

  return (
    <Sidebar collapsible="offcanvas" {...props}>
      <SidebarHeader>
        <SidebarMenu>
          <SidebarMenuItem>
            <SidebarMenuButton
              asChild
              className="data-[slot=sidebar-menu-button]:!p-1.5"
            >
              <a href="#">
                <Image
                  src="/icon.png"
                  alt="PromptFolio"
                  width={20}
                  height={12}
                  className="size-5 rounded-sm"
                />
                <span className="text-base font-semibold">PromptFolio</span>
              </a>
            </SidebarMenuButton>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>
      <SidebarContent>
        <NavMain items={navMain} />
        <NavDocuments items={data.settings} />
        <NavSecondary items={data.navSecondary} className="mt-auto" />
      </SidebarContent>
      <SidebarFooter>
        <NavUser user={currentUser} />
      </SidebarFooter>
    </Sidebar>
  )
}
