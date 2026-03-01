"use client"

import type React from "react"
import { createContext, useContext, useEffect, useMemo, useState } from "react"

type User = { email: string }
type AuthContextType = {
  user: User | null
  login: (email: string, password: string) => Promise<void>
  signup: (email: string, password: string) => Promise<void>
  logout: () => void
}
const AuthContext = createContext<AuthContextType | undefined>(undefined)

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null)

  useEffect(() => {
    try {
      const raw = localStorage.getItem("authUser")
      if (raw) setUser(JSON.parse(raw))
    } catch {
      // ignore
    }
  }, [])

  const login = async (email: string, _password: string) => {
    const u = { email }
    localStorage.setItem("authUser", JSON.stringify(u))
    setUser(u)
  }

  const signup = async (email: string, _password: string) => {
    const u = { email }
    localStorage.setItem("authUser", JSON.stringify(u))
    setUser(u)
  }

  const logout = () => {
    localStorage.removeItem("authUser")
    setUser(null)
  }

  const value = useMemo(() => ({ user, login, signup, logout }), [user])
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error("useAuth must be used within AuthProvider")
  return ctx
}
