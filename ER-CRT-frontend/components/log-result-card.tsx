"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import type { AnalyzeResponse } from "@/lib/api"

function categoryVariant(cat: string) {
  const c = cat.toLowerCase()
  if (c.includes("error") || c.includes("fail")) return "destructive" as const
  if (c.includes("success") || c.includes("fix")) return "default" as const
  return "secondary" as const
}

export function LogResultCard({ data }: { data: AnalyzeResponse }) {
  const variant = categoryVariant(data.category || "")
  return (
    <Card className="border">
      <CardHeader className="flex flex-row items-center justify-between">
        <CardTitle className="text-base">AI Analysis</CardTitle>
        <Badge variant={variant}>{data.category || "Info"}</Badge>
      </CardHeader>
      <CardContent className="space-y-3">
        <div>
          <div className="text-sm font-medium">Explanation</div>
          <p className="text-sm opacity-90">{data.explanation}</p>
        </div>
        <div>
          <div className="text-sm font-medium">Suggested Fix</div>
          <p className="text-sm opacity-90">{data.fix}</p>
        </div>
        <details className="rounded-md bg-muted/40 p-3">
          <summary className="text-sm font-medium">View Raw Log</summary>
          <pre className="mt-2 overflow-auto rounded-md bg-muted p-3 text-xs">{data.raw_log}</pre>
        </details>
      </CardContent>
    </Card>
  )
}
