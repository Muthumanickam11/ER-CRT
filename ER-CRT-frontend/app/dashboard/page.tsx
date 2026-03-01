"use client"

import { Navbar } from "@/components/navbar"
import { Sidebar } from "@/components/sidebar"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Protected } from "@/components/protected"
import { useEffect, useState } from "react"

function useAnalyzeCount() {
  const [count, setCount] = useState(0)
  useEffect(() => {
    const c = Number(localStorage.getItem("analyzeCount") || "0")
    setCount(c)
  }, [])
  return count
}

export default function DashboardPage() {
  const count = useAnalyzeCount()
  return (
    <Protected>
      <div className="min-h-screen">
        <Navbar />
        <div className="mx-auto grid max-w-6xl grid-cols-1 gap-4 px-4 py-6 md:grid-cols-[14rem_1fr]">
          <Sidebar />
          <main className="space-y-4">
            <section className="rounded-xl border bg-card p-6">
              <h1 className="text-xl font-semibold text-balance">Welcome to your Dashboard</h1>
              <p className="mt-1 text-sm opacity-80">Track your analysis activity at a glance.</p>
            </section>
            <section className="grid grid-cols-1 gap-4 md:grid-cols-3">
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">Total Logs Analyzed</CardTitle>
                </CardHeader>
                <CardContent className="text-2xl font-semibold">{count}</CardContent>
              </Card>
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">Recent Activity</CardTitle>
                </CardHeader>
                <CardContent className="text-sm opacity-80">Your latest AI fix summaries will appear here.</CardContent>
              </Card>
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">Categories</CardTitle>
                </CardHeader>
                <CardContent className="text-sm opacity-80">Database, Network, Auth, etc.</CardContent>
              </Card>
            </section>
          </main>
        </div>
      </div>
    </Protected>
  )
}
