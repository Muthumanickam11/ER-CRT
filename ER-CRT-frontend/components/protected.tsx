"use client"

import type React from "react"

import { useEffect } from "react"
import { useRouter } from "next/navigation"
import { useAuth } from "@/context/auth-context"

export function Protected({ children }: { children: React.ReactNode }) {
  const { user } = useAuth()
  const router = useRouter()
  useEffect(() => {
    if (!user) router.replace("/login")
  }, [user, router])
  if (!user) return null
  return <>{children}</>
}
