"use client"

import { Navbar } from "@/components/navbar"
import { Sidebar } from "@/components/sidebar"
import { Protected } from "@/components/protected"
import { LogInputBox } from "@/components/log-input-box"
import { LogResultCard } from "@/components/log-result-card"
import { Loader } from "@/components/loader"
import { analyzeLog, type AnalyzeResponse } from "@/lib/api"
import { useState } from "react"
import { useToast } from "@/hooks/use-toast"

export default function ErrorAnalyzerPage() {
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<AnalyzeResponse | null>(null)
  const { toast } = useToast()

  const onAnalyze = async (text: string) => {
    setLoading(true)
    setResult(null)
    try {
      const data = await analyzeLog(text)
      setResult(data)
      const curr = Number(localStorage.getItem("analyzeCount") || "0")
      localStorage.setItem("analyzeCount", String(curr + 1))
    } catch (e: any) {
      toast({ title: "Analyze failed", description: e?.message || "Failed to analyze log" })
    } finally {
      setLoading(false)
    }
  }

  return (
    <Protected>
      <div className="min-h-screen">
        <Navbar />
        <div className="mx-auto grid max-w-6xl grid-cols-1 gap-4 px-4 py-6 md:grid-cols-[14rem_1fr]">
          <Sidebar />
          <main className="space-y-6">
            <section className="rounded-xl border bg-card p-6">
              <h1 className="text-xl font-semibold text-balance">Error Analyzer</h1>
              <p className="mt-1 text-sm opacity-80">Paste your error logs to get AI explanations and fixes.</p>
              <div className="mt-4">
                <LogInputBox onAnalyze={onAnalyze} />
              </div>
            </section>

            {loading && <Loader />}

            {!loading && result && (
              <section className="space-y-3">
                <LogResultCard data={result} />
              </section>
            )}
          </main>
        </div>
      </div>
    </Protected>
  )
}
