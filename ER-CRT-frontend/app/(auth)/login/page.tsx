"use client"

import type React from "react"

import { useState } from "react"
import { useRouter } from "next/navigation"
import Link from "next/link"
import { useAuth } from "@/context/auth-context"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Navbar } from "@/components/navbar"
import { useToast } from "@/hooks/use-toast"

export default function LoginPage() {
  const { login } = useAuth()
  const { toast } = useToast()
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [loading, setLoading] = useState(false)
  const router = useRouter()

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    try {
      await login(email, password)
      toast({ description: "Logged in successfully" })
      router.replace("/dashboard")
    } catch (e: any) {
      toast({ title: "Login failed", description: e?.message || "Login failed" })
    } finally {
      setLoading(false)
    }
  }

  return (
    <main>
      <Navbar />
      <section className="mx-auto max-w-md px-4 py-10">
        <h1 className="mb-6 text-center text-2xl font-semibold text-balance">Welcome back</h1>
        <form onSubmit={onSubmit} className="space-y-4 rounded-xl border bg-card p-6">
          <div className="space-y-2">
            <Label htmlFor="email">Email</Label>
            <Input id="email" type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
          </div>
          <div className="space-y-2">
            <Label htmlFor="password">Password</Label>
            <Input
              id="password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>
          <Button type="submit" className="w-full" disabled={loading}>
            {loading ? "Signing in..." : "Login"}
          </Button>
          <p className="text-center text-sm">
            No account?{" "}
            <Link className="underline" href="/signup">
              Sign up
            </Link>
          </p>
        </form>
      </section>
    </main>
  )
}
